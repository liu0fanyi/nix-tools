"""Record Fuzzel startup milestones and bounded samples of slow launches."""

import os
from pathlib import Path
import re
import selectors
import socket
import subprocess
import sys
import time


STAGES = {
    b"apps loaded": "apps_loaded",
    b"icon themes loaded": "icon_themes_loaded",
    b"icon paths resolved": "icon_paths_resolved",
    b"frame rendered": "first_frame",
}
TIMING = re.compile(rb"timing\.c:\d+: ([a-z ]+) in (\d+)s (\d+)\xc2\xb5s")
SAMPLE_AT = (1, 5, 15, 30, 60)


def read_proc(path):
    try:
        return Path("/proc", path).read_text().strip()
    except OSError:
        return ""


def wait_state(pid):
    stat = read_proc(f"{pid}/stat").rpartition(") ")[2]
    if not stat:
        return "?"
    channel = read_proc(f"{pid}/wchan") or "?"
    return f"{stat[0]}/{channel}"


def pressure(resource):
    # The full line measures simultaneous stalls of all non-idle tasks.
    for line in read_proc(f"pressure/{resource}").splitlines():
        if line.startswith("full "):
            return line.split()[1].removeprefix("avg10=")
    return "?"


def main(command):
    start = time.monotonic()
    niri = re.search(r"\.(\d+)\.sock$", os.environ.get("NIRI_SOCKET", ""))
    seen = set()
    last_stage = "start"

    with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM | socket.SOCK_NONBLOCK) as journal:
        def log(event, details=""):
            elapsed_ms = round((time.monotonic() - start) * 1000)
            message = (
                f"SYSLOG_IDENTIFIER=fuzzel-startup\nPRIORITY=6\n"
                f"MESSAGE=pid={os.getpid()} elapsed_ms={elapsed_ms} stage={event} {details}\n"
            )
            try:
                journal.sendto(message.encode(), "/run/systemd/journal/socket")
            except OSError:
                pass

        # Launch first so a slow journald cannot hold up Fuzzel.
        try:
            process = subprocess.Popen(
                [
                    *command, "--log-no-syslog", "--log-colorize=never",
                    "--log-level=info", "--print-timing-info",
                ],
                stderr=subprocess.PIPE,
            )
        except OSError as error:
            log("exec_failed", f"errno={error.errno}")
            return 1
        log("start", f"fuzzel_pid={process.pid}")
        deadlines = iter(SAMPLE_AT)
        next_sample = next(deadlines)
        pending = b""

        with selectors.DefaultSelector() as selector:
            selector.register(process.stderr, selectors.EVENT_READ)
            while True:
                elapsed = time.monotonic() - start
                if "first_frame" not in seen and elapsed >= next_sample:
                    log(
                        "waiting",
                        f"last_stage={last_stage} fuzzel={wait_state(process.pid)} "
                        f"niri={wait_state(niri[1]) if niri else '?'} "
                        f"io_full_avg10={pressure('io')} memory_full_avg10={pressure('memory')}",
                    )
                    next_sample = next(deadlines, float("inf"))
                    while next_sample <= elapsed:
                        next_sample = next(deadlines, float("inf"))
                timeout = max(0, min(next_sample - elapsed, 1))
                if "first_frame" in seen:
                    timeout = 1
                if not selector.select(timeout):
                    if process.poll() is not None:
                        break
                    continue
                chunk = os.read(process.stderr.fileno(), 8192)
                if not chunk:
                    break
                lines = (pending + chunk).split(b"\n")
                pending = lines.pop()
                for line in lines:
                    phase, details = "", ""
                    timing = TIMING.search(line)
                    if timing:
                        phase = STAGES.get(timing[1], "")
                        duration_us = int(timing[2]) * 1_000_000 + int(timing[3])
                        details = f"duration_us={duration_us}"
                    elif b"info: main.c:" in line and b": version:" in line:
                        phase = "initialized"
                    elif b"info: wayland.c:" in line and b"gamma-correct blending:" in line:
                        phase = "wayland_connected"
                    elif b"info: fcft.c:" in line and b": size=" in line:
                        phase = "font_loaded"
                    if phase and phase not in seen:
                        seen.add(phase)
                        last_stage = phase
                        log(phase, details)

        status = process.wait()
        if "first_frame" not in seen or status > 0:
            log("exit", f"status={status} last_stage={last_stage}")
        return status if status >= 0 else 128 - status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

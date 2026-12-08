#!/usr/bin/env python3
"""Maintain a repository overview and publish only its Markdown reading entry."""
import argparse
from datetime import date
import fcntl
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import shlex
import subprocess
import sys
import tempfile

START = "<!-- recent-commits:start -->"
END = "<!-- recent-commits:end -->"
DATED_TABLES = "<!-- work-progress:dated-tables -->"
TABLE_PREVIEW_ROWS = 8
TABLES = {"tasks": "待办", "bugs": "Bug"}
COLUMNS = ("ID", "日期", "条目", "状态", "下一步")
NO_DATE = "—"
COMPLETED_STATES = {"已关闭", "已验收", "已结项"}
MUTED_CELL = '<span style="opacity:0.68;filter:grayscale(1)">'
CELL_END = "</span>"
ROW_ID = re.compile(r" <!-- progress-id:([a-z0-9][a-z0-9_-]*) -->$")
DISPLAY_ID = re.compile(r"([TB])-([0-9]{3,})")
NEXT_NUMBER = re.compile(r"^<!-- progress-next-number: ([1-9][0-9]*) -->\n\n", re.M)
ROW_LINK = re.compile(r"^\[((?:\\.|[^\\\]])*)\](?=\()")


def repository(path):
    root = Path(path).resolve()
    actual = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--show-toplevel"], text=True).strip()
    if Path(actual).resolve() != root:
        raise ValueError("--repo must name the repository root")
    source = root / "specs/README.md"
    if source.is_symlink() or source.parent.is_symlink() or not source.is_file():
        raise ValueError("Create a regular specs/README.md from confirmed specs first")
    return root, source


def fold_table(header, rows):
    preview = "\n".join(header + rows[:TABLE_PREVIEW_ROWS])
    remaining = rows[TABLE_PREVIEW_ROWS:]
    if not remaining:
        return preview
    overflow = "\n".join(header + remaining)
    return (
        f"{preview}\n\n<details>\n<summary>展开剩余 {len(remaining)} 条</summary>\n\n"
        f"{overflow}\n\n</details>"
    )


def fold_current_status(text):
    table_lines = r"(?:^\|[^\n]*\|[ \t]*\n)+"
    section = re.search(r"^## 当前情况[ \t]*\n(?P<body>.*?)(?=^## |\Z)", text, re.M | re.S)
    if not section:
        return text
    table = re.search(
        rf"(?P<main>{table_lines})(?:\n<details>\n<summary>展开剩余 \d+ 条</summary>\n\n"
        rf"(?P<overflow>{table_lines})\n</details>\n)?",
        section["body"], re.M,
    )
    if not table:
        return text
    header = table["main"].splitlines()[:2]
    rows = table["main"].splitlines()[2:]
    if table["overflow"]:
        overflow = table["overflow"].splitlines()
        if overflow[:2] != header:
            raise ValueError("Current status preview and expanded table need matching headers")
        rows += overflow[2:]
    start = section.start("body") + table.start()
    end = section.start("body") + table.end()
    return text[:start] + fold_table(header, rows) + "\n" + text[end:]


def recent(root, dated_tables=False):
    command = ["git", "-C", str(root), "log", "--no-merges"]
    if dated_tables:
        command += ["--date=format-local:%Y-%m-%d", "--format=%cd%x09%h%x09%s"]
        env = {**os.environ, "TZ": "Asia/Shanghai"}
    else:
        command += ["-100", "--format=%cs%x09%h%x09%s"]
        env = None
    output = subprocess.check_output(command, env=env, text=True)
    rows = []
    for line in output.splitlines():
        date, sha, subject = line.split("\t", 2)
        if re.match(r"^(?:docs?|tests?|ci|build|chore)(?:\(|!|:)|^(?:Record|Document) ", subject, re.I):
            continue
        # Display commit subjects as text; do not interpret Markdown or HTML.
        subject = re.sub(r"([\\`*_{}\[\]()<>#!|])", r"\\\1", subject)
        rows.append((date, subject, f"`{sha}`"))
    rows.sort(key=lambda row: row[0], reverse=True)
    if dated_tables:
        header = ["| 日期 | 变化 | 提交 |", "| --- | --- | --- |"]
        return "\n" + fold_table(header, list(map(markdown_row, rows))) + "\n"
    return "\n".join("- " + " · ".join(row) for row in rows[:8]) or "- 尚无可显示的功能提交。"


def refreshed(root, text):
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError("specs/README.md needs exactly one recent-commits marker pair")
    before, rest = text.split(START)
    _, after = rest.split(END)
    dated_tables = DATED_TABLES in text
    if dated_tables:
        before = fold_current_status(before)
    return before + START + "\n" + recent(root, dated_tables) + "\n" + END + after


def markdown_row(cells):
    return "| " + " | ".join(cells) + " |"


def split_row(line):
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip()[1:-1])]


def checked_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("Use YYYY-MM-DD for the recorded date")
    return date.fromisoformat(value).isoformat()


def incoming_row(record):
    required = {"date", "title", "status", "next"}
    if not isinstance(record, dict) or not required <= record.keys() or record.keys() - required - {"link", "id"}:
        raise ValueError("Each row needs date, title, status and next, with optional link and id")
    if any(not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1
           for value in record.values()):
        raise ValueError("Every row field must be nonempty single-line text")
    title = record["title"].strip()
    label = re.sub(r"([\\\[\]|<>])", r"\\\1", title)
    link = record.get("link")
    if link:
        if re.search(r"[\s()|<>\\]", link) or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", link) and not link.startswith(("https://", "http://")):
            raise ValueError("Use a relative spec link or an HTTP(S) link")
        label = f"[{label}]({link})"
    key = record.get("id")
    if key and not DISPLAY_ID.fullmatch(key):
        marker = ROW_ID.fullmatch(f" <!-- progress-id:{key} -->")
        if not marker:
            raise ValueError("Use lowercase letters, digits, underscores or hyphens for id")
        label += marker[0]
    cells = [checked_date(record["date"]), label]
    cells.extend(record[field].strip().replace("|", r"\|") for field in ("status", "next"))
    return key, title, cells


def row_identity(label):
    marker = ROW_ID.search(label)
    if marker:
        label = label[:marker.start()]
    link = ROW_LINK.match(label)
    title = re.sub(r"\\([\\\[\]|<>])", r"\1", link[1] if link else label)
    return marker[1] if marker else None, title


def update_table(text, heading, records):
    is_bug_table = heading == TABLES["bugs"]
    prefix = "B" if is_bug_table else "T"
    sections = list(re.finditer(r"^## " + re.escape(heading) + r"[ \t]*$", text, re.M))
    if not sections:
        if records is None:
            return text
        following_headings = "最近变化"
        if DATED_TABLES in text:
            following_headings = ("当前情况|" if is_bug_table else "Bug|当前情况|") + following_headings
        following = re.search(r"^## (?:" + following_headings + r")[ \t]*$", text, re.M)
        if not following:
            raise ValueError("Missing overview section: " + heading)
        position = following.start()
        text = text[:position] + f"## {heading}\n\n" + text[position:]
        return update_table(text, heading, records)
    if len(sections) != 1:
        raise ValueError("Expected one section: " + heading)
    start = sections[0].end()
    following = re.search(r"^## ", text[start:], re.M)
    end = start + following.start() if following else len(text)
    section = text[start:end]
    stored_numbers = NEXT_NUMBER.findall(section)
    if len(stored_numbers) > 1:
        raise ValueError("Expected one number counter in " + heading)
    section = NEXT_NUMBER.sub("", section)
    tables = list(re.finditer(r"(?:^\|[^\n]*\|[ \t]*\n?)+", section, re.M))
    if len(tables) > 1:
        raise ValueError("Expected one overview table in " + heading)
    rows = []
    if tables:
        table = tables[0]
        header, separator, *body = map(split_row, table[0].splitlines())
        if tuple(header) not in (COLUMNS, COLUMNS[1:], COLUMNS[2:]) or len(separator) != len(header):
            raise ValueError("Unexpected overview columns in " + heading)
        if any(len(row) != len(header) for row in body):
            raise ValueError("Malformed overview row in " + heading)
        legacy_columns = len(COLUMNS) - len(header)
        missing_cells = ["", NO_DATE][:legacy_columns]
        rows = [missing_cells + row for row in body]
        rows = [
            [cell[len(MUTED_CELL):-len(CELL_END)]
             if cell.startswith(MUTED_CELL) and cell.endswith(CELL_END) else cell
             for cell in row]
            for row in rows
        ]
    elif records is None:
        return text

    used_numbers = set()
    for row in rows:
        if row[1] != NO_DATE:
            checked_date(row[1])
        if row[0]:
            match = DISPLAY_ID.fullmatch(row[0])
            if not match or match[1] != prefix:
                raise ValueError("Invalid overview ID: " + row[0])
            number = int(match[2])
            if number < 1 or match[2] != f"{number:03d}" or number in used_numbers:
                raise ValueError("Invalid or duplicate overview ID: " + row[0])
            used_numbers.add(number)

    next_number = max(int(stored_numbers[0]) if stored_numbers else 1,
                      max(used_numbers, default=0) + 1)
    for row in rows:
        if not row[0]:
            row[0] = f"{prefix}-{next_number:03d}"
            next_number += 1

    for record in records or ():
        key, title, cells = incoming_row(record)
        identities = [row_identity(row[2]) for row in rows]
        if key and DISPLAY_ID.fullmatch(key):
            matches = [i for i, row in enumerate(rows) if key == row[0]]
            if not matches:
                raise ValueError("Unknown overview ID in " + heading + ": " + key)
            key = None
        else:
            matches = [i for i, (row_key, _) in enumerate(identities) if key and key == row_key]
            if not matches:
                matches = [i for i, (row_key, row_title) in enumerate(identities)
                           if title == row_title and (not key or not row_key)]
        if len(matches) > 1:
            raise ValueError("Ambiguous overview row: " + title)
        if matches:
            index = matches[0]
            old_key, _ = identities[index]
            old_label = ROW_ID.sub("", rows[index][2])
            if "link" not in record and (link := ROW_LINK.match(old_label)):
                label = ROW_ID.sub("", cells[1])
                cells[1] = f"[{label}]{old_label[link.end():]}"
            if row_key := key or old_key:
                cells[1] = ROW_ID.sub("", cells[1]) + f" <!-- progress-id:{row_key} -->"
            rows[index] = [rows[index][0], *cells]
        else:
            rows.append([f"{prefix}-{next_number:03d}", *cells])
            next_number += 1
    rows.sort(key=lambda row: (
        row[3] not in COMPLETED_STATES,
        "" if row[1] == NO_DATE else row[1],
    ), reverse=True)
    rows = [
        [f"{MUTED_CELL}{cell}{CELL_END}" for cell in row]
        if row[3] in COMPLETED_STATES else row
        for row in rows
    ]
    rendered = (f"<!-- progress-next-number: {next_number} -->\n\n"
                + "\n".join(map(markdown_row, (COLUMNS, ("---",) * len(COLUMNS), *rows))) + "\n")
    if tables:
        section = section[:table.start()] + rendered + section[table.end():]
    else:
        if section.strip() == "暂无已登记项":
            section = ""
        section = section.rstrip() + "\n\n" + rendered + "\n"
    return text[:start] + section + text[end:]


def with_updates(root, text, updates):
    if not isinstance(updates, dict) or not updates.keys() <= TABLES.keys():
        raise ValueError("Use a JSON object with tasks and/or bugs arrays")
    for key, heading in TABLES.items():
        if key in updates:
            if not isinstance(updates[key], list):
                raise ValueError(f"{key} must be an array")
            text = update_table(text, heading, updates[key])
        else:
            text = update_table(text, heading, None)
    return refreshed(root, text)


def apply_updates(root, source, updates):
    # Lock the directory, whose identity remains stable across atomic replacement.
    lock = os.open(source.parent, os.O_RDONLY)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        original = source.read_text()
        result = with_updates(root, original, updates)
        reading_entry(root, result)
        if result != original:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=source.parent, delete=False) as temp:
                pending = Path(temp.name)
                try:
                    temp.write(result)
                    temp.flush()
                    pending.chmod(0o644)
                    pending.replace(source)
                finally:
                    pending.unlink(missing_ok=True)
    finally:
        os.close(lock)


def reading_entry(root, text):
    # The source lives in specs/, while the NUC reading entry lives at project root.
    def link(match):
        target = match[1]
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith(("#", "/")):
            return match[0]
        path, sep, anchor = target.partition("#")
        relocated = posixpath.normpath("specs/" + path)
        if relocated == ".." or relocated.startswith("../"):
            raise ValueError("Overview link escapes repository: " + target)
        local = root / relocated
        if not local.exists() or not local.resolve().is_relative_to(root):
            raise ValueError("Missing or external overview link: " + target)
        return "](" + relocated + (sep + anchor if sep else "") + ")"
    return re.sub(r"\]\(([^)\s]+)\)", link, text)


REGISTRY = Path(__file__).resolve().parents[3] / "project/projects.json"
PROJECTS_ROOT = "/home/liou/dufs-lan/projects"


def registrations():
    data = json.loads(REGISTRY.read_text())
    if data["remote_host"] != "liou@nuc.local" or data["remote_root"] != PROJECTS_ROOT:
        raise ValueError("Unexpected project publication registry")
    names = [p["name"] for p in data["projects"]]
    if len(names) != len(set(names)) or any(not re.fullmatch(r"[a-zA-Z0-9_-]+", n) for n in names):
        raise ValueError("Unique safe project names required")
    return data["projects"]


def registered(root):
    if "/xiaoqiang/" in str(root) + "/":
        raise ValueError("xiaoqiang is excluded; retain its original dedicated publication rules")
    projects = registrations()
    for project in projects:
        if str(root) == project["root"]:
            return project
    worktrees = subprocess.run(
        ["git", "-C", str(root), "worktree", "list", "--porcelain", "-z"],
        capture_output=True, text=True,
    )
    linked_roots = {line.removeprefix("worktree ") for line in worktrees.stdout.split("\0")
                    if line.startswith("worktree ")}
    for project in projects:
        if str(root) in project.get("aliases", []) or project["root"] in linked_roots:
            mirror = f'{PROJECTS_ROOT}/{project["name"]}.md'
            raise ValueError(
                f"NUC mirror was not updated: {mirror}. This worktree is not the "
                f"publication source. Reconcile the overview with the owning project at "
                f'{project["root"]} before publishing from there.'
            )
    raise ValueError("Register the owning project centrally before publication")


def source_url(root):
    remotes = subprocess.check_output(["git", "-C", str(root), "remote"], text=True).splitlines()
    remote = "product" if "product" in remotes else "origin" if "origin" in remotes else None
    if not remote:
        return None
    raw = subprocess.check_output(["git", "-C", str(root), "remote", "get-url", remote], text=True).strip()
    match = re.fullmatch(r"git@(github.com|gitee.com):([a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+?)(?:\.git)?", raw)
    if not match:
        match = re.fullmatch(r"(?:https://|ssh://git@)(github.com|ssh.github.com|gitee.com)(?::443)?/([a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+?)(?:\.git)?", raw)
    if not match:
        return None
    host = match[1].replace("ssh.github.com", "github.com")
    sha = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    published = subprocess.check_output(["git", "-C", str(root), "for-each-ref", "--format=%(refname)", "--contains", sha, "refs/remotes/" + remote + "/"], text=True).strip()
    if not published:
        return None  # Local-only or failed pushes must not produce broken source links.
    return "https://" + host + "/" + match[2] + "/blob/" + sha + "/"


def project_entry(root, text):
    # Keep source links local in Git, but publish only the concise Markdown overview.
    # Details link to the exact existing Git commit; no spec tree or source is uploaded.
    reading_entry(root, text)  # Validate local references and repository containment.
    base = source_url(root)
    def link(match):
        label, target = match[1], match[2]
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith(("#", "/")):
            return match[0]
        path, sep, anchor = target.partition("#")
        relocated = posixpath.normpath("specs/" + path)
        if not base:
            return label  # No invented remote or broken links for local-only repositories.
        tracked = subprocess.run(["git", "-C", str(root), "ls-files", "--error-unmatch", relocated], capture_output=True)
        changed = subprocess.run(["git", "-C", str(root), "diff", "--quiet", "HEAD", "--", relocated], capture_output=True)
        if tracked.returncode or changed.returncode:
            return label + "（本地记录待提交）"
        from urllib.parse import quote
        return "[" + label + "](" + base + quote(relocated, safe="/") + (sep + anchor if sep else "") + ")"
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)


def local_overview(project):
    source = Path(project["root"]) / "specs/README.md"
    try:
        if source.is_symlink() or source.parent.is_symlink():
            return None
        return source.read_text()
    except (FileNotFoundError, NotADirectoryError, IsADirectoryError):
        return None


def published_overviews(names):
    # Only the safe names from the registry reach this read-only SSH command.
    directory = shlex.quote(PROJECTS_ROOT)
    keys = " ".join(shlex.quote(name) for name in names)
    command = (
        f"if test -d {directory}; then cd {directory} || exit 1; "
        f"for name in {keys}; do "
        'if test -f "$name.md" && ! test -L "$name.md"; then printf "%s\\n" "$name"; fi; '
        "done; fi"
    )
    result = subprocess.run(["ssh", "liou@nuc.local", command], check=True, capture_output=True, text=True)
    return set(names).intersection(result.stdout.splitlines())


def index_entry(find_mirrors=None):
    lines = ["# 工程总纲", "", "每个项目一份 Markdown；项目名称可打开当前情况、后续计划、待处理问题与最近变化。", ""]
    projects = registrations()
    sources = {p["name"]: local_overview(p) for p in projects}
    unavailable = [name for name, text in sources.items() if text is None]
    mirrored = find_mirrors(unavailable) if unavailable and find_mirrors else set()
    for category in dict.fromkeys(p["category"] for p in projects):
        lines += ["## " + category, "", "| 项目 | 当前情况 |", "| --- | --- |"]
        for project in projects:
            if project["category"] != category:
                continue
            name = project["name"]
            text = sources[name]
            label = f"[{name}]({name}.md)"
            if text is None:
                if name in mirrored:
                    lines.append(f"| {label} | 本机总纲暂不可用，显示上次同步版本 |")
                else:
                    lines.append(f"| {name} | 本机总纲暂不可用 |")
                continue
            section = text.partition("## 当前情况")[2].split("\n## ")[0]
            first = next((l[2:].strip() for l in section.splitlines() if l.startswith("- ")), "暂无已确认状态")
            first = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", first).replace("|", "\\|")
            lines.append(f"| {label} | {first} |")
        lines.append("")
    return "\n".join(lines)


def publish(root, text, destination=None, dry_run=False):
    project = registered(root)
    if destination is not None and destination.rstrip("/") != PROJECTS_ROOT:
        raise ValueError("Project summaries publish only to " + PROJECTS_ROOT)
    entries = {
        project["name"] + ".md": project_entry(root, text),
        "README.md": index_entry(None if dry_run else published_overviews),
    }
    with tempfile.TemporaryDirectory(prefix="project-overview-") as temp:
        stage = Path(temp)
        for name, body in entries.items():
            (stage / name).write_text(body)
            (stage / name).chmod(0o644)
        mkdir = ["ssh", "liou@nuc.local", "mkdir -p -m 755 " + shlex.quote(PROJECTS_ROOT)]
        # Explicit files only; never --delete on the shared projects directory.
        transfer = ["rsync", "-ptz", "--checksum", "--chmod=F644", *[str(stage/name) for name in entries], "liou@nuc.local:" + PROJECTS_ROOT + "/"]
        if dry_run:
            print(entries[project["name"] + ".md"], end="")
            print(shlex.join(mkdir)); print(shlex.join(transfer))
            return
        subprocess.run(mkdir, check=True)
        subprocess.run(transfer, check=True)
        result = subprocess.run(transfer[:1] + ["--dry-run", "--itemize-changes"] + transfer[1:], check=True, capture_output=True, text=True)
        if result.stdout.strip():
            raise ValueError("Overview mirror mismatch: " + result.stdout)
        print("Verified project overview: " + PROJECTS_ROOT + "/" + project["name"] + ".md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--entry", action="store_true", help="Render the current overview with project-root links")
    group.add_argument("--write", action="store_true", help="Update the local overview and refresh recent commits")
    group.add_argument("--publish", action="store_true", help="Publish only README.md to an explicit project mirror")
    parser.add_argument("--remote-dir")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--updates", help="JSON file with tasks/bugs arrays, or - for stdin (requires --write)")
    args = parser.parse_args()
    if args.updates and not args.write:
        parser.error("--updates requires --write")
    try:
        root, source = repository(args.repo)
        text = source.read_text()
        if args.entry:
            print(project_entry(root, text), end="")
        elif args.publish:
            publish(root, text, args.remote_dir, args.dry_run)
        else:
            updates = {}
            if args.updates:
                updates = json.load(sys.stdin) if args.updates == "-" else json.loads(Path(args.updates).read_text())
            if args.write and not args.dry_run:
                apply_updates(root, source, updates)
            else:
                result = with_updates(root, text, updates)
                reading_entry(root, result)
                print(result, end="")
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()

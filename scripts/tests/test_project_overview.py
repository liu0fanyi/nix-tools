import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

source = Path(__file__).parents[1] / "../config/agent-rules/skills/work-progress/scripts/overview.py"
spec = importlib.util.spec_from_file_location("overview", source.resolve())
overview = importlib.util.module_from_spec(spec)
spec.loader.exec_module(overview)


class OverviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Synthetic Test")
        self.git("config", "user.email", "test@example.invalid")
        (self.root / "specs/001-demo").mkdir(parents=True)
        (self.root / "specs/001-demo/tasks.md").write_text("- [ ] 已确认的下一步")
        (self.root / "README.md").write_text("repo")
        self.text = "# Demo\n[计划](001-demo/tasks.md) · [仓库](../README.md)\n## 最近变化\n" + overview.START + "\n" + overview.END + "\n"
        (self.root / "specs/README.md").write_text(self.text)
        registry = self.root / "registry.json"
        registry.write_text(json.dumps({"remote_host":"liou@nuc.local", "remote_root":overview.PROJECTS_ROOT,
            "projects":[{"name":"demo", "root":str(self.root), "aliases":[str(self.root/"alias")], "category":"Test"}]}))
        patcher = patch.object(overview, "REGISTRY", registry)
        patcher.start(); self.addCleanup(patcher.stop)

        self.git("add", ".")
        self.git("commit", "-qm", "修复编辑器跳动", "-m", "SYNTHETIC_SECRET_BODY")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True)

    def test_recent_uses_subjects_only_filters_maintenance_and_escapes_markup(self):
        for i in range(10):
            self.git("commit", "--allow-empty", "-qm", f"feat: 变化 {i}")
        self.git("commit", "--allow-empty", "-qm", "docs: 更新总纲")
        self.git("commit", "--allow-empty", "-qm", "feat: [unsafe](https://example.invalid)")
        result = overview.refreshed(self.root, self.text)
        self.assertEqual(len([line for line in result.splitlines() if line.startswith("- ")]), 8)
        self.assertNotIn("更新总纲", result)
        self.assertNotIn("SYNTHETIC_SECRET_BODY", result)
        self.assertIn(r"\[unsafe\]", result)
        self.assertIn("已确认的下一步", (self.root / "specs/001-demo/tasks.md").read_text())

    def test_dated_tables_use_full_history_and_keep_status_after_tracking_tables(self):
        status = "## 当前情况\n\n| 日期 | 状态 | 依据 |\n| --- | --- | --- |\n| 2026-12-08 | 已实测 | [记录](001-demo/tasks.md) |"
        text = (overview.DATED_TABLES + "\n" + self.text).replace("## 最近变化", status + "\n\n## 最近变化")
        for i in range(9):
            self.git("commit", "--allow-empty", "-qm", f"feat: 变化 {i}")
        for i in range(100):
            self.git("commit", "--allow-empty", "-qm", f"docs: 文档 {i}")
        with patch.dict("os.environ", {"GIT_COMMITTER_DATE": "2026-12-07T17:00:00+00:00"}):
            self.git("commit", "--allow-empty", "-qm", "feat: [X|Y]", "-m", "SYNTHETIC_SECRET_BODY")

        item = {"date": "2026-12-08", "title": "待检查", "status": "待验收", "next": "查看记录"}
        result = overview.with_updates(self.root, text, {"tasks": [item], "bugs": [item]})
        self.assertLess(result.index("## 待办"), result.index("## Bug"))
        self.assertLess(result.index("## Bug"), result.index(status))
        self.assertIn(status, result)
        table = result.split(overview.START)[1].split(overview.END)[0]
        self.assertEqual(len([line for line in table.splitlines() if line.startswith("| 20")]), 11)
        self.assertIn("<summary>展开剩余 3 条</summary>", table)
        self.assertIn(r"| 2026-12-08 | feat: \[X\|Y\] |", table)
        self.assertNotIn("SYNTHETIC_SECRET_BODY", table)

    def test_manual_status_folds_and_refills_without_losing_records(self):
        header = "| 日期 | 状态 | 依据 |\n| --- | --- | --- |\n"
        rows = [f"| 2026-12-{day:02d} | 状态 {day} | [记录](001-demo/tasks.md) |\n" for day in range(10, 0, -1)]
        text = (overview.DATED_TABLES + "\n" + self.text).replace(
            "## 最近变化", "## 当前情况\n\n" + header + "".join(rows) + "\n备注保留。\n\n## 最近变化"
        )
        result = overview.refreshed(self.root, text)
        preview, expanded = result.split("<details>", 1)
        self.assertIn(rows[7], preview)
        self.assertIn("<summary>展开剩余 2 条</summary>", expanded)
        self.assertIn(rows[8], expanded)
        self.assertTrue(all(result.count(row) == 1 for row in rows))
        self.assertEqual(overview.refreshed(self.root, result), result)

        edited = result.replace(rows[0], "").replace(rows[9], "")
        refreshed = overview.refreshed(self.root, edited)
        self.assertNotIn("<details>", refreshed)
        self.assertTrue(all(refreshed.count(row) == 1 for row in rows[1:9]))
        self.assertIn("备注保留。", refreshed)

    def test_entry_relocates_links_and_rejects_missing_and_escape(self):
        entry = overview.reading_entry(self.root, self.text)
        self.assertIn("](specs/001-demo/tasks.md)", entry)
        self.assertIn("](README.md)", entry)
        for bad in ["../../outside.md", "missing.md"]:
            with self.assertRaises(ValueError):
                overview.reading_entry(self.root, f"[bad]({bad})")
        (self.root / "specs/link").symlink_to("/etc/hosts")
        with self.assertRaises(ValueError):
            overview.reading_entry(self.root, "[bad](link)")

    def test_dry_run_changes_neither_local_source_nor_remote(self):
        src = self.root / "specs/README.md"
        before = src.read_bytes()
        subprocess.run(["python3", str(source.resolve()), "--repo", str(self.root), "--write", "--dry-run"], check=True, capture_output=True)
        self.assertEqual(src.read_bytes(), before)
        actual_run = subprocess.run
        with patch.object(overview.subprocess, "run", side_effect=actual_run) as run:
            overview.publish(self.root, self.text, overview.PROJECTS_ROOT, True)
            self.assertTrue(all(call.args[0][0] == "git" for call in run.call_args_list))

    def update(self, payload, *flags):
        return subprocess.run([
            "python3", str(source.resolve()), "--repo", str(self.root), "--write", "--updates", "-", *flags
        ], input=json.dumps(payload), capture_output=True, text=True)

    def test_updates_convert_legacy_rows_and_sort_by_recorded_date(self):
        content = ("## Bug\n\n| 条目 | 状态 | 下一步 |\n| --- | --- | --- |\n"
                   "| [历史条目](001-demo/tasks.md) | 待核对 | 原有内容 |\n\n")
        text = self.text.replace("## 最近变化", content + "## 最近变化")
        old = {"date": "2026-11-08", "title": "较早", "status": "待复现", "next": "打开文件"}
        new = {"date": "2026-12-04", "title": "今天", "status": "已登记", "next": "看 A|B",
               "link": "001-demo/tasks.md"}
        update = {"bugs": [old, new], "tasks": [new]}
        result = overview.with_updates(self.root, text, update)
        self.assertIn("## 待办", result)
        self.assertIn("| ID | 日期 | 条目 | 状态 | 下一步 |", result)
        bug = result.split("## Bug\n", 1)[1].split("\n## ", 1)[0]
        self.assertLess(bug.index("2026-12-04"), bug.index("2026-11-08"))
        self.assertIn(r"| B-003 | 2026-12-04 | [今天](001-demo/tasks.md) | 已登记 | 看 A\|B |", bug)
        self.assertIn("| B-001 | — | [历史条目](001-demo/tasks.md) | 待核对 | 原有内容 |", bug)
        self.assertEqual(result, overview.with_updates(self.root, result, update))
        self.assertIn("修复编辑器跳动", result)

    def test_closed_bugs_sort_last_and_preserve_links_when_reopened(self):
        example = {"date": "2026-12-01", "next": "核对", "link": "001-demo/tasks.md"}
        active = dict(example, title="仍待观察", status="已验收，观察")
        fixed = dict(example, date="2026-12-03", id="fixed", title="已验收项", status="已验收")
        closed = dict(example, date="2026-12-02", title="已关闭项", status="已关闭")
        result = overview.with_updates(self.root, self.text, {"bugs": [closed, active, fixed]})
        lines = {title: next(line for line in result.splitlines() if title in line)
                 for title in ("仍待观察", "已验收项", "已关闭项")}
        self.assertLess(result.index(lines["仍待观察"]), result.index(lines["已验收项"]))
        self.assertLess(result.index(lines["已验收项"]), result.index(lines["已关闭项"]))
        for title in ("已验收项", "已关闭项"):
            self.assertEqual(lines[title].count(overview.MUTED_CELL), 5)
            self.assertIn(f"[{title}](001-demo/tasks.md)", lines[title])
        self.assertNotIn(overview.MUTED_CELL, lines["仍待观察"])
        self.assertEqual(result, overview.with_updates(self.root, result, {}))
        self.assertIn("[已验收项](specs/001-demo/tasks.md)", overview.reading_entry(self.root, result))

        reopened = {key: value for key, value in fixed.items() if key != "link"}
        reopened["status"] = "待复验"
        result = overview.with_updates(self.root, result, {"bugs": [reopened]})
        accepted_line = next(line for line in result.splitlines() if "已验收项" in line)
        self.assertNotIn(overview.MUTED_CELL, accepted_line)
        self.assertIn("[已验收项](001-demo/tasks.md)", accepted_line)
        self.assertEqual(result.count("progress-id:fixed"), 1)
        self.assertLess(result.index("已验收项"), result.index("仍待观察"))

    def test_accepted_tasks_sort_last_and_restore_when_reopened(self):
        done = {"id": "completed", "title": "已验收待办", "date": "2026-12-06", "status": "已验收",
                "next": "验收完成", "link": "001-demo/tasks.md"}
        active = {"title": "待重开待办", "date": "2026-12-05", "status": "已安装，待验收", "next": "重开"}
        result = overview.with_updates(self.root, self.text, {"tasks": [active, done]})
        self.assertLess(result.index(active["title"]), result.index(done["title"]))
        accepted = next(line for line in result.splitlines() if done["title"] in line)
        self.assertEqual(accepted.count(overview.MUTED_CELL), 5)
        self.assertIn("[已验收待办](001-demo/tasks.md)", accepted)
        self.assertEqual(result, overview.with_updates(self.root, result, {}))
        self.assertIn("[已验收待办](specs/001-demo/tasks.md)", overview.reading_entry(self.root, result))
        reopened = dict(done, id="T-002", status="待复验")
        reopened.pop("link")
        result = overview.with_updates(self.root, result, {"tasks": [reopened]})
        self.assertIn("| T-002 | 2026-12-06 | [已验收待办](001-demo/tasks.md)", result)
        self.assertLess(result.index(done["title"]), result.index(active["title"]))
        self.assertNotIn(overview.MUTED_CELL, result)

    def test_upsert_uses_id_across_renames_and_title_across_link_changes(self):
        record = {"id": "editor-jump", "date": "2026-12-04", "title": "编辑器跳动",
                  "status": "已登记", "next": "查证", "link": "001-demo/tasks.md"}
        initial = overview.with_updates(self.root, self.text, {"bugs": [record]})
        completed = dict(record, title="编辑器位置跳动", status="已关闭", link="001-demo/tasks.md#复验")
        result = overview.with_updates(self.root, initial, {"bugs": [completed]})
        self.assertEqual(result.count("progress-id:editor-jump"), 1)
        self.assertNotIn("[编辑器跳动]", result)
        without_id = {k: v for k, v in completed.items() if k != "id"}
        without_id["link"] = "001-demo/tasks.md#另一次复验"
        result = overview.with_updates(self.root, result, {"bugs": [without_id]})
        self.assertEqual(result.count("progress-id:editor-jump"), 1)
        self.assertIn("另一次复验", result)

    def test_omitted_link_preserves_existing_references_across_updates(self):
        record = {"id": "editor-jump", "date": "2026-12-04", "title": "编辑器跳动",
                  "status": "已登记", "next": "查证", "link": "001-demo/tasks.md"}
        initial = overview.with_updates(self.root, self.text, {"bugs": [record]})
        initial = initial.replace("tasks.md) <!-- progress-id:", "tasks.md)／[复验](001-demo/tasks.md#复验) <!-- progress-id:")
        without_link = {key: value for key, value in record.items() if key != "link"}
        renamed = dict(without_link, title="编辑器位置跳动", status="待复现")
        result = overview.with_updates(self.root, initial, {"bugs": [renamed]})
        self.assertIn("[编辑器位置跳动](001-demo/tasks.md)／[复验](001-demo/tasks.md#复验)", result)
        update_status = {key: value for key, value in renamed.items() if key != "id"}
        result = overview.with_updates(self.root, result, {"bugs": [dict(update_status, status="已确认")]})
        self.assertIn("[编辑器位置跳动](001-demo/tasks.md)／[复验](001-demo/tasks.md#复验)", result)
        self.assertEqual(result.count("progress-id:editor-jump"), 1)
        self.assertIn("| 已确认 |", result)

    def test_cli_updates_preview_validation_and_atomic_write(self):
        overview_path = self.root / "specs/README.md"
        before = overview_path.read_bytes()
        record = {"title": "问题", "status": "待处理", "next": "打开原文",
                  "date": "2026-12-04", "link": "001-demo/tasks.md"}
        dry_run = self.update({"bugs": [record]}, "--dry-run")
        self.assertEqual(dry_run.returncode, 0, dry_run.stderr)
        self.assertIn("| B-001 | 2026-12-04 | [问题]", dry_run.stdout)
        self.assertEqual(overview_path.read_bytes(), before)
        for invalid in (dict(record, date="2026-02-31"), dict(record, link="missing.md")):
            self.assertNotEqual(self.update({"bugs": [record, invalid]}).returncode, 0)
            self.assertEqual(overview_path.read_bytes(), before)
        self.assertEqual(self.update({"bugs": [record]}).returncode, 0)
        self.assertEqual(overview_path.read_text(), dry_run.stdout)

    def test_two_update_commands_preserve_both_rows(self):
        invocations = []
        for title in ("并行甲", "并行乙"):
            payload = {"bugs": [{"date": "2026-12-04", "title": title, "status": "待处理", "next": "复验"}]}
            proc = subprocess.Popen([
                "python3", str(source.resolve()), "--repo", str(self.root), "--write", "--updates", "-"
            ], stdin=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            proc.stdin.write(json.dumps(payload))
            proc.stdin.close()
            invocations.append(proc)
        for proc in invocations:
            self.assertEqual(proc.wait(timeout=10), 0, proc.stderr.read())
            proc.stderr.close()
        text = (self.root / "specs/README.md").read_text()
        self.assertIn("并行甲", text)
        self.assertIn("并行乙", text)
        self.assertEqual(text.count("| B-001 |"), 1)
        self.assertEqual(text.count("| B-002 |"), 1)

    def test_existing_tables_get_stable_ids_without_updates(self):
        legacy = ("## 待办\n\n| 日期 | 条目 | 状态 | 下一步 |\n| --- | --- | --- | --- |\n"
                  "| 2026-12-03 | 旧任务 | 待办 | 复验 |\n\n")
        text = self.text.replace("## 最近变化", legacy + "## 最近变化")
        text = overview.with_updates(self.root, text, {})
        self.assertIn("| T-001 | 2026-12-03 | 旧任务 |", text)
        self.assertEqual(text, overview.with_updates(self.root, text, {}))
        renamed = {"id": "T-001", "date": "2026-12-03", "title": "新任务名称", "status": "待办", "next": "复验"}
        text = overview.with_updates(self.root, text, {"tasks": [renamed]})
        self.assertIn("| T-001 | 2026-12-03 | 新任务名称 |", text)
        self.assertNotIn("旧任务", text)
        with self.assertRaisesRegex(ValueError, "Unknown overview ID"):
            overview.with_updates(self.root, text, {"tasks": [dict(renamed, id="T-002")]})

    def test_public_id_preserves_closed_row_links_and_deleted_number_is_not_reused(self):
        record = {"date": "2026-12-04", "title": "问题", "status": "待处理",
                  "next": "复验", "id": "tracked", "link": "001-demo/tasks.md"}
        text = overview.with_updates(self.root, self.text, {"bugs": [record]})
        update = {key: value for key, value in record.items() if key != "link"}
        update.update(id="B-001", title="问题改名", status="已关闭")
        text = overview.with_updates(self.root, text, {"bugs": [update]})
        line = next(line for line in text.splitlines() if "问题改名" in line)
        self.assertIn(overview.MUTED_CELL + "B-001" + overview.CELL_END, line)
        self.assertIn("[问题改名](001-demo/tasks.md) <!-- progress-id:tracked -->", line)
        removed = text.replace(line + "\n", "")
        text = overview.with_updates(self.root, removed, {"bugs": [record]})
        self.assertIn("| B-002 |", text)

    def test_publish_is_only_named_overview_and_index_no_delete_with_checksum(self):
        calls = []
        actual_run = subprocess.run
        def run(command, **kwargs):
            if command[0] == "git":
                return actual_run(command, **kwargs)
            calls.append(command)
            if command[0] == "rsync":
                self.assertEqual({Path(p).name for p in command[-3:-1]}, {"demo.md", "README.md"})
                self.assertEqual(Path(command[-3]).read_text(), overview.project_entry(self.root, self.text))
            return subprocess.CompletedProcess(command, 0, stdout="", stderr="")
        with patch.object(overview.subprocess, "run", side_effect=run):
            overview.publish(self.root, self.text, overview.PROJECTS_ROOT, False)
        self.assertEqual(len(calls), 3)
        self.assertEqual(calls[1][-1], "liou@nuc.local:" + overview.PROJECTS_ROOT + "/")
        self.assertIn("--checksum", calls[1])
        self.assertIn("--dry-run", calls[2])
        self.assertTrue(all("--delete" not in call for call in calls))

    def test_unavailable_other_source_preserves_only_verified_old_mirror_link(self):
        registry = json.loads(overview.REGISTRY.read_text())
        registry["projects"].extend([
            {"name": "old-only", "root": str(self.root / "missing"), "category": "Test"},
            {"name": "never-published", "root": str(self.root / "unknown"), "category": "Test"},
        ])
        overview.REGISTRY.write_text(json.dumps(registry))
        actual_run = subprocess.run
        commands = []

        def run(command, **kwargs):
            if command[0] == "git":
                return actual_run(command, **kwargs)
            commands.append(command)
            if command[0] == "ssh" and "for name in" in command[-1]:
                self.assertIn("old-only never-published", command[-1])
                return subprocess.CompletedProcess(command, 0, stdout="old-only\n", stderr="")
            if command[0] == "rsync":
                paths = [Path(path) for path in command[-3:-1]]
                self.assertEqual([path.name for path in paths], ["demo.md", "README.md"])
                index = paths[-1].read_text()
                self.assertIn("[old-only](old-only.md) | 本机总纲暂不可用，显示上次同步版本", index)
                self.assertIn("| never-published | 本机总纲暂不可用", index)
                self.assertNotIn("(never-published.md)", index)
            return subprocess.CompletedProcess(command, 0, stdout="", stderr="")

        with patch.object(overview.subprocess, "run", side_effect=run):
            overview.publish(self.root, self.text, dry_run=True)
            self.assertEqual(commands, [])
            overview.publish(self.root, self.text)
        self.assertEqual([command[0] for command in commands], ["ssh", "ssh", "rsync", "rsync"])

    def test_own_missing_overview_is_still_rejected(self):
        (self.root / "specs/README.md").unlink()
        with self.assertRaisesRegex(ValueError, "regular specs/README"):
            overview.repository(self.root)

    def test_source_links_use_fixed_git_revision_and_uncommitted_links_are_text(self):
        self.git("remote", "add", "origin", "git@github.com:example/demo.git")
        sha = self.git("rev-parse", "HEAD").strip()
        self.assertNotIn("https://github.com/", overview.project_entry(self.root, self.text))
        self.git("update-ref", "refs/remotes/origin/main", sha)
        entry = overview.project_entry(self.root, self.text)
        self.assertIn("https://github.com/example/demo/blob/" + sha + "/specs/001-demo/tasks.md", entry)
        (self.root / "specs/001-demo/tasks.md").write_text("changed")
        entry = overview.project_entry(self.root, self.text)
        self.assertIn("计划（本地记录待提交）", entry)
        self.assertNotIn("/specs/001-demo/tasks.md", entry)

    def test_xiaoqiang_is_excluded_even_if_registered(self):
        root = Path('/data/project/xiaoqiang/device-common')
        with patch.object(overview, 'registrations', return_value=[{'name': 'excluded', 'root': str(root), 'aliases': []}]):
            with self.assertRaisesRegex(ValueError, 'xiaoqiang is excluded'):
                overview.registered(root)

    def test_worktree_alias_cannot_overwrite_primary_summary(self):
        with self.assertRaises(ValueError):
            overview.registered(self.root / "alias")

    def test_unlisted_linked_worktree_reports_owning_project_and_nuc_mirror(self):
        with tempfile.TemporaryDirectory() as temp:
            linked = Path(temp) / "active worktree"
            self.git("worktree", "add", "-q", "--detach", str(linked))
            with self.assertRaisesRegex(ValueError, "NUC mirror was not updated") as error:
                overview.registered(linked)
            self.assertIn(overview.PROJECTS_ROOT + "/demo.md", str(error.exception))
            self.assertIn(str(self.root), str(error.exception))
        registry = json.loads(overview.REGISTRY.read_text())
        registry["projects"].append(dict(registry["projects"][0]))
        overview.REGISTRY.write_text(json.dumps(registry))
        with self.assertRaises(ValueError):
            overview.registrations()

    def test_rejects_shared_roots_wrong_area_and_symlink_source(self):
        for dest in ["/home/liou/dufs-lan/todos", "/home/liou/dufs-lan/todos/demo", "/home/liou/dufs-lan/todos/projects", "/home/liou/dufs-lan/projects/..", "/home/liou/dufs/demo", "/tmp/demo"]:
            with patch.object(overview.subprocess, "run") as run:
                with self.assertRaises(ValueError):
                    overview.publish(self.root, self.text, dest, False)
                run.assert_not_called()
        src = self.root / "specs/README.md"
        src.unlink()
        src.symlink_to(self.root / "README.md")
        with self.assertRaises(ValueError):
            overview.repository(self.root)

---
name: work-progress
description: 对照原始反馈、所属 Spec 和验收回执维护项目总纲、待办表、Bug 表与 Git 最近变化。用于项目进度、会话交接和阶段收尾，按中央登记向 NUC projects 镜像摘要。
---

# 项目总纲与 Spec 联动

维护源在 nix-tools/config/agent-rules/skills/work-progress，安装位置为符号链接。
所属仓库 specs/NNN-<feature> 仍是需求与任务的权威源；工作区根没有产品规格。

## 更新顺序

1. 读适用 AGENTS、constitution、相关 Spec、当前工作树和上版总纲。收到待跟进的反馈、延期决定或会话交接时，在所属 Spec 的任务或问题记录当场登记，沿用原编号或标题锚点，留下原始出处、已有证据、下一步或启动条件。交接还需核对原分支、实际合入及发行输入。
2. 收尾逐条对照上版未关闭项、本轮反馈与延期决定、所属任务和最新回执。一张卡的不同问题分别查证。区分已实现、已上线和用户验收通过；证据冲突或缺失时标为待核对。每个未关闭项应在表中可查，或由一行链接到逐项清单。只有凭对应回执关闭、按明确决定取消或已迁移且原位置可追溯时，才从原表移除。阶段结项不关闭跨阶段事项。
3. 更新本仓 **specs/README.md** 的当前情况、待办表和 Bug 表。默认当前情况保留两三条实际状态。已约定采用带日期表格的项目按下节维护。完整细节留在所属 Spec。用户指定阅读的总纲在另一仓或另一工作树时，核对实际文件，在该页登记指向权威条目的引用并核对两处状态。
4. 先提交已核对的源码和任务更新，再用 `overview.py --write --updates` 合并本次待办和 Bug，刷新 Git 变化并提交总纲。待办和 Bug 均先列未完成项，再列结束项，两组内按登记日期倒序。状态为「已关闭」「已验收」「已结项」的记录置灰，保留 Markdown 链接。未核实日期的旧项显示「—」。修改既有项时沿用原登记日期和条目名，可用固定 `id` 对应改名项。只提交当前任务文件，保留无关改动。按所属仓现有策略推送。
5. 收尾要分别验证本地总纲、Git 和 NUC 阅读镜像。先对实际工作树预演发布，再执行并核验 checksum、目标和权限。若当前是非发布源的 worktree 或主仓有冲突，说明改动已到哪、本地最新阅读入口、NUC 镜像仍是哪版以及归并阻塞。不要把本地写入或 Git 推送当成 NUC 同步完成。只维护当前修改项目；批量更新限于用户确认的范围。

```markdown
# 项目名

## 当前情况
- 实际可用到哪里；需要时标明待上线/待验收。

## 待办

| ID | 日期 | 条目 | 状态 | 下一步 |
| --- | --- | --- | --- | --- |
| T-001 | YYYY-MM-DD | [原任务](NNN-feature/tasks.md#验收) | 待验收 | 启动条件及要核对的结果 |

## Bug

| ID | 日期 | 条目 | 状态 | 下一步 |
| --- | --- | --- | --- | --- |
| B-001 | YYYY-MM-DD | [原问题](NNN-feature/issues.md#问题标题) | 待复现 | 影响入口及要保留的证据 |

## 最近变化
<!-- recent-commits:start -->
<!-- recent-commits:end -->
```

示例链接替换为实际条目。核对相关来源后，空表写「暂无已登记项」。总纲中的状态、勾选与结项以原条目为准。

## 带日期的完整表格

默认显示最近八条 Git 变化。项目约定使用完整表格时，在总纲标题下加 `<!-- work-progress:dated-tables -->`，按「待办」「Bug」「当前情况」「最近变化」排列。当前情况手工维护 `日期 | 状态 | 依据`，用原始事件或验证日期，按北京时间倒序。最近变化由同一个 `overview.py --write` 按北京时间生成 `日期 | 变化 | 提交`，读取完整 Git 历史并沿用原有筛选。后两个表格均无条数上限。迁移时保留仍需查看的旧状态、原日期及证据链接，继续按所属项目的发布规则同步。

## 共用入口

中央登记表：`/home/liou/nix-tools/config/agent-rules/project/projects.json`。
登记每个产品的主来源、worktree 别名及阅读名称。同仓不重复建项目，不把参考 submodule 当新产品。
从别名 worktree 发布会拒绝覆盖主来源；先按所属产品规则核对真实当前分支与总纲再操作，不合并或改写用户分支。

```bash
python3 ~/.codex/skills/work-progress/scripts/overview.py --repo <产品根> --write --dry-run
python3 ~/.codex/skills/work-progress/scripts/overview.py --repo <产品根> --write --updates <本次更新.json>
python3 ~/.codex/skills/work-progress/scripts/overview.py --repo <产品根> --publish --dry-run
python3 ~/.codex/skills/work-progress/scripts/overview.py --repo <产品根> --publish
```

`--updates` 接收 `tasks` 和 `bugs` 数组，字段为 `date`（YYYY-MM-DD）、`title`、`status`、`next`，可加 `link` 和 `id`。更新既有条目可传表里的 `T-001`、`B-001` 或原有小写 `id`，省略 `link` 会保留原链接。人读编号由脚本在每个总纲内分配，改名、重排、关闭和重开都沿用。保留表上方的编号计数注释，已有编号不会重复分配。本次无变化的数组可省略。`--updates -` 从标准输入读取，`--dry-run` 输出预览。只传 `--write` 时也会给旧表补编号并刷新 Git 最近变化。
发布只写 `liou@nuc.local:/home/liou/dufs-lan/projects/<登记名>.md` 与同目录 README.md 索引；共享目录永不使用 --delete，不运行 NUC Git。不复制整个 specs/docs/.git、源码、用户文件、配置、凭据或运行产物。
本地引用保留相对路径，发布阅读版转换为现有远程仓的精确提交链接；本地未提交文件或无远程时退化为文字，不虚构 URL。公开/私有策略未确认时不建远程。

普通主仓的 sync-todos 已接入该工具；未接入的旧脚本不能再用于进度发布，尤其不可在旧 worktree 里运行遗留镜像。后续项目在中央登记并核对即可，无需逐项目加 AGENTS。

用户确认 xiaoqiang 不动：本轮批量整理和 projects 登记仅包括非 xiaoqiang 工程。
xiaoqiang 不加入中央 projects 索引，不发布摘要或规格到 todos，不更新其进度文件。
其进度、固件、下载索引及接线/恢复等资料继续按原 `/home/liou/dufs/<工程发布目录>/`
白名单维护。遇到“全部项目”等泛称仍保留这一明确排除，不据泛称推翻例外。

旧 todos 工程资料只在明确清理任务中处理：精确名单、todos 外私有备份、逐文件 SHA 校验、新摘要完整核验之后才能删除；个人待办/学习资料/资产与运行数据保持原样。不因正常收尾再次清理旧资料。

收尾核对本地总纲、Spec、Git 与 NUC 摘要一致。失败报告已完成部分与剩余步骤，不把文档同步称为应用发布。

# 任务

- [x] T001 提炼桌面集成、Android 更新与 0.1.18 操作反馈要求。
- [x] T004 修复带 CI 跳过标记的提交无 Cachix 产物导致 rerun 卡死：wait-for-ci 对顶端提交自动 workflow_dispatch 补跑，非顶端明确报错。
- [ ] T002 后续版本实测共享更新器完整下载/安装及数据保留。
- [ ] T003 公开稳定版门槛评估（暂停，重新确认范围后实施）。
- [x] T005 根因收敛：revision 改为运行期注入，不再参与 derivation 哈希；实证源码相同、commit 不同得到同一 store path。

## 最新版缓存保护（LP）

- [x] LP1 发布入口增加固定名称及 `--keep-revisions 1`，失败不移动旧 Pin，CI 拒绝旧任务回写。
- [x] LP2 失败路径回归及当前固定输出远端 Pin/保留策略核验。
- [x] LP3 文档、独立提交/适用远程推送和本仓镜像校验。

LP 阶段 3/3，剩余 0。四应用共 18 项隔离回归通过；本应用远端 Pin、保留一版及实际发布结果见[证据](latest-cache-pin-results.json)。本轮仅改缓存发布流程；安装 flake.lock 和运行包不变，不要求用户执行 rerun。

## 延迟准备修复正式发布（2026-11-26）

- [x] T006 Linux `0.2.0` 已从 `1f74f687f568` 发布至 `liu0fanyi-nix` Cachix。回读并校验包内容、缓存签名及 NAR 哈希。358 项共享运行依赖的元数据在 NixOS 官方缓存核对通过。`clipboard-sync-latest` 指向本次产物，保留一版。回读产物与本机实测的包一致。 [桌面 CI](https://github.com/liu0fanyi/clipboard-sync/actions/runs/45751366092) · [本机实测](../006-clipboard-reliability/tasks.md#工作站安装及大目录实测2026-11-26)
- [x] T007 Windows 已发布至 `windows-build`。回下载 `clipboard-sync.exe`，已校验来源提交 `1f74f687f568`、PE 文件头及随附 SHA-256。 [Windows 产物](https://github.com/liu0fanyi/clipboard-sync/tree/ec95eca5bcbca4b4fd510573dfa1e8a96e4ab20f)
- [x] T008 Android `0.1.19`（`versionCode=1019`）使用同一源码提交发布。官网与 GitHub 镜像清单一致，回下载 APK 均为 14,237,217 B，SHA-256 为 `082e605b914a8f51090604dc81f8587044d6ab55a5e0dabf4502240603b876c6`。APK 包名、原签名证书、发行构建与手机入口均核验通过。 [Android CI](https://github.com/liu0fanyi/clipboard-sync/actions/runs/45751684547) · [官网 APK](https://wttliou.top/releases/clip/Clip-0.1.19-arm64.apk) · [GitHub 镜像](https://github.com/liu0fanyi/clipboard-sync-releases/tree/android-v0.1.19)
- [x] T009 `nix-tools` 本地安装锁和子模块指针已固定到 `1f74f687f568`（`3b66cbc`）。安装选项求值得到已验收的 Cachix 输出路径。

正式发布阶段剩余 0 项。

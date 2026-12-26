# 任务

### Bevy Sketch Linux 0.2.22

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.22](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.22)，源码为 `c71a0e89efdcb7662a977e1d8b6726b66c24dbcd`。横排记录支持画布 Markdown 预览。
- [x] 已核对 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/xccaajqkzbi5y67nsl2jwgzynr3zqa19-bevy-sketch-0.2.22`。
- [ ] 手动应用 PC 配置，核对标题栏 0.2.22，试用横排记录的 Markdown 预览。

### Bevy Sketch Linux 0.2.21

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.21](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.21)，源码为 `5d8f8ab55dbe473964821c25076617ebc21bf1af`。排版拖动画布时关联文字一起移动。
- [x] 已核对 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/07j8nvrhjcis7ysdgs7rzsnwakmnzx3k-bevy-sketch-0.2.21`。
- [x] 本机安装路径已回读 0.2.21，排版拖动和撤销仍待日常复查。

### Bevy Sketch Linux 0.2.20

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.20](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.20)，源码为 `774e71109238b73219bcf6e48d52fecd739aa27f`。修复排版彻底删除隐藏画稿时的 HTTP 400。
- [x] 已核对 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/mf83j7cmrlgr0bnbb9zszr9vmfikza83-bevy-sketch-0.2.20`。
- [x] 本机命令行已回读 0.2.20。删除操作的日常复查仍使用临时画稿。

### Bevy Sketch Linux 0.2.19

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.19](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.19)，源码为 `df967ebdc2f3acc722373c1ce97fa9ac0e722045`。PC 默认采用较小的显存分配块。
- [x] 已核对 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/zfpqs6hi1m2k9d6m37bq3kgnmxmpaxpx-bevy-sketch-0.2.19`。
- [x] 本机命令行已回读 0.2.19，下一次更新目标为 0.2.20。

### Bevy Sketch Linux 0.2.18

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.18](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.18)，源码为 `2613d418b342e5401c9091d52fda57c1d3193c98`。默认按层加载，图层面板支持折叠、展开及拖动滚动条。
- [x] 已核对 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/ynnsjv7qxkj12gls0jplish8kqvq2122-bevy-sketch-0.2.18`。
- [x] 本机命令行已回读 0.2.18，下一次更新目标为 0.2.19。

### Bevy Sketch Linux 0.2.17

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.17](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.17)，源码为 `8715802429cd522303d20fb64adf4326a182df4a`。画笔、橡皮与套索使用 Web 同款光标和落点。
- [x] 已核对 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/wd86q70c8bp5fcg21flcd0cq16f2cxqf-bevy-sketch-0.2.17`。
- [x] 本机命令行已回读 0.2.17，下一次更新目标为 0.2.18。

### Bevy Sketch Linux 0.2.16

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.16](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.16)，源码为 `62843f146e34dd51b2f904243e67ff78b071309d`。整层变换跳过空白区，失败时提示具体原因。
- [x] 已核对 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/zm3rzp85514rqhk2g9n2g3cskgglcw69-bevy-sketch-0.2.16`。
- [x] 0.2.16 的安装目标已由 0.2.17 取代，未单独确认本机切换。

### Bevy Sketch Linux 0.2.15

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.15](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.15)，源码为 `b204afce4b9b30cc4515b08b5f25b03a97bd7dd2`。快速取色按落笔时的 Alt 状态判断。
- [x] 已核对 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/sg7jydrz1i3sgga3n0b6irlgdq7wp050-bevy-sketch-0.2.15`。
- [x] 本机命令行已确认 0.2.15。实体笔取色仍由 Sketch B-032d-04b 验收。

### Bevy Sketch Linux 0.2.14

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.14](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.14)，源码为 `678db50490ff5b21e3061d0edd6564082e545cb6`。修复用笔点过界面后鼠标无法绘画，增加输入和变换诊断。
- [x] 已验证 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/7b1g73a1xvdmj5qhhwjs35gwpiqmqqi4-bevy-sketch-0.2.14`。
- [x] 本机命令行已确认 0.2.14。笔鼠切换验收仍由 Sketch B-032d-02d 跟踪。

### Bevy Sketch Linux 0.2.13

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.13](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.13)，源码为 `fe7fcb3d666e6ac68587bf1db1e6769745817ae9`。整稿自动保存分批取数，后台压缩。新增输入状态诊断。
- [x] 已验证 Cachix 签名和 `bevy-sketch-latest`，安装路径为 `/nix/store/mi9ff2kq8b7rb64p96bwwr13b4hk0br9-bevy-sketch-0.2.13`。
- [x] 本机命令行已确认 0.2.13。实际落笔验收仍由 Sketch B-034c 与 B-032d-02d 跟踪。

### Bevy Sketch Linux 0.2.12

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.12](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.12)，源码为 `ba958d8a17a40e5658d35713289e8a8edbfb9e00`。本版减少大画稿的内存占用和切页卡顿，修复框选与变换退出后的工具状态。
- [x] 核对 Cachix 签名、`bevy-sketch-latest` 与发行版本。安装路径为 `/nix/store/ff42cnaw3j3hb0xg65liwplpw59bck32-bevy-sketch-0.2.12`。
- [x] 2026-12-21 已核对本机启动路径和命令行版本 0.2.12。

### Bevy Sketch Linux 0.2.11

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.11](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.11)，源码为 `1b30c90cd4269d71765e6fed54ef49e29223a118`。本版修复新文字框格式保存、Helix 焦点和图层快捷键。
- [x] 核对 Cachix 签名、`bevy-sketch-latest` 与发行版本。安装路径为 `/nix/store/i7l7f9rdik2iii6bqrc40yij3glmp3g6-bevy-sketch-0.2.11`。
- [ ] 手动应用 PC 配置后，在窗口标题和 `bevy-sketch --version` 核对 0.2.11。

### Bevy Sketch Linux 0.2.10

- [x] liu-bigpc 固定到 [Bevy Sketch 0.2.10](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.10)，源码为 `1ff109ae48106eb12d4557ffe55db80598d17c4c`。
- [x] 已核对 Cachix 签名、`bevy-sketch-latest` 与包版本。固定路径为 `/nix/store/jwk2pc4fa666kc13dmmy6g9kd7zxlgwg-bevy-sketch-0.2.10`。
- [ ] 手动应用 PC 配置后，在窗口标题和 `bevy-sketch --version` 核对 0.2.10。

### Bevy Sketch Linux 0.2.9

- [x] 固定 liu-bigpc 使用已签名的 0.2.9，主窗口标题显示发行版本。
- [ ] 手动应用 PC 配置，在 Sketch 核对标题栏和命令行的版本。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/xyli4s5rzfzm81c3n02r3ai90py42bl0-bevy-sketch-0.2.9`，发行源码为 `13ff9fcab06598d56695586a85a1b8c94c6912ce`。[Bevy Sketch 0.2.9](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.9)

### Bevy Sketch Linux 0.2.8

- [x] 固定 liu-bigpc 使用已签名的 0.2.8，包含原生 Helix 自动回显、后台保存和 Z 加笔尖拖拽缩放。
- [ ] 手动应用 PC 配置，在 Sketch 核对版本、笔记自动摆放与实体笔缩放。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/3187jm2x2kv5m9d079pwnl6migk35q2q-bevy-sketch-0.2.8`，发行源码为 `6ab44c359e5a011c54300f22314f080811d64d3d`。[Bevy Sketch 0.2.8](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.8)

### Bevy Sketch Linux 0.2.7

- [x] 固定 liu-bigpc 使用已签名的 0.2.7，支持数位笔在 T 文字工具中拖出文字框。
- [ ] 手动应用 PC 配置，在 Sketch 核对版本和实体笔拖框。保存回读随 TagAll 修复的应用复测。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/g8fg1ii656ns8y17098hwb51s0xcwcn1-bevy-sketch-0.2.7`，发行源码为 `a19daaefdb86f8d7247140d2d5286602181f8a84`。[Bevy Sketch 0.2.7](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.7)

### Bevy Sketch Linux 0.2.6

- [x] 固定 `liu-bigpc` 使用已签名的 0.2.6。新版本在桌面入口和终端入口均处理失效的诊断输出。
- [ ] 用户一次应用新版 Sketch 和 [Fuzzel 输出管道修复](#fuzzel-应用输出管道隔离)，从实际菜单核对版本与开窗。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/7sn7qm76d9i76snmfmyk8gxzgzgp3m8l-bevy-sketch-0.2.6`。发行源码为 `01962e030902700f9fc879de1ae91096fbfecf35`。[Bevy Sketch 0.2.6](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.6)

### Bevy Sketch Linux 0.2.5

- [x] 固定 `liu-bigpc` 使用已签名的 0.2.5。此版可通过 Ctrl+Shift+V 粘贴系统剪贴板里的图片。
- [ ] 用户更新工作站并从应用菜单核对版本。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/p8aafq92hy6242szaqi3d2rzblb0yck6-bevy-sketch-0.2.5`。发行源码为 `22faeebdda9bc3aa692c57d2d1901126a9c7aefd`。[Bevy Sketch 0.2.5](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.5)

### Bevy Sketch Linux 0.2.4

- [x] 固定 `liu-bigpc` 使用已签名的 0.2.4。此包修复 Wayland 数位笔悬停和落笔，补充原生笔记保存失败的滚动诊断日志。
- [ ] 用户按日常流程更新工作站并核对应用菜单启动版本。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/9y8n2a610pkc4wr4m0xqgr26ywav39gv-bevy-sketch-0.2.4`。发行源码为 `86a5fa6057aac04cae4c6c8098ebef50edce7058`。[Bevy Sketch 0.2.4](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.4)

### Bevy Sketch Linux 0.2.3

- [x] 固定 `liu-bigpc` 使用已签名的 0.2.3。此包修复原生排版新建画布退出，并提供工作区切换、重新登录和滚动诊断日志。
- [ ] 用户按日常流程更新工作站并核对应用菜单启动版本。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/5avmya5yqimwsr4msxq2h0p0m01jkwmf-bevy-sketch-0.2.3`。发行源码为 `d06138b52ff5bc61063b4d3c22c5aa70a17c992c`。[Bevy Sketch 0.2.3](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.3)

### Bevy Sketch Linux 0.2.2

- [x] 固定 `liu-bigpc` 使用已签名的 0.2.2。此包在同一窗口填写账号和密码，并通过系统密钥环恢复节点登录。
- [ ] 用户按日常流程更新工作站并核对应用菜单启动版本。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/n02njfv29kbcfvp5xbk6nc05136h3hxz-bevy-sketch-0.2.2`。发行源码为 `6301c9ed016b361fbd4c4c65d00bd7833db121bb`。[Bevy Sketch 0.2.2](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.2)

### Bevy Sketch Linux 0.2.1

- [x] 固定 `liu-bigpc` 使用已签名的 0.2.1。此包包含原生 T 拖拽建框、默认 Helix、扩大编辑区及双 Esc 退焦。
- [ ] 用户按日常流程更新工作站并核对应用菜单启动版本。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/7kgc4p3bjn66zvfjdnxsk754xr1z4xmq-bevy-sketch-0.2.1`。发行源码为 `2e84c338254bb42058115d51a98435f5afc3edf3`。[Bevy Sketch 0.2.1](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.1)

### Bevy Sketch Linux 0.2.0

- [x] 固定 `liu-bigpc` 使用已签名的 0.2.0 Cachix 路径。包包含本机 Helix 编辑和原生 Wayland 支持。
- [ ] 用户按日常流程更新工作站并从应用菜单打开。

Cachix `liu0fanyi-nix` 的 `bevy-sketch-latest` 指向 `/nix/store/pipzgkvgwi08s9qpba1han859hgjh4ix-bevy-sketch-0.2.0`。发行源码为 `62595f38a6a6dd3d327239d1afaa2a9e8cb13608`。[Bevy Sketch 0.2.0](https://github.com/liu0fanyi/bevy-sketch/releases/tag/v0.2.0)

### Bevy Sketch Linux 0.1.0

- [x] 固定正式包运行路径与 `liu-bigpc` 的 Home Manager 安装入口，系统更新前校验 Cachix。
- [x] 核对 Cachix 签名、包路径、桌面文件、产品版本与 PC 主机配置求值。
- [ ] 用户按日常流程更新工作站，并从应用菜单打开 Bevy Sketch。

正式包 `/nix/store/cdmgc1s8qdcmk3cjak79y2zb6l754ann-bevy-sketch-0.1.0` 已签名缓存，产品源码 `a77d0ce96449e4fb0b3b2d962c6f2983d8ed4a0f`。应用更新由用户执行；产品功能与原生画板验收由 [Sketch 规格](https://github.com/liu0fanyi/bevy-sketch/blob/95f720f4b9487be8e2e25cabf7da343ee84a8ee4/specs/003-native-workspace/tasks.md#linux-正式发行) 跟踪。

## 当前状态导航（2026-10-21 整理）

本文件保留历次构建和验收证据；日期较早的“未 switch”只描述当时状态，不能覆盖后续记录，也不能作为当前系统尚未激活的证明。没有明确实机证据的事项继续待验收。

| 范围 | 当前入口与剩余事项 |
| --- | --- |
| Tag Browser | 当前候选版为 nix.49；新发行安装证据与待验收事项见 [014 任务](../014-application-entry-boundary/tasks.md)，010 中 nix.1–31 为历史记录，不要求逐版重新安装。 |
| 菜谱 | 精简菜谱既有快照已全部处理；阶段 U 的 U2/U3 已完成，输入绑定、页面、索引和重建通过结构核验。旧 OCR/视觉选图/独立复审流程仅保留历史与工具维护背景，不再作为精简全库运行前置条件。 |
| 桌面配置 | Y3 缩放、Z3 输入法恢复、AB3 默认浏览器仍待实机确认；不能仅凭后来执行过 switch 自动勾选。 |
| 工具更新 | AA 的旧版 Antigravity 安装验收已被 AC3 替代；AC3、AG3 各保留一项当前应用验收，版本以锁定配置为准。 |
| 资源诊断 | Tag Browser 的定向滚动采样见 TC；AD、AF 已完成，atop 后台采集已停用（AJ），AE3 仍待重开 EDA 并核对进程 core 限制。 |
| 本轮补登记 | 向日葵、磁力下载、文档工具、mpv 和 MIME 增量维护统一见阶段 AH；规格整理与提交见阶段 AI。 |

截图编辑的当前入口是 Screen Mark；录屏用 Fn+O/Shift+Fn+O，编辑器为 Screen Cut。下文 Satty、Avidemux 及旧录屏组合属于演进记录，被替代方案的待验收备注不计入当前任务。

## Tag Browser 私有候选版系统安装

- [x] 将 Tag Browser 独立 flake 的私有 `stable` 提交锁入 `flake.lock`，仅 `liu-bigpc` 引用其浏览器包。
- [x] `rerun.nu` 在该主机切换前核对 Cachix 精确输出，支持首次使用 `fetch-closure`；系统配置也声明该特性。
- [x] 验证浏览器缓存路径、完整 NixOS toplevel、Home Manager generation 与 `.desktop` 入口，并同步规格镜像。
- [x] 用户在普通终端激活 `nix.6` 后确认设置弹层显示对应发行标签；系统启动路径解析到 `rkr6vns479n3ar7zf8568j11qa5rsm5v`。Agent 未代执行系统 switch。
- [ ] 继续验收尚未覆盖的桌面文件操作、阅读器、媒体与升级回退；先前安装版的 NUC 工作区切换已由用户确认。
- [x] `v0.1.0-nix.7` 锁定到 `248afd1`，Cachix 精确输出 `hrgw8llhmvg81sh1dn0iqi69y05kfs7b`；完整系统与 Home Manager 构建通过。用户在普通终端完成系统切换；系统命令与桌面入口均指向新包。旧窗口仍显示 `nix.6`，关闭后用户确认新窗口显示 `nix.7`。文件操作等真实窗口验收仍按 [手动测试用例](/data/project/tag-browser/specs/009-shared-tag-core/manual-test-cases.md) 执行。

- [x] `v0.1.0-nix.8` 已锁定私有正式 `stable` 提交 `06a9ecd`，Cachix 精确输出 `398kazfrbzxxha1z3wf5vi8rfasyii91` 与私有 Release 附件一致；完整 `liu-bigpc` toplevel `f8q5sf77lyikv73yc6rylx4nhbpvms3w` 构建通过，其中系统浏览器入口解析至该输出，启动脚本显示 `v0.1.0-nix.8`。Home Manager generation `dcaa7vlyc27dy6wdknk026jglscq8k1a` 已核对。Agent 未执行系统 switch；用户实际窗口版本和 M14/M17–M19 人工验收仍待完成。

- [x] `v0.1.0-nix.10` 已锁定私有正式 `stable` 提交 `e674258`，Cachix 精确输出 `/nix/store/05dxqxf29kvdv7x558lqibfh0byy4yj9-tag-browser-0.1.0` 与私有 Release 附件一致；完整 `liu-bigpc` toplevel `/nix/store/l01rw3di3ppwylxpbh4rs5649ss8z3pf-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 构建通过，系统浏览器入口解析至新缓存输出，Home Manager generation 为 `/nix/store/jm06d763dcrscivd16rv286xy16ri8ps-home-manager-generation`。用户系统激活和真实窗口验收尚未执行。
- [x] `v0.1.0-nix.11` 已锁定 Tag Browser 私有 `stable` 提交 `82f2436016947bb1c22f655a98e01c595721db6f`；Cachix 精确输出 `/nix/store/rj61500r77g02cp5afm1zc6wsh58cwbp-tag-browser-0.1.0` 与发行 CI、本机构建及 Release 附件一致。完整 `liu-bigpc` toplevel `/nix/store/gq4l3r4iqdn98zwyghdkqihacmpxkasj-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 构建通过，系统浏览器命令和桌面入口均解析至该输出；Home Manager generation 为 `/nix/store/9y9hnmq27cf8pjd190ys5wrl27f3wjyh-home-manager-generation`。构建包含工作树中已有的其他依赖锁定和 `gnumeric` 配置变更；本次仅提交 Tag Browser 输入。用户仍需在普通终端执行系统切换，之后实际窗口验证多个 NUC 目录并存和切换。
- [x] `v0.1.0-nix.12` 已锁定私有 `stable` 提交 `ee931f35759b37e0ebdb56d0351c75e1d42e70c8`，Cachix 精确输出 `/nix/store/vyf861h3i89xd8zgq2icq25rw9ig5q9z-tag-browser-0.1.0` 与发行附件及本机一致。普通点击文件默认新开标签页，目录原地导航；Node 40 项、Firefox 浏览器 320 项通过。完整系统 `/nix/store/iqkijp219znkyrpmwhgzgizqcy998czy-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 构建通过，浏览器命令和桌面入口解析至新输出；Home Manager `/nix/store/9y9hnmq27cf8pjd190ys5wrl27f3wjyh-home-manager-generation` 已构建。构建包含工作树已有依赖锁定与 gnumeric 配置，本次仅提交 Tag Browser 输入。用户执行系统切换后验收筛选列表普通点击 Markdown→PDF 时两个文件页并存；Agent 不执行工作站 switch。
- [x] `v0.1.0-nix.13` 已锁定私有 `stable` 提交 `621bbbf829490ccb52f202e70c8e0f85fe81b7cf`；每个文件标签页使用独立 DUFS 消息会话，修复 Markdown→PDF 两页被广播覆盖。Node 40 项、Firefox 351 项检查通过。CI、本机及 Release 输出 `/nix/store/zqix9hzj3iy0f0s0wmbs55z1gf3jn2im-tag-browser-0.1.0` 一致，Cachix 命中，包内修复源码一致。完整系统 `/nix/store/lcfijrv094qkn343dhf7il3im8jfdb8b-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 及 Home Manager `/nix/store/9y9hnmq27cf8pjd190ys5wrl27f3wjyh-home-manager-generation` 构建通过；系统命令和桌面入口均解析至新输出，启动器版本 nix.13。构建包含工作树已有依赖更新与 gnumeric 配置，本次提交仅包含浏览器输入和状态。用户尚需手动系统切换后复核两文件标签各自保留内容及路径。
- [x] `v0.1.0-nix.14` 已锁定私有 `stable` 提交 `aa037654b054a6305d4cbef44a94d8fd3766d6ad`；发布 URL 可见、窄侧栏及宽度记忆、侧栏开关和下载入口。NUC Markdown 目录、保存反馈和工具栏修复已通过 frontend 部署及内容复核。Node 40 项、Firefox 383 项检查通过。CI、本机、Release 与 Cachix 精确输出 `/nix/store/267l93c1ch10vs554r3h2y7kmqa836k9-tag-browser-0.1.0` 一致，包内 JS/CSS 与验证源码一致。完整系统 `/nix/store/6kmg3x22zkqy8wlg3h5jb9pvd2jx3n1b-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 和 Home Manager `/nix/store/9y9hnmq27cf8pjd190ys5wrl27f3wjyh-home-manager-generation` 构建通过；系统命令、桌面入口及激活单元已核对。保留工作树原有依赖更新和 gnumeric 配置，本次提交只含浏览器输入与状态；用户手动系统切换及实际窗口验收待完成。

候选版 `v0.1.0-nix.1` 固定 Tag Browser 提交 `8407033`、缓存输出
`qk0ib615vv19769l9faphk4mazl530da`。Cachix `path-info --refresh` 与
`nix copy --refresh --no-recursive` 均成功；完整 `liu-bigpc` toplevel
`vrh4rlm991kn08zfc6ivq6q7wjs1pyw2`、Home Manager generation
`dcaa7vlyc27dy6wdknk026jglscq8k1a` 构建通过。系统产物的
`sw/bin/tag-browser` 指向缓存包，`share/applications/tag-browser.desktop`
含桌面入口。配置求值含 `fetch-closure`，Home Manager 激活环境含
`HOME_MANAGER_BACKUP_EXT=hm-backup`。未执行 switch 或真实 GUI 验收。

候选版 `v0.1.0-nix.2` 固定 Tag Browser 提交 `95a9b08`，缓存输出
`cwlrzrvysycidl7x4mfkr57655h4n8sh`；发行 CI 与本机构建的 store path 一致，
Cachix narinfo 返回 HTTP 200。更新锁定输入后，完整 `liu-bigpc` toplevel
`qvakvibsz0ccqj73rjy5y0hpg76r1ria` 与 Home Manager generation
`dcaa7vlyc27dy6wdknk026jglscq8k1a` 构建通过；系统产物的浏览器命令与
`.desktop` 均解析至该缓存输出。未执行系统 switch；PC/NUC 直连工作区待实际窗口验收。

候选版 `v0.1.0-nix.3` 固定 Tag Browser 提交 `ca59bb2`，Cachix 输出
`jvaran6c056qvkywvg95zhkj4qvkyib8`；发行 CI 与本机构建路径一致，
Cachix narinfo 返回 HTTP 200。完整 `liu-bigpc` toplevel
`d640zmy849jnivg1picni1i6ww4lwzam` 构建通过，Home Manager generation
`dcaa7vlyc27dy6wdknk026jglscq8k1a` 已包含；系统浏览器命令与 `.desktop`
都解析到新缓存输出。已退出的旧浏览器进程不再阻止启动新版；未执行系统 switch，
真实 GUI 直连 NUC 与 Markdown 粘贴仍待用户验收。

候选版 `v0.1.0-nix.4` 固定 Tag Browser 提交 `3bebb09`，Cachix 输出
`ipbf75js23c6q65pcrk5a25ng872yfah`；浏览器能力检查和 tag API 复用
同来源的 Firefox HTTP Basic 认证，包的运行库路径含 Speech Dispatcher。发行 CI
与本机路径一致，Cachix narinfo HTTP 200；完整 `liu-bigpc` toplevel
`220pscfjw86fjnbndl2q7dbs9wdhiyxd` 构建通过，Home Manager generation
仍为 `dcaa7vlyc27dy6wdknk026jglscq8k1a`；系统浏览器命令与桌面入口
均解析到新缓存输出。未执行 switch；真实 NUC 切换、语音提示和 Markdown 粘贴
待用户在新版图形会话验收。

候选版 `v0.1.0-nix.5` 固定 Tag Browser 提交 `a532532`，Cachix 输出
`7yhknjdwfngaanjf8amwpqs4vvs6nqj5`；401 登录弹层已提供「登录并切换」
和就地反馈，输入凭据用于待切换工作区的验证与保存。发行 CI 与本机输出一致，
Cachix narinfo HTTP 200；完整 `liu-bigpc` toplevel
`677h7ivj5jidhah1d8zqzqh8138371j6` 构建通过，Home Manager generation
`dcaa7vlyc27dy6wdknk026jglscq8k1a`，浏览器命令与 `.desktop` 均解析到新包。
未执行 switch；PC/NUC 实际切换和图片粘贴待用户图形会话验收。

候选版 `v0.1.0-nix.6` 固定 Tag Browser 提交 `8c87a19`，Cachix 输出
`rkr6vns479n3ar7zf8568j11qa5rsm5v`。浏览器设置弹层现显示运行中的
发行标签；用户已确认上一候选版可切换至 NUC。发行 CI 与本机 Nix 构建
路径一致，Cachix narinfo HTTP 200。完整 `liu-bigpc` toplevel
`cqgy0xnpk3fb7w51r8d2sc20b9xkvckf` 构建通过，Home Manager generation
`dcaa7vlyc27dy6wdknk026jglscq8k1a` 已包含；系统命令与桌面入口均解析到
新包。Agent 未执行系统 switch；用户随后完成激活并确认设置弹层的
`v0.1.0-nix.6` 标签，当前系统的浏览器命令也解析到同一缓存包。

## 2026-09-27 桌面应用与通知整理

- [x] T017 封装嘉立创下单助手 5.0.69，提供桌面入口、主屏缩放和可执行的 Electron helper；用户已确认修复版能打开登录窗口。
- [ ] T018 用户登录后验收下单助手的实际业务流程；此前启动验证未覆盖登录。
- [x] T019 封装百度网盘 8.7.0 官方 DEB，使用独立锁定的 GTK2 依赖并仅向 liu-bigpc 提供。
- [ ] T020 用户激活后验收百度网盘启动、登录与文件传输。
- [x] T021 调整 Mako：ChatGPT/Antigravity 通知常驻，Blueman 操作成功后关闭旧提示。
- [ ] T022 用户激活后实测两类常驻通知与 Blueman 操作菜单。
- [x] T023 验证本次 liu-bigpc toplevel、HM generation、相关包和生成配置，记录结果并同步规格镜像。

本次仅提交声明式配置和规格，不执行本机系统 switch。
完整 toplevel `yayldwkq5jnwn34cypk56d6nan74wql8` 与 HM generation
`kaqwjilkfsxsrvfbyb0jklj97jyzjnqs` 构建通过；Mako 求值含普通通知 5000ms、
ChatGPT/Antigravity 0ms 和 Blueman 60000ms。`just test` 通过：deploy 44 项，
scripts 74 项（跳过 4 项）。构建不代表百度网盘和通知交互已经桌面验收。

- [x] T015 安装 FreeCAD，保留 Blender，验证 liu-bigpc 完整系统/HM 构建及桌面入口。
- [ ] T016 用户 switch 后验收 FreeCAD 启动、建模与保存；不代用户激活。

2026-09-20 FreeCAD：官方 AppImage 1.1.3 固定 SHA-256，Nix 封装构建通过；
临时 XDG 目录下 `freecad freecadcmd --version --safe-mode` 返回 1.1.3，退出 0。
桌面入口为 FreeCAD，命令为 freecad，使用官方 SVG 图标；Blender 保留。
完整 toplevel `j8vv5nwlmfa9zfgwcijqkv42gzahws64` 与 HM generation
`64gswn69klvhhidmz5nxzlfbj08wncnc` 构建通过。未 switch、未实测图形建模。
本次不新增服务、组、内核模块或 udev 规则，对应验证项不适用。

- [x] T012 声明 KiCad 与官方嘉立创 EDA 专业版 3.2.203 的独立包和 Home Manager 模块。
- [x] T013 EDA：校验官方包哈希/入口，构建两个应用、liu-bigpc toplevel 和 home-manager-generation。
- [x] T014 EDA：用户手动 switch 后验证启动器、界面缩放、中文输入及工程保存；不代用户激活。

2026-09-23 EDA 缩放：针对用户实测反馈默认 XWayland 下界面与字体过小（96 DPI 1.0x 渲染）的问题，
在 `home-manager/packages/lceda-pro.nix` 增加 scaleFactor 参数与 launcher 包装脚本，
动态注入 `--force-device-scale-factor`；并在 `nix_modules/eda.nix` 中将 `features.niri.primaryOutputScale`
（liu-bigpc 为 1.5）传入。用户手动 switch 后实机验证界面与字体放大生效，大小恢复正常。

2026-09-20 EDA：KiCad 10.0.6 构建及临时 XDG 目录下 `kicad-cli version` 通过。
嘉立创 3.2.203 官网 ZIP SHA-256 已验证；使用 libarchive + C.UTF-8 处理上游中文
EULA 文件名编码不一致，保留许可证，不执行上游 chmod 777/root 安装脚本。
官方 Electron 36.3.1 Node 模式启动成功，12 秒 headless 冒烟测试加载 SQLite，
未传 --no-sandbox，最终由 timeout 停止（124，非正常退出）；出现 fontconfig
兼容警告，未做真实界面验收。图标、desktop 入口与命令均已检查。
完整 toplevel `7avxa1pr11j87jf4pb54wd88aihkbm64` 与 HM generation
`bkj630dbsf392fmf3s2241i0nbfpzpw3` 构建成功，HOME_MANAGER_BACKUP_EXT=hm-backup。
未 switch；本任务不新增服务、组、内核模块或 udev 规则，对应验证项不适用。

- [x] T001 收敛主机配置与密钥维护约束。
- [ ] T002 下次主机变更时分别核对构建、激活与桌面验收，不沿用旧快照作为现状。
- [x] T003 liu-bigpc 启用 BlueZ/Blueman，Waybar 条件增加蓝牙状态与管理入口，不改其他主机。
- [x] T004 验证蓝牙配置求值及 Waybar 生成内容；bluez/Blueman/powerOnBoot 为 true，JSON 有且仅有一个 bluetooth 模块和绝对路径管理入口。
- [x] T006 通过 just sync-todos 同步蓝牙规格与任务状态，checksum 复查通过。

2026-09-14：整机 toplevel.drvPath 求值通过（nmfr49zlkxhxkv842yi33jwcbln4jwxf）；
未执行完整构建、switch 或桌面验收，T005 保持待验证。已有 default.nix 暂存修改未动。
- [ ] T005 用户 switch 后验证 bluetooth.service、适配器与点击配对管理窗口；不自动配对或信任设备。
- [x] T007 为 Blueman 交互通知增加点击操作菜单与可见提示，取消此类通知5秒自动消失；不自动接受配对。
- [ ] T008 验证 Mako 生成配置和菜单脚本；switch 后由用户实测 Confirm/Deny，JBL 配对结果单独核对。

2026-09-14 真实链路验证：复用安装中的 Blueman _NotificationBubble，测试186的直接invoke
及用户点击测试188菜单Confirm均实际收到一次confirm回调；不是只验证菜单exit 0。
JBL随后读取Paired/Bonded/Connected均yes，未删除配对或断开。截图092736确认是旧通知157，
已单独dismiss（非确认/拒绝）；永久超时导致旧请求残留，改60秒且history=false。
图形菜单回调已通过，测试193的Deny菜单也实际收到deny回调；实际全新硬件配对的图形全流程仍未复测，取消及过期测试待补。
60秒/history=false规则求值通过，待用户rerun激活；未执行switch，未把真实配对全流程标记完成。

2026-09-14 Mako：生成配置求值、git diff --check 通过；蓝牙 actionable 规则含独立超时、
提示文本与绑定通知 ID 的菜单入口，普通5秒超时和勿扰模式保留。尚未 switch 或实测点击，
不能据此宣称 JBL 已配对成功。通知保留不延长 BlueZ/音箱自己的认证时限。

2026-09-14 点击失败复现：makoctl menu 缺少程序参数分隔符，Fuzzel 的 --dmenu 被当成
makoctl 参数，报 invalid option。补充 -- 后，用独立测试通知151和无副作用选择器验证
菜单命令退出0；Fuzzel显示测试单独执行，未操作JBL配对。修正后仍需switch及用户点击验收。

- [x] T009 liu-bigpc 增加数位笔"侧键+划动=滚轮"手势守护进程（evdev→uinput 虚拟笔带
  REL_WHEEL），普通划动/绘画不受影响；不改其他主机。
- [x] T010 手势状态机单元测试 14 项通过；`pen-scroll` 经 writePython3 打包成功
  （flake8 构建期校验通过），systemd 单元与 uinput 组求值正确。
- [x] T011 用户 rerun 后实机验收：侧键+**笔尖接触**划动滚动、悬空划动不滚动、
  不选中文本、侧键单击仍是点击、绘画与笔尖拖动选中行为不变（见 docs/pen-scroll.md）。
   2026-09-17 用户确认可用；首轮曾出现悬空也滚动，修正接触判定后通过。
   后续追加验收：平滑滚动（v120 高分辨率滚轮）与指针落点（复刻 niri 映射后
   偏差 0.000000 px）均已由用户确认"不乱动、很丝滑"。

2026-09-16 首次 switch 失败：`writePython3` 产出单文件，`home-manager-path` 的
buildEnv 拒绝合并（"is a file and can't be merged into an environment"）。
改用 `writePython3Bin` 后，`toplevel`、`home-manager-path`(glnpn00angymgmjw4rw3lwhzcxfmbdaq)
与 `home-manager-generation` 均构建通过；`home-path/bin/pen-scroll` 指向
`2wpr1abwcxcv60jv1y3dxpksnmvmwzd8-pen-scroll/bin/pen-scroll`。
教训已记入 docs/pen-scroll.md：只构建单个包不足以发现此类错误，必须构建到
home-manager path / toplevel。仍未 switch，T011 待用户验收。

2026-09-16 第二次 switch：toplevel 构建并激活成功（uinput 组 uinput:x:987:liou 生效），
但 home-manager 激活被 ~/.dsh/hooks/{hooks.json,notify-stop.sh} 两个手写遗留文件阻断
（398ac6d 声明、文件更早手写；HM 报 would be clobbered）。该冲突与本功能无关，但会
阻断整个 HM 激活并连带 pen-scroll 服务装不上。已在 flake.nix 设
home-manager.backupFileExtension = "hm-backup"，求值确认
home-manager-liou.service 环境含 HOME_MANAGER_BACKUP_EXT。用户需重跑 rerun 并重新登录，
T011 仍待桌面手势验收。

2026-09-17 第三次：服务已安装并启动，但 /dev/uinput 不可写导致退出循环
（evdev.uinput.UInputError，restart counter 70）。两处修复：(1) 服务加
SupplementaryGroups=[input,uinput]，由 systemd 启动时 setgroups，无需重新登录
（extraGroups 只写 /etc/group，附加组在登录时捕获，故对已有会话无效）；
(2) UInputError 派生自 Exception 而非 OSError，原 except OSError 抓不到，
已改为 retryable_errors() 并在 grab 前检查 /dev/uinput 可写性，且把
build_mirror 移到 grab 之前。toplevel 与 home-manager-generation 构建通过，
生成的 pen-scroll.service 含 SupplementaryGroups=input/uinput 且二进制含新逻辑。
仍未实测桌面手势，T011 待用户验收。

2026-09-17 权限方案定稿：SupplementaryGroups 在 user service 上以 216/GROUP 失败
（systemd#15659：systemd --user 无 CAP_SETGID）；udev uaccess 因 extraRules 落在
99-local.rules、晚于 73-seat-late.rules 的执行点而不生效（nixpkgs#308681）。
两条均回退，最终采用最简单的 extraGroups=[uinput] + **重新登录**。
toplevel 构建通过。**随后定位到真正的根因：本机启用 linger**
（configuration.nix 声明式创建 /var/lib/systemd/linger/liou），user@1000.service
不随注销停止、长期持有首次启动的组快照，因此"重新登录"对本机用户服务永远无效
（实测 id 有 input 无 uinput，而 /dev/uinput 权限正常）。最终改为 **systemd 系统服务**
（nixos/modules/pen-scroll.nix）：由 PID 1 启动、具备 CAP_SETGID，
SupplementaryGroups=[input,uinput] 正常工作且不依赖会话组快照；home-manager 用户服务
已整体移除。生成的 unit 已验证含 SupplementaryGroups=input/uinput、User=liou、
WantedBy=multi-user.target。无需注销/重启，待用户 switch 后验收手势。

2026-09-17 手势语义修正：用户实测反馈"悬空也会滚动"。原因是手势启动只判断越过
死区、未要求笔尖接触板面。已加 tip_down 条件，并把死区锚点改为**笔尖落点**
（先悬空移远再落笔不会立刻滚动）；同时修正 armed 期间被吞掉的落点收尾，
避免出现没有配对的抬笔事件。新增"悬空不得滚动"回归测试，共 25 项 pen-scroll 测试通过。
另外发现构建期 flake8 会报 W503（早先本地用 --max-line-length 未覆盖），
已改为提取 _should_begin_scroll() 规避行首二元运算符。toplevel 构建通过。

2026-09-17 体验修正（用户实测反馈"划动结束后又往回滚一点"）：复现确认这不是
灵敏度/死区问题，而是状态机 bug——抬笔只更新 tip_down、未结束手势，侧键仍按住时
引擎停留在 SCROLLING，把手部自然回带当成反向划动。已改为**笔尖离板即结束手势**并
回到 ARMED（对齐 libinput on-button scrolling：松开指定按钮即 stop_scroll）；
新增 gestured 标志避免滚动过的按压在松开侧键时补发点击。另按用户反馈把滚动速度
从 6mm/刻度调为 4mm/刻度（+50%）。pen-scroll 测试 32 项通过，toplevel 构建通过。

2026-09-17 起手响应修正：用户反馈"向上划相当长度才开始滚动"。量化确认死区只有 0.2mm
（非主因），真正延迟是"必须攒满一整格（4mm）才发滚轮事件"，即离散量化。
改为**越过死区即刻发出第一个刻度**（对齐 libinput "once engaged, any movement will
scroll"）：起始延迟 4.3mm→1.6mm，而同样划 45mm 前后都是 12 格，**速率不变**。
死区同时改为按分辨率换算的 **1.5mm**（原为抽象 20 单位），仅用于吸收点击抖动。
pen-scroll 测试 36 项通过，toplevel 构建通过。

2026-09-17 平滑滚动重构：用户反馈"还是不够顺滑，达不到用笔画线的效果"。
定位到根本限制——**数位板通道的滚轮轴是整数**（libinput 的 tablet_process_relative
只处理 REL_WHEEL，明确忽略 REL_WHEEL_HI_RES），因此只能整格跳。
改为**指针通道 + REL_WHEEL_HI_RES（v120）**，实测三证：libinput 输出连续值
`vert -0.75/-6.0*`；GTK4 客户端收到 `dy=-0.0250`（1/40 格）；应用层确实消费细粒度。
发现 libinput 的 ACC_V120_THRESHOLD=60 会丢弃起手小步，故起手先发一整格预热。
又因虚拟指针无法跟随焦点输出（niri 的 libinput 设备不报告输出，绝对指针会被映射到
双屏并集），增加 niri IPC 查询焦点输出几何并反解坐标；IPC 不可用时自动回退数位板通道。
测试 48 项通过（含坐标映射往返、包围盒、回退、预热），toplevel 与生成的 unit 均验证通过。

2026-09-17 指针偏移修正：用户反馈"划动时鼠标指针不在原位，结束才恢复"。
根因为坐标映射算法不一致——第一版用**留黑边(letterbox)**，而 **niri 用裁剪填满(cover)**，
非中心位置最大相差约 107 逻辑像素，指针因此落在偏离笔尖处。
已按 niri 的 compute_tablet_position 逐步复刻（含 transform 与 ratio 裁剪分支），
用 niri-ipc 真实双屏几何对照最大偏差 **0.000000 px**（Dell Normal 与 Philips 旋转 90°
均通过）。测试增至 49 项。

2026-09-16 pen-scroll：确认 niri 仅转发设备真实上报的数位板滚轮轴（smithay
`wp_tool.wheel`），libinput 只对 libwacom 标注带滚轮的笔产生该轴，Chromium
`WaylandTabletTool::Wheel()` 明确未实现，故必须软件翻译。已求值 hardware.uinput、
uinput 组、systemd 单元与包构建；未执行 switch，未由 Agent 代改本机系统，
T011 保持待用户验收。

## 2026-09-30 PC 私人节点恢复

- [x] 核对 Tag Browser nix.8 空列表：本机 `127.0.0.1:5006` 无响应，NUC 接口正常；01:01:10 系统收到用户管理器中的 `shutdown` 进程（PID 2293411）发起的整机关机请求；随后用户管理器终止、五个 `dufs-plus-pc` rootless Podman 容器收到停止信号。07:17 再次开机后容器未自动恢复。日志未显示单独停止容器，也不能确定是谁或什么程序启动了 `shutdown`。浏览器运行逻辑未变。
- [x] 启动原有五个容器，确认本机 locations 为 2、tags 为 44，相关 API 返回 HTTP 200；未重建容器或修改持久化数据。
- [x] 为 liu-bigpc 配置 Home Manager 用户 oneshot 服务：用户管理器启动时，仅恢复 compose 标签为 `dufs-plus-pc`、重启策略为 `unless-stopped` 且处于 exited 状态的原有容器。
- [ ] 用户手动 switch 后验证服务已安装，并在下次用户管理器重启后确认 PC 节点自动恢复、Tag Browser 标签及工作区正常显示；Agent 不执行工作站 switch。

- [x] `v0.1.0-nix.15` 已锁定私有 stable `d4fa799ed68cce54f010e4d29040dcf05039bddf`：统一两行头部、列表区域已打开组及真实窗口宽度恢复；Node 40 项、Firefox 361 项通过。私有 Release、CI 36828143469 与本机输出 `/nix/store/yhgcdfw8b0zh39xd4gzf57bsqa4j773n-tag-browser-0.1.0` 一致且 Cachix 命中。完整系统 `/nix/store/pr5dlhxzn7p4xl0hmxh03qbp8myvm6ng-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`、Home Manager `/nix/store/zl7xn3ddcbnl2hiflxxz7vgj8a6bncvc-home-manager-generation` 构建通过，系统命令/桌面入口/激活 ExecStart/hm-backup 均核对。保留工作树原有 AGENTS、依赖和 gnumeric 改动；只提交浏览器输入及发行状态。用户手动切换和试用待完成。

- [x] `v0.1.0-nix.16` 已锁定私有 stable `f3bcdb0958c918a00ca3076bc42dc8352b6f25cc`：共用 Web/文件标签徽标、连续打标保留选择、按约定退出多选；Node 40 项、Firefox 377 项通过。CI 36847770030、本机及私有 Release 输出 `/nix/store/ify4f3jfsn7m5rrl2w3dvy4wfy98274c-tag-browser-0.1.0` 一致，Cachix narinfo 命中。完整系统 `/nix/store/l1250ah7i7gxnz1szw1dcjqzzaim7y8k-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`、Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建通过；浏览器命令、桌面入口、激活 ExecStart 和 hm-backup 环境核对。保留工作树原有 AGENTS、其他依赖及 gnumeric 改动；仅提交浏览器输入与发行状态。用户手动 switch 和真实安装版试用待完成；宽度沿用 nix.15 修复，未重复修改。

- [x] `v0.1.0-nix.17` 已锁定私有 stable `c694cb44994a6b052b7e5d89746cb42daff1d895`：普通导航复用当前页、每页独立筛选与会话恢复、固定条件摘要；Node 44 项、Firefox 410 项通过。CI 36859693129、本机、私有 Release 与签名 Cachix narinfo 精确输出 `/nix/store/jzj0k8cink35v43lqzxg51fh8k06izqb-tag-browser-0.1.0` 一致，安装包源码/默认启动 3/桌面入口/隔离配置启动核对。完整系统 `/nix/store/cd4ahh890gzz0m4r9g6vmz1181hn59p9-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 和 Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建通过，系统浏览器命令、桌面入口、激活 generation/wrapper 及 hm-backup 环境核对。NUC Markdown 光标行修复已部署，index 摘要 `12df80178bc95455c4e228ae7333e17a8b0227f8b9060a9245a23ac323692612`、备份 `frontend-cvocpxAN.tar`，rsync/认证入口检查及 Bevy 目录保护通过。保留工作树既有 AGENTS、其他依赖及 gnumeric 变更，本次仅提交浏览器输入和发行状态；用户手动工作站 switch 及真实安装版试用尚未执行。

- [x] `v0.1.0-nix.18` 已锁定私有 stable `0a53f339933c4c555a1438d63ad4553202ca9eb9`：筛选入口移到固定高度底栏，详情向上展开，列表边界不随条件或展开状态改变。Node 44 项、Firefox 421 项检查通过。CI 36865851454、本机、私有 Release 精确输出 `/nix/store/fzw3rb1x8crzzzinhnzwxfhlgynz4cyl-tag-browser-0.1.0` 一致，Cachix 信任签名核对；PC 归档 SHA256 `b88d3035442a0fb0694185d1bdc7f9194e5d40a42084edd22f15bd904b544a80` 与 GitHub 上传摘要一致，包内 JS/CSS、启动默认 3、发行标签、桌面入口及隔离配置启动核对。完整系统 `/nix/store/0gya2w7xrd0cy5sp1dyh1vzl8yxpbxn8-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建通过，系统命令/桌面入口/激活 generation 和 wrapper/hm-backup 均核对。保留工作树既有 AGENTS、其他依赖及 gnumeric 改动，本次只提交浏览器输入和发行状态。未部署 DUFS，用户手动工作站 switch 及安装版试用待完成。

- [x] `v0.1.0-nix.19` 已锁定私有 stable `4fbd40276d71e424f1c0175dff07e5ced583c099`：设置原生顶层浮层避免地址栏遮挡版本号，设置和筛选详情使用适应明暗模式的不透明底色。Node 44 项、Firefox 433 项检查通过；CI 36872101871、本机、私有 Release 与 Cachix 精确输出 `/nix/store/6rcfylmfni7idrqmbah64ngqgzcadvfm-tag-browser-0.1.0` 一致，缓存签名信任核对通过。PC 归档 SHA256 `961da74df18804bcafdeb34446b2f52a22faff00e3a284033605be68d4f6a4da` 与 GitHub 摘要一致，包内 JS/CSS、启动默认 3、发行标签和隔离配置启动核对。完整系统 `/nix/store/swl0qsd5zlidibyh3ziz0nf01h8m3inf-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 和 Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建成功；系统命令、桌面入口、激活 generation/wrapper 和 hm-backup 环境核对。保留工作树既有 AGENTS、其他依赖及 gnumeric 改动，仅提交浏览器输入和发行状态。用户手动工作站 switch 及安装版试用待完成。

- [x] `v0.1.0-nix.20` 已锁定私有 stable `754ce75af5594a0366077b7958ec78cd99ab45c7`：已打开固定上方并独立滚动，目录/筛选结果按实际页面与节点上下文恢复滚动位置。Node 44 项、Firefox 456 项检查通过；CI 36875961801、本机、私有 Release 和 Cachix 精确输出 `/nix/store/p94lf165s9krpmsycbpsiakzh1m45szl-tag-browser-0.1.0` 一致，签名信任验证通过。PC 归档 SHA256 `dfd93ab8aa6bf2b16666e91ec24303405f1b1d9310a5adeb3c848bf6f9319a70` 与 GitHub 摘要一致，归档源码、启动默认 3、发行标签、桌面入口及隔离启动核对。完整系统 `/nix/store/fiqwpv6q0nlda5ax6d5a4zfjjcfb4xfw-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 和 Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建通过，命令/桌面入口/激活 generation 与 wrapper/hm-backup 均核对；最终发行记录提交后的系统输出保持一致。保留原有 AGENTS、其他依赖与 gnumeric 变更，仅提交浏览器输入及发行状态。用户手动工作站 switch 及真实安装版试用待完成。

- [x] `v0.1.0-nix.21` 已锁定私有 stable `c8b2262754cab8bd5455aa2967e622ce5151f904`：上下分区支持拖动与键盘调整高度、分别向上/向下折叠，并记忆比例和独立折叠状态，展开恢复滚动位置。Node 44 项、Firefox 481 项检查通过；CI 36881779698、本机、私有 Release 和 Cachix 精确输出 `/nix/store/p6407jikdw2rvi0cr0di8sgsxk6hvfxi-tag-browser-0.1.0` 一致，签名信任验证通过。PC 归档 SHA256 `b7c8e0d53a06509def71a4f41a8973b6ff13f546bd08fc0f4ea1b95667fd0554` 与 GitHub 摘要一致，归档源码、默认会话恢复 3、发行标签、桌面入口和隔离启动核对。完整系统 `/nix/store/nnrk8z7d8i2xn3xwdy39m9bmmrhpqbf6-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建成功，系统命令/桌面入口/激活 generation 与 wrapper/hm-backup 均核对；最终发行记录提交后的系统输出保持一致。保留既有 AGENTS、其他依赖和 gnumeric 变更，仅提交浏览器输入及发行状态。用户手动工作站 switch 及实际安装版试用待完成。

- [x] `v0.1.0-nix.22` 已锁定私有 stable `05ec0819d6fbd7a6cfc6491a53b3a017e43e455a`：筛选详情入口统一到标签标题的计数处；无标签/仅排除筛选的目录网格和瀑布流恢复同步滚动，视频定位恢复；标签右键工具栏支持点击外部空白处和 Esc 关闭。Node 44 项、Firefox 498 项检查通过；CI 36889587449、本机、私有 Release 和签名 Cachix 精确输出 `/nix/store/aa8qw1mf5mvylvjvrhzpqz4ngslvp63s-tag-browser-0.1.0` 一致。归档 SHA256 `2f70d37f37fc1fb8381ac26116c18dbbc427905f4c44026684d2bc9bddccdaa0` 与 GitHub 摘要一致；包内源码、默认会话恢复 3、发行标签、桌面入口及隔离启动核对。完整系统 `/nix/store/0llx8a5n56z58svb39k5g77vbb3ldcnj-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建通过，系统命令/桌面入口/激活 generation 与 wrapper/hm-backup 环境核对；最终发行记录提交后的系统输出保持一致。保留既有 AGENTS、其他依赖和 gnumeric 变更，仅提交浏览器输入及发行状态。用户手动工作站 switch 和安装版试用待完成。

- [x] `v0.1.0-nix.23` 已锁定私有 stable `7c06dac16068f61b9cb2daff254a2e1d7145bd11`：文件待办琥珀/今日绿色与 countdown 数字按钮，递减到零完成，正文和其他元数据保留；按节点与版本保护写入，保存不重绘列表，保持滚动/URL/筛选/多选。Node 54 项、Firefox 530 项检查通过。CI 36894617831、本机、私有 Release 和签名 Cachix 精确输出 `/nix/store/3pjpf4z8kxz231dkl775myjmd9dqnng9-tag-browser-0.1.0` 一致；归档 SHA256 `1c04ba4dc476787a7b7b24499b33ee43e70a0b3dcd64f5ab798ad9b1cdf627cd` 与上传摘要一致。包内模块、锁定 YAML 与许可证、默认恢复 3、发行标签、桌面入口和隔离启动核对。完整系统 `/nix/store/2a8lwp8r6wkbypi3ybc77s624638yw0c-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建通过；系统命令/桌面入口/激活 generation 与 wrapper/hm-backup 环境核对，最终发行记录提交后的系统输出保持一致。保留既有 AGENTS、其他依赖与 gnumeric 改动，仅提交浏览器输入和发行状态。用户手动工作站 switch 与安装版试用待完成。


- [x] 私有 `v0.1.0-nix.24` 已发行并锁定 Tag Browser `7f50e65e1c60d090ec550a9c3de9b459282bffee`：多窗口节点/认证隔离、正常关窗恢复及菜单、目录待办恢复与按标签页隐藏完成。Node 67 项、Firefox 643 项检查通过；最终 Nix 二进制 5/5 快速正常关窗/重启场景通过。CI 37008161500、本机、Release 与签名 Cachix 精确输出 `/nix/store/5ybm3k8ddc36xc1mzzq8b4fx3ysvlxsb-tag-browser-0.1.0` 一致，归档 SHA256 `061ca63477f8bb6c61cdbd636cd65130eee2f41129a14d9310193d31744b8af3` 与 GitHub 上传摘要一致。完整系统 `/nix/store/25d4plwx2cz5yzysqc3vvr0chsc3hipx-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建通过，系统命令/桌面入口/激活 generation 核对。只提交浏览器输入和发行状态，保留原有 AGENTS、其他锁定依赖及 home-manager 改动；构建不表示系统已切换。用户在普通终端运行 `nu rerun.nu liou --host liu-bigpc`，随后按 Tag Browser 012 固定三组收尾检查，Agent 不执行 switch。


- [x] 私有 `v0.1.0-nix.25` 已发行，Tag Browser 锁定 `5206662d05b931b6ff3b0a222e36a5fc2f60b044`：顶部/底部工具栏图标、悬停提示、可访问名称与 32px 点击范围。67 项 Node、713 项 Firefox 检查通过；CI 37016820898、本机、Release 精确输出 `/nix/store/axrq2cjzqlnb4117gyqrs2bkwjgv0b3l-tag-browser-0.1.0` 一致，Cachix 命中和签名信任通过。完整系统 `/nix/store/41wsrqqz1jra4llzy5r9asa6j657vn9z-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`、Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建通过，系统浏览器命令与激活目标核对。保留既有 AGENTS、其他锁定节点与 home-manager 改动，仅更新浏览器输入。Agent 不执行 switch，用户在普通终端运行 `nu rerun.nu liou --host liu-bigpc` 并确认 app nix.25。


- [x] 私有 `v0.1.0-nix.26` 已发行并锁定 `8a2327abe02ebc6b0c94678ffd234d1676139760`：继承 nix.25 工具栏图标，新增 Ctrl+T/切页/关页活动行定位及地址栏左侧原生后退/前进。67 项 Node、724 项 Firefox 检查通过，CI 37020228750 成功，PC/Release/签名 Cachix 精确输出 `/nix/store/8hkindcisj8rm57l0ph60kvqb587sd18-tag-browser-0.1.0` 一致。归档 SHA256 `58681f6ce776c96a094bbec1b466621fe5a109c515da36dc51aa50f8530f15cc` 与上传摘要一致，包内模块/路径边界/临时配置启动/版本核对通过。完整系统 `/nix/store/jch484cbsjqkqplnjfwkb1izqy8alnfv-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`、Home Manager `/nix/store/q15phfx28v6slnc9li55qbl6wfr25f90-home-manager-generation` 构建成功，系统命令、桌面入口及激活目标一致。仅提交浏览器输入与状态；既有 AGENTS、其他依赖及 home-manager 工作树改动保持。Agent 不执行 switch；用户运行 `nu rerun.nu liou --host liu-bigpc`，正常关闭旧窗口后重开并确认 nix.26。

## Satty 截图标注

- [x] 仅 liu-bigpc 加入 Satty，保留原截图键，增加 Shift+Print 框选后编辑。
- [x] 验证完整 toplevel、Home Manager generation、生成 KDL 与脚本依赖；Satty 0.22.0 来自缓存，脚本 ShellCheck 和 Niri validate 通过，安装命令及 HM 激活目标一致。
历史待验收：Satty 标注复制/保存及取消；现已改用 Screen Mark，后续按其专项验收追踪。

## wf-recorder 快捷键录屏

- [x] 仅 liu-bigpc 添加 wf-recorder 和 Ctrl+Shift+Print 开始/停止框选录屏，保留截图快捷键。
- [x] wf-recorder 0.6.0：完整系统/HM、KDL 和 ShellCheck 通过；9 项不捕获桌面的控制检查通过，合成视频确认奇数尺寸补齐后 H.264/yuv420p 编码有效，命令及 HM 激活目标核对；真实画面/性能留待用户验收。
历史待验收：旧 Ctrl+Shift+Fn+I 入口；当前 Fn+O 按“HHKB右手Fn区录屏”验收，播放与性能按现行录屏流程检查。

## 录屏后复制文件

- [x] 正常停止后自动复制文件 URI，独立剪贴板生命周期，失败保留原文件并通知。
- [x] 完整系统/HM、Niri validate 和 ShellCheck 通过；隔离检查覆盖 URI 特殊字符/MIME、独立剪贴板 owner、复制成功与失败通知、失败/空录屏不复制；未修改当前剪贴板。
- [ ] 用户 switch 后验证视频在目标聊天应用 Ctrl+V 附件粘贴。

## 录屏声音、压缩与轻量剪辑

- [x] 默认系统声音，Waybar 左键选择系统/麦克风/两者/无声，右键开始/停止；
  无麦克风明确拒绝，录制期间拒绝切换，混音模块失败/结束清理且核对所有权。
- [x] 使用24fps、H.264 veryfast/CRF24、VBV4Mbps/8Mb、48帧 GOP、AAC128kbps/48kHz；
  合成720p视频确认24fps H.264及AAC音轨，真实体积、清晰度和CPU待用户试用。
- [x] 添加 Alt+Shift+Print 独立编辑入口，成功结束后打开 Avidemux 2.8.1；普通录屏不打开，
  文档说明 Copy关键帧剪切、另存与原文件剪贴板。
- [x] 8项Python音源/失败清理回归、9项隔离录屏控制检查、ShellCheck、Niri validate、
  Waybar JSON、编辑器实际路径及完整系统/HM构建通过；不捕获真实桌面/音频、不更改剪贴板。
- [ ] 用户手动switch后实测Waybar音源菜单、系统声音、编辑快捷键和MP4剪辑；
  检查实际播放同步、CPU占用与传输体积，接入麦克风后再验证麦克风/混音。

## Avidemux 预览蓝屏修复

- [x] 确认实机使用软件解码但VDPAU显示；添加screen-record-edit合并Qt软件预览/解码偏好，
  自动备份、原子更新，保留其余偏好和视频原文件。
- [x] 完整系统/HM、ShellCheck、Niri validate、HM激活目标与4项隔离配置检查通过；
  独立Xvfb加载9.166秒录屏副本正常退出，帧缓冲截图目视确认画面和Lavcodec/RGB。
  仅写临时HOME，未修改用户当前偏好、未切换系统、未捕获用户桌面。
历史待验收：Avidemux 预览和剪辑；录屏编辑器现为 Screen Cut，不再要求验收旧接线。

- [x] v0.1.0-nix.27 已锁定私人 stable f55bed647022a53edc9547bbfa9510196ab64bf7：紧凑原生后退/刷新/前进。CI 37097191342、本机、Release/Cachix 精确输出 /nix/store/kkqb2kyqxvqwqq3vsjssn8xwx8cfwpak-tag-browser-0.1.0 一致，缓存命中与预取通过。完整系统 /nix/store/6brxrs87p668iad3xkyvwk6afr6xg2xh-nixos-system-liu-bigpc-26.11.20260922.b6c98e9 和 Home Manager /nix/store/ibkqmbdcw1b27a751zz1qbidwsa1ics2-home-manager-generation 构建通过。保留工作树既有 AGENTS、home.nix 和其他依赖更新，只提交浏览器锁输入与本条发行状态；未执行用户系统 switch。NUC 前端图片粘贴新鲜位置校验已部署，实际剪贴板待用户验收，详情以 dufs-plus 009 为准。

## Screen Cut菜单、声明式安装与自动编辑
- [x] 固定packages/screen-cut.nix Cachix输出并安装到Niri home.packages；rerun支持首次fetch-closure。
- [x] 用Screen Cut替换录屏编辑接线，成功且--edit才打开刚录制文件，普通/失败/空文件不打开。
- [x] 验证完整liu-bigpc toplevel、Home Manager generation、desktop/KDL/ShellCheck与隔离收尾行为；用户switch待执行。

## 截图/录屏快捷键统一
- [x] 检查现有键位，改录屏为Cmd+S/Cmd+Shift+S，截图保留Fn+I/Shift+Fn+I；手册与规格同步。
- [x] 校验最终KDL的快捷键唯一性和动作、Niri validate、完整系统/HM构建；镜像与提交。
历史待验收：Cmd+S 录屏组合；已由下节 Fn+O/Shift+Fn+O 替代。

验收：最终126个Niri绑定无重复；Print/Shift+Print/Ctrl+Print/Alt+Print保留，
Mod+S与Mod+Shift+S正确映射普通/--edit录屏，旧录屏组合已移除。
Niri validate、完整liu-bigpc系统与Home Manager构建通过；没有录用户桌面、没有switch。
原Alt+Shift+Fn+I具体实机冲突源尚未确认，不把避开旧组合视为已确认输入法或固件故障。

## HHKB右手Fn区录屏
- [x] 将录屏改为Fn+O（Scroll_Lock）/Shift+Fn+O，保留Fn+I截图与Shift+Fn+I编辑，释放Cmd+S组合；规格手册同步。
- [x] 验证最终绑定唯一性、动作和旧组合移除、Niri validate、完整系统/HM；镜像并提交推送。
- [ ] 用户应用配置后验证HHKB实际Fn+O/Shift+Fn+O识别及录屏收尾编辑。

Fn+O验收：最终126个绑定无重复；Scroll_Lock/Shift+Scroll_Lock正确映射
普通/--edit录屏；Print家族截图和XF86AudioRaiseVolume保留，所有旧录屏组合移除。
Niri validate、完整系统及HM构建通过。实际HHKB按键仍待用户应用配置验证；未执行switch。

## Screen Cut波形与恢复缓存更新
- [x] 发布与核验新版desktop bundle gdybxp8862gwmy6c5qfc70wzm0p072j2；程序pir9q22hmk7vgi00cny9yvc158z4w2ar，三个新增路径签名、bundle归档SHA256通过。
- [x] packages/screen-cut.nix更新固定缓存输出；完整liu-bigpc toplevel mbgs58ij78k7xp9a6mpxr8d4qk9i3kkp、HM 4m2l11gvcvd7y4x8mc3s2a8md5sxzz22构建通过，home-path命令与desktop Exec均指向新版程序。
- [x] 产品27单元测试、合成媒体/软件预览、隔离Xvfb重启后undo/redo与zoom、独立Wayland视频复制回归通过；权威规格为screen-cut 005。
- [ ] 用户普通终端rerun后关闭旧窗口，验收波形、缩放和相同视频恢复。

本次只提交Screen Cut pin与010对应规格；保留既有AGENTS、其他依赖锁和home.nix变更。
构建包含这些工作树已有变更，不代用户执行switch；录屏快捷键与dufs-plus未改。

## Screen Cut切点与手动字幕更新
- [x] 发布并核验006/007运行包、缓存签名及归档摘要，更新固定包pin。
- [x] 验证完整liu-bigpc系统/HM和命令/desktop目标，镜像与提交推送。
- [ ] 用户rerun后验收切点循环、中文IME、字幕保存与复制。

产品权威规格为screen-cut 006/007；用户系统尚未切换。

当前006/007发行：bundle sxr1p0xkxa474c07c0xz6y3lm0m6253w，程序8hl15snq8k9xv7hl8vhj1ngwhp0qizc4；
三输出可信签名、匿名bundle归档长度与SHA256通过。完整系统p9sdw6fwdn8c5bl43xbnzk9j7l75sgmw、
HM 3kzmsikh4r3xzqq9kmy3gc2mhnylma0x构建通过，home-path命令及desktop Exec均指向新版。
产品35单元测试、clippy、旧GUI回归、发行包媒体/字幕/循环与独立Wayland复制通过。
本次只提交pin和010规格，保留AGENTS/flake.lock/home.nix已有变更；未执行switch。

## Screen Cut配乐与麦克风旁白更新
- [x] 发布008运行包，固定bundle arrsa3p4q795xkw02503wrz9xyr4wmq4；程序syk31fg5kxddwg3vmmlp5rrrbz4bvdyg、desktop bxk4vxp8cajacpzfpq1rh2bh2lgny5ps，三输出可信签名及匿名bundle长度/SHA256通过。
- [x] 完整liu-bigpc系统h39k8qir3jxgczimp8l2hraqj38wmfj6、HM xdjymz1d21s68z0082c2p9cw8b8g6cr1构建通过，home-path命令及desktop Exec均指向新版；镜像与提交推送。
- [x] 产品41单元测试、clippy、旧GUI回归、正式程序配音/mock麦克风及wrapper媒体/字幕/循环、独立Wayland复制通过。
- [ ] 用户rerun后关闭旧窗口，实测麦克风旁白、叠加/替换、输入延迟与保存/复制，按产品008 quickstart。

仅提交Screen Cut pin与010规格；保留既有AGENTS、flake.lock、home.nix改动，完整构建包含当前工作树。
录屏快捷键、其他产品不变；自动化不采集真实输入，Agent未执行switch。

## Screen Cut缓存提示
- [x] rerun在liu-bigpc切换前求值screen-cut-binary-path，核对并预取Cachix精确bundle，显示检查/命中信息；错误阻止切换。pin仍仅来自packages/screen-cut.nix。
- [x] nu-check和独立真实缓存检查段通过；完整系统h39k8qir3jxgczimp8l2hraqj38wmfj6与HM xdjymz1d21s68z0082c2p9cw8b8g6cr1构建通过，安装产物保持一致。镜像与提交推送；未执行switch。

- [x] 私有 nix.28 已锁定 Tag Browser d090045a1233ccc5e4f783738acdee813c4e51b3，修复原生导航按钮悬停多余背景。67 项 Node、750 项 Firefox、最终包 5 个多窗口恢复场景及隔离包装器版本启动通过；CI 37123646286 成功，PC/Release/Cachix 精确输出 /nix/store/4c7w0fp52hlwbrp7mnj2bdy3ivdzhrrj-tag-browser-0.1.0 一致，缓存签名导入与验证通过。完整系统 /nix/store/a0ji9jsl8zjlgqbhcdvi43khlp9a1sr9-nixos-system-liu-bigpc-26.11.20260922.b6c98e9 和 Home Manager /nix/store/xdjymz1d21s68z0082c2p9cw8b8g6cr1-home-manager-generation 构建通过，实际系统浏览器路径和激活备份设置核对。只更新浏览器锁节点，保留 AGENTS、home.nix 与其他输入的既有修改；Agent 不执行 switch。用户普通终端执行 nu rerun.nu liou --host liu-bigpc，正常关闭旧窗口再重开确认 nix.28。


## Tag Browser nix.29 发布（历史）

- [x] 锁定私人 stable 66a0b28ff8119fca593f96e734d2b1dc2c209425，默认启用 Firefox 原生兼容 token，修复 Bilibili 浏览器过低跳转。67 项 Node、778 项 Firefox 检查、最终包 5 个多窗口恢复场景通过；CI 37131641915 成功，PC/Release/Cachix 精确输出 /nix/store/krx6h0rdgq803r76pz5zrdsvx38yb5vw-tag-browser-0.1.0 一致，缓存命中和签名验证通过。
- [x] 完整系统 /nix/store/lx962ngr6y98vx7sdkzx8zhqcizpa4il-nixos-system-liu-bigpc-26.11.20260922.b6c98e9 与 Home Manager /nix/store/xdjymz1d21s68z0082c2p9cw8b8g6cr1-home-manager-generation 构建通过，系统浏览器及桌面入口核对。仅更新浏览器锁节点与本段状态，保留既有 AGENTS、home.nix、其他锁节点修改；未执行 switch。
历史待验收：nix.29 的版本显示与 Bilibili 实机操作；后续版本安装按 014 追踪，不要求回装 nix.29。

## Screen Mark 截图编辑器与共享绘画核心

- [x] 声明式安装固定Cachix包、菜单图标及rerun独立缓存命中提示。
- [x] Shift+Fn+I接入Screen Mark，截图脚本隔离回归、Niri配置及唯一快捷键核对通过。
- [x] 当前共享核心版的可信缓存/运行依赖、完整liu-bigpc系统/HM、实际二进制和desktop入口核对通过；规格镜像与提交推送。
- [x] 用户确认当前绘画可用及平滑手感：“可以了，挺好用的”；产品003已完成。
- [ ] 截图键、中文IME、目标网页图片粘贴等实机专项按screen-mark 001追踪。
- [ ] 压力笔宽、悬停/抬笔/移出、翻转橡皮等实机专项按screen-mark 002追踪。

产品功能权威规格在/data/project/screen-mark/specs/，本仓仅管理安装与接线。当前发行pin以packages/screen-mark.nix为准；共享库17测试、本产品9测试/Clippy和正式GUI/tablet-v2回归通过，运行闭包由官方Nix缓存与应用Cachix提供且签名可信。
当前手感已由用户确认；专项检查不因总体反馈自动勾选。Agent不执行switch，保留既有AGENTS、flake.lock、home.nix改动。

## Screen Mark 0.2.0 发行

- [x] 固定 Cachix 签名包 `/nix/store/x75860n5c35i8r9rxc2bwqsrc858yrr2-screen-mark-0.2.0`，核对 rerun 的缓存求值、查找和预取。
- [x] 构建完整系统 `/nix/store/fqqdbqy6h1r85zb7jkmwinpalhd8lmsn-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 Home Manager `/nix/store/0k9a2xhnmafa5gwn38cjfsn0iq46zz2g-home-manager-generation`。两份产物的菜单、PNG/JPEG 类型和截图编辑包装器均指向 0.2.0。

用户应用系统配置后，重新打开 Screen Mark 即可使用 JPEG、滚轮调色、高光与阴影和分色。产品验收见 Screen Mark 001。

## Tag Browser nix.30 安装输入

- [x] 固定 product stable 74c8d27676bc39fcbfd94844b77c3c3eb32e00b9；本机、Release、Cachix 输出 /nix/store/bnx9dp6xpf6y0iakx3mgx9ai5cy6cvzv-tag-browser-0.1.0 一致，缓存受信任签名通过。71 项 Node 和 783 项 Firefox 检查通过，多窗口标签刷新、重复名称反馈已发行；dufs-plus 列表定位修复独立部署 NUC。
- [x] 完整 liu-bigpc toplevel 与 Home Manager generation 构建通过；系统浏览器命令解析到新包。只更新 tag-browser-src 输入，保留既有 antigravity-nix、chatgpt-deb、codex-cli-nix 锁定和 AGENTS/home.nix 改动；不执行 switch。
历史待验收：nix.30 的两窗口标签与 PDF 定位；后续版本安装按 014 追踪，产品专项仍以 tag-browser 010、dufs-plus 001 为准。

## YouTube 视频下载工具

- [x] 声明式添加 yt-dlp，核对锁定包默认包含 FFmpeg、Deno 与 yt-dlp-ejs，补充使用说明及 README 入口。
- [x] 构建 liu-bigpc 完整 toplevel 和 Home Manager generation，验证安装命令及依赖。
- [x] 同步规格与文档镜像，独立提交推送本次变更。
- [ ] 用户在普通终端执行系统切换，并以实际 YouTube 视频验收下载。

视频下载工具验证：完整系统 `/nix/store/8js00nzbxdj4hdkk8cy7hs3d3f19l2qy-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 Home Manager `/nix/store/ga0drr27wpxgk8pm2carlpn0ihx9462f-home-manager-generation` 构建通过；安装入口的 yt-dlp 版本为 2026.08.19，运行依赖与激活单元核对。构建包含既有工作树配置；本次只提交 yt-dlp 相关变更，未执行 switch 或真实视频下载。

## 本地字幕 OCR 批处理

- [x] 实现固定依赖的独立运行环境、字幕区域探测/手动覆盖、SRT和待检查报告。
- [x] 实现分块续跑、既有输出保护、目录监测和磁盘空间门槛。
- [x] 验证真实视频、顶部字幕、无字幕、续跑与外部编辑保护，启动当前B站目录处理。
- [x] 同步规格与说明，独立提交并推送脚本。

自动字幕未经过全量人工校对；其待检查条目以视频旁的ocr.json为准。

验证：独立Nix运行环境构建及正式入口通过；5项回归检查通过。两段真实视频、顶部字幕片段与无字幕片段完成；顶部自动区域正确，重复4文件全部跳过，外部编辑即使指定replace-owned仍保留，发布中断和检查点恢复结果一致。B站下载改为每5页穿插下载；OCR监测服务已启动。全量OCR与人工校对尚未完成，不能按本验证宣称所有视频适配。

## 视频菜谱工具当前状态

截至2026-10-06；后续顺序见[方案](plan.md#下一步可续跑控制器)。勾选表示对应交付完成，不代表后台AI或人工校对已完成。

### 已完成

- [x] v1菜谱与食材契约、内部/阶段Schema、整理/独立审阅/选图/修复提示词及真实局部示例。
- [x] 固定菜谱库构建、跨记录验收、HTML/Recipe JSON导出、离线目录及食材搜索工具。
- [x] 十份全片OCR试稿：54个步骤、53张实际操作图；来源证据、处理记录、候选与缺图说明保存在Downloads。
- [x] 汇总全部76个食材名称并完成两轮清单审阅与纠错；当前词典v3含60个食材身份、3个上位类，70个名称映射，6个保留歧义。词典与实际目录内嵌索引一致。
- [x] 14项Python结构/输出保护回归及Node检索断言通过；实际10页面、53图片、目录往返、导出一致性及390px宽度通过。
- [x] 真实目录搜索验证：豆腐2道、蘑菇3道、香菇1道、多词AND/可选排除/空结果/清空/分页可用。模拟4200项丰富索引约9.5MB，当前PC Chrome筛选中位1.8ms/P95 2.4ms；仅为模拟规模与本机结果。
- [x] 用户确认十道菜试验效果可用；记录为浏览/试验反馈，未据此提升逐事实审阅或人工校对状态。

交付入口：Downloads/Bilibili/老东北美食 [514273130]/菜谱库试验-10道/index.html。原媒体保留，私有审阅及截图不进入资料镜像。每步3张代表帧加一次定点补帧；全部展示图已查看，未选候选未全量精细核验。鹿茸菇炒香一步因蒸汽遮挡留空。独立语义审阅仍pending，十份试稿均needs_review、human_reviewed=false。

### P0：稳定批处理入口与恢复

- [x] 固化来源/全片字幕准备、候选抽帧及阶段任务包生成，摆脱/tmp试验专用脚本。
- [x] 实现持久任务状态、去重、阶段输入/输出与配置摘要、状态查询/日志、任务包导出/结果导入。
- [x] 验证中断续跑、完成阶段复用、配置变更重算、坏结果隔离和原媒体/已有输出保护。

P0验收：11项新增批处理测试、相关共25项Python回归及3项Node检索测试通过；正式Nix入口通过。十道菜1814条全片字幕登记/种子校验，10个当前独立审阅包及1个真实新视频整理包导出通过，重复运行复用全部成功阶段；视频/字幕/原菜谱库摘要与元数据未变。全部十任务为waiting_review，未导入新的模型结论；报告留Downloads/菜谱工具数据/批处理-10道-P0/P0-validation-final.json，不进入资料镜像。抽帧为每窗口代表策略，按步骤检查点恢复。

### P1：模型接入与十道菜质量复核

- [x] 提供Responses独立适配器、四阶段模型配置、上传范围开关及默认零预算配置样例。
- [ ] 配置真实模型服务、凭证、上传范围与费用上限。
- [x] 实现超时/拒绝/限额暂停、usage费用估算与持久预留、响应恢复、最多两次修复；本地模拟请求测试通过。
- [ ] 配置后验证真实服务与聊天关闭后的独立执行。
- [x] 补齐食材用量独立审阅与视觉observations的证据转换/白名单修复再审阅；保留未知和源冲突。
- [x] 用用户授权的会话子代理独立复核十道菜逐事实证据、食材/用量/数字、步骤完整性和实际选图；修复后复审，未知和结构化覆盖缺口保留。

P1程序验收：相关39项Python回归与Node食材检索断言通过。模拟服务覆盖真实图片请求、零上传/零预算拦截、限流与坏结果限次、超时未知不重复、不可变响应恢复、凭证不落盘和旧请求费率保留；合成资料验证食材全覆盖、修复再审阅及视觉观察帧证据。真实十道菜1814条字幕、157项食材记录的完整审阅任务与模型预览已准备，310个源文件摘要/元数据未变；外部请求0。该准备阶段报告留Downloads/菜谱工具数据/批处理-10道-P1/P1-readiness.json；后续会话子代理验收见下。

P1真实子代理验收：十道1814cue、166事实、157食材、54步；162张新候选实际逐张查看，48步选图、6步缺图。31份独立审阅响应、18份修复响应共73处字段修复与54份选图响应经控制器导入，10任务complete，新库10道均needs_review、55个开放疑点及human_reviewed=false。80食材名称全清单复核，词典revision4（65项，73名映射、6歧义、1组合待映射）；豆腐命中2道、蘑菇3道、香菇1道。修复种子历史input冲突、重复同内容frame组装、非结构化数量原句丢失；精确源码摘要限定仅组装修复复用非assemble缓存。43项Python回归与Node食材检索测试通过。310个原文件元数据、注册媒体与种子摘要未变；外部模型API请求0，不推断会话成本。新库为Downloads/Bilibili/老东北美食 [514273130]/菜谱库试验-10道-子代理复核/index.html；私有结果与报告留P1/子代理复核报告.json，不进入Git/NUC。长期无人值守依旧待配置外部或本地模型。

### P2：小批验证后扩容

- [x] 实现受审阅的完整结构修订准备入口，保留旧来源/ID/证据/问题，变更项强制待审；窄图窗重新取候选并经独立复核，在既有十道完成revision2归档/发布与无视频重建。
- [ ] 继续补齐剩余变式食材索引、复合数量表达与来源歧义；建立绑定原片/字幕/片段的OCR疑点复核回执，不能直接清除原OCR标记来通过删除门槛。
- [ ] 随后处理30–50个视频，验收质量、恢复、耗时/开销及缺图率；每批复核全库食材清单并同步词典与目录。
- [ ] 根据小批结果明确全库运行门槛与资源配置，再安排4000多条处理。

质量补齐验收：既有十道1814cue，修订后275事实、189食材、54步；648张新候选实际逐张查看，53步选图、糯米排骨土豆切配/铺盘1步仍缺图。25份独立全文审阅、6份修复与54份选图响应按原契约接受，全部revision2发布；8道needs_review、2道ready，19项开放来源/结构疑点。10份原OCR报告仍待复核，全部视频保留；310个原文件元数据与10份媒体摘要未变，无视频控制器重建及发布物/索引校验通过。修订入口新待审问题使用版本ID，防止重开并覆盖历史已解决问题；85项Python回归与Node检索测试通过。全部113食材名称/189次出现复核并同步权威词典revision5：83项，新增18项和34别名，103名映射、9歧义、1组合保持未映射；实际目录豆腐2道/蘑菇3道/香菇1道，江米、荷叶、虾皮、白胡椒粉各1道，可选项过滤通过。原下载不续跑，外部模型API调用0；私有报告和食材审阅包仅Downloads/菜谱工具数据/质量补齐-10道。

人工烹饪校对属于可选的独立验收，不由AI审阅或用户接受页面效果自动完成。


## Tag Browser nix.31 安装输入

- [x] 输入改用自有 product-stable，固定 `88c3cab2d49322d0c2e198f57f7250d8ee1cf040`；旧 stable 不再承载现行产品开发。私有 Release/本机/Cachix 输出 `/nix/store/6xc0mnfz4piy09gffzl0grvycw3lbysa-tag-browser-0.1.0` 一致，归档 SHA256、缓存命中、预取及签名核验通过，CI 37457364836 成功。
- [x] 完整系统 `/nix/store/92cw19q6frsal7gw5brgfhm8mhjp6ga5-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 Home Manager `/nix/store/ga0drr27wpxgk8pm2carlpn0ihx9462f-home-manager-generation` 构建通过；系统浏览器命令指向 nix.31，hm-backup 设置保持。只提交浏览器输入及本条安装状态，保留其他锁节点和 AGENTS/home.nix 改动。
历史待验收：nix.31 安装与窗口版本；后续安装按 014 追踪，真实 PDF 观察仍按 tag-all 019 P01–P03，不要求回装旧版。

### 串行生命周期与视频释放

- [x] 实现大清单持久登记、串行下载/OCR/AI任务交换、保留视频数与磁盘空间门槛。
- [x] 实现逐视频不可变接受归档与固定页面发布、目录索引、删除后独立重建。
- [x] 实现显式删除预演与执行、缺图/开放疑点阻止释放、准确文件身份及隔离删除。
- [x] 验证发布/删除各中断点续跑、源和页面被修改拒绝、符号链接/越界拒绝、完成不重复AI。
- [x] 用真实十道已复核结果验证流程迁入与保留、不删除原视频；全清单登记与合成测试分别验收。

生命周期验收：相关80项Python回归（含37项flow）及Node食材检索测试通过；正式Nix入口help、只读status及完成目录run --watch通过。合成4200条清单登记，单写者、失败容量、双磁盘空间、低频下载参数与已完成下载复用、OCR来源门槛、发布/隔离/unlink中断恢复、误删保护、版本复审、词典更新及任务交换闭环均验收；AI合法回复归档失败保持accepted并可重试，重复递送不重复推进。新下载使用模拟，不据此宣称线上全量可下。真实十道结果归档/发布与无视频控制器重建通过，310个原文件未变，实际视频删除0；十道均needs_review，仍保留原视频。私有报告位于Downloads/菜谱工具数据/串行流程-10道验证，不进入Git/NUC。外部模型调用0；30–50道与4000多条执行尚未完成。

### 单视频紧凑会话与实测

- [x] 实现只带当前阶段必要材料的摘要绑定视图与只读语义预检，保持原契约/全文复审与选图质量门槛。
- [x] 实现真实请求usage逐响应去重与阶段登记，区分缓存输入/非缓存输入/输出和缺记录，回归验证继承记录/冲突计数保护。
- [x] 对一个已有视频重新执行全片本地OCR→全新整理→独立复审/修复→实际选图→图后独立复审→食材清单复核→归档/HTML/JSON/搜索目录，报告真实菜谱阶段用量和开发调度范围。

单视频实测完成至发布与食材复核：6分04秒、153cue、14步/14图，实际查看168候选；全文图后复审覆盖50事实、22食材及26疑点，保留8开放项和OCR pending，status=needs_review，不释放视频。18个全新阶段执行者137次实际请求（含整理重试），输入4,863,774，其中缓存4,430,208、非缓存433,566；输出45,650；总4,909,424。根代理开发/测试/调度截至快照另12,905,697，不能当单视频固定成本。食材词典升为6（2新增、10别名、1歧义），旧ID/别名/歧义保留；全清单覆盖22/22。96项Python回归、词典更新后8项专项、Node检索及8个真实搜索查询通过；原310文件身份未变、归档校验及不调用视频/队列的重建索引相同。后台OCR与初试副本写入冲突触发身份保护，保留审计并换隔离media-root全片重做；只在新任务摘要完全一致时复用本次刚生成的整理回复，未采用既有十道菜谱或旧AI结果。私有任务/图片/用量报告保留Downloads。此样本仍需来源核验，不代表所有菜谱能自动达到ready，也未执行4000条。

### 步骤视频替代视觉选图

- [x] 实现clips配置、独立窗口裁剪、严格片段来源/文件/格式验证及文字复审后直接组装，无视觉AI阶段。
- [x] 实现左文右视频、多帧手动选图、视频/图片/两者显示及本机JSON/JPEG持久保存与导入导出。
- [x] 接入归档/发布/无视频重建及clips释放媒体条件，保持旧图片模式、OCR/事实门槛与不可变归档。
- [x] 完成队列恢复/媒体篡改/选图安全与真实视频演示验收，更新手册并提交推送、镜像规范。

新流程已用同一真实视频演示：完整步骤字幕范围扩展/合并后14个MP4共73,136,953字节，独立片段和原始时间可在右侧播放，无select_images/review_visual任务。复用旧已独立核验的同源文字结果并保存摘要审计，不冒称新模型执行；OCR及文字疑点仍保留，实际删除0，原310文件身份未变。归档、发布及无视频重建通过。100项全套回归通过，随后5项片段专项覆盖完整字幕窗、多窗/恢复、手选保存与同源HTTP保护、无图片ready释放预演/媒体篡改拒绝、修订片段再生成；最终生命周期专项另行复核。隔离Zen配置下实测多张已选图显示及原始时间标签，未读取既有浏览器Cookie。演示、片段、选图与原始报告仅Downloads或临时测试目录；公开仓库仅工具、合成测试和规格。

### 仅使用平台中文 AI 字幕

- [x] 新建 CLI 流程默认 AI-only，先获取字幕再下载视频，不 OCR；保存正负准入回执。
- [x] 缺字幕 skipped 不占容量/不阻断续跑；网络、风控、登录及损坏字幕可 retry，已有文件不因跳过删除。
- [x] 禁止旧字幕/seed/adopt 绕过、绑定 AI 字幕来源、保留文字/片段及删除门槛；新增无 OCR 入口运行环境。
- [x] 完成合成全流程与低频真实视频验证，更新手册，提交推送并按白名单镜像核验。

AI-only 验收：最终117项菜谱Python回归通过，覆盖缺字幕跳过、failed/retry、正负检查点续跑、只获取中文正文、登录/风控/空字幕拒绝、来源回执篡改及完整clips归档/释放预演/无视频重建。正式无OCR入口help和实际处理通过，运行闭包无OCR推理包/启动器。低频真实探测3条已有视频，获取121/131/254条平台ai-zh字幕；中文筛选插件在BV17wYF6mE22实测仅有ai-zh轨道。没有遇到真实缺字幕项，跳过分支用合成数据验证，不据此推断全库字幕覆盖率。

基于121条新平台字幕重新执行整理及独立文字复审（不复用旧OCR菜谱），产出14步、23食材、15个MP4共80,223,948字节，生成HTML/JSON/目录；4个食材搜索、归档与不读取原视频的重建/索引一致通过。保留15开放问题，status=needs_review、human_reviewed=false，OCR与视觉AI调用均0；原417个媒体/字幕文件身份未变，实际删除0。真实毫秒字幕揭示旧SRT解析浮点相加不一致，统一整数秒+毫秒算法并新增真实时间修改仍拒绝的回归，复用已完成文字/片段续跑，不绕过来源核验。试验仅处理一份菜谱，另外两条只保存字幕检查点；未运行4000条。私有媒体/字幕/任务/报告只在Downloads新ROOT；公开Git及NUC镜像仅工具/合成测试/规格手册。

### 精简菜谱与原视频键盘浏览（阶段 S）

- [x] S1：实现只取 AI 字幕和封面、单次文本提取、进度续跑，不下载视频或调用 OCR/切片/复审。
- [x] S2：生成材料/步骤/原封面 HTML/JSON、食材目录和原视频时间链接，产出真实样稿。
- [x] S3：实现按住播放松开停、可调速、真实邻帧键盘浏览及暂停截图原网页脚本，明确 API/截图限制。
- [x] S4：完成合成/真实字幕与封面、隔离 Zen 媒体功能验证及规范收尾、提交推送与白名单镜像。

阶段只按 S1–S4 固定验收项计数；不把用户安装脚本/真实 B 站页面确认冒称程序验收，也不自动扩大至全库或浏览器配置写入。

S1/S2/S4 程序与收尾验收：9 项新增 Python 用例、3 项 Node 食材检索通过；合成清单 4200 条登记，字幕缺失/错误重试/输入与结果篡改/断点重建覆盖。真实样稿复用已验证的 121 条平台 AI 字幕，取得原封面，单次新文本整理生成 19 材料/12 步骤；4 个食材查询与可选食材排除通过，HTML/JSON/目录 HTTP 200，私有元数据路径 404。新 ROOT 文件约 1.97 MB，无视频/OCR/片段/视觉 AI/独立复审，原 417 媒体与字幕文件身份未变。公开 Git 与 NUC 白名单只包含工具、合成测试、规格和手册，真实字幕/封面/AI回复留 Downloads；当前预览 8765 由本任务旧预览切换而来。

阶段 S 验收已完成：0.2.0 用 document-start/page 捕获主页面分片 MP4 帧时间表，实际邻帧键盘浏览、按住/松开、倍速、暂停截图已实现；无额外媒体请求。9 项 Node 帧索引回归覆盖可变样本时长、B 帧重排、默认时长、编辑/时间偏移、64位时间、缺失与乱序/重传分片、任意分块、初始化切换及损坏输入。隔离 Zen 的恒定帧率、timestampOffset、变帧率、带符号 B 帧偏移 4 类素材，共60次显示画面对照独立ffmpeg解码帧全部通过，含2×按住播放后暂停再前后单帧的衔接。比对由本地代码完成，不调用视觉AI。初版探测发现 seekToNextFrame 缺失，且暂停跳转回调时间不是真实源帧 PTS；自然暂停画面还可能与 currentTime 差一帧，已通过立即暂停后稳定到已知真实帧解决，不能仅依据播放时间改变验证逐帧。

默认暂停、按住/松键/失焦暂停、0.25×慢放、输入不抢键、无索引拒绝伪逐帧、关闭模式恢复平台、PNG实际保存及真实跨域截图失败提示回归通过。不支持 Worker/非MP4/sequence/裁剪/复杂编辑表时明确拒绝，缺帧或未缓冲不跳秒猜测。脚本更新到本任务已有8765只读预览，安装或更新后须刷新B站页，以page上下文足够早运行。真实B站+用户脚本管理器组合尚待用户试用，与合成媒体程序验收分开；未擅写真实浏览器配置、下载原站视频或执行四千条处理。只提交本任务工具/测试/规格/手册并推送，NUC白名单预演/摘要同步；保留原有五项未提交配置改动。阶段 S 剩余0项，下一步由用户安装新版并在原视频页试用，站点兼容问题按实际反馈修复。


### 精简十道试验（阶段 T）

- [x] T1：按用户明确删除授权核对本次 B 站原视频及试验输入副本，记录逐文件删除审计，保留字幕/清单/既有菜谱并确认下载停止。
- [x] T2：只获取平台中文 AI 字幕和原封面，完整字幕单次提取材料、用量及制作过程，产出十份新精简菜谱，不用 OCR/视频下载/切片/视觉 AI/独立复审。
- [x] T3：核验十道材料索引、时间引用、断点重建及本地页面，更新规格并提交推送、按白名单镜像。

阶段仅按 T1–T3 三项固定验收计数；用户本轮明确要求删除已有下载视频，此授权替代此前样稿的原视频保留要求，只删除核对过的本次账号原视频及四份原视频输入副本。派生步骤片段及历史菜谱保留，FreeCAD 等其他下载不在范围。实际逐文件清单、字幕、封面和 AI 结果留在 Downloads，公开仓库只记录流程与验收摘要。


T1–T3 实际验收：精确删除209个账号原视频及4份试验输入副本，文件合计21,139,164,975字节，私有逐文件身份与完成审计已保存；208份既有字幕身份未变，57个FreeCAD课程视频保留，派生片段/旧菜谱不删除。宿主无本次下载/OCR活动任务。新独立ROOT登记十条，复用3份有效平台AI字幕缓存、低频新取7份，十条均有字幕（此次真实跳过0，不推断全库覆盖率）。逐条完整读取共1481条字幕后新整理178项材料和86步，JSON/HTML/原封面/食材目录发布10份，ai_draft=true，未调用独立复审或视觉AI。

所有字幕/封面/AI包摘要、真实cue引用、步骤时间顺序与时长范围、发布JSON、封面解码、断点无网络重建及页面摘要一致通过；本地目录和全部菜谱/封面HTTP200，私有配置/数据库/平台元数据路径404。Node食材检索与隔离Zen实际输入搜索（等待页面120ms防抖）、别名、可选筛选、空结果及10张封面加载通过。新ROOT约18.9MB，原视频/OCR/切片为0；字幕不清、用量未知与替代方案保留说明，不假称已人工认证或视觉复核。预览切换到本任务已有8765，不启动四千条处理。

本轮仅提交010规格、精简手册及AGENTS本次清理记录，AGENTS使用独立差异暂存，其他任务原有五份未提交配置/手册改动保留；公开Git/NUC只同步规范和验收摘要，私有原字幕、封面、AI回复、删除清单与浏览器报告留Downloads。阶段T剩余0项，下一步交用户查看十道样稿效果。


### 全量精简菜谱（阶段 U）

- [x] U1：核对完整投稿快照，继承十道完成结果，登记全量去重队列，实现并启动低频有界采集与断点续跑。
- [x] U2：按已登记清单逐批完成单次AI材料/步骤提取和页面发布；无中文AI字幕跳过，失败单独记账，不用视频/OCR/切片/独立复审。
- [x] U3：全量结束后核对完成/跳过/失败及清单覆盖、材料检索、页面与输入绑定、重建和报告。

阶段以 U1–U3 三项固定验收计数。采用已完成动态分页快照去重4159条，不冒称当前实时投稿数；前十道完整继承，新ROOT只存字幕、封面、AI任务/结果和页面。后台只采集字幕/封面，每条平台请求间隔15秒，视频间隔至少60秒；待AI输入最多10条，达到上限等待，首个错误标failed并停止，缺字幕独立skipped。AI输出由当前会话逐批产生，不据采集器运行冒称四千道自动整理完成。公开Git/NUC不保存清单正文、字幕、封面或AI回复。


U1启动验收：既有快照complete=true、364页、4159个去重BV ID，记录来源摘要；SQLite备份继承十道登记与完整字幕/封面/AI结果，十份结果逐字节不变，输入包绑定均通过。新增有界collect通过12项精简Python回归，覆盖实际来源准入、待AI上限、排除等待/已完成项、重开检查点、缺字幕、错误停止、普通写锁等待、watch上限等待及停止标记；平台内部15秒间隔、全量额外60秒间隔，默认max_pending=10。宿主后台有界采集已启动，已新取首条218条平台字幕并单次整理发布第十一份，全量库11份页面/封面/JSON/来源摘要验证通过，新增视频文件0。本任务8765已切到全量ROOT，十道样稿目录保留。

当前11/4159份已发布，其他4148条仍需采集或AI整理，不宣称全量完成或模型无人值守；失败/无字幕将分别记账，AI阶段仍依赖活动会话。U1完成，阶段U剩余2项：U2全量逐批整理、U3全量最终核验。实际清单/来源报告/字幕/AI输出及PID/采集日志留Downloads；公开提交仅工具、合成回归及规格手册，其他任务五份未提交改动保留。


### 实时进度条（阶段 V）

- [x] V1：只读统计实际队列，区分菜谱发布与来源处理，按真实采集锁判断运行/等AI/停止，不暴露私有路径或错误正文。
- [x] V2：实现本地自动刷新的进度页及目录入口，展示双进度条与五类状态计数，保持采集任务运行。
- [x] V3：完成统计/HTTP边界/浏览器刷新验证，更新手册并提交推送、白名单镜像。

V仅按三项验收计数，不扩大U的全量整理阶段；U2/U3仍在进行。写入范围为本仓库scripts/010 specs/菜谱手册及本任务全量库目录页面；只重启自有8765预览，不修改Cookie、其他服务或原菜谱结果，不调用视觉AI或模型复审。


V1–V3验收完成：14项精简Python回归通过，新增覆盖五类计数/来源与菜谱不同进度/真实独占锁判活/停止与来源结束状态，以及实时HTTP读取、no-store、私有配置/SQLite/采集正文404、Host拒绝。自有8765预览已重新启动，采集器未停止，实际4159总数、11已发布及3待AI快照与网页接口一致，目录入口及页面/API HTTP200。隔离Zen验证实际条值11/4159；第二次响应使用合成增加一份验证五秒自动刷新，数据库未改动，不能据此宣称发布第十二道。私有报告留Downloads。公开提交仅实现、合成验证及规范；原有五份未提交改动保留，按白名单预演同步与checksum核验。阶段V剩余0项；下一步继续U2全量AI整理及U3最终核验，两项仍未完成。


U2运行边界补充：有界来源采集器达到待整理上限时等待AI结果导入；当前没有后台AI消费者，仅保持会话窗口或进度页打开不会触发整理。进度页和手册明确显示该边界。批次整理与发布须实际执行，不能由采集器运行状态推断全流程持续运行。全量整理和最终核验仍按U2/U3未完成项维护，真实执行数量、删除核查及批次验收只存本地数据目录。


### 自动AI消费者（阶段W）

- [x] W1：实现单次全文Codex CLI消费者、校验发布和断点复用、失败停止及真实进度状态；通过不访问外部模型的程序测试。
- [x] W2：获得明确模型目的地传输授权后，用真实任务验证自动生成发布，再启动持续后台消费者。
- [x] W3：完成规范收尾、公开差异边界核对、提交推送及白名单镜像。

W只补用户要求的自动模型执行缺口，不把U2/U3的全库结果算已完成。真实模型测试被自动审批拒绝，原因是字幕向已登录Codex/OpenAI外部目的地的明确授权尚缺；不绕过。十项新合成测试覆盖自动提取发布、结果复用、未完成调用拒绝重复、错误cue拒绝、停止/互斥、超时子进程终止、真实活锁状态、缓存输入绑定、服务Schema兼容且本地唯一性不放宽、机械步骤排序保留原始答案，既有十四项回归通过。实际运行数量、字幕和输出仍只留本地数据目录。

用户后续已明确授权整批字幕与基本信息发送至Codex/OpenAI，先单条验证再持续执行；审批阻塞已解除。真实单条已自动生成、绑定校验和发布，消费者以独立后台进程运行，具体验收与运行数量仅留本地。服务Schema兼容及机械排序已修正并覆盖测试，不增加独立AI复审。

W2补充验收：后台自行完成下一条提取、校验发布并开始后续任务，证明不依赖主会话逐批调度。两条真实输入/响应绑定、时间引用和HTTP发布验证通过，来源采集与AI活锁状态均由原进度页呈现；本地未新增视频。阶段W三项完成，剩余0；U2全量处理与U3最终核验仍未完成，由消费者继续推进。


### 前端日志与停滞诊断（阶段X）

- [x] X1：核查来源停止但AI仍等待的停滞原因，保留检查点并恢复已诊断的单条来源任务和低频采集。
- [x] X2：实现有界白名单事件日志、状态报告/真实进展区分及全流程阻塞提示，旧时间未知、重复等待合并。
- [x] X3：完成合成、真实接口和隔离浏览器验证，安全任务边界重启、规范收尾及白名单镜像。

16项精简与10项消费者回归通过，新增覆盖日志尾部有界/等待合并/私密字段不外显、AI活着但来源停止的真实阻塞、旧时间与状态报告不冒充进展。隔离Zen首次取实际日志，第二次用合成停止与恶意文本验证5秒刷新、醒目阻塞和textContent安全，不写真实队列；真实来源恢复后发布继续推进，原严格封面校验未放宽。具体数量、视频ID、原日志和浏览器报告只留私有数据目录，公开仅通用工具/合成测试/规范。阶段X剩余0；U2全量整理与U3最终核验仍未完成。


U2连接恢复补充：新增严格路由失败准入、三次退避上限及持久尝试归档；进度页显示连接错误、重试次数/计划时间，不把重试当作发布。合成用例覆盖故障后发布、跨重启上限、未知/推理事件拒绝与停止保留；实际恢复与运行数量仅保存在私有ROOT。U2全量整理与U3最终核验保持未完成，本次不新增全库完成声明。

U2恢复验证：14项消费者及16项精简回归通过；隔离Zen验证真实日志、合成有限重试显示、五秒刷新和受阻/文本安全。真实中断项重新绑定校验并发布后，消费者独立续跑下一项；原始故障尝试完整保留。实际计数和身份只记录私有ROOT，阶段U仍剩U2/U3两项。


U2封面恢复补充：截断图片响应增加三次低频重取，保持严格解码、原站地址和体积限制，损坏响应不保存；未扩大风控/认证/网络错误重试。18项精简回归通过，新增真实合成JPEG截断后恢复、持续失败上限及412/超时/未知格式不重试。原进度页显示受控来源重试事件，实际故障身份/数量/审计只留私有ROOT，U2/U3仍未完成。


### 桌面应用统一大字（阶段 Y）

- [x] Y1：核对实际显示器缩放、相关应用后端与既有微信/EDA设置，形成统一入口及应用清单。
- [x] Y2：配置XSETTINGS/Xft DPI和独立应用参数，防止重复倍率，完整toplevel/HM构建及隔离FreeCAD Qt探针通过，镜像文档。
- [ ] Y3：用户手动switch后重开FreeCAD、向日葵、Codex与EDA，确认主屏字体可读且微信未重复放大。

2026-10-09：主屏150%/副屏100%实测，当前Codex主进程原生Wayland，FreeCAD/微信为XWayland。独立satellite显示的XSETTINGS为144 DPI，FreeCAD自带Qt6默认及微信基础DPI96+倍率1.5组合的DPR均为1.5；完整系统与Home Manager构建通过，未执行switch或重开用户应用。阶段Y按Y1–Y3计数，剩余1项Y3实机生效与字号确认。向日葵自带CEF参数实际效果仍待Y3，不把构建或探针等同所有真实界面验收。


### 输入法候选窗断线恢复（阶段 Z）

- [x] Z1：确认Fcitx的X11断线及微信上下文失去显示分组，重连无效后重启输入法，用户确认候选词恢复且微信未关闭。
- [x] Z2：增加仅liu-bigpc/Niri启用的事件等待恢复服务，验证正常已连接状态不触发恢复、隔离真实Xvfb断线触发恢复；完整toplevel/HM构建、服务路径及hm-backup核对通过，镜像文档。
- [ ] Z3：用户手动switch后确认恢复服务正常运行，后续复发时核对自动恢复及其他应用症状。

2026-10-09：OpenX11Connection仅恢复候选UI不能重新分组旧fcitx4上下文；实际重启Fcitx后用户确认恢复。最终脚本容忍已有X11连接，xprop阻塞等待断线再请求重启；独立总线/Xvfb/Fcitx回归使用标记替代systemctl，未操作真实显示服务器。系统与HM构建通过，未执行switch。阶段Z剩余1项Z3，其他应用偶发问题尚未逐项实测；阶段Y字号仍待用户应用后验收。

2026-10-22 Z2修正：本次登录日志确认graphical-session.target、fcitx5-daemon及重连辅助服务形成排序环，systemd删除主服务启动任务。辅助服务改为仅由daemon拉起，取消挂到graphical-session.target；主服务增加Type=dbus及BusName=org.fcitx.Fcitx5，避免辅助服务首次控制器调用抢先D-Bus激活第二实例。当前会话已启动输入法并切回rime；恢复时实际由D-Bus激活实例持有总线名，不能将其冒称新版声明式服务已生效。完整系统`/nix/store/fxbs35pwnkj9s6x1chbvvgxkbj9a37sm-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`及HM`/nix/store/2hjawbmlab55js57z44kha1dg35phb1s-home-manager-generation`构建通过，产物单元路径、Type/BusName及wants链接核对正确；隔离systemd依赖图验证通过。未执行switch，阶段Z仍剩1项Z3：用户手动应用并确认登录启动及后续断线恢复。


### Antigravity 更新（阶段 AA）

- [x] AA1：检查当前安装与上游锁定，仅更新antigravity-nix，主应用2.18.1→2.22.0、CLI1.2.14→1.3.2。
- [x] AA2：完整liu-bigpc toplevel及HM generation构建通过；包内版本、CLI实际执行、HM命令、桌面入口和hm-backup核对完成，镜像更新文档。
历史待验收 AA3：2.22.0 的安装窗口确认已由阶段 AC 的 2.24.0/CLI 1.4.0 更新替代，实机验收统一追踪 AC3；不宣称旧版已验收。

2026-10-10：锁定bb5f514a1efaa377f823e5c41d957cb5c9f2d579，应用app.asar元数据2.22.0，agy --version输出1.3.2；仅antigravity-nix锁定节点变化，未执行switch或关闭用户应用。阶段 AA 的旧版实机验收已转由 AC3 追踪，不再单列重复安装任务。


### 默认浏览器修复（阶段 AB）

- [x] AB1：诊断官方Codex desktop声明普通http/https与未指定默认浏览器造成的回退；即时恢复Zen，验证Codex深链接及磁力关联保留。
- [x] AB2：声明式固定Zen并过滤Codex普通网页协议；完整toplevel/HM构建、生成关联及desktop检查通过，备份冲突预防与文档镜像完成。
- [ ] AB3：用户手动switch后确认持久配置，当前会话已恢复不依赖switch。

2026-10-10：四类网页默认关联均为zen.desktop，生成Codex入口只保留专用codex URL及既有文件支持。原MIME配置和旧HM备份均保留；未执行switch。阶段AB剩余1项AB3持久生效确认。


U2容量恢复补充：明确未输出内容的模型容量拒绝增加三次额外请求，等待5/10/20分钟；原始事件归档，重试次数与等待期限跨重启保留。页面显示容量原因、次数及计划时间；未知/超时/额度/残缺或推理事件仍停止。18项消费者和18项精简回归通过；真实恢复报告仅留Downloads。U2全量处理与U3最终核验保持未完成。


U2 采集解耦补充：取消字幕/封面默认待AI上限，独立连续低频采集；19项精简与11项工坊回归通过，覆盖无AI时13条待处理仍采集、AI故障不阻塞源且不重推模型。真实任务边界切换与运行验证仅留Downloads；U2批量处理及U3最终核验仍未完成。

### ESP32-P4 SIP 测试端口

- [x] 在 liu-bigpc 增加仅测试板可访问的 TCP 15090、UDP 18000–18101 声明式规则。
- [x] 完整 toplevel/Home Manager 构建及规则求值验证，镜像规格。
- [x] 用户手动 rerun 后验证板端 SIP 注册与 RTP 媒体。本地四编码及 G.722 EQ 短测通过，产品侧证据见 esp32-p4-sip/specs/010-rtp-adf-codec/。

- [x] NUC仅防火墙应用：保留现网全部软件，完成脚本/闭包核对、定向规则激活及重载/默认开机项/现有服务核验；产品LAN通话与长稳仍由T105-B2f2验收。见contracts/sip-lab-nuc.md。


U2 字幕舍入恢复验收：平台4毫秒尾部误差保留原件、解析裁到视频时长；1组边界回归及19项精简回归通过。真实输入摘要、结果和当前数量仅留Downloads；U2全量处理与U3最终核验仍未完成。


### 优先工具更新（阶段 AC）

- [x] AC1：核对安装与上游版本，固定 Codex CLI 0.163.0、Zen 1.23.3b、Cursor 3.25.6、Antigravity 2.24.0/CLI 1.4.0 和 uv 0.13.1；保持系统 nixpkgs 及其他工具输入不变。
- [x] AC2：完整 liu-bigpc toplevel/HM generation 构建，核对命令、包内版本、桌面入口、HM 激活环境和既有系统设备权限；文档镜像。
- [ ] AC3：用户在普通终端手动 switch，任务结束后重开相关应用，确认实际版本及登录、输入法、浏览器媒体和工具基本操作。

2026-10-18：升级按用户指定的五项优先工具进行；Antigravity 主应用与 CLI 同步更新。Cursor 复用原 Nix 打包与 Wayland/fcitx5 参数，仅覆盖官方固定版本 AppImage；uv 使用核对官方 SHA256 的 musl 静态二进制，继续由 programs.uv 管理。独立输入仅 codex-cli-nix、zen-browser、antigravity-nix 及 Codex 的 flake-utils 依赖变化。Zen 上游哈希错误已按官方 Release asset.digest 核对后覆盖，Gecko 158 保留 ffmpeg_9 包装。完整系统 `/nix/store/960lw1dpjyrlpn9hwnclkb1p56dcln60-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 HM `/nix/store/0i09gkw18y6v3yhb5bwjly2bnpig88ca-home-manager-generation` 构建通过；全部 CLI、Cursor package.json、Antigravity app.asar、桌面入口、激活脚本、hm-backup、用户服务路径与系统设备权限核对完成，uv/uvx 及临时项目初始化通过。构建包含工作区已有配置，未执行 switch 或重开 GUI。阶段 AC 剩余1项 AC3：用户手动应用及真实界面验收。构建/核对报告保存在 `/tmp/tool-upgrade-*-20261018*`。


### 系统资源历史记录（阶段 AD）

- [x] AD1：核对现有资源指标和锁定 atop 模块，配置仅 liu-bigpc 的 5 秒采样、7 天保留及本地日志权限。
- [x] AD2：完整 toplevel/HM 构建，核对后台服务、轮转/记账和内核支持，隔离录制回放，补充并镜像文档。
- [x] AD3：用户手动 switch 后确认服务正常、日志持续增长，下一次卡顿记录时刻并回看对应进程。

2026-10-18：锁定 atop 2.13.0；后台通过 /etc/default/atop 读取 5 秒间隔、7 天保留参数，
保留上游每日轮转/记账，日志目录 0700、UMask=0077。完整系统
`/nix/store/99im529qywapg3p32m5d2ws1s3yn2zin-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
及 HM `/nix/store/0i09gkw18y6v3yhb5bwjly2bnpig88ca-home-manager-generation` 构建通过。
核对合成服务及 drop-in、开机依赖、轮转和配置重启触发；内核 PSI、TASKSTATS、
TASK_DELAY_ACCT、TASK_IO_ACCOUNTING、BSD_PROCESS_ACCT 均为 y；HOME_MANAGER_BACKUP_EXT、
pen-scroll ExecStart/input/uinput 组和内核 uinput 保持正确。隔离宿主录制三帧，
回放确认后两帧均为 5 秒，含进程、磁盘、PSI 与换页数据；非 root 探针不能代替系统
服务完整权限验收。日志保留按上游 mtime/每日清理语义，约 8–9 个日期文件，文档已注明。
构建与探针证据仅留 `/tmp/resource-history-*-20261018*`，不随文档同步。
当日未执行 switch，AD3 当时待验收；最终状态以后文 2026-10-20 AD3 完成记录为准。


2026-10-18 AD3 生效核对：用户手动 rerun 后，当前系统为已验证的 99im529… generation。
atop、atopacct、atop-rotate.timer 均 active，atop 实际命令行为
`atop -w /var/log/atop/atop_20261018 5`，配置 LOGINTERVAL=5、LOGGENERATIONS=7，
服务零重启、启动日志无错误，服务 I/O 统计已显示写入。会话无 root 读取权限，
未直接打开 0700 日志目录内文件；以实际进程和服务写入计数核对记录运行。
当日 AD3 的应用与后台记录已核验，回放当时待真实事件；已由下文 2026-10-20 记录闭环。


U2 末尾帧级误差恢复：2组边界测试与19项精简回归通过，覆盖24毫秒恢复、原件不变、60毫秒/非末条拒绝。真实恢复审计与结果仅留Downloads；U2全量处理和U3最终核验仍未完成。


2026-10-20 AD3 真实卡顿初查（09:24–09:28，本机 CST）：监控服务持续 active，
今日历史文件由实际进程以 5 秒间隔写入。可读 journal 记录 09:24:13 lceda-pro
TRAP 与 wechat SEGV；两个 systemd-coredump 实例随后持续写盘，EDA 对应实例累计
写入超过 20GiB，单次实时 vmstat 显示约 200–310MiB/s 写入、30–38% iowait，
I/O PSI full 最近一分钟约 37–39%，桌面多个进程为 D 等待，系统盘 94%→95%。
当前内存可用约 20GiB，内存压力低，存在换入但不能仅凭 swap 已用量判断原因。
主要嫌疑为崩溃转储引发的 I/O 拥塞；崩溃起因及卡顿前的其他负载尚未确定。
当前会话不能 sudo，既有 SSH 本机身份也未通过认证，无法直接读取 root 专属历史；
已请用户导出指定时段系统/进程报告至仅用户可读的 /tmp 文件，等待历史回放。
当时 AD3 尚未勾选，最终状态见下文完成记录；本次初查未终止转储、关闭应用、清理磁盘或修改系统配置。


2026-10-20 AD3 完成：用户导出 root 专属 09:15–09:28 系统报告及
09:23–09:28 进程报告（末尾受导出时刻限制），真实回放验证通过。
以 09:24:14 为分界，系统盘平均忙碌度 12.8%→87.0%，I/O PSI full 平均
2.0%→42.7%；进程报告中 EDA 对应转储累计约 32GiB 写盘（进程区间统计），
systemd 最终计费 30.7G 写入、12.3G 读取、6.1G 内存峰值，09:29:13 达 5 分钟
运行上限自动终止；微信转储 09:28:39 完成。差异属统计窗口/计费口径，不将其
视为同一精确字节值。确定本次主要卡顿机制为转储引起的 I/O 拥塞，崩溃根因未定。
atop 系统/进程历史可关联到事件，阶段 AD 剩余 0 项；转储限额改进及应用崩溃
调查不扩大本阶段验收范围。实际原始报告仍留本机 /tmp，不镜像运行数据。


### 嘉立创 EDA 禁用完整转储（阶段 AE）

- [x] AE1：核对 systemd 的 RLIMIT_CORE 行为，仅在 EDA 启动器设置软硬 core 限制为 0。
- [x] AE2：完整系统/HM 构建，隔离核对启动链的限制、继承及参数保留，更新并镜像文档。
- [ ] AE3：用户手动 switch，保存工程后完全退出并重开 EDA，确认新主程序及子进程 core 限制为 0。


2026-10-20 AE2 完成：完整系统
`/nix/store/50k8ajaq3bj9vxlxkhzxfr82rcm9pfsa-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
及 HM `/nix/store/wvay46pv9h1asyrbs8qcqcy4lz5kj0ff-home-manager-generation` 构建通过。
隔离替代二进制运行真实 FHS 启动链，软硬RLIMIT_CORE均为0，无法调高硬上限，
子进程继承为0，150%缩放、带空格参数和URI转发均保留。desktop仍指向包装命令，
全局coredump配置无变化，hm-backup、pen-scroll路径与input/uinput组和内核uinput
核对正确。证据留本机 `/tmp/eda-no-core-*-20261020*`，文档/规格按固定目录镜像。
未执行switch、重开真实EDA或故意崩溃真实应用。阶段AE剩余1项AE3：用户手动应用
后保存工程并完全重开，核对新主程序及子进程资源限制。


### 多日资源历史排查（阶段 AF）

- [x] AF1：解析三日全部已导出系统指标，排除累计首帧，定位磁盘、CPU和换页异常窗口。
- [x] AF2：分析异常时段进程归属，区分确认事实、相关性和仍待验证的原因。
- [x] AF3：输出多类问题及优先处理建议，记录覆盖范围和限制，镜像结论文档。


2026-10-20 AF 完成：已分析全部三日导出的26136个有效系统区间（36.3小时），
核对atop2.13字段定义，排除RESET开机累计首帧；区间PSI不再差分，CPU不重复
计入guest，页/扇区与间隔换算正确。进程前三报告三日CPU/mem/dsk三个分段均完整。
确认多次rustc并行编译造成CPU近全满；02:11和08:32两段低CPU高机械盘忙碌
窗口分别由PID1639442、2460506的rg持续进入磁盘前三，与I/O full约67%、65%
相吻合。08:42换页窗口有rustc约28%驻留内存，内存阻塞与编译相关，尚未核对
cgroup限制及具体任务；不宣称已定位每一次用户感知卡顿或证明所有原因。
报告记录完整覆盖范围、代表时段、统计方法和搜索/构建/内存调查优先级，未改变
运行配置或停止任务；进程命令/具体搜索路径归属仍未知，不以推测替代证据。
资料仅留本机/tmp，去隐私的结论并入docs/resource-history.md并镜像。
阶段AF剩余0项；落实调优和验证收益需后续按用户要求进行，不扩充本阶段验收项。


### 四项安全与稳定性工具更新（阶段 AG）

- [x] AG1：固定 FreeCAD 1.1.4、GitHub CLI 2.102.0、pnpm 12.14.0、KiCad 10.0.7 的来源与版本，仅为 gh/KiCad 引入独立工具包输入，pnpm 固定官方平台包，保留系统与其他应用锁定。
- [x] AG2：完整 liu-bigpc toplevel/HM generation 构建，核对实际版本、基本离线操作、桌面入口、相关服务与设备权限及 HM 激活备份选项，镜像文档。
- [ ] AG3：用户在普通终端手动 switch，完成当前任务后重开 FreeCAD/KiCad，确认版本、工程打开/保存、输入法、缩放与 KiCad 3D 视图。

2026-10-20：用户指定更新四项。FreeCAD 延续固定官方 Linux AppImage，校验官方 Release asset.digest；gh/KiCad 仅消费独立 tool-updates 输入，pnpm 12.14.0 固定官方 npm 平台包及 dist.integrity SHA512，不整体刷新系统 nixpkgs、不升级 Podman、npm 或其他工具。完整系统 `/nix/store/lfqd67qf36fkq6y9rv86i8x5g7ca6lpm-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 HM `/nix/store/lsmvj6ksqb9bvsdvhlgr706q86radhaz-home-manager-generation` 构建通过。四项版本、命令与桌面入口核对正确；临时 HOME/缓存/运行目录下，pnpm 离线安装和读端预先关闭的 stdout 管道回归通过（退出0，无异常转储），KiCad CLI 空原理图 SVG 导出通过，FreeCAD 控制台新建/保存/重开 FCStd 与 STEP 导出通过。HM 激活脚本/hm-backup、输入法恢复与缩放服务路径、pen-scroll/input/uinput/内核模块核对完成，MIME 无外部脱离改动。构建包含工作区已有配置；Agent 未执行 switch，也未操作用户工程或重启应用。阶段 AG 剩余1项 AG3：用户手动应用与真实窗口验收。构建、配置和探针报告在 `/tmp/tool-fixes-*-20261020*`。


U2 平台AI末尾规范化验收：3组边界与20项精简回归通过，覆盖227毫秒尾部恢复、来源摘要/原件不变、回执/任务/复核一致，以及非末尾/起点越界拒绝。原后台于空闲检查点重载，真实输入和审计只留Downloads；U2全量处理与U3最终核验仍未完成。


### 桌面配置补登记（阶段 AH）

- [x] AH1：登记工作区已有的向日葵、qBittorrent、文档查看工具、mpv 快捷键及 MIME 增量维护；明确主机范围与实机验收边界。
- [x] AH2：核对完整 liu-bigpc toplevel/HM 构建与生成配置，验证 MIME 脚本、配置差异和文档镜像。
- [ ] AH3：用户应用后确认向日葵启动/登录/远端连接、qBittorrent 关联/订阅/直连、Sioyek/Gnumeric 打开文件及 mpv 字幕/截图复制；MIME 合法新增关联按需吸收，不凭构建勾选桌面操作。

AH 汇总此前未进入规格的现有实现，不新增远控账号、无人值守策略或媒体下载。向日葵作为被控端的 Niri 支持未经验证，不作为当前“PC 主控其他电脑”用途的完成条件。具体安装与兼容性见 docs/sunlogin-client.md、docs/magnet-download.md；mpv 模块跟随现有 Home Manager 导入，并非仅 liu-bigpc 启用。

### 规格整理与提交（阶段 AI）

- [x] AI1：盘点 33 个原有未提交文件，补齐 010 中遗漏的配置范围、现行任务导航与历史替代关系，保留真实待验收事项。
- [x] AI2：完成必要核验与固定目录镜像，记录检查结果及限制，提交当前工作区改动并确认 Git 状态。


2026-10-21 AH2 核对：完整系统 `/nix/store/8s1s07qaq5aikmyvrv9n7mqvl3wx7h1x-nixos-system-liu-bigpc-26.11.20260922.b6c98e9` 与 HM `/nix/store/lsmvj6ksqb9bvsdvhlgr706q86radhaz-home-manager-generation` 构建通过。生成的输入法恢复单元 ExecStart、向日葵入口、150% 缩放、八项 MIME 锚点、hm-backup、pen-scroll/input/uinput 与内核模块均核对；隔离临时文件验证合法 PDF 关联吸收、核心协议覆盖拒绝，不改真实桌面。git-crypt 暂存对象确认加密，差异空白检查通过；规格/文档固定目录镜像及 checksum 复核通过。未执行 switch、重开应用或远控连接。阶段 AH 剩 1 项 AH3：用户实际桌面验收。


2026-10-21 AI2 核验边界：部署回归 112 项通过；原有 test_backup_failure_never_activates 漏 mock，调用真实 SSH 失败，排除后单列记录，未修改部署实现。直接运行脚本全套时缺 jsonschema/Pillow；补齐锁定临时环境后完整回归在限定时间内未结束，不宣称全套通过。完整系统/HM 构建、生成服务与 MIME 隔离检查均通过；本轮仅整理规格、清理脚本行尾空白并收录已有改动，不扩展功能。当前 33 个文件作为一次本地提交归档；未推送或执行系统切换。阶段 AI 共两项，提交收尾后剩余 0；阶段 AH 仍剩 AH3 实机验收。


### 结束 atop 后台采集（阶段 AJ）

- [x] AJ1：复核既有分析、确认开机日志复制开销，关闭后台采集/记账/轮转并保留手动CLI及历史。
- [x] AJ2：完整系统/HM构建，确认生成系统无atop后台单元和开机依赖，更新并镜像文档。
- [ ] AJ3：用户手动switch后确认三个后台单元均非active，后续重启不再等待atop。

2026-10-26：当前运行atop.service的systemd-analyze blame为1分44.812秒，启动
journal逐项显示同版本原始日志仍复制为.new。已有整理结论覆盖10月18–20日，
未额外读取21–26日root专属日志。当前会话sudo因no_new_privs被拒绝，未能即时
停服；持久关闭依赖用户手动switch。未删除历史或执行系统切换。


2026-10-26 AJ2 完成：完整系统
`/nix/store/bwz2vfpj6jnbl7s3bnsq06ayfldq4kqx-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
及HM `/nix/store/jmd9khpiy6lnyxbmms1zmw4iav87i6j3-home-manager-generation` 构建通过。
求值确认 programs.atop=false，services/timers/systemdPackages均无atop，
专用default/atop已移除；生成系统单元目录及.wants/.requires无atop项，
手动atop/atopsar保留，atop -V实测2.13.0。hm-backup、pen-scroll ExecStart、
input/uinput组与内核uinput正确；构建包含工作区已有输入法配置，未覆盖其改动。
直接无交互systemctl停服同样被要求认证，三个现有单元尚未停用，不将配置验证
写成已运行生效。文档/规格按固定目录镜像，证据留/tmp/atop-disable-*-20261026*。
阶段AJ剩1项AJ3：用户手动应用后确认服务关闭，后续重启不再等待atop。


2026-10-26 阶段 U 收尾：原冻结清单全部进入 published/skipped 终态，无等待或失败；SQLite 完整性、清单覆盖、平台字幕与封面摘要、任务/回复绑定、材料步骤时间范围、结果与发布页面、食材索引一致性通过全量核验。早期回复接收摘要按原 JSON 序列化复原精确匹配，未改写来源或数据库摘要。目录单次重建字节一致，实际食材查询和页面 HTTP 可用，私有文件返回404，本库无视频/音频。详细报告仅留本机 Downloads，不上传清单、字幕、封面或模型输出。范围是原快照，不代表当前 UP 主最新投稿覆盖；AI 整理稿未经逐道人工语义复审，食材别名尚未全面归一（如番茄/西红柿检索集合不同）。采集和消费者正常完成退出，仅恢复本地浏览服务；U2/U3 完成，阶段 U 剩余0项。


### 网页封面WebP（WP，2026-10-26）

- [x] WP1：明确960长边、质量78的展示图与原始来源分离，规范可恢复迁移及JPEG清理白名单。
- [x] WP2：实现后续发布及optimize-covers、来源/成品回执、目录兼容，并通过22项精简回归。
- [x] WP3：现有全库封面压缩，核对原件摘要、WebP解码/尺寸、页面与索引、实际占用，详细报告留本机。


WP3验收：全库已发布封面转WebP、逐张严格解码及尺寸检查通过；来源摘要、菜谱JSON保持不变，页面和索引统一WebP，目录重建字节一致。原发布目录重复JPEG已按摘要白名单清理，原始来源封面保留；独立预览及工坊封面HTTP/MIME通过。22项精简回归通过，压缩计数、具体体积和详细报告仅留本机。WP1–WP3完成，阶段WP剩余0项。


### Helix 输入法配置试用（阶段 HX）

- [x] HX1：实现进程独立状态、交互启动/退出恢复和常用 normal/select/insert 按键绑定，保留原自定义编辑行为。
- [x] HX2：完整系统/HM 构建、生成配置与隔离状态回归；收尾仅提交本次白名单并发布登记总纲。
- [x] HX3：用户手动应用后试用输入法恢复方案，确认体验无问题，接受当前配置方案；本轮无需 Helix 补丁。


HX2 核验：完整系统 `/nix/store/hcvgyhzhnk1dny9sqy30949p268jz85f-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
及 HM `/nix/store/963lxm7bv3qw6y40vk7mz5sxwxc1lzyy-home-manager-generation` 构建通过。
用临时控制器替代生成脚本中的 fcitx5-remote，验证中文/英文恢复、重复 normal、
不可用控制器、0.4 秒超时、会话隔离和非交互 CLI；PTY 运行真实 Helix 25.07.1
与生成配置，覆盖八个 normal 插入入口、select i、Ctrl-C、启动/退出恢复及目录清理。
HM 激活 hm-backup、pen-scroll ExecStart、input/uinput 组和内核模块核对通过。
未改变当前桌面输入法、未执行 switch；Rime 内部状态、候选 Esc、焦点与延迟体验
留 HX3。证据仅留 `/tmp/helix-ime-work/`；构建包含当时工作树已有其他配置。


2026-10-29 HX3：用户反馈“我试了一下，没啥问题”，确认接受当前方案。
阶段 HX 三项完成，剩余 0；不把总体试用反馈扩写为逐个边界场景的独立测试证据。

2026-10-29 提交前复核：完整系统/HM 构建通过；当前系统已指向
`/nix/store/wfa8yvq2lzxljw8m0z0cxziq1qwl9lbm-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`。
Fcitx5 主服务及重连辅助均 active，Type=dbus、BusName 与依赖关系正确；
未额外重启输入法或模拟真实显示断线，Z3 的登录/断线验收保持待确认。
atop、atopacct、atop-rotate 三个单元均 not-found/inactive，AJ3 的应用后停用
检查已通过；尚未观察下一次重启，AJ3 仍保留这一项待确认。
本轮仅归档现有配置与历史记录，撤回知识卡脚本中违反 AGENTS 的沙盒 SSH 绕过，
不执行部署、清理、系统切换或服务重启。

### dsh 更新与 Nix Node 兼容修复（阶段 DS，2026-10-30）

- [x] DS1：验证官方 Node 24.20.0 的原生加载器兼容性，固定专用 Nix 运行时与 dsh wrapper；将 dsh 更新至 0.2.1-rc.5，隔离验证五个插件更新及通知桥接，备份并更新实际 Web profile。
- [x] DS2：构建完整 liu-bigpc toplevel/HM generation，核对生成入口、备份/设备权限；认证 HTTP、插件加载及 PTY 探针通过，登记本地手册与项目总纲。
- [ ] DS3：用户在普通终端手动 switch 后，从现有桌面入口或 dsh 命令打开 Web，确认界面与实际使用。

已复现 nixpkgs Node 22.23.2/24.19.0/24.20.0 下 Unsupported/no-getter，旧 dsh
rc.2 也失败；相同版本的官方 Node 24.20.0 及其 Nix ELF 修复产物通过加载器探针。
完整系统 `/nix/store/ynb1sba5i8xm023ippcwx1f3hl34kwwq-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
及 HM `/nix/store/kidiwl6j4vmhdn7imcqjd6l9sb37zif1-home-manager-generation` 构建通过。
实际 HM wrapper 固定专用 Node，dsh-web ExecStart 保持既有入口，hm-backup、
pen-scroll/input/uinput 与内核 uinput 核对正确；未执行系统 switch。
隔离 profile 认证 HTTP 200、无插件加载错误，核心 PTY 命令退出 0；详细日志与探针
只留 `/tmp/dsh-official-node-20261030/`，其中本地临时 URL 含认证 token，不发布日志。
插件版本与备份位置见 `docs/dsh-web-operations.md`；不将启动验收扩写为模型/SSH/
Blender/记忆后端业务验收。官方桌面端不支持 Linux，社区 AppImage 仅完成来源调查。
阶段 DS 剩余 1 项 DS3：用户手动应用与界面试用。


### 嘉立创 EDA 4.1 升级（阶段 ED4）

- [x] ED4.1：固定官网 Linux x64 4.1.93 ZIP 和实取 SHA-256，核对原包布局、图标、入口与版本；保留缩放、FHS 和 core 限制。
- [x] ED4.2：构建 liu-bigpc 完整 toplevel 与 Home Manager generation，核对实际启动链、桌面入口、hm-backup 和既有设备权限；不启动真实 EDA 或执行 switch。
- [x] ED4.3：用户在普通终端手动 switch，保存工程后重开 EDA，核验客户端版本及网关连接，并重测工程详情/ERC明细接口；不以构建成功冒充接口已修复。

用户授权客户端更新；此前仅升级官方 easyeda-api skill 1.1.36→1.1.62。
旧客户端实际为3.2.203；官方4.1.93发布于2026-10-29，Linux x64下载链接已核可用。
公开文档中新接口的版本要求仍须与实际客户端逐项核对，不保证4.1.93已支持所有4.2接口。
系统切换遵守本仓AGENTS，由用户执行；保留当前EDA进程、工程与已有库。


ED4.1/2 核验：官方包 SHA-256 为
`1835a98cc58945229d313e879d785fa038dc2d10a85ea4a1998924e6dcf5f8f9`，
ZIP完整性与650个条目、主程序/辅助进程755权限、图标及原目录布局通过；
实际应用元数据为4.1.93.be2a4d1d（ZIP根version文件为Electron版本，未误当应用版本）。
完整系统 `/nix/store/94790zvmcpc9jpdq7yixn067wa32ngb2-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
与HM `/nix/store/sscfpj7kwc62v4pj3r23l1vzs8z39zr3-home-manager-generation` 构建通过；
HM命令指向4.1.93 FHS入口，desktop仍为lceda-pro，启动链保留主屏1.5倍缩放、
软硬core限制0且未加--no-sandbox。hm-backup、input/uinput/dialout组、uinput模块
及pen-scroll服务ExecStart/附加组核对正确。
未执行switch、启动新版、退出旧版、打开/转换工程或修改网关；GUI/接口验收保留ED4.3。
阶段ED4剩余1项ED4.3：用户执行 `nu rerun.nu liou --host liu-bigpc`，保存后退出并重开EDA，
再查实际客户端版本、扩展连接和先前失败接口。


ED4.3实机复测（2026-10-30）：用户报告已手动应用并重开，当前系统实际指向上列
94790zvm候选，网关新窗口运行版本4.1.93。开始只有Start Page、没有活动工程；
核对无设计标签后打开既有Camera预览，waitForReady返回true/state=ready。
工程详情正常返回（旧forEach错误未复现），板级列表7项，就绪状态接口可用；
ERC返回rule/primitives明细，包含ATTRMATCHCODE与SHOWDANDLING，均为警告。
实际网表91件；新版位号省略$CBB后缀，确认对应唯一后全部管脚网络及电气节点一致；
只读检查前后设计记录保持。未编辑电路、保存设计、同步PCB或修改网关。
独立CBB库按旧标识和当前个人库查询均未取得记录，新增/复制/删除未做写入验收，
这些是复用工程的后续事项，不扩写为本次客户端升级全部API成功。
阶段ED4三项完成，剩余0项；原理图/模块工作按产品原任务继续。

### 嘉立创 EDA 4.1.126 更新（阶段 ED5）

- [x] ED5.1：固定官网 Linux x64 4.1.126 ZIP 和 SHA-256。核对 ZIP、应用元数据与图标，将新版 ZIP 根目录的 Chromium 语言资源安装至应用目录，完成软件包离线求值。
- [x] ED5.2：2026-12-06 用户正常 rerun 后从桌面成功打开 4.1.126。只读核对实际运行包的版本和已生效的沙盒补丁。桌面启动验收剩余 0 项。

2026-12-06 用户正常 rerun 后，个人 profile 的 `lceda-pro.desktop` 指向 `lceda-pro`，当前命令解析到 4.1.126 的 Nix 包。该入口实际引用的应用自身版本为 `4.1.126.e878aa07`。当时确认安装已生效，桌面启动留待后续实机验收。

应用元数据为 `4.1.126.e878aa07.837f8b`，官方 ZIP 的 SHA-256 为
`0ccfe1ba4f23b4dd8359ab51506cb1b51953660075cdb5ec8d5f2ebf582412b5`。

#### B-002 嘉立创 EDA 4.1.126 启动白屏

- [x] 2026-12-06 用户从桌面打开 4.1.126 后看到白屏。日志记录两个 Electron 子进程以 `SIGILL` 退出，主进程仍在。
- [x] 使用原 Nix 启动器、临时用户目录和独立 Xvfb 复现。渲染进程创建共享内存时报 `ESRCH` 并崩溃，屏幕中央 1,472 个采样像素全白。宿主 `/dev/shm` 为可写 tmpfs，临时文件与 `memfd_create` 通过。关闭 GPU、软件渲染以及把共享内存临时文件改到 `/tmp` 均未恢复。相同隔离环境的 4.1.93 能绘制界面。
- [x] 4.1.93 与 4.1.126 的 Electron 主二进制、沙盒辅助程序及图形库字节一致。新版桌面入口的 `app.js` 无条件追加 `--no-sandbox`。系统调用跟踪显示，渲染器仍由受限 zygote 创建，却跳过系统调用过滤初始化并直接对 `/dev/shm` 执行 `openat`，随后出现 `ESRCH` 和 `SIGILL`。
- [x] 只删除桌面入口的强制开关，在原 FHS 启动器和独立 Xvfb 中重验。修订版的渲染进程成功安装 seccomp 过滤器，窗口采样恢复绘制，未出现共享内存致命错误。原版对照仍全白并复现崩溃。本地 Nix 打包已加入同一处变更。
- [x] 2026-12-06 用户确认正常启动。实际运行的 `4.1.126.e878aa07` 包已移除桌面入口的强制开关。API Gateway 已握手一个窗口。EDA Agent 扩展一开始在重试 60832，该端口没有 daemon。启动已安装的 v1.22.0 后，扩展 v1.22.0 自动注册并持续心跳。只复验连接，当前 daemon 为用户会话的临时服务。白屏 Bug 已关闭。

### 嘉立创 EDA 4.1.128 更新

- [x] 固定官网 Linux x64 4.1.128 ZIP 及 SHA-256，核对应用版本 `4.1.128.eafc08c8`、内置 Chromium 语言包和桌面沙盒补丁。更新 Nix 包配置，核对 Nix 和补丁后 JavaScript 语法。
- [ ] 在 liu-bigpc 保存现有工程后应用 Nix 配置，用桌面启动 4.1.128，复现用户所报错误并回读 API Gateway 与 EDA Agent 连接。

### KiCad Happy 仿真引擎

- [x] 在现有 EDA 模块加上 `pkgs.ngspice`；离线求值确认 liou 的 Home Manager 软件包列表包含 `ngspice-45`。
- [x] 用户终端的 `ngspice --version` 返回 ngspice-45。KiCad Happy 自动从 Home Manager 的个人 profile 找到该命令，离线运行 5 V 等值电阻分压样例，输出 2.50 V，1 项仿真通过。

### 文档与表格默认应用修复（阶段 OF，2026-10-31）

- [x] OF1：核对受管 MIME 软链接和 Codex 的格式声明，显式将文档设为 AbiWord、表格设为 Gnumeric，并保留原有协议与其他关联。
- [x] OF2：完整 liu-bigpc 系统/HM 构建，隔离和当前会话14项默认关联核验、GIO查询、旧配置备份及动态 MIME 即时修复；维护手册与总纲。
- [ ] OF3：用户在文件管理器双击现有 DOCX/表格，确认实际打开应用符合预期。

完整系统 `/nix/store/9cp393rafkqvs3i3h72xlmyrf5msisrd-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
及 HM `/nix/store/sz560x2x42lg5myvsllmza812hc5p0h9-home-manager-generation` 构建通过。
原有8项默认关联逐项保持；14项文档/表格 xdg-mime 查询通过，GIO DOCX/XLSX/CSV
确认 AbiWord/Gnumeric。ABIWord OpenXML导入插件与Gnumeric Excel插件均存在，
未打开/修改用户文档，不将查询结果当成格式保真或实际窗口验收。
核对 HM 备份环境、现有 pen-scroll ExecStart/组、input/uinput、内核与udev求值。
本次仅即时更新已备份的用户动态 MIME 文件，未执行系统switch；Nix声明保证下次
正常应用仍保持默认应用。MIME反哺脚本保留宏表格类型键名大小写。
证据留 `/tmp/office-mime-20261031/`。阶段OF剩1项OF3：用户双击文件确认。

### DiskTree 图形版安装（阶段 DT，2026-11-01）

- [x] DT1：按用户确认安装 tobi/disktree 图形版，固定官方0.11.0 Linux x64发布包和GitHub asset.digest，补齐Nix动态库、图标和桌面入口。
- [x] DT2：验证完整liu-bigpc系统/HM构建、生成命令与桌面入口、现有备份/设备权限配置；实际Niri测试窗口使用临时样例目录，维护总纲。
- [ ] DT3：用户在普通终端手动应用配置，从应用菜单打开DiskTree确认实际使用。

当前nixpkgs无同名包，使用 `home-manager/packages/disktree-bin.nix` 固定官方发布物，
不执行上游install.sh、不改系统Nixpkgs锁定。包的VERSION与CLI帮助验证通过；
实际Niri窗口app_id=disktree、持续运行检查通过，测试进程已停止。
仅扫描临时样例目录，未扫描整盘、未删除任何用户文件；上游整盘扫描动作保留为用户入口。
本次未执行系统switch。构建、来源摘要与启动证据留 `/tmp/disktree-install-20261101/`。

完整系统 `/nix/store/phn92wifpj7712a62wmj8w6lfqncch9a-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
及HM `/nix/store/xz9wm63g763kc3q5kqgf7vak80ka4i6c-home-manager-generation` 构建通过。
HM home-path命令、desktop实际Exec与0.11.0标识、图标一致；hm-backup、系统
pen-scroll ExecStart/input/uinput、内核uinput及udev求值核对通过，Office默认应用保留。
阶段DT剩余1项DT3：用户手动运行 `nu rerun.nu liou --host liu-bigpc` 并从菜单打开试用。

### 系统盘安全清理（阶段 SC，2026-11-01）

- [x] SC1：按AGENTS统一入口定位系统盘大头、登记旧插件目录候选并检查占用，保存镜像/容器快照及活跃构建状态。
- [x] SC2：仅清理确认无占用的旧插件临时目录与可重下载运行时缓存，保护源码、个人数据、服务与受保护镜像；活跃构建期间不清Podman。
- [x] SC3：核对磁盘、保留项与镜像/容器快照，将清理操作记录追加到AGENTS第七节并同步登记总纲。

清理明细统一记录在本仓AGENTS第七节，不另建清理文档。
阶段SC三项完成，剩余0项；Podman因活跃构建保留，不将暂停其他任务或额外清理列入本阶段条件。


### 系统盘与数据盘安全清理（阶段 SD，2026-11-04）

- [x] SD1：核对宿主真实磁盘、活跃构建、打开文件及镜像/容器快照；按构建标记和Git检查形成精确缓存白名单。
- [x] SD2：清理无占用的过期插件临时目录、Podman构建残留及/data中可重建的Rust/CMake缓存；保护源码、个人文件、SDK、Bevy独立目录和服务。
- [x] SD3：复核磁盘与所有原镜像标签、服务容器，记录AGENTS第七节并发布登记总纲。

清理明细与本机审计位置统一记录在AGENTS第七节，不另建清理文档。
阶段SD三项完成，剩余0项；无新增清理或系统切换待办。


### 追加缓存安全清理（阶段 SE，2026-11-04）

- [x] SE1：继续盘点/data和系统盘，区分Firefox对象目录、ESP ccache、包缓存与源码/SDK/学习资料；核对无构建、无打开文件、Git未跟踪。
- [x] SE2：按精确白名单清理可重建缓存，保留下载缓存根目录与SDK/源码/资料。
- [x] SE3：核对两盘空间、原镜像标签与服务容器，追加AGENTS第七节记录并同步登记总纲。

阶段SE三项完成，剩余0项；详细清理记录统一见AGENTS第七节。


### CMT低延迟实验编译缓存清理（阶段 SF，2026-11-04）

- [x] SF1：核对低延迟麦克风工作树.build中的构建标记、对象文件白名单、宿主活跃进程和文件占用，登记保留资料。
- [x] SF2：仅删除核验过的可重建目标文件和静态库，保留固件、ELF、配置、测试/发布证据及源码。
- [x] SF3：复核保留文件、目录与磁盘空间，将操作记录追加AGENTS第七节并同步登记总纲。

阶段SF三项完成，剩余0项；明细统一记录在AGENTS第七节。

### aMule 安装与网络引导（阶段 AM，2026-11-04）

- [x] AM1：为liu-bigpc声明aMule、ed2k关联和专用数据盘目录，核验服务器/Kad引导原件与摘要，保留现有磁力协议和应用可写配置。
- [x] AM2：完整系统/HM构建及配置求值，隔离空任务验证图形窗口、服务器更新与双网络连接；初始化本机应用配置，核验mihomo直连并维护手册和登记总纲。
- [x] AM3：用户在普通终端手动应用系统配置，从菜单打开aMule，确认实际eD2k/Kad状态；若仍受限，按手册检查路由器映射。

aMule 3.0.1由当前flake锁定的nixpkgs提供，未刷新锁文件。
完整系统 `/nix/store/1yyq7n4542q7xcpgqvwhppsm1qyxzh0z-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
与HM `/nix/store/5sg6jj7rhf6i5123ffm91i3c6jyllm4b-home-manager-generation` 构建通过。
求值及产物核验ed2k入口、原http/https/magnet/codex关联、HM备份环境、
已有pen-scroll ExecStart及input/uinput组、内核uinput和udev配置。
PC新增TCP4662、UDP4665/4672放行尚未切换；不开放EC/Web控制端口。
首次初始化已单独应用到 `~/.aMule/` 及 `/data/Downloads/aMule/`，未激活整套HM，
未导入个人下载链接，下载目录为空。隔离测试窗口已停止。
网络实测已连接eD2k与Kad，当前为Low ID/Kad有防火墙，UPnP未发现WAN服务。
仅mihomo两条aMule进程直连规则已热加载并通过controller核验，原qBittorrent直连保留；
运行时配置保留0600备份，仓库secrets索引仍为git-crypt加密，未将凭据加入Nix store。
证据留 `/tmp/amule-setup-20261104/`；使用说明见 `docs/ed2k-download.md`。
AM3实机检查（2026-11-04）：用户已手动应用并打开aMule，当前系统指向上述
完整候选；实际主窗口app_id为org.amule.aMule，TCP4662和UDP4665/4672均监听。
防火墙ExecReload执行上述含端口放行的脚本并成功退出（status=0）。
当前真实日志确认eD2k服务器与Kad均连接，仍为Low ID/Kad有防火墙；
UPnP报告WAN Service not detected。mihomo处于rule模式，5条aMule活动连接
均使用DIRECT，两条aMule及原qBittorrent直连规则仍存在。
未修改运行中的aMule配置、下载任务或路由器。PC侧安装与端口配置已应用，
不能将本次结果称为公网入站可达或High ID验收完成。
AM3路由器检查：确认网关YR1900G已开启UPnP，标准设备描述和WANIPConnection
接口可用；WAN与用户提供值、国内直连出口一致，未发现上级NAT证据。
完整只读枚举有64条映射，aMule三端口均缺失。新增第一条被路由器拒绝，
明确返回 `Port mapping table id full !`，没有新增或删除任何条目。
当前PC已有3条MiniTP SDK映射不视为垃圾；其他设备映射也保留。
公网服务器只读连接PC TCP4662超时，未上传资料或修改服务器配置。
诊断证据留 `/tmp/amule-setup-20261104/router-*.json` 及同目录设备描述。
用户选择自行登录设置；已准备手册中的三条虚拟服务器规则。
用户随后要求减少微信占用并确认没有微信语音/视频通话。现查41条明确wechat voip
条目，35条来自192.168.1.9，声明租期21600秒。逐条回读确认身份后清理这41条，
原23条其他映射逐项保持，未动MiniTP SDK或随机描述条目。
已通过标准UPnP接口创建并回读三条aMule映射，总条目64→26，微信41→0；
公网TCP4662再次测试已可连接。运行时映射租期0，但未声明为跨路由器重启持久。
网关公开的UPnP动作无按应用/设备限额接口，未设微信长期配额或自动清理任务；
用户知道微信后续仍可重新申请。审计为同目录wechat-mapping-cleanup.json。
AM3最终实机验收：用户确认已断开重连，真实日志先显示连接eMule Sunrise为High ID，
随后显示“已连接至 Kad (ok）”。6条当前aMule连接均为DIRECT，其中包含UDP4672。
本轮仅调整路由器运行时映射，未新增Nix配置，用户无需再次rerun。
阶段AM三项完成，剩余0项；不把微信长期配额或跨路由器重启持久化另加为阶段条件。


### Codex 桌面卡顿排查与升级（阶段 CX，2026-11-06）

- [x] CX1：检查宿主资源与桌面日志，核对当前版本及官方 Linux 更新包，只刷新 chatgpt-deb 输入。
- [x] CX2：完整 liu-bigpc toplevel/HM generation 构建及生成入口、既有权限和核心 MIME 关联核验，记录结果并发布登记总纲。
- [x] CX3：用户在普通终端手动应用系统配置，完全退出后重开 Codex，确认版本与空闲卡顿是否改善。

运行中桌面为26.928.31416，官方latest DEB为26.1103.31037；仅更新flake.lock中
chatgpt-deb的narHash，其他输入不变。启动后有明显I/O等待，随后短采样已回落；
内存充足、无swap使用，未观察到GPU资源紧张。桌面日志持续重试41个找不到的旧聊天，
并重连不可达的已保存远程主机；插件安装两次因复制后的临时目录只读而失败。
上述为观察结果，不能单独证明卡顿根因，也不能宣称升级已经修复。
未删除聊天、修改运行中全局状态、重启桌面或执行系统switch；诊断明细仅留本机
`/tmp/codex-check-20261106/diagnosis.json`，不发布个人聊天或远程主机资料。
完整构建沿用工作树原有Helix改动，未修改或提交该文件；未处理无关girl.md。

CX2：完整系统 `/nix/store/ram2bsyhzqrwc7irw2i3mmnflqryggr9-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
与HM `/nix/store/d8ba79dqbcbgwl3q9jaglf9bdqp466mf-home-manager-generation` 构建通过。
生成包元数据确认为26.1103.31037；HM入口指向新FHS包装，保留原生Wayland和缩放。
HM备份环境为hm-backup，生成pen-scroll服务的ExecStart、input/uinput组、内核模块、
udev及http/https/html/xhtml、magnet/bittorrent、codex和网盘协议基线均核验通过。
阶段CX剩余1项CX3；下一步由用户在普通终端执行
`nu rerun.nu liou --host liu-bigpc`，再完全退出重开Codex确认版本与实际体验。

CX3复核（2026-11-06）：用户已手动rerun并完全重开；当前系统精确指向上述完整候选，
运行中桌面元数据为26.1103.31037。重开后本次日志未见thread not found；
不可达远程主机仍反复重连，插件复制和清理仍报EACCES。启动界面约3.8秒可见，
侧栏ready仍约20秒，不能认定所有启动耗时都改善。
约10秒宿主采样：后端codex约49%单核CPU，读647MB、写234MB，系统I/O压力明显；
内存约27GiB可用、swap未使用。该后端持有rollout-maintenance锁，正在读历史会话并写
rollout-compress临时文件，后续快照已处理到另一批文件，证明历史压缩维护有实际推进；
不将所有磁盘读写或卡顿单独归因于压缩。未停止维护、改运行中状态或删除历史记录。
仅本机证据为 `/tmp/codex-check-20261106/reopened-diagnosis.json` 和
`reopened-resources.json`。阶段CX三项复核完成，剩余0项；升级已生效，
实际卡顿仍有高I/O及既有错误，不能记为修复成功，也无需再次rerun。


### Codex 不可达主机重连与插件复制权限修复（阶段 CY，2026-11-06）

- [x] CY1：定位仅一台不可达主机的自动连接设置及Nix只读插件复制问题；为该主机排队一次性启动前关闭操作，NUC保持开启。
- [x] CY2：实现只读源绑定与可写复制权限修复，完整系统/HM构建、隔离回归及既有配置核验通过，提交并同步总纲。
- [x] CY3：用户手动应用后完全退出并重开Codex，确认主机不再自动重连、插件重新物化成功且无新增权限错误。

运行中的Codex会从内存写回全局设置，因此单次磁盘修改不能视为已即时停连。
新增启动前一次性设置处理：有活跃SingletonLock时不消费请求，完全退出后再启动时
只将排队主机的auto-connect布尔值设为false，备份原设置并保留其余字节与JSON字段。
请求仅存本机用户state目录，不将个人主机资料加入仓库，NUC的auto-connect保持true。
插件错误源于Node fs.cp复制Nix store的只读权限后，上游对visualize元数据的写入失败。
启动包装按固定包路径缓存原始插件并仅增加所有者写权限，再在FHS内只读绑定回原路径；
应用复制后的临时插件可写，原包仍只读，升级后按新store路径自动使用独立缓存。
仅操作连接设置及插件源缓存；未写聊天记录、聊天数据库或历史压缩文件，未重启运行中桌面。

CY2：最终系统 `/nix/store/8nkfvhqywhg38v4nl2xbrgwnhx9r2d2n-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`
与HM `/nix/store/psdxs28vpxlc8dkhap1nk7jwhbqqyhc3-home-manager-generation` 构建通过。
使用实际生成包装在隔离HOME/cache下验证836份插件文件内容及可执行位保持，缓存再次启动
复用不重拷；Node实际复制复现旧EACCES，新只读绑定源的复制品可写元数据且可清理，
写源仍返回EROFS。一次性连接设置回归覆盖活跃应用时延后、退出后仅改目标字段、
原设置0600备份及重复启动无操作；生成helper与源码一致，启动脚本bash语法检查通过。
HM备份环境、数位笔服务/组/内核/udev和核心MIME关联与前次求值完全一致。
运行中旧进程曾覆盖直接修改，故最终采用本机0600待处理请求，必须由新包装在完全退出后
启动时消费；不将该主机当前内存中的连接状态误记为已经停止。测试证据仅留
`/tmp/codex-fix-20261106/`，个人连接信息不进入仓库。
阶段CY剩余1项CY3；下一步用户普通终端执行 `nu rerun.nu liou --host liu-bigpc`，
再完全退出重开Codex。未代为switch、退出当前应用或修改任何聊天记录。

CY3实机验收（2026-11-06）：用户已手动应用并重开。当前系统精确指向上述最终候选，
HM启动入口为 `/nix/store/l8hsyv3rmbxz25r2s4dqw9y9xph2l8s3-chatgpt-bwrap`。
一次性请求已消费并生成本机原设置备份；不可达主机auto-connect=false，NUC保持true。
新进程日志中该主机仅为disconnected，无连接尝试或重连失败；未出现No route to host。
6个内置插件物化成功，随后runtime marketplace复用成功；新日志中写入、清理及解析
权限错误均为0，thread not found也为0。未修改聊天记录、聊天数据库或历史压缩文件。
本机证据 `/tmp/codex-fix-20261106/live-verification.json`。
阶段CY三项完成，剩余0项；两项指定修复已实机生效，无需再次rerun或重开。
不将本轮连接/插件验收泛化为所有界面卡顿均已消除。

## Android 同文中文九宫格（阶段 TR，2026-11-10）

- [x] TR1 核对官方APK、九宫格配置版本/摘要与手机安装边界。
- [x] TR2 安装并启用同文，部署中文九宫格，保留搜狗回退。
- [x] TR3 实测中文候选、移动/选区及Helix控制键；明确兼容结果。
- [x] TR4 保存配置/恢复说明，提交推送并同步总纲。

同一跨仓阶段只计TR1–TR4；不把旧T阶段或测试子项重复累加。

TR验证：官方3.3.13 ARM64正式APK已安装并与发行SHA256逐字节核对，rime-pure 2.0.0原始trime.7z摘要一致；clover_jiugong + tongwenfeng_plus生效，手机自有installation_id保持，本地两份补丁与手机一致。搜狗包保留，未迁移其词库；当前输入法为Trime。实际九宫格64426出现“你好”并只提交一次，编辑页左右键能移动Helix光标且正文不变；本仓小补丁将Clear换成Esc，实测回到Helix normal。Shift+Left未扩展Helix选区，明确保留为应用兼容问题，不能宣称选区已修。

只测试独立知识卡QA。用户暂停操作后，临时后缀通过Helix撤销，原有QA草稿逐字核对保持；未修改正式知识卡/PC/NUC网页或电脑Rime，未执行系统switch或任何完整构建。手机触控测试已结束并明确交还用户；结果不记录私人正文或词库。证据为android-trime-results.json；恢复方法见docs/android-trime.md。

用户补充底部空白反馈：核对v3.3.13源码，主题底部padding为0，实际额外空白来自FULL导航栏模式的系统手势/导航frame避让。开启“高级→忽略系统手势边衬区”，UI开关读回true并在QA实屏确认大块空白消失；没有更改系统导航方式。这属于同一TR配置验收，不新增阶段计数。

TR1–TR4四项完成，剩余0步。配置和恢复说明已提交推送，总纲按中央登记发布并checksum核验；原有Helix源码修改与已暂存补丁、其他资料保持。下一步用户试用九宫格，Helix选区/手机最小操作入口属于已记录的应用兼容后续，未冒充本次已完成。

## Trime Helix控制页纠正（权威计数沿知识卡012/K）

用户反馈默认编辑页角键为Home/End和Ctrl+z/y、Shift选择无效且不切换Helix模式，确认此前示意图并未对应已安装配置。本仓维护专用Helix键盘补丁及协议/恢复说明，应用接入与候选验收在knowledge-cards/specs/012-mobile-touch-editor的K1–K4，不另建重复阶段、不重开已完成TR安装事实。控制页必须明确标为Helix，保留通用编辑入口，不把输入法Shift当编辑器select。

K1–K3真机验证完成：Ctrl+Alt功能键绕开Rime裸F4方案菜单；Helix/输入实现真实normal/insert，中心选区进入select并扩展。前后词、行首尾与四向逐键通过；真实中文提交一次，撤销/重做后既有草稿完全恢复。default与返回输入均明确九宫格布局，系统手势留白设置保留。证据android-trime-helix-results.json；仅独立无网络QA更新，正式应用未替换。K4提交与总纲回查沿知识卡012，不重复计数。

## Trime词库与键盘精简（KX，2026-11-12）

- [x] KX1 核对手机实际方案、词库和主题动作，明确交互方案及问题根因。
- [x] KX2 准备词库/精简Helix/符号工具栏候选，并完成隔离检查。
- [x] KX3 核实九宫格拼音消歧的实现边界，给出可审核方案；不冒充已实现。
- [x] KX4 用户暂停后备份/部署白名单配置，真机验证词语、混合符号和Helix撤销重做，保留原草稿与学习库。
- [x] KX5 提交推送、维护手册/总纲与镜像回查。

KX1：实际手机仍为官方3.3.13、clover_jiugong、tongwenfeng_plus；静态配置与本地固定版本一致。Helix页上下重复Esc/输入且Tab误标“字词”。主题尾部重复定义liquid_keyboard_switch为旧_liquid_keyboard开关，覆盖前面的有效FUNCTION动作。手机clover.dict只导入clover.base/huayu，未包含黄仁勋；既有Nix rime-ice基础词库包含该词。尚未修改手机配置或操作手机界面。原未提交Helix配置/暂存补丁继续保留。


KX2/KX4：候选工具校验固定公共表，生成7文件；手机完整资料目录已私有备份，只覆盖6份变化文件并经官方部署，读回build主题为15格、Esc/输入各1、工具栏6、独立FUNCTION符号动作。隔离librime1.17查询旧词库604候选无目标，新词库黄仁勋首位；真机数字48264736986单次提交该词。中文模式工具栏#/:/-均为ASCII，实际左下符打开英文面板并提交*；Ctrl+Alt F5/F6使正文撤销/恢复。QA原cards/drafts/edits/removals逐表恢复，QA已停止并交还手机；未替换APK、未改正式应用/PC Rime或服务，未清除学习库。证据android-trime-keyboard-results.json不含私人正文。

KX3仍待原型验证：手册已给出“独立选音行→词候选行”的交互和filter/processor隔离验证步骤，官方现版本主题/候选注音不能直接当作可点选音。未实现、不部署未经验证的候选回调，不擅自维护替代签名APK。用户已明确授权将本轮提交及收尾状态推送origin/main并同步NUC总纲。KX5维护手册、来源和脱敏结果，只发布projects/nix-tools.md及共享README.md并checksum回查，私人备份/截图不上传。KX阶段剩余1项KX3，下一步验证选音不提交正文、退格/取消与用户词频保留。


KX3评估与实现交接：真实隔离Rime11项验证通过，64可锁定NI/MI并继续输入，退格/取消不提交正文，选词仍提交中文，隔离学习候选顺序保留。用户已选择独立拼音栏并接受定制APK，建立本机独立产品/data/project/trime-mobile，基于官方固定v3.3.13，未配置自有远程、不向官方仓推送。后续实现/QA/真机交付只沿trime-mobile/specs/001-t9-reading-panel的TP1–TP5计数，本仓KX评估阶段剩余0项；不将交接写成APK已完成或已安装。正式同文、个人学习库和PC Rime未改。

## Trime正式发行与旧手机包退役（2026-11-13状态）

trime-mobile已完成永久签名3.3.14发行及原QA数据迁移，当前默认仍是com.osfans.trime.qa。用户后续明确要求备份后移除旧原版：其外部目录全部439文件独立双份归档、源清单核验后卸载，源端无userdb，私有偏好不可导出已由用户明确接受。旧知识卡QA的50个私有数据文件也双份核验后归档并卸载。手机只保留正式知识卡0.1.1与定制同文3.3.14；历史TR/KX/QA10记录不改写，当前事实以知识卡013和trime-mobile002为准，不新增本仓执行计数。

## Z-Library 终端客户端 Nix 接入（阶段 ZL，2026-11-15）

- [x] ZL1 固定 heartleo/zlib 发行版与官方摘要，接入 Nix 包及 Home Manager。
- [x] ZL2 验证 CLI、完整 PC toplevel 和 Home Manager generation，提交并同步摘要。
- [ ] ZL3 用户手动应用系统配置并交互登录，验证实际搜索和下载。

固定官方 v0.0.14 Linux x86_64 静态发行包，下载 SHA256 与 GitHub release asset.digest 一致。
Nix 属性名为 zlib-cli，运行命令为 zlib；不替换压缩库 pkgs.zlib。
独立软件包构建及 version/search/download 帮助检查通过，doctor 检查的9个内置域名均返回 HTTP 200。
尚未登录账号，未验证真实搜索和下载；未执行系统 switch。
配置求值确认客户端已进入 home.packages；HM备份扩展为hm-backup，数位笔系统服务、input/uinput组、uinput模块及HTTP/HTTPS/磁力/Codex协议基线正确。本次无新增服务或设备规则。
完整系统与HM generation构建通过：`/nix/store/ad92k4qjvsxd3khj33b14nf7yxrzfy96-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`、`/nix/store/plzbfq2qpff84qr0mp4imsg6qcyyqfzp-home-manager-generation`。`nix run .#zlib-cli -- version`通过；HM安装路径解析到固定客户端。构建日志及求值/连通性证据位于`/tmp/zlib-cli-*`。
阶段ZL剩余1项ZL3：用户普通终端运行`nu rerun.nu liou --host liu-bigpc`后交互登录并验收实际搜索下载。也可先`nix run .#zlib-cli -- tui`试用。未代为switch；原有Helix、AGENTS及其他资料改动不纳入本次提交。


## 系统盘安全清理（2026-11-16）

- [x] 定位系统盘与数据盘占用，核对活跃构建和可重建缓存边界。
- [x] 清理已确认闲置的容器/缓存和 Nix 无引用产物，保留服务、镜像标签与历史代。
- [x] 核对前后磁盘、容器和 profile 状态；详细操作记录统一追加到仓库 AGENTS.md 第七节，总纲只保留摘要。

本次清理阶段剩余0项。已完成授权范围；有占用的Gradle缓存、回收站与文档产物保留，不据目录名删除个人成果。

## 第二轮大项清理（2026-11-16）

- [x] 复核回收站、旧验收图片与临时测试目录的清理边界和使用状态。
- [x] 执行获授权清理，核对文档数量、源PDF摘要及保留目录。
- [x] 核对系统盘降至74%、可用106.8GiB；详细记录统一见AGENTS第七节。

本阶段剩余0项；系统历史代、源码、聊天记录、发布回滚产物与数据盘保留。

## 工作站工具更新与移除 Cursor（2026-11-18）

- [x] 固定 Zen 1.24.2b、Codex CLI 0.169.1、uv 0.13.9、pnpm 12.21.0、gh 2.105.0、Antigravity 2.32.2／agy 1.5.10、KiCad 10.0.8、Syncthing 2.1.7 和 KeePassXC 2.8.0。按用户后续指示从 Home Manager 移除 Cursor。
- [x] dsh 正式 Web profile 更新侧栏 0.32.0、上下文 0.85.1、SSH 2.4.48、记忆 0.5.38，并将两个 hook 包对齐 dsh 0.2.2-rc.1。侧栏 0.32.1 要求更新的 dsh。侧栏先于 SSH 补丁加载，正式 profile 回环地址已验证认证后 HTTP 200，旧依赖保留在用户 dsh 备份目录。
- [x] 完整 PC 系统和 Home Manager 构建通过。候选无 Cursor 命令及桌面入口。核对 10 项工具版本、pnpm 离线安装、uv 离线锁定及 Syncthing 新服务路径，现有 HM 备份变量与数位笔服务和设备组检查通过。
- [ ] 用户手动应用并检查常用桌面工具与同步状态。
- [ ] Podman 6.2.0：当前 Nixpkgs 可取 6.1.4，独立 VFS 存储镜像构建、导出与导入已通过。现用 5.8.7 为 SQLite，五个容器使用 bridge 或 host。按用户指示暂缓升级；恢复升级时再验收目标版本、容器配置与网络迁移。

## 系统盘与数据盘缓存清理（2026-11-18）

- [x] 复核宿主无活跃构建，清理无引用Nix产物、闲置运行时下载缓存、10个可重建Cargo target。
- [x] 核对系统代、Podman标签与容器及两块盘的实际容量。详细操作见 AGENTS.md 第七节。

## 第二轮精确缓存清理（2026-11-18）

- [x] 复核闲置下载缓存和混合构建目录，按生成标记与逐文件白名单清理中间产物，复核系统盘和数据盘容量；详细记录见 AGENTS.md 第七节。

## 深度盘点后优先项清理（2026-11-18）

- [x] 清理确认闲置的 Buildah 临时层及缓存、9份旧 atop 日志和6个工程的 Cargo 缓存，核对容量和镜像状态；详细记录见 AGENTS.md 第七节。

## ClashTUI 订阅节点延迟显示更新（CT，2026-11-18）

- [x] CT1：确认 0.3.1 未读取提供方节点详情；固定上游 `8eb76a1253161434ae8d5c0ad68821cb84a7cd12`（0.3.2 开发版），接入系统包与独立 `.#clashtui` 构建入口。
- [x] CT2：构建客户端并验证提供方相关回归测试、完整 liu-bigpc 系统与 Home Manager generation，以及已有服务与权限选项。
- [ ] CT3：用户普通终端手动应用系统，重新打开 clashtui，确认各订阅节点显示延迟或 FAIL，并验收 `at` 批量测速。

更新仅涉及客户端；mihomo、订阅与当前代理选择保持原样。Holytech 的线路连接异常独立于显示问题，不作为客户端阶段完成条件。

验证：上游测试355通过、0失败、1忽略；版本检查为0.3.2。临时配置连接现用mihomo的真实TUI已显示`Holy-JP-A [Vless] FAIL`、`Holy-JP-CF-A [Vmess] 3024ms`等节点明细，未切换节点；临时进程已退出。客户端产物`/nix/store/5lzc6vxf75qjlnn7sc26nrdh79rc4r77-clashtui-0.3.2`；完整系统`/nix/store/bnmrpvg1x83yd3az730dj97av81nasgh-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`；HM generation`/nix/store/7crxf77vci4ff1jnksc14gpn26h0z92m-home-manager-generation`。系统候选中的clashtui指向新包，HM备份变量、数位笔ExecStart与input/uinput组、uinput模块及udev选项均已检查。日志与界面捕获位于`/tmp/clashtui-*20261118*`。CT剩余1项CT3，用户运行`nu rerun.nu liou --host liu-bigpc`后重开客户端验收；未代为switch。

## Holytech 订阅 REALITY 参数恢复（HU，2026-11-19）

- [x] HU1：对照 Clash 与 V2RayN 格式，逐项核对12条VLESS原始链接，隔离实例绑定物理网卡验证各自参数；确认Clash导出漏REALITY公钥且ALPN错误，原始链接完整。
- [x] HU2：备份运行配置、提供方缓存和加密恢复源，将vpn1改用subscriptions.php并设置User-Agent为v2rayN/7.0；配置校验通过后热重载，实际刷新订阅成功，保留86400秒更新间隔与当前DMIT选择。
- [x] HU3：正式mihomo加载36节点，缓存保留12条VLESS及公钥；台湾A/B实测371/467ms，日本A、美国A及VMess对照也通过。仅更改获取订阅的格式，mihomo/clashtui内核与管理方式不变，无NixOS switch。

阶段HU剩余0项。完整12节点隔离测试9个至少成功一次，香港B/美国B/韩国SK两次超时，部分线路不稳定独立于订阅恢复；未自动选择Holytech节点。备份、配置校验和正式验收在`/tmp/holytech-apply-_3pc1vl3/`，完整隔离结果在`/tmp/holytech-full-vless-f700f4bx/results.json`。凭据只保留运行目录和git-crypt保护的`secrets/mihomo-config.yaml`，不写总纲。

## Helix 补丁与 Agent 入口精简（HP，2026-11-19）

- [x] HP1：核对并归档原有Helix双宽字符软换行补丁及Nix接入。完整liu-bigpc系统和Home Manager generation构建通过，产物hx版本25.07.1；本轮未重新进行中文标点边界的交互验收，也未执行switch。
- [x] HP2：按用户要求将AGENTS从636行精简至71行，移除清理流水、历史故障复盘与重复说明；保留环境、部署、switch验证、SSH、安全及清理保护边界。build-agent-guide改为导航，文档相对链接检查通过，不另建清理流水文档。

阶段HP变更核验剩余0项。完整系统`/nix/store/nknzkljf7zbp8fqp3c3in3ygskjivlb2-nixos-system-liu-bigpc-26.11.20260922.b6c98e9`，HM`/nix/store/ssmn13yvf7zf6v8sbkrszbbs0701k7lv-home-manager-generation`；构建与选项证据在`/tmp/helix-publish-*20261119*`。提交范围仅为Helix两文件、两份入口文档及本次进度记录；girl.md与ref/colorchecker24保持原样。用户后续需要应用系统时仍由普通终端手动rerun。

## Tag Browser 旧验收档案清理（2026-11-18）

- [x] 复核并清理60份闲置超过48小时的隔离测试档案，详情见 AGENTS.md 第七节。

## Tag Browser CPU 滚动采样（TC，2026-11-20）

- [x] TC1：在 liu-bigpc 配置系统服务，将 Tag Browser 进程与线程 CPU、进程常驻内存和系统压力写入权限为 0700 的本地状态目录。单文件最多 4 MiB，含当前文件共保留 4 份。
- [x] TC2：验证真实进程采样、异常前后记录、日志轮换与 PID 重用。完整 liu-bigpc 系统与 Home Manager 构建通过，核对采样单元的启动目标、ExecStart 和运行身份。
- [x] TC3：原版采样服务已实机运行，状态目录的滚动日志记录了 11 月 23 日主进程从 0.93 GiB 增至 5.35 GiB、同 PID 回落至 1.07 GiB 的过程。
- [x] TC4：每个样本为内存重点进程记录匿名、文件映射、共享内存和 Swap。单次 RSS 变化达 128 MiB 或约 10 秒变化达 256 MiB 时保留前后上下文。异常时尝试读取 `smaps_rollup`，受限时标为不可读。验证真实进程采样、峰值回放、进程 ID 重用和完整系统及 Home Manager 构建。
- [ ] TC5：用户手动应用增强版，确认运行的单元指向新脚本且正式滚动日志出现 `memory` 数据。

服务每 2 秒观察一次，平时每 30 秒写一条。浏览器 CPU 达单核 65%、系统内存完全停顿达 10%、采样延迟达 4 秒或 RSS 突变时，写入异常前后约 10 秒的数据。采样日志位于 `/var/lib/tagbrowser-cpu-sampler/samples.jsonl`，不包含 URL、命令行和浏览历史。实机浏览器的 `smaps_rollup` 对同用户采样器返回权限拒绝，基础内存分类已通过实机隔离验证。

## 系统盘与进程监控浮窗（2026-11-21）

- [x] 通过 `just system-monitor` 打开半透明 Niri 浮窗，首行显示系统盘吞吐、平均读写请求延迟和整机 I/O PSI，进程表支持按读写、CPU 和内存排序。
- [x] 验证伪终端渲染、排序切换和退出。实机确认浮窗启动成功，重复执行入口会聚焦原窗口，无需应用系统配置。
- [x] 增加 Fuzzel 的「系统监控」启动项。完整系统与 Home Manager 构建通过，核对 `HOME_MANAGER_BACKUP_EXT=hm-backup`。已登记构建产物并通过实机 Fuzzel 搜索打开浮窗。
- [x] 首行增加整机 CPU 与 RAM，进程 CPU 改按整机总算力计。核对归一化结果、磁盘延迟和 69 列显示。

## B-004 Cmd+D 启动器偶发卡顿

- [x] 确认 `Cmd+D` 直接启动 Fuzzel 1.14.1。12 月 10 日 09:31，scope 开始与图标渲染警告相隔 18.9 秒。两条日志仅给出时间线索，首帧可能早于图标警告。正常 Niri 会话首帧约 20 毫秒，关闭图标无可见提速，用户按键复测成功弹出。
- [x] 为 liu-bigpc 的 `Cmd+D` 增加本机启动日志。Nix 求值生成的配置通过 `niri validate`。真实 Niri 测试记录到应用扫描、Wayland、字体、图标阶段及首帧。模拟延迟 1.2 秒验证超时采样、首帧去重和日志字段。
- [ ] 用户手动应用配置，再按一次 `Cmd+D`，确认实际快捷键写入 `fuzzel-startup` 日志。
- [ ] 卡顿再现时，按实际时间对照启动阶段、Fuzzel/Niri 等待状态及 I/O 和内存压力，定位最长等待点。

使用 `journalctl --user -b -t fuzzel-startup -o short-precise` 读取。每次启动记录第一条阶段计时。首帧未报时在第 1、5、15、30、60 秒采样等待状态。日志中的首帧为 Fuzzel 的渲染计时，屏幕实际呈现需结合用户观察。

## Fuzzel 应用输出管道隔离

- [x] 用当前 liu-bigpc 的 `Mod+D` 入口在隔离 Niri 会话中复现。Fuzzel 退出后，派生程序继承的 stderr 返回 `EPIPE`。
- [x] 在 Fuzzel 执行应用前，让应用的 stderr 跟随桌面会话 stdout。Fuzzel 自身 stderr 继续供启动计时采集。新 Niri 配置通过求值和语法检查。
- [x] 用测试应用核对菜单关闭后的 stderr 可写，带空格和分号的参数原样到达，启动日志仍记录应用扫描和首帧计时。
- [ ] 与新版 Sketch 一起手动应用 PC 配置，按 `Mod+D` 打开 Sketch，核对窗口和启动计时。

## 本机磁盘空间告警（2026-11-24）

- [x] 在 `liu-bigpc` 接入 Monit，每分钟检查 `/nix` 所在系统盘与 `/data`，阈值分别为 50 GiB 和 35 GiB。空间不足时发出 Mako 桌面告警，持续不足时每小时提醒。
- [x] 持久启用用户服务并热重载 Mako 的常驻规则。实机核对 `/nix` 与 `/data` 均触发真实低空间通知，通知保留至手动关闭。
- [ ] 在系统盘空间稳定后完成 NixOS 和 Home Manager 构建，核对告警单元和 Mako 常驻规则。系统盘再次降至 0 GiB 时中止了本轮完整构建。告警单元与 Mako 配置已单独构建、启用并实机验证。

## Bootvine 安装（2026-11-29）

- [x] BV1 固定 Bootvine 官方 v0.1.5 模块，在 `liu-bigpc` 启用开关机进度。核对现用 systemd initrd、`/dev/tty12` 和运行时服务目标。
- [x] BV2 完成 NixOS 和 Home Manager 构建，核对新 initrd 和开关机单元，确认系统差异后设置下次启动项。
- [ ] BV3 下次正常重启时观察开机进度，并用 `sudo bootvine health` 核对运行情况。

第 326 代已设为 systemd-boot 默认项，第 325 代仍可选且当前仍在运行。新 initrd 已核对 Bootvine 可执行文件和 `sysinit.target` 启动链接，增加约 1.3 MiB。开机和关机单元都使用 `/dev/tty12` 及 systemd 的默认 root 身份。Home Manager 沿用当前 generation，备份设置经产物核对为 `hm-backup`。安装已完成，剩余 1 项实机启动验收（BV3）。

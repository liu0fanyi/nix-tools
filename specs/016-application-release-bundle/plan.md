# 计划

Constitution Check：只在PC实现/验收，nix-tools owns交付；读取产品proof与固定制品，不修改产品源码、Bevy/quick-note、认证或用户profile。外部参考无新增，锁定依赖不变；自产文档spec/contracts，工具scripts，合成数据仅临时目录。核对工作区AGENTS及本仓constitution。没有系统switch、服务发布或数据恢复。

模块：application_release_bundle.py负责清单/冻结/证明与prepare桥接；check_application_bundle.py只负责自有组合生命周期；application-bundle.browser.cjs只负责隔离浏览器场景。just提供create/check/prepare固定入口，沿用原Manager，不复制其事务。纯合同单元覆盖漂移、错误证明、版本不匹配/路径逃逸、伪造成功和prepare前拒绝；真实CLI/Basic/strict/API/WASM覆盖组合。

顺序按B1–B4。只使用合成namespace迁移fixture，不重跑生产迁移；若实际组合发现业务失败，报告具体失败并在所属产品另按规格修复，不降低断言。

本轮nix.124完整后端包装适配：组合工具原只登记037增量证明，而本轮PDF执行器正确进入full。加入显式full-matrix输入核验，保留原增量路径；不重编产品、不降低原39步矩阵/实际CLI/源码与隔离运行门槛，不改管理器。宪法核对：PC构建、冻结组件、独立应用/认证/数据保护和无系统switch保持；无外部参考新增。唯一交付计数仍归Tag Browser049本轮发行。

Tag All 040 T12 的 NUC 网关候选只改已知私有站点。原生设备改用 Iroh 后，移除旧节点转发和认证例外，节点专用 HTTP 路径返回 410，共用目录、搜索、正文和审批路径遵守原 Web 认证。独立 `/device-api` 继续转到受限 Unix socket，沿用产品鉴权。生成配置使用合成凭据做 Caddy 验证，旧渲染保持可用于回退。候选接入发布器前继续核对实际 Web／Authelia、外设入口、只读和旧客户端反馈。实施、计数及生产切换门禁归 Tag All 040。宪法核对沿用 PC 隔离、固定制品、既有认证和来源分层，无新增外部参考与依赖。

候选渲染通过 9 项配置回归，旧模式生成的 Caddyfile 和报告与旧版逐字节一致。Caddy 2.11.4、Authelia 4.39.20 和当前 Rust 开发程序同在隔离网络运行。旧同步和握手入口返回 410，目录与审批经实际两步登录后返回 200，独立外设令牌从原入口读取合成音乐清单。网关日志 SHA-256 `ca813f42ea930b2dc6c093a36835a39c3ac20fa6795046b7cfa244dc3c10d993`。本轮验证的是选用新渲染后的实际接线，PC 签名监听及发现服务的发布处理和 NUC 安装回退仍待正式候选。

T12 候选配置由同一 NUC 装配函数输出 Compose、Caddy 和只读传输。选用 Iroh 时核对节点启用 Iroh、外设 socket 仍在原固定位置，再生成三份配置。真实 Compose provider 核对旧发现服务已从组合移除，实启 Caddy 及 Authelia 验证退役和登录。PC 由原 Nix 候选显式选择 Iroh，编排中移除旧 TLS 服务及对旧 socket 的配置，启动检查拒绝仍在运行的旧发现容器，容器回退入口仍可求值。实际 PC 入口以独立网络、真实 DUFS 和合成文档验证文件读取与旧 TCP 5009、Unix socket 缺席。正式产物、配置备份和切换回退仍按产品 T12 门禁复核。

PC 的运行中 Home Manager 配置已包含上一代原生工作区单元。扩展候选时先在候选求值中排除旧单元注册，再导入候选单元，避免两个模块写入同一个 `xdg.configFile`。旧 generation 单独保留为回退输入。已用真实 `liu-bigpc` 基础配置核对两种模式的服务集合，Iroh 变体的 Home Manager derivation 求值成功。

T12 正式入口补充只读退役预演。沿用 native-bundle 的固定后端证明，核对两种 PC 服务代的核心、文件服务及旧网关依赖；用现有 NUC 渲染器核对已装网关及 Compose，输出参与切换与回退的摘要和精确差异。拒绝未识别的配置漂移。预演使用隔离输入，只返回评审结果，实际备份、激活和生产复验仍归 Tag All 040。已核对工作区和本仓规则，复用现有固定依赖及配置渲染器。

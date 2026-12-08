# 在 nix-tools 目录下执行
#
# 用法:
#   nu rerun.nu [用户名]                # 自动检测系统类型并执行对应部署
#   nu rerun.nu --home-target liou      # 非 NixOS 部署指定的 homeConfigurations
#   nu rerun.nu --nixos [用户名]        # 强制 NixOS 系统 switch（与系统类型不一致会报错）
#   nu rerun.nu --no-nixos [用户名]     # 强制 standalone home-manager switch（同上）
#   nu rerun.nu liou --host liu-bigpc --boot
#                                        # 仅设置下次启动，不热切换当前系统
#   nu rerun.nu liou --host liu-bigpc --install-bootloader
#                                        # 重装 bootloader 并切换系统
#
# 说明:
#   - 自动读取 /etc/os-release 判断系统：ID=nixos → NixOS 主机。
#   - NixOS 主机：走 `sudo nixos-rebuild switch --flake .#<host>`，
#     重建整个系统，包含 NixOS 集成的 home-manager（用户配置随系统一起更新），
#     因此不应再单独跑 standalone home-manager switch。
#   - 非 NixOS 主机（如 Ubuntu）：走 standalone home-manager：
#     `nix run .#home-manager -- switch --flake .#<home-target>`，
#     此时 nixos-rebuild / nixosConfigurations 不可用。
#   - --nixos / --no-nixos 可显式覆盖自动检测；若覆盖结果与本机系统类型矛盾，
#     脚本拒绝执行并提示（防止在 NixOS 上跑 standalone、或反之）。
#   - 目标默认 liou；NixOS 主机名默认取当前主机名（可用 --host 显式覆盖）。
#     不再固定默认 homebox：那会在非 homebox 机器上误切到别的系统配置。
#   - 非 NixOS 机器默认部署 homeConfigurations.liou-nuc；可用
#     --home-target 选择其他 standalone 配置。target 参数仅 NixOS 分支有效。
def main [
    target: string = "liou"
    --nixos # 强制 NixOS 系统 switch（覆盖自动检测）
    --no-nixos # 强制 standalone home-manager switch（覆盖自动检测）
    --host: string = "" # NixOS 配置名（flake 里的 nixosConfigurations.<host>）；留空则取当前主机名
    --home-target: string = "liou-nuc" # standalone 配置名
    --boot # NixOS only：构建并设置下次启动，不立即切换当前系统
    --install-bootloader # NixOS only：强制（重）安装 bootloader，绕过普通 update 路径
] {
    # 自动检测：/etc/os-release 中 ID=nixos 即为 NixOS 系统
    let os_id = (open /etc/os-release | lines | where ($it | str starts-with "ID=") | first | str replace "ID=" "" | str trim)
    let detected_is_nixos = ($os_id == "nixos")

    # --host 留空时按当前主机名推断，避免把「工作站」默认成别的机器。
    # 曾因固定默认 homebox 而在 liu-bigpc 上误切系统 profile，故不再保留固定默认值。
    let resolved_host = if ($host | str trim) == "" {
        (hostname | str trim)
    } else {
        $host
    }
    # 显式传入的主机名必须真实存在于 flake，避免拼写错误落到错误配置。
    let known_hosts = [
        "homebox"
        "homebox-install"
        "homebox-install-16g"
        "homebox-install-24g"
        "homebox-install-32g"
        "homebox-install-64g"
        "liu-bigpc"
        "nuc"
    ]
    if ($detected_is_nixos and (not ($known_hosts | any {|h| $h == $resolved_host }))) {
        error make { msg: $"flake 中不存在主机 ($resolved_host)；可用 --host 指定，候选：($known_hosts | str join ', ')" }
    }

    # 显式覆盖：--nixos 与 --no-nixos 互斥
    if ($nixos and $no_nixos) {
        error make { msg: "--nixos 与 --no-nixos 不能同时使用" }
    }

    let use_nixos = if $nixos {
        true
    } else if $no_nixos {
        false
    } else {
        $detected_is_nixos
    }

    # 防呆：覆盖结果与本机系统类型矛盾时拒绝执行
    if ($use_nixos != $detected_is_nixos) {
        let sys_label = if $detected_is_nixos { "NixOS" } else { "非 NixOS" }
        let mode_label = if $use_nixos { "NixOS system switch" } else { "standalone home-manager switch" }
        error make {
            msg: $"本机是 ($sys_label)，但你显式指定了 ($mode_label)。"
        }
    }

    if ($boot and (not $use_nixos)) {
        error make { msg: "--boot 仅适用于 NixOS system 部署" }
    }

    if ($install_bootloader and (not $use_nixos)) {
        error make { msg: "--install-bootloader 仅适用于 NixOS system 部署" }
    }

    # 动态软链接状态与 MIME 关联核对：
    # 检查外部应用是否修改了 ~/.config/mimeapps.list，拦截非法劫持并提示增量合法项反哺
    let sync_mime = ($env.PWD | path join "scripts" "sync-mimeapps.py")
    if ($sync_mime | path exists) {
        python3 $sync_mime
    }

    # Desktop binaries pinned in Cachix (including Screen Cut) use fetchClosure.
    $env.NIX_CONFIG = (($env.NIX_CONFIG? | default "") + "\nextra-experimental-features = fetch-closure\n")

    # clipboard-sync 是本仓库中由独立 CI 发布到 Cachix 的自有包。
    # 部署前直接查询并预取精确的 store path：如果 CI 尚未上传，立即终止，
    # 避免 nixos-rebuild / home-manager 静默回退到本机编译 Rust 项目。
    # 显式访问 Cachix（而不是普通 nix build）也能绕过 nix-daemon 中旧的
    # narinfo 404 负缓存。
    let clipboard_cache = "https://liu0fanyi-nix.cachix.org"
    let clipboard_attr = $"($env.PWD)#clipboard-sync.outPath"
    print $"(ansi cyan)Checking clipboard-sync binary cache...(ansi reset)"
    print "  [1/3] Resolving store path..."

    let clipboard_eval = (nix eval --raw $clipboard_attr | complete)
    if $clipboard_eval.exit_code != 0 {
        error make {
            msg: $"无法求值 clipboard-sync store path：\n($clipboard_eval.stderr | str trim)"
        }
    }
    let clipboard_path = ($clipboard_eval.stdout | str trim)
    if ($clipboard_path | is-empty) {
        error make { msg: "clipboard-sync store path 为空，停止部署" }
    }

    print $"  [2/3] Verifying Cachix artifact: ($clipboard_path)"
    let cache_check = (nix path-info --refresh --store $clipboard_cache $clipboard_path | complete)
    if $cache_check.exit_code != 0 {
        error make {
            msg: $"Cachix 尚未发布 clipboard-sync：($clipboard_path)\n请等待 clipboard-sync 的 GitHub Actions Linux 构建完成后重试。\n($cache_check.stderr | str trim)"
        }
    }

    print "  [3/3] Prefetching cached package..."
    let cache_copy = (nix copy --refresh --no-recursive --from $clipboard_cache $clipboard_path | complete)
    if $cache_copy.exit_code != 0 {
        error make {
            msg: $"从 Cachix 预取 clipboard-sync 失败，停止部署：\n($cache_copy.stderr | str trim)"
        }
    }
    print $"(ansi green)✓ clipboard-sync 已命中 Cachix: ($clipboard_path)(ansi reset)"

    if ($use_nixos and $resolved_host == "liu-bigpc") {
        # The private Tag Browser flake resolves its fixed Cachix output with
        # fetchClosure. Enable this for the first switch as well as later ones.
        $env.NIX_CONFIG = (($env.NIX_CONFIG? | default "") + "\nextra-experimental-features = fetch-closure\n")
        let browser_cache = "https://liu0fanyi-nix.cachix.org"
        let browser_attr = $"($env.PWD)#tag-browser-binary-path"
        print $"(ansi cyan)Checking Tag Browser binary cache...(ansi reset)"
        let browser_eval = (nix eval --raw $browser_attr | complete)
        if $browser_eval.exit_code != 0 {
            error make { msg: $"无法求值 Tag Browser store path：\n($browser_eval.stderr | str trim)" }
        }
        let browser_path = ($browser_eval.stdout | str trim)
        if ($browser_path | is-empty) {
            error make { msg: "Tag Browser store path 为空，停止部署" }
        }
        let browser_check = (nix path-info --refresh --store $browser_cache $browser_path | complete)
        if $browser_check.exit_code != 0 {
            error make { msg: $"Cachix 尚未发布 Tag Browser：($browser_path)\n($browser_check.stderr | str trim)" }
        }
        let browser_copy = (nix copy --refresh --no-recursive --from $browser_cache $browser_path | complete)
        if $browser_copy.exit_code != 0 {
            error make { msg: $"从 Cachix 预取 Tag Browser 失败：\n($browser_copy.stderr | str trim)" }
        }
        print $"(ansi green)✓ Tag Browser 已命中 Cachix: ($browser_path)(ansi reset)"

        let screen_cut_cache = "https://liu0fanyi-nix.cachix.org"
        let screen_cut_attr = $"($env.PWD)#screen-cut-binary-path"
        print $"(ansi cyan)Checking Screen Cut binary cache...(ansi reset)"
        let screen_cut_eval = (nix eval --raw $screen_cut_attr | complete)
        if $screen_cut_eval.exit_code != 0 {
            error make { msg: $"无法求值 Screen Cut store path：\n($screen_cut_eval.stderr | str trim)" }
        }
        let screen_cut_path = ($screen_cut_eval.stdout | str trim)
        if ($screen_cut_path | is-empty) {
            error make { msg: "Screen Cut store path 为空，停止部署" }
        }
        let screen_cut_check = (nix path-info --refresh --store $screen_cut_cache $screen_cut_path | complete)
        if $screen_cut_check.exit_code != 0 {
            error make { msg: $"Cachix 尚未发布 Screen Cut：($screen_cut_path)\n($screen_cut_check.stderr | str trim)" }
        }
        let screen_cut_copy = (nix copy --refresh --no-recursive --from $screen_cut_cache $screen_cut_path | complete)
        if $screen_cut_copy.exit_code != 0 {
            error make { msg: $"从 Cachix 预取 Screen Cut 失败：\n($screen_cut_copy.stderr | str trim)" }
        }
        print $"(ansi green)✓ Screen Cut 已命中 Cachix: ($screen_cut_path)(ansi reset)"

        let screen_mark_cache = "https://liu0fanyi-nix.cachix.org"
        let screen_mark_attr = $"($env.PWD)#screen-mark-binary-path"
        print $"(ansi cyan)Checking Screen Mark binary cache...(ansi reset)"
        let screen_mark_eval = (nix eval --raw $screen_mark_attr | complete)
        if $screen_mark_eval.exit_code != 0 {
            error make { msg: $"无法求值 Screen Mark store path：\n($screen_mark_eval.stderr | str trim)" }
        }
        let screen_mark_path = ($screen_mark_eval.stdout | str trim)
        if ($screen_mark_path | is-empty) {
            error make { msg: "Screen Mark store path 为空，停止部署" }
        }
        let screen_mark_check = (nix path-info --refresh --store $screen_mark_cache $screen_mark_path | complete)
        if $screen_mark_check.exit_code != 0 {
            error make { msg: $"Cachix 尚未发布 Screen Mark：($screen_mark_path)\n($screen_mark_check.stderr | str trim)" }
        }
        let screen_mark_copy = (nix copy --refresh --no-recursive --from $screen_mark_cache $screen_mark_path | complete)
        if $screen_mark_copy.exit_code != 0 {
            error make { msg: $"从 Cachix 预取 Screen Mark 失败：\n($screen_mark_copy.stderr | str trim)" }
        }
        print $"(ansi green)✓ Screen Mark 已命中 Cachix: ($screen_mark_path)(ansi reset)"

        print $"(ansi cyan)Checking Knowledge Cards binary cache...(ansi reset)"
        let cards_eval = (nix eval --raw $"($env.PWD)#knowledge-cards-binary-path" | complete)
        if $cards_eval.exit_code != 0 { error make { msg: $"无法求值 Knowledge Cards store path：\n($cards_eval.stderr | str trim)" } }
        let cards_path = ($cards_eval.stdout | str trim)
        if ($cards_path | is-empty) { error make { msg: "Knowledge Cards store path 为空，停止部署" } }
        let cards_cache = "https://liu0fanyi-nix.cachix.org"
        let cards_check = (nix path-info --refresh --store $cards_cache $cards_path | complete)
        if $cards_check.exit_code != 0 { error make { msg: $"Cachix 尚未发布 Knowledge Cards：($cards_path)\n($cards_check.stderr | str trim)" } }
        # The application is signed in Cachix. Its runtime can also reference paths
        # that are available only from the upstream NixOS cache.
        let cards_substituters = $"($cards_cache) https://cache.nixos.org"
        let cards_copy = (nix build --refresh --no-link --max-jobs 0 --option builders "" --option substituters $cards_substituters $cards_path | complete)
        if $cards_copy.exit_code != 0 { error make { msg: $"预取 Knowledge Cards 运行依赖失败：\n($cards_copy.stderr | str trim)" } }
        print $"(ansi green)✓ Knowledge Cards 已命中 Cachix: ($cards_path)(ansi reset)"

        print $"(ansi cyan)Checking Bevy Sketch binary cache...(ansi reset)"
        let sketch_eval = (nix eval --raw $"($env.PWD)#bevy-sketch-binary-path" | complete)
        if $sketch_eval.exit_code != 0 { error make { msg: $"无法求值 Bevy Sketch store path：
($sketch_eval.stderr | str trim)" } }
        let sketch_path = ($sketch_eval.stdout | str trim)
        if ($sketch_path | is-empty) { error make { msg: "Bevy Sketch store path 为空，停止部署" } }
        let sketch_check = (nix path-info --refresh --store $clipboard_cache $sketch_path | complete)
        if $sketch_check.exit_code != 0 { error make { msg: $"Cachix 尚未发布 Bevy Sketch：($sketch_path)
($sketch_check.stderr | str trim)" } }
        let sketch_substituters = $"($clipboard_cache) https://cache.nixos.org"
        let sketch_copy = (nix build --refresh --no-link --max-jobs 0 --option builders "" --option substituters $sketch_substituters $sketch_path | complete)
        if $sketch_copy.exit_code != 0 { error make { msg: $"预取 Bevy Sketch 运行依赖失败：
($sketch_copy.stderr | str trim)" } }
        print $"(ansi green)✓ Bevy Sketch 已命中 Cachix: ($sketch_path)(ansi reset)"

    }

    if $use_nixos {
        let action = if $boot { "boot" } else { "switch" }
        print $"(ansi green)NixOS system ($action): flake#($resolved_host)(ansi reset)"
        # 需要提权：nixos-rebuild 最后要把新系统链接到
        # /nix/var/nix/profiles/system。inputs 更新应单独执行
        # `nix flake update`，普通 switch 保持 flake.lock 的可复现性。
        # 以当前用户完成 flake 求值和构建（可使用 ~/.ssh 访问私有 inputs），
        # 只在写系统 profile 和激活配置时由 nixos-rebuild 提权。
        if $install_bootloader {
            nixos-rebuild $action --sudo --install-bootloader --flake $"($env.PWD)#($resolved_host)"
        } else {
            nixos-rebuild $action --sudo --flake $"($env.PWD)#($resolved_host)"
        }
    } else {
        # CLI 与模块都来自当前 flake.lock 中的同一个 Home Manager input。
        print $"(ansi green)Deploying Home Manager target: ($home_target) - standalone(ansi reset)"
        nix run .#home-manager -- switch --flake $".#($home_target)" -b backup
    }

    if ($use_nixos and $boot) {
        print $"(ansi yellow)✓ 已设置 flake#($resolved_host) 为下次启动配置；当前系统尚未热切换。(ansi reset)"
        print "  确认账户迁移等启动前步骤完成后再重启。"
        return
    }

    # ── 部署后自检：home-manager 是否真正更新到当前 git 状态 ──
    # NixOS 集成的 home-manager 有时不会被 switch 正确重新激活（历史上 activation
    # 被 exit 0 中断过）。这里对比生效指针与当前 git 构建结果即可：
    # generation 对齐 = 该 generation 下的所有文件（systemd units、ssh config、
    # wrapper 脚本等）必然都已部署，无需逐个检查。
    #
    # 生效指针说明：home-manager >= 24.11 用 $XDG_STATE_HOME/nix/profiles/home-manager
    # 作为真实生效 generation（switch 会更新它）。旧的
    # $XDG_STATE_HOME/home-manager/gcroots/current-home 已废弃不再维护（会停在旧值，
    # 导致误报“未对齐”），故这里读 profile 链接。
    print $"(ansi cyan)--- 部署后自检 ---(ansi reset)"
    # NixOS 集成的权威来源：home-manager-<user>.service 的 ExecStart 参数
    # 就是实际激活的 generation（由 nixos-rebuild 生成/更新）。
    # 读 ~/.local/state/nix/profiles/home-manager 指针在 NixOS 集成下不会被
    # nixos-rebuild 更新（那是 standalone 模式的路径），会永久误报"未对齐"。
    let current_gen = if $use_nixos {
        # systemctl cat 输出含 ExecStart=...hm-setup-env <gen>，取最后一个 store 路径
        let unit_name = $"home-manager-($target).service"
        let unit = (systemctl cat $unit_name | complete)
        if $unit.exit_code != 0 {
            error make { msg: $"无法读取 ($unit_name)：($unit.stderr | str trim)" }
        }
        let exec_lines = ($unit.stdout | lines | where { |l| ($l | str starts-with "ExecStart=") })
        if ($exec_lines | is-empty) {
            error make { msg: $"($unit_name) 中没有 ExecStart，无法确认 Home Manager generation" }
        }
        let svc = ($exec_lines | first | str replace "ExecStart=" "")
        ($svc | split row " " | last | str trim)
    } else if ($env.HOME | path join ".local/state/nix/profiles/home-manager" | path exists) {
        (readlink -f ($env.HOME | path join ".local/state/nix/profiles/home-manager") | str trim)
    } else {
        # 极老版本 fallback：读 legacy current-home
        let legacy = ($env.HOME | path join ".local/state/home-manager/gcroots/current-home" | path expand)
        if not ($legacy | path exists) {
            error make { msg: "找不到 standalone Home Manager profile；switch 可能没有成功创建 generation" }
        }
        (readlink -f $legacy | str trim)
    }
    # 按系统类型取构建路径；standalone 必须与上面实际 switch 的目标一致。
    let flake_attr = if $use_nixos {
        $".#nixosConfigurations.($resolved_host).config.home-manager.users.($target).home.activationPackage"
    } else {
        $".#homeConfigurations.($home_target).activationPackage"
    }
    # nix build 输出多行（构建日志 + 路径），取最后一行非空 = store 路径
    let expected_gen = (nix build --no-link --print-out-paths $flake_attr | lines | where { |l| ($l | str trim) != "" } | last | str trim)

    if ($current_gen == $expected_gen) {
        print $"(ansi green)✓ home-manager generation 已更新: ($current_gen)(ansi reset)"
    } else {
        print $"(ansi yellow)⚠ home-manager generation 未对齐:(ansi reset)"
        print $"  当前: ($current_gen)"
        print $"  期望: ($expected_gen)"
        print "  → switch 已构建但生效指针未指向新 generation（部署可能未激活）。"
        print "    先手动激活，再重跑确认："
        print $"      ($expected_gen)/activate"
        print "    若激活后仍不一致（nix profile 已指向新 gen 而显示旧值），"
        print "    说明是 home-manager 旧 current-home 指针残留，可忽略："
        print "    实际生效以 nix profile 链接 ~/.local/state/nix/profiles/home-manager 为准。"
    }
}

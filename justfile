set positional-arguments
set shell := ["bash", "-euo", "pipefail", "-c"]

# Owned loopback native core/file gateway only; no deployment or system activation.
check-native-workspace tag_all dufs_plus tag_browser:
    python3 scripts/check-native-workspace.py "$1" "$2" "$3"

# 组合安装产物与合成迁移；不激活用户配置或操作现网状态。
check-native-install tag_all dufs_plus:
    python3 scripts/check-native-install.py "$1" "$2"

check-native-migration tag_all:
    python3 scripts/check-native-migration.py "$1"

check-native-stack-runtime tag_all dufs_plus:
    python3 scripts/check-native-stack-runtime.py "$1" "$2"

# E3.b: full candidate + synthetic TLS/guards; no service or system activation.
check-application-pc tag_all dufs_plus:
    python3 scripts/check-application-pc.py "$1" "$2"

# E3.c: generated NUC dual entry and transport gates; no production activation.
check-application-nuc tag_all dufs_plus whisper:
    python3 scripts/check-application-nuc.py "$1" "$2" "$3"

# E3.d: immutable candidate/configuration and state-preserving rehearsal only.
check-application-update tag_all:
    python3 scripts/check-application-update.py "$1"

# E4.a: real TLS, two-factor sessions and fixed readonly gateway; owned transient unit only.
check-application-trust tag_all:
    python3 scripts/check-application-trust.py "$1"

# 固定 PC 节点只读预演，无 --apply。
plan-native-pc:
    python3 scripts/plan-native-pc.py

# 目标必须明确；infra 只更新基础设施，all 包括两个产品。
deploy target component="infra" *args:
    python3 deploy/scripts/release-apps.py --target "$1" "$2" "${@:3}"

# NUC 运维，所有操作在 NUC 执行。
manage +args:
    python3 -c 'import shlex, subprocess, sys; subprocess.run(["ssh", "liou@nuc.local", shlex.join(["python3", "/media/liou/project/me/nix-tools/deploy/scripts/manage.py", "--config", "/media/liou/project/me/nix-tools/deploy/instances/home.toml", "--output", "/home/liou/.local/share/dufs-plus/runtime/home", *sys.argv[1:]])], check=True)' "$@"

test:
    python3 -m unittest discover -s deploy/tests
    python3 -m unittest discover -s scripts/tests

# 在当前 Niri 会话打开系统盘和进程监控浮窗。
system-monitor:
    python3 scripts/system-monitor.py

# 按共享 work-progress 发布登记总纲与索引；先 --dry-run
sync-todos *args:
    python3 scripts/sync-todos.py {{args}}

# 只读设备预检；不接收 --yes/--flake，不执行安装。
install-check host *args:
    python3 scripts/host-install.py --host "$1" --check "${@:2}"

install-plan host *args:
    python3 scripts/host-install.py --host "$1" --plan "${@:2}"

# PC 上用独立虚拟盘验证 NUC 分区和 UEFI 引导，不连接真实磁盘。
install-test-nuc:
    nix build --impure --no-link --print-out-paths -L --file scripts/tests/nuc-install-vm.nix

# 本机规则安装：默认预演，--apply 安装，--check 核验。
agent-rules *args:
    python3 scripts/agent-rules.py "$@"

# Actual generated Caddy peer entries, synthetic identities only; no discovery broadcasts.
check-native-peer-gateway tag_all dufs_plus:
    python3 scripts/check-native-peer-gateway.py {{tag_all}} {{dufs_plus}}

# Synthetic Caddy CA storage takeover and live renewal, no production PKI.
check-native-peer-renewal tag_all dufs_plus:
    python3 scripts/check-native-peer-renewal.py {{tag_all}} {{dufs_plus}}

# Adapted synthetic TOML; malformed discovery rejected before any broadcast.
check-native-config-runtime tag_all:
    python3 scripts/check-native-config-runtime.py {{tag_all}}

# Hash-bound native application update; preview by default, explicit saved-editor apply.
native-release target *args:
    #!/usr/bin/env bash
    set -euo pipefail
    python3 scripts/native_application_release.py --scope "$1" "${@:2}"

# Fixed real-component combination gate; preparation only, no activation.
native-bundle-create config output:
    python3 scripts/application_release_bundle.py create {{quote(config)}} --output {{quote(output)}}

check-native-bundle bundle result:
    python3 scripts/application_release_bundle.py check {{quote(bundle)}} --result {{quote(result)}}

native-bundle scope bundle result *args:
    python3 scripts/application_release_bundle.py prepare {{quote(scope)}} {{quote(bundle)}} --result {{quote(result)}} {{args}}

# Read-only PC/NUC configuration retirement preview for a fixed Iroh backend.
native-bundle-retirement-preview inputs:
    python3 scripts/application_release_bundle.py retirement-preview {{quote(inputs)}}

# Scoped Iroh transport update, read-only unless explicitly prepared or applied.
native-iroh-retirement target *args:
    python3 scripts/native_iroh_retirement.py {{quote(target)}} {{args}}

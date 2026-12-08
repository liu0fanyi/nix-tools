{
  description = "Nix Config";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixpkgs-unstable";
    # 单独锁定工具包（gh、KiCad、KeePassXC、Syncthing），保留系统基线。
    tool-updates.url = "github:NixOS/nixpkgs/nixpkgs-unstable";
    # 百度网盘官方 Linux 客户端仍需 gtkmm2；当前 unstable 已移除该库。
    nixpkgs-gtkmm2.url = "github:NixOS/nixpkgs/nixos-26.05";
    home-manager = {
      url = "github:nix-community/home-manager";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    disko = {
      url = "github:nix-community/disko";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    nix-gl = {
      url = "github:nix-community/nixGL";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    niri = {
      url = "github:YaLTeR/niri";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    bootvine = {
      url = "git+https://codeberg.org/wvhulle/bootvine?ref=refs/tags/v0.1.5";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    # Zen Browser（自动跟随上游更新，GitHub Actions 每日检查）
    zen-browser = {
      url = "github:youwen5/zen-browser-flake";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    # OpenAI Codex CLI（sadjow/codex-cli-nix：社区维护、每小时自动更新、
    # 原生 Rust 二进制 + Cachix 缓存；比 nixpkgs unstable 滞后更少，
    # 见 https://github.com/sadjow/codex-cli-nix）
    codex-cli-nix = {
      url = "github:sadjow/codex-cli-nix";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    # OpenAI 官方 Linux 桌面包。上游只提供会滚动更新的 latest URL；把它作为
    # 非 flake 输入锁进 flake.lock，运行 `nix flake update chatgpt-deb` 即可升级。
    chatgpt-deb = {
      url = "file+https://persistent.oaistatic.com/codex-app-prod/linux/deb/latest/chatgpt_amd64.deb";
      flake = false;
    };
    # Google Antigravity 2.0（agentic IDE）。nixpkgs 里目前只有上一代
    # antigravity-ide / antigravity-cli，没有 2.0 拆出的 Base App
    # （antigravity-hub；NixOS/nixpkgs#524225 至今未合并），所以走这个社区
    # flake：164 stars，GitHub Actions 每日跟进上游版本并校验哈希与构建。
    # follows 本仓库 nixpkgs，避免引入第二份 nixpkgs，也让 google-chrome
    # 等依赖与系统同源。
    antigravity-nix = {
      url = "github:jacopone/antigravity-nix";
      inputs.nixpkgs.follows = "nixpkgs";
    };
    # 独立应用 flake：其 CI 与本仓库消费完全相同的 package derivation，便于命中 Cachix。
    clipboard-sync-src = {
      # refs/ 只保存上游源码参考 submodules，不参与构建。显式启用
      # export-ignore，避免不同 Git fetch 状态是否保留空 submodule 目录而
      # 产生不同 NAR hash。
      url = "git+ssh://git@github.com/liu0fanyi/clipboard-sync.git?ref=master&exportIgnore=1";
    };
    # Tag Browser releases are built by its own CI and stored in Cachix.
    # Pin the private product flake; only liu-bigpc installs its desktop app.
    tag-browser-src = {
      url = "git+ssh://git@github.com/liu0fanyi/tag-browser.git?ref=product-stable&exportIgnore=1";
    };
  };

  outputs =
    { nixpkgs, home-manager, disko, ... }@inputs:
    let
      system = "x86_64-linux"; # 如果是 ARM 架构则改为 "aarch64-linux"
      pkgs = nixpkgs.legacyPackages.${system};
      username = "liou";
      # 原始 Rust 包（未包装）。保持它作为 `.#clipboard-sync` 与 Cachix 校验目标，
      # 使 rerun.nu 仍然校验真正的编译产物，而不是被本地包装层掩盖。
      clipboardSyncPackage = inputs.clipboard-sync-src.packages.${system}.default;

      # 源码 revision 不在编译期烘焙（否则每个提交都会改变 store path），
      # 改由运行期注入。这里取子模块 input 的 rev；本地脏树等无 rev 情形回退
      # "unknown"，不影响功能，只影响 `--version` 显示。
      clipboardSyncRevision =
        if inputs.clipboard-sync-src ? rev then
          builtins.substring 0 12 inputs.clipboard-sync-src.rev
        else
          "unknown";

      homeManagerNixosModule = {
        home-manager = {
          useGlobalPkgs = true;
          useUserPackages = true;
          # 遇到非 Home Manager 管理的同名文件（手写遗留文件、旧 activation
          # 产物）时，改名为 <file>.hm-backup 而不是直接失败。默认 null 会让
          # 整个 home-manager 激活以 "Existing file ... would be clobbered"
          # 中止，一次冲突就会连带阻断所有其它声明（如用户 systemd 服务）。
          backupFileExtension = "hm-backup";
          extraSpecialArgs = {
            inherit username inputs clipboardSyncPackage clipboardSyncRevision;
            # 标记 NixOS 集成，home.nix/niri.nix 据此分流。
            isNixOS = true;
          };
          users.liou = import ./home-manager/home.nix;
        };
      };

      mkNixosConfiguration =
        {
          hostModule,
          installSwapSizeGiB ? null,
        }:
        nixpkgs.lib.nixosSystem {
          inherit system;
          specialArgs =
            {
              inherit username inputs;
            }
            // nixpkgs.lib.optionalAttrs (installSwapSizeGiB != null) {
              inherit installSwapSizeGiB;
            };
          modules =
            [
              inputs.disko.nixosModules.disko
              ./nixos/configuration.nix
              hostModule
              home-manager.nixosModules.home-manager
              homeManagerNixosModule
            ]
            ++ nixpkgs.lib.optional (installSwapSizeGiB != null) ./nixos/install-swap-lv.nix;
        };

      # 动态生成 home-manager 配置的函数
      mkHomeConfig =
        username: extraModules:
        home-manager.lib.homeManagerConfiguration {
          inherit pkgs;
          extraSpecialArgs = {
            inherit username inputs clipboardSyncPackage clipboardSyncRevision;
            # standalone（非 NixOS）：显式提供 isNixOS = false
            isNixOS = false;
          };
          modules = [
            ./home-manager/home.nix
          ]
          ++ extraModules;
        };
    in
    {
      # Expose the Home Manager CLI from the same locked input as the modules.
      # `nix run .#home-manager` therefore cannot drift to a registry nixpkgs.
      packages.${system} = {
        clashtui = import ./packages/clashtui.nix { inherit pkgs; };
        home-manager = home-manager.packages.${system}.home-manager;
        zlib-cli = pkgs.callPackage ./home-manager/packages/zlib-cli.nix { };
        clipboard-sync = clipboardSyncPackage;
        tag-browser = inputs.tag-browser-src.packages.${system}.default;
        bevy-sketch = import ./packages/bevy-sketch.nix { inherit pkgs; };
        default = clipboardSyncPackage;
      };

      # Cache preflight reads the immutable published browser output, not the
      # small symlinkJoin package that installs it into the system profile.
      tag-browser-binary-path = inputs.tag-browser-src.lib.${system}.binaryPath;
      screen-cut-binary-path = (import ./packages/screen-cut.nix { inherit pkgs; }).binaryPath;
      screen-mark-binary-path = (import ./packages/screen-mark.nix { inherit pkgs; }).binaryPath;
      knowledge-cards-binary-path = (import ./packages/knowledge-cards.nix { inherit pkgs; }).binaryPath;
      bevy-sketch-binary-path = (import ./packages/bevy-sketch.nix { inherit pkgs; }).binaryPath;

      homeConfigurations = {
        "liou" = mkHomeConfig "liou" [ ];

        # nuc（家庭 NAT，无公网 IPv4）：额外加载 autossh 反向隧道模块，
        # 让外网能 SSH 进来（经 aliyun VPS 跳板）。
        # nuc 上直接跑 `nu rerun.nu`（rerun.nu 的非 NixOS 分支固定用此配置）。
        "liou-nuc" = mkHomeConfig "liou" [ ./home-manager/nix_modules/nuc-tunnel.nix ];

        # 添加环境时只需一行：
        # "otheruser" = mkHomeConfig "otheruser" [ ];
      };

      # 192.168.1.6 的 NixOS 配置（nixos-anywhere 远程安装用）。
      # hardware-configuration.nix 只保留通用占位；nixos-anywhere 安装时临时生成
      # 目标机版本，脚本退出后恢复占位文件。
      nixosConfigurations.homebox = mkNixosConfiguration {
        hostModule = ./nixos/hosts/homebox.nix;
      };

      # Existing Windows/NixOS dual-boot desktop. Its shared ESP and additional
      # disks are intentionally kept out of the destructive homebox disko plan.
      nixosConfigurations.liu-bigpc = mkNixosConfiguration {
        hostModule = ./nixos/hosts/liu-bigpc;
      };

      # NUC desktop + container host; plain NVMe system disk, existing media preserved.
      nixosConfigurations.nuc = mkNixosConfiguration {
        hostModule = ./nixos/hosts/nuc;
      };

      # Fresh nixos-anywhere installs. The script chooses a tier from target RAM.
      nixosConfigurations.homebox-install = mkNixosConfiguration {
        hostModule = ./nixos/hosts/homebox.nix;
        installSwapSizeGiB = 16;
      };
      nixosConfigurations.homebox-install-16g = mkNixosConfiguration {
        hostModule = ./nixos/hosts/homebox.nix;
        installSwapSizeGiB = 16;
      };
      nixosConfigurations.homebox-install-32g = mkNixosConfiguration {
        hostModule = ./nixos/hosts/homebox.nix;
        installSwapSizeGiB = 32;
      };
      nixosConfigurations.homebox-install-24g = mkNixosConfiguration {
        hostModule = ./nixos/hosts/homebox.nix;
        installSwapSizeGiB = 24;
      };
      nixosConfigurations.homebox-install-64g = mkNixosConfiguration {
        hostModule = ./nixos/hosts/homebox.nix;
        installSwapSizeGiB = 64;
      };
    };
}

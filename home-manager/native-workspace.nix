# Optional companion to tag-all's independently packaged core service.
{ config, lib, pkgs, ... }:
let
  cfg = config.services.tag-native-workspace;
  gateway = import ../packages/native-workspace.nix {
    inherit pkgs;
    inherit (cfg) frontendRoot authFile fileSocket gatewayPort corePort localAuthentication applicationEntry;
    peerSocket = if cfg.applicationEntry then cfg.peerSocket else null;
    peer = if cfg.peer.enable then cfg.peer else null;
    peerAdministration = cfg.administratorEnvironmentFile != null;
  };
  unitArg = value: lib.replaceStrings [ "%" "$" ] [ "%%" "$$" ] (toString value);
  command = args: lib.escapeShellArgs (map unitArg args);
in {
  options.services.tag-native-workspace = {
    enable = lib.mkEnableOption "isolated authenticated native workspace gateway";
    applicationEntry = lib.mkEnableOption "application-owned HTTP with Caddy private TLS only";
    irohOnly = lib.mkEnableOption "application-owned HTTP without a legacy peer gateway";
    peerSocket = lib.mkOption { type = lib.types.nullOr lib.types.str; default = null; };
    frontendRoot = lib.mkOption { type = lib.types.path; description = "Previously built dufs-plus dist, immutable in production."; };
    workspace = lib.mkOption { type = lib.types.str; description = "Explicit existing workspace, matching native core."; };
    authFile = lib.mkOption { type = lib.types.str; description = "Runtime private Caddy basic_auth entries; never copied to the Nix store."; };
    localAuthentication = lib.mkOption { type = lib.types.enum [ "basic" "loopback" ]; default = "basic";
      description = "Loopback explicitly preserves an existing local anonymous PC entry; the gateway remains bound only to 127.0.0.1."; };
    gatewayPort = lib.mkOption { type = lib.types.port; default = 18006; };
    corePort = lib.mkOption { type = lib.types.port; default = 18081; };
    fileSocket = lib.mkOption { type = lib.types.str; default = "${config.xdg.dataHome}/tag-all/native-workspace/files.sock"; };
    administratorEnvironmentFile = lib.mkOption { type = lib.types.nullOr lib.types.str; default = null;
      description = "Private runtime administrator environment shared with core; never imported into the store."; };
    workspaceBindPaths = lib.mkOption { type = lib.types.listOf lib.types.str; default = [];
      description = "Validated mappings from the authoritative native stack module."; };
    workspaceMountDirectories = lib.mkOption { type = lib.types.listOf lib.types.str; default = []; };
  };
  options.services.tag-native-workspace.peer = {
    enable = lib.mkEnableOption "explicit private HTTPS peer entry";
    listenAddress = lib.mkOption { type = lib.types.str; default = "127.0.0.1"; };
    serverName = lib.mkOption { type = lib.types.str; default = "localhost"; };
    port = lib.mkOption { type = lib.types.port; default = 18009; };
    allowedNetworks = lib.mkOption { type = lib.types.listOf lib.types.str; default = [ "127.0.0.1/32" ]; };
    tlsMode = lib.mkOption { type = lib.types.enum [ "files" "internal" ]; default = "files";
      description = "Internal reuses an offline-copied Caddy storage with the existing CA and automated renewal."; };
    storageDirectory = lib.mkOption { type = lib.types.str; default = "";
      description = "Private existing Caddy storage root (including pki/), outside the served workspace; never live-shared with the old gateway."; };
    certificateFile = lib.mkOption { type = lib.types.str; default = ""; };
    privateKeyFile = lib.mkOption { type = lib.types.str; default = ""; };
  };
  config = lib.mkIf cfg.enable {
    assertions = lib.optionals (cfg.applicationEntry && !cfg.irohOnly) [
      { assertion = cfg.peer.enable && cfg.peerSocket != null;
        message = "TLS-only gateway requires an explicit private peer socket."; }
      { assertion = cfg.peerSocket != null && lib.hasPrefix "/" cfg.peerSocket
          && builtins.stringLength cfg.peerSocket < 108
          && cfg.peerSocket != cfg.fileSocket
          && !(lib.hasPrefix "/nix/store/" cfg.peerSocket)
          && cfg.peerSocket != cfg.workspace
          && !(lib.hasPrefix (cfg.workspace + "/") cfg.peerSocket)
          && !(lib.any (c: lib.hasInfix c cfg.peerSocket) [ "\n" "\r" "\"" "\\" "{" "}" " " ]);
        message = "Application peer socket must be a distinct safe private runtime path."; }
    ] ++ lib.optionals cfg.irohOnly [
      { assertion = cfg.applicationEntry && !cfg.peer.enable && cfg.peerSocket == null;
        message = "Iroh-only requires application-owned HTTP and disables legacy TLS and its socket."; }
    ] ++ lib.optionals cfg.peer.enable [
      { assertion = lib.all (port: cfg.peer.port != port) [ cfg.corePort cfg.gatewayPort ];
        message = "Native peer entry requires a separate TLS port."; }
      { assertion = lib.match "[a-zA-Z0-9][a-zA-Z0-9.-]*" cfg.peer.serverName != null
          && lib.match "[0-9.]+" cfg.peer.listenAddress != null
          && cfg.peer.allowedNetworks != []
          && lib.all (network: lib.match "[0-9.]+(/[0-9]+)?" network != null) cfg.peer.allowedNetworks;
        message = "Native peer entry requires an explicit safe DNS name, IPv4 bind and allowed networks."; }
      { assertion = cfg.peer.tlsMode != "files" || lib.all (path: lib.hasPrefix "/" path
          && !(lib.any (c: lib.hasInfix c path) [ "\n" "\r" "\"" "\\" "{" "}" ])
          && !(lib.hasPrefix (cfg.workspace + "/") path)) [ cfg.peer.certificateFile cfg.peer.privateKeyFile ];
        message = "Native peer TLS files must be explicit safe runtime paths outside the workspace."; }
      { assertion = cfg.peer.tlsMode != "internal" || (lib.hasPrefix "/" cfg.peer.storageDirectory
          && !(lib.any (c: lib.hasInfix c cfg.peer.storageDirectory) [ "\n" "\r" "\"" "\\" "{" "}" ])
          && cfg.peer.storageDirectory != cfg.workspace
          && !(lib.hasPrefix (cfg.workspace + "/") cfg.peer.storageDirectory)
          && cfg.peer.certificateFile == "" && cfg.peer.privateKeyFile == "");
        message = "Internal native peer TLS requires a safe private storage path and no static TLS files."; }
    ] ++ lib.optionals (cfg.administratorEnvironmentFile != null) [
      { assertion = lib.hasPrefix "/" cfg.administratorEnvironmentFile && !lib.hasPrefix (cfg.workspace + "/") cfg.administratorEnvironmentFile;
        message = "Native gateway administrator environment must be a runtime path outside the workspace."; }
    ] ++ [
      { assertion = builtins.stringLength cfg.fileSocket < 108;
        message = "Native DUFS Unix socket path must fit the Linux 107-byte limit."; }
      { assertion = cfg.applicationEntry || cfg.gatewayPort != cfg.corePort;
        message = "Native gateway and core require distinct loopback ports."; }
      { assertion = lib.hasPrefix "/" cfg.workspace && lib.hasPrefix "/" cfg.authFile;
        message = "Native workspace/auth file must be explicit absolute paths."; }
      { assertion = !lib.hasPrefix (cfg.workspace + "/") cfg.authFile;
        message = "Native gateway credentials must remain outside the served workspace."; }
      { assertion = lib.hasPrefix "/" cfg.fileSocket && !lib.hasPrefix (cfg.workspace + "/") cfg.fileSocket;
        message = "Native DUFS socket must be absolute and outside the served workspace."; }
    ];
    systemd.user.services.tag-native-files = {
      Unit = {
        Description = "Native workspace file service (private Unix socket)";
        ConditionPathIsDirectory = map (path: lib.replaceStrings [ "%" ] [ "%%" ] path) cfg.workspaceMountDirectories;
      };
      Service = {
        ExecStartPre = command [ (pkgs.writeShellScript "native-file-socket-dir" ''
          set -eu
          umask 077
          directory=${lib.escapeShellArg (builtins.dirOf cfg.fileSocket)}
          test ! -L "$directory"
          ${pkgs.coreutils}/bin/mkdir -p -- "$directory"
          test "$(${pkgs.coreutils}/bin/stat -c %u -- "$directory")" = "$(${pkgs.coreutils}/bin/id -u)"
          test "$(${pkgs.coreutils}/bin/stat -c %a -- "$directory")" = 700
          socket=${lib.escapeShellArg cfg.fileSocket}
          test ! -L "$socket"
          if test -e "$socket"; then test -S "$socket"; fi
          workspace=$(${pkgs.coreutils}/bin/realpath -e -- ${lib.escapeShellArg cfg.workspace})
          actual=$(${pkgs.coreutils}/bin/realpath -m -- "$socket")
          case "$actual" in "$workspace"|"$workspace"/*) exit 2 ;; esac
        '') ];
        ExecStart = command [ "${gateway.dufs}/bin/dufs" cfg.workspace "--bind" cfg.fileSocket
          "--allow-upload" "--allow-delete" "--allow-search" "--allow-archive" ];
        Restart = "on-failure";
        UMask = "0077";
        NoNewPrivileges = true;
        PrivateTmp = true;
        PrivateUsers = lib.mkIf (cfg.workspaceBindPaths != []) true;
        BindPaths = cfg.workspaceBindPaths;
      };
    };
    systemd.user.services.tag-native-workspace = lib.mkIf (!cfg.irohOnly) {
      Unit = {
        Description = if cfg.applicationEntry then "Private peer TLS transport" else "Native workspace authenticated gateway";
        Requires = [ "tag-all-core.service" "tag-native-files.service" ];
        After = [ "tag-all-core.service" "tag-native-files.service" ];
      };
      Service = {
        EnvironmentFile = lib.mkIf (!cfg.applicationEntry && cfg.administratorEnvironmentFile != null)
          (lib.escapeShellArg (lib.replaceStrings [ "%" ] [ "%%" ] cfg.administratorEnvironmentFile));
        ExecStartPre = lib.optionals (!cfg.applicationEntry) [ (command [ (pkgs.writeShellScript "native-workspace-auth-check" ''
          set -eu
          file=${lib.escapeShellArg cfg.authFile}
          test -f "$file" && test ! -L "$file"
          test "$(${pkgs.coreutils}/bin/stat -c %u -- "$file")" = "$(${pkgs.coreutils}/bin/id -u)"
          test "$(${pkgs.coreutils}/bin/stat -c %a -- "$file")" = 600
          workspace=$(${pkgs.coreutils}/bin/realpath -e -- ${lib.escapeShellArg cfg.workspace})
          actual=$(${pkgs.coreutils}/bin/realpath -e -- "$file")
          case "$actual" in "$workspace"|"$workspace"/*) exit 2 ;; esac
          ${lib.optionalString (cfg.administratorEnvironmentFile != null) ''
            environment=${lib.escapeShellArg cfg.administratorEnvironmentFile}
            test -f "$environment" && test ! -L "$environment"
            test "$(${pkgs.coreutils}/bin/stat -c %u -- "$environment")" = "$(${pkgs.coreutils}/bin/id -u)"
            test "$(${pkgs.coreutils}/bin/stat -c %a -- "$environment")" = 600
            environment=$(${pkgs.coreutils}/bin/realpath -e -- "$environment")
            case "$environment" in "$workspace"|"$workspace"/*) exit 2 ;; esac
            test -n "''${TAG_PEER_ADMIN_TOKEN:-}"
          ''}
        '') ]) ] ++ lib.optionals cfg.peer.enable [ (command [ (pkgs.writeShellScript "native-peer-tls-check" ''
          set -eu
          ${lib.optionalString (cfg.peer.tlsMode == "internal") ''
            storage=${lib.escapeShellArg cfg.peer.storageDirectory}
            test -d "$storage" && test ! -L "$storage"
            test "$(${pkgs.coreutils}/bin/stat -c %u -- "$storage")" = "$(${pkgs.coreutils}/bin/id -u)"
            test "$(${pkgs.coreutils}/bin/stat -c %a -- "$storage")" = 700
            # Reject symlinked parents inside private storage, not just the leaf key.
            for directory in "$storage/pki" "$storage/pki/authorities" "$storage/pki/authorities/local"; do
              test -d "$directory" && test ! -L "$directory"
              test "$(${pkgs.coreutils}/bin/stat -c %u -- "$directory")" = "$(${pkgs.coreutils}/bin/id -u)"
              test "$(${pkgs.coreutils}/bin/stat -c %a -- "$directory")" = 700
            done
          ''}
          for file in ${lib.escapeShellArgs (if cfg.peer.tlsMode == "internal" then
            map (name: cfg.peer.storageDirectory + "/pki/authorities/local/" + name)
              [ "root.crt" "root.key" "intermediate.crt" "intermediate.key" ]
            else [ cfg.peer.certificateFile cfg.peer.privateKeyFile ])}; do
            test -f "$file" && test ! -L "$file"
            test "$(${pkgs.coreutils}/bin/stat -c %u -- "$file")" = "$(${pkgs.coreutils}/bin/id -u)"
            test "$(${pkgs.coreutils}/bin/stat -c %a -- "$file")" = 600
            workspace=$(${pkgs.coreutils}/bin/realpath -e -- ${lib.escapeShellArg cfg.workspace})
            actual=$(${pkgs.coreutils}/bin/realpath -e -- "$file")
            case "$actual" in "$workspace"|"$workspace"/*) exit 2 ;; esac
          done
        '') ]) ];
        ExecStart = command [ "${gateway.caddy}/bin/caddy" "run" "--config" gateway.config "--adapter" "caddyfile" ];
        Restart = "on-failure";
        UMask = "0077";
        NoNewPrivileges = true;
        PrivateTmp = true;
        Environment = map (value: lib.escapeShellArg (lib.replaceStrings [ "%" ] [ "%%" ] value)) [
          "XDG_CONFIG_HOME=${config.xdg.dataHome}/tag-all/native-workspace/config"
          "XDG_DATA_HOME=${config.xdg.dataHome}/tag-all/native-workspace/data"
        ];
      };
      Install.WantedBy = [ "default.target" ];
    };
  };
}

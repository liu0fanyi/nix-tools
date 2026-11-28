# Read-only candidate factory. Imported only by the preflight build, never automatically.
{ tagAllSource, corePackage, frontendRoot, pdfContainer ? null, processingContainers ? null, toolRuntime ? null, applicationEntry ? false, canonicalNamespace ? applicationEntry, irohOnly ? false }:
{ config, lib, pkgs, ... }:
let
  guard = mode: "${pkgs.python3}/bin/python3 ${../../scripts/native_pc_mode_guard.py} --mode ${mode} --podman ${pkgs.podman}/bin/podman --systemctl ${pkgs.systemd}/bin/systemctl${lib.optionalString irohOnly " --iroh-only"}";
  root = "/home/liou/.local/share/tag-all/pc-native";
in {
  # Cold rootless API startup requires the NixOS setuid UID/GID wrappers.
  systemd.user.services.podman.path = [ "/run/wrappers" ];
  assertions = [
    { assertion = config.networking.hostName == "liu-bigpc" && config.users.users.liou.uid == 1000; message = "Native PC candidate is limited to liu-bigpc user liou uid 1000."; }
    { assertion = !irohOnly || applicationEntry; message = "Iroh-only PC requires the application-owned web listener."; }
  ];
  home-manager.users.liou = {
    imports = [ (import ../../home-manager/native-stack.nix { inherit tagAllSource; }) ];
    services.tag-native-stack = {
      enable = true;
      package = corePackage;
      inherit applicationEntry irohOnly;
      entryConfigurationFile = if applicationEntry then root + "/config/application-entry.toml" else null;
      peerSocket = if applicationEntry && !irohOnly then root + "/sockets/peer.sock" else null;
      inherit frontendRoot pdfContainer processingContainers toolRuntime;
      nodeId = "pc";
      workspace = if canonicalNamespace then "/home/liou/tag-workspaces/pc" else "/home/liou/dufs-lan";
      workspaceMountsRecursive = !canonicalNamespace;
      workspaceMounts = if canonicalNamespace then {
        dufs = "/home/liou/dufs-lan";
        project = "/data/project";
        home = "/home/liou";
      } else { project = "/data/project"; };
      # Preserve the existing anonymous PC entry, strictly on loopback.
      localAuthentication = "loopback";
      gatewayPort = 5006;
      corePort = 18081;
      configurationFile = root + "/config/node.toml";
      environmentFile = root + "/config/peer-admin.env";
      authFile = root + "/config/basic.entries";
      syncMode = "configured";
      peer = {
        enable = !irohOnly;
        tlsMode = "internal";
        storageDirectory = root + "/peer-caddy/caddy";
        serverName = "liu-bigpc.local";
        listenAddress = "192.168.1.100";
        port = 5009;
        allowedNetworks = [ "192.168.1.0/24" ];
      };
    };
    services.tag-native-workspace.fileSocket = lib.mkIf applicationEntry (root + "/sockets/files.sock");
    services.tag-all-core.stateDirectory = root + "/data";
    # Candidate activation alone cannot create an empty replacement database.
    systemd.user.targets.tag-native-stack.Unit.ConditionPathExists = [ (root + "/ready") ("!" + root + "/container-mode") ];
    systemd.user.services = {
      tag-all-core.Unit.After = [ "podman.socket" ];
      tag-all-core.Unit.Wants = [ "podman.socket" ];
      tag-native-files.Unit.After = [ "podman.socket" ];
      tag-native-files.Unit.Wants = [ "podman.socket" ];
      tag-native-workspace = lib.mkIf (!irohOnly) {
        Unit.After = [ "podman.socket" ];
        Unit.Wants = [ "podman.socket" ];
        Unit.ConditionPathExists = [ (root + "/ready") ("!" + root + "/container-mode") ];
        Service.ExecCondition = guard "native";
      };
      tag-all-core.Service.ExecCondition = guard "native";
      tag-all-tools = lib.mkIf (toolRuntime != null) {
        Service.ExecCondition = guard "native";
        Service.ExecStartPre = "${pkgs.python3}/bin/python3 ${../../scripts/native_tool_boot_guard.py} --state ${toolRuntime.stateDirectory}";
        Unit.ConditionPathExists = [ (root + "/ready") ("!" + root + "/container-mode") ];
      };
      tag-native-files.Service.ExecCondition = guard "native";
      tag-all-core.Unit.ConditionPathExists = [ (root + "/ready") ("!" + root + "/container-mode") ];
      tag-native-files.Unit.ConditionPathExists = [ (root + "/ready") ("!" + root + "/container-mode") ];
      pc-private-node-restore = {
        Install.WantedBy = lib.mkForce [ "default.target" ];
        # This oneshot starts containers; stopping it must not kill their conmon.
        Service.KillMode = "process";
        Service.ExecCondition = guard "container";
        Service.ExecStart = lib.mkForce "${pkgs.writeShellScript "restore-native-pc-fallback" ''
          set -eu
          ${pkgs.podman}/bin/podman --remote --url unix:///run/user/1000/podman/podman.sock start \
            dufs-plus-pc_tag-server_1 dufs-plus-pc_peer-discovery_1 \
            dufs-plus-pc_peer-gateway_1 dufs-plus-pc_dufs_1 dufs-plus-pc_caddy_1
        ''}";
        Unit.ConditionPathExists = lib.mkForce [ (root + "/ready") (root + "/container-mode") ];
      };
    };
  };
}

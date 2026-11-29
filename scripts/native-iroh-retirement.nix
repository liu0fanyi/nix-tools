{ pkgs }:
let
  modules = [
    ./native_iroh_retirement.py
    ./iroh_cutover_transaction.py
    ./iroh_transport_config.py
    ./application_entry_transaction.py
    ./application_entry_retirement.py
    ./application_entry_release.py
    ./application_entry_startup.py
    ./application_nuc_ingress.py
    ./native_application_release.py
    ./native_nuc_startup.py
    ./native_nuc_bundle.py
    ./native_nuc_plan.py
    ./native_nuc_guard.py
    ./native_pc_snapshot.py
    ./native_pc_config.py
  ];
in pkgs.runCommand "tag-native-iroh-retirement" {
  nativeBuildInputs = [ pkgs.makeWrapper ];
} ''
  mkdir -p "$out/bin" "$out/libexec/scripts" "$out/libexec/deploy/scripts" "$out/libexec/deploy/instances"
  ${pkgs.lib.concatMapStringsSep "\n" (module: ''
    install -m 644 ${module} "$out/libexec/scripts/${baseNameOf (toString module)}"
  '') modules}
  install -m 644 ${../deploy/scripts/render.py} "$out/libexec/deploy/scripts/render.py"
  install -m 644 ${../deploy/instances/home.toml} "$out/libexec/deploy/instances/home.toml"
  install -m 644 ${../deploy/haproxy.readonly.cfg} "$out/libexec/deploy/haproxy.readonly.cfg"
  makeWrapper ${pkgs.python3}/bin/python3 "$out/bin/tag-native-iroh-retirement" \
    --add-flags "-B $out/libexec/scripts/native_iroh_retirement.py"
  "$out/bin/tag-native-iroh-retirement" --help > /dev/null
''

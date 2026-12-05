{ pkgs }:
let
  packagePath = "/nix/store/99071jrp8hql8i2xqj42cw0wncyy2ijx-knowledge-cards-0.1.39";
  cached = builtins.fetchClosure {
    fromStore = "https://liu0fanyi-nix.cachix.org";
    fromPath = packagePath;
    inputAddressed = true;
  };
in pkgs.symlinkJoin {
  name = "knowledge-cards-0.1.39";
  paths = [ cached ];
  passthru.binaryPath = packagePath;
  meta = { description = "Local-first knowledge cards"; mainProgram = "knowledge-cards"; platforms = [ "x86_64-linux" ]; };
}

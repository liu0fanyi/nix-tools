{ pkgs }:
let
  packagePath = "/nix/store/zkd70c0di7llr58ldkrfn9817rah16xw-knowledge-cards-0.1.28";
  cached = builtins.fetchClosure {
    fromStore = "https://liu0fanyi-nix.cachix.org";
    fromPath = packagePath;
    inputAddressed = true;
  };
in pkgs.symlinkJoin {
  name = "knowledge-cards-0.1.28";
  paths = [ cached ];
  passthru.binaryPath = packagePath;
  meta = { description = "Local-first knowledge cards"; mainProgram = "knowledge-cards"; platforms = [ "x86_64-linux" ]; };
}

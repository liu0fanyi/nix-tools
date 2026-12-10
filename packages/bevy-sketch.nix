{ pkgs }:
let
  packagePath = "/nix/store/7sn7qm76d9i76snmfmyk8gxzgzgp3m8l-bevy-sketch-0.2.6";
  cached = builtins.fetchClosure {
    fromStore = "https://liu0fanyi-nix.cachix.org";
    fromPath = packagePath;
    inputAddressed = true;
  };
in pkgs.symlinkJoin {
  name = "bevy-sketch-0.2.6";
  paths = [ cached ];
  passthru.binaryPath = packagePath;
  meta = {
    description = "Infinite drawing board and comic editor";
    mainProgram = "bevy-sketch";
    platforms = [ "x86_64-linux" ];
  };
}

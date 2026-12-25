{ pkgs }:
let
  packagePath = "/nix/store/mf83j7cmrlgr0bnbb9zszr9vmfikza83-bevy-sketch-0.2.20";
  cached = builtins.fetchClosure {
    fromStore = "https://liu0fanyi-nix.cachix.org";
    fromPath = packagePath;
    inputAddressed = true;
  };
in pkgs.symlinkJoin {
  name = "bevy-sketch-0.2.20";
  paths = [ cached ];
  passthru.binaryPath = packagePath;
  meta = {
    description = "Infinite drawing board and comic editor";
    mainProgram = "bevy-sketch";
    platforms = [ "x86_64-linux" ];
  };
}

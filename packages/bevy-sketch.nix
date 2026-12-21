{ pkgs }:
let
  packagePath = "/nix/store/7b1g73a1xvdmj5qhhwjs35gwpiqmqqi4-bevy-sketch-0.2.14";
  cached = builtins.fetchClosure {
    fromStore = "https://liu0fanyi-nix.cachix.org";
    fromPath = packagePath;
    inputAddressed = true;
  };
in pkgs.symlinkJoin {
  name = "bevy-sketch-0.2.14";
  paths = [ cached ];
  passthru.binaryPath = packagePath;
  meta = {
    description = "Infinite drawing board and comic editor";
    mainProgram = "bevy-sketch";
    platforms = [ "x86_64-linux" ];
  };
}

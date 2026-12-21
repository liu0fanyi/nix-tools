{ pkgs }:
let
  packagePath = "/nix/store/sg7jydrz1i3sgga3n0b6irlgdq7wp050-bevy-sketch-0.2.15";
  cached = builtins.fetchClosure {
    fromStore = "https://liu0fanyi-nix.cachix.org";
    fromPath = packagePath;
    inputAddressed = true;
  };
in pkgs.symlinkJoin {
  name = "bevy-sketch-0.2.15";
  paths = [ cached ];
  passthru.binaryPath = packagePath;
  meta = {
    description = "Infinite drawing board and comic editor";
    mainProgram = "bevy-sketch";
    platforms = [ "x86_64-linux" ];
  };
}

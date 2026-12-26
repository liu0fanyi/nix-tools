{ pkgs }:
let
  packagePath = "/nix/store/xccaajqkzbi5y67nsl2jwgzynr3zqa19-bevy-sketch-0.2.22";
  cached = builtins.fetchClosure {
    fromStore = "https://liu0fanyi-nix.cachix.org";
    fromPath = packagePath;
    inputAddressed = true;
  };
in pkgs.symlinkJoin {
  name = "bevy-sketch-0.2.22";
  paths = [ cached ];
  passthru.binaryPath = packagePath;
  meta = {
    description = "Infinite drawing board and comic editor";
    mainProgram = "bevy-sketch";
    platforms = [ "x86_64-linux" ];
  };
}

{
  lib,
  stdenvNoCC,
  fetchurl,
  libarchive,
  buildFHSEnv,
  makeDesktopItem,
  symlinkJoin,
  writeShellScript,
  scaleFactor ? null,
}:
let
  version = "4.1.126";
  files = stdenvNoCC.mkDerivation {
    pname = "lceda-pro-files";
    inherit version;
    src = fetchurl {
      url = "https://image.lceda.cn/files/lceda-pro-linux-x64-${version}.zip";
      sha256 = "sha256-DM/huk8jtN2DWatRUGyxtRlTZgB1zbXsjV8uv1gkErU=";
    };
    nativeBuildInputs = [ libarchive ];
    env.LC_ALL = "C.UTF-8";
    # Upstream ZIP has inconsistent local/central Unicode filenames for its
    # Chinese EULA. libarchive handles this without suppressing extraction errors.
    unpackPhase = ''
      runHook preUnpack
      bsdtar -xf "$src"
      runHook postUnpack
    '';
    postPatch = ''
      # This release disables Chromium's sandbox in desktop startup even
      # though its renderer uses a sandboxed zygote. Keep normal brokering.
      substituteInPlace lceda-pro/resources/app/app.js \
        --replace-fail ',Te.app.commandLine.appendSwitch("no-sandbox");function u5e' ';function u5e'
    '';
    dontConfigure = true;
    dontBuild = true;
    # Preserve upstream Electron/native modules; run them in an FHS environment.
    dontFixup = true;
    installPhase = ''
      runHook preInstall
      mkdir -p "$out/opt"
      cp -r lceda-pro "$out/opt/lceda-pro"
      # Upstream now ships Chromium's locale packs at the ZIP root.
      cp -r locales "$out/opt/lceda-pro/"
      chmod +x "$out/opt/lceda-pro/lceda-pro"
      for size in 16 24 32 48 64 96 128 256 512; do
        install -Dm644 "lceda-pro/icon/icon_''${size}x''${size}.png" \
          "$out/share/icons/hicolor/''${size}x''${size}/apps/lceda-pro.png"
      done
      runHook postInstall
    '';
  };
  launcher = writeShellScript "lceda-pro-launcher" ''
    # Inherited by Electron and its children. Hard zero prevents the app from
    # raising the soft limit again; systemd-coredump skips the memory image.
    ulimit -S -H -c 0 || exit 1
    exec "${files}/opt/lceda-pro/lceda-pro" \
      ${lib.optionalString (scaleFactor != null) "--force-device-scale-factor=${toString scaleFactor}"} \
      "$@"
  '';
  runtime = buildFHSEnv {
    pname = "lceda-pro";
    inherit version;
    targetPkgs =
      p: with p; [
        alsa-lib
        at-spi2-atk
        at-spi2-core
        atk
        cairo
        cups
        dbus
        expat
        fontconfig
        freetype
        gdk-pixbuf
        glib
        gsettings-desktop-schemas
        gtk3
        libdrm
        libgbm
        libglvnd
        libnotify
        libpulseaudio
        libsecret
        libX11
        libXScrnSaver
        libXcomposite
        libXcursor
        libXdamage
        libXext
        libXfixes
        libXi
        libXrandr
        libXrender
        libXtst
        libxcb
        libxkbcommon
        mesa
        nspr
        nss
        nssmdns
        pango
        stdenv.cc.cc.lib
        systemd
        wayland
        xdg-utils
        zlib
      ];
    # Do not run the upstream root installer or disable Electron's sandbox.
    runScript = "${launcher}";
  };
  desktop = makeDesktopItem {
    name = "lceda-pro";
    desktopName = "LCEDA Pro";
    genericName = "PCB Design";
    comment = "嘉立创 EDA 专业版";
    exec = "lceda-pro %U";
    icon = "lceda-pro";
    categories = [
      "Development"
      "Electronics"
    ];
    keywords = [
      "PCB"
      "EDA"
      "嘉立创"
      "立创"
    ];
    startupWMClass = "JLCEDA Pro";
    startupNotify = true;
  };
in
symlinkJoin {
  name = "lceda-pro-${version}";
  paths = [
    runtime
    desktop
    files
  ];
  passthru = { inherit files; };
  meta = {
    description = "嘉立创 EDA 专业版 (official Linux desktop client)";
    homepage = "https://lceda.cn/page/download";
    license = lib.licenses.unfree;
    platforms = [ "x86_64-linux" ];
    mainProgram = "lceda-pro";
  };
}

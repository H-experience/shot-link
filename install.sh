#!/bin/sh
# Installs shot-link for your user only. Run it again to update. "./install.sh --remove" takes it out again.
set -e
cd "$(dirname "$0")"
bin="$HOME/.local/bin"; data="${XDG_DATA_HOME:-$HOME/.local/share}"; app="$data/applications/shot-link.desktop"
if [ "$1" = --remove ]; then
    rm -f "$bin/shot-link" "$app" "$data/icons/hicolor/scalable/apps/shot-link.svg"
    for s in 16 32 48 256; do rm -f "$data/icons/hicolor/${s}x$s/apps/shot-link.png"; done
    echo "Removed. Your pictures in ~/Pictures/Screenshots were not touched."; exit
fi
install -Dm755 shot-link "$bin/shot-link"
for s in 16 32 48 256; do install -Dm644 "icons/icon-$s.png" "$data/icons/hicolor/${s}x$s/apps/shot-link.png"; done
install -Dm644 icons/shot-link.svg "$data/icons/hicolor/scalable/apps/shot-link.svg"
mkdir -p "$data/applications"
cat > "$app" <<D
[Desktop Entry]
Type=Application
Name=Screenshots
Comment=Look at, copy and upload your screenshots
Exec="$bin/shot-link" --app
Icon=shot-link
Terminal=false
Categories=Graphics;
StartupWMClass=shot-link
Actions=new;

[Desktop Action new]
Name=New screenshot
Exec="$bin/shot-link"
D
touch "$data/icons/hicolor"; gtk-update-icon-cache -q -t "$data/icons/hicolor" 2>/dev/null || true
for p in xfce4-screenshooter curl notify-send; do command -v $p >/dev/null || echo "Still missing: $p"; done
echo "Installed. For the key, set this command in Settings > Keyboard > Application Shortcuts:"
echo "  $bin/shot-link"

#!/usr/bin/env bash
set -euo pipefail

DEST="${HOME}/.local/share/animated-wallpapers"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Installing Ubuntu Animated Wallpapers to ${DEST}..."
mkdir -p "${DEST}"
cp "${SCRIPT_DIR}/wallpaper.html" "${DEST}/wallpaper.html"
cp "${SCRIPT_DIR}/shuffle-wallpapers.py" "${DEST}/shuffle-wallpapers.py"
chmod +x "${DEST}/shuffle-wallpapers.py"

WALLPAPER_URL="file://${DEST}/wallpaper.html?interval=60&hud=0&shuffle=1"

# Create a handy desktop launcher entry
APP_DIR="${HOME}/.local/share/applications"
mkdir -p "${APP_DIR}"
cat > "${APP_DIR}/animated-wallpapers.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Animated Wallpapers (Random Shuffle)
Comment=Random-ordered procedural animated wallpapers (snow, fire, aurora, geometric designs)
Exec=python3 "${DEST}/shuffle-wallpapers.py" --interval 60 --hud
Icon=preferences-desktop-wallpaper
Terminal=false
Categories=Utility;DesktopSettings;
EOF

echo ""
echo "Installed!"
echo ""
echo "Option A — Best for Ubuntu GNOME / Wayland (true live desktop wallpaper):"
echo "  1. Install Hidamari (once):"
echo "       flatpak install -y flathub io.github.jeffshee.Hidamari"
echo "  2. Open Hidamari -> select 'Web Page' -> paste this URL:"
echo "       ${WALLPAPER_URL}"
echo "  3. It will auto-shuffle randomly every 60s with smooth crossfades."
echo ""
echo "Option B — Instant preview / fullscreen window (no extra apps):"
echo "       python3 \"${DEST}/shuffle-wallpapers.py\" --interval 30 --hud"
echo ""
echo "Option C — Shuffle a folder of .mp4/.webm videos with mpv / mpvpaper:"
echo "       python3 \"${DEST}/shuffle-wallpapers.py\" --videos ~/Videos/Wallpapers --interval 120"

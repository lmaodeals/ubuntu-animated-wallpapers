# Ubuntu Random-Ordered Animated Wallpapers

A zero-dependency procedural animated wallpaper pack for Ubuntu featuring **8 live scenes** that cycle in **random (no-repeat) order** with smooth dual-layer crossfades:

1. **Snowfall Night** — Layered drifting snow, moon glow, twinkling stars, mountain silhouettes
2. **Fire & Embers** — Rising organic flame plumes, glowing heat bed, floating sparks
3. **Aurora Light** — Flowing emerald, cyan, and violet aurora curtains over a starfield
4. **Geometric Mandala** — Rotating concentric neon polygons, lattice spokes, harmonic petals
5. **Neon Bokeh** — Soft glowing out-of-focus drifting light orbs
6. **Silk Plasma Waves** — Undulating iridescent ribbon waves
7. **Digital Light Rain** — Cascading cyan/emerald luminous trails
8. **Hyperspace Starfield** — 3D warp star streaks rushing toward you

## Quick Setup on Ubuntu

```bash
chmod +x install-ubuntu.sh
./install-ubuntu.sh
```

### Set as a real live desktop wallpaper (GNOME / Wayland / X11)
Using **Hidamari** (recommended on Ubuntu):
```bash
flatpak install -y flathub io.github.jeffshee.Hidamari
```
Open Hidamari, pick **Web Page**, and paste:
```
file:///home/YOUR_USER/.local/share/animated-wallpapers/wallpaper.html?interval=60&hud=0&shuffle=1
```

### URL Options
| Parameter | Default | Description |
|-----------|---------|-------------|
| `interval` | `30` | Seconds before auto-shuffling to the next random wallpaper (`0` = manual) |
| `hud` | `1` | Set `hud=0` to hide on-screen controls for pure desktop mode |
| `speed` | `1` | Animation speed multiplier (e.g. `0.7` calm, `1.5` energetic) |
| `scene` | random | Optional starting scene (`snow`, `fire`, `aurora`, `mandala`, `bokeh`, `plasma`, `rain`, `starfield`) |

### Keyboard Shortcuts
- `Space` / `→` — Shuffle to next random wallpaper
- `←` — Previous wallpaper
- `P` — Pause / Resume
- `H` — Toggle HUD controls
- `F` — Toggle Fullscreen
- `1`–`8` — Jump straight to a specific scene

### Using your own video folder (`.mp4` / `.webm` / `.gif`)
```bash
python3 shuffle-wallpapers.py --videos ~/Videos/Wallpapers --interval 120
```
Automatically uses `mpvpaper` if installed (wlroots/Sway/Hyprland) or falls back to `mpv`.

#!/usr/bin/env python3
"""
Random-ordered animated wallpaper launcher for Ubuntu.

Supports:
  1. Web mode (default): Opens wallpaper.html in a clean fullscreen/kiosk window
     or prints the exact file:// URL for Hidamari (recommended on Ubuntu GNOME/Wayland).
  2. Video shuffle mode (--videos DIR): Randomly shuffles .mp4/.webm/.gif files in a
     directory with no immediate repeats and plays them via mpv / mpvpaper.
"""

import argparse
import os
import random
import shutil
import subprocess
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
WALLPAPER_HTML = HERE / "wallpaper.html"
SCENES = ["snow", "fire", "aurora", "mandala", "bokeh", "plasma", "rain", "starfield"]


def build_url(interval: int, hud: bool, speed: float, scene: str | None) -> str:
    params = {
        "interval": str(interval),
        "hud": "1" if hud else "0",
        "speed": str(speed),
        "shuffle": "1",
    }
    if scene:
        params["scene"] = scene
    return f"{WALLPAPER_HTML.as_uri()}?{urllib.parse.urlencode(params)}"


def run_web_mode(args: argparse.Namespace) -> None:
    if not WALLPAPER_HTML.exists():
        sys.exit(f"Error: {WALLPAPER_HTML} not found.")

    start_scene = args.scene or random.choice(SCENES)
    url = build_url(args.interval, args.hud, args.speed, start_scene)
    print(f"Wallpaper URL (use in Hidamari -> Web Page):\n  {url}\n")

    if args.print_url:
        return

    # Try common Chromium-based browsers in kiosk/app mode, then Firefox, then xdg-open
    candidates = [
        ("google-chrome", ["--app=" + url, "--kiosk", "--no-first-run"]),
        ("chromium", ["--app=" + url, "--kiosk", "--no-first-run"]),
        ("chromium-browser", ["--app=" + url, "--kiosk", "--no-first-run"]),
        ("firefox", ["--kiosk", url]),
        ("xdg-open", [url]),
    ]
    for bin_name, flags in candidates:
        exe = shutil.which(bin_name)
        if exe:
            print(f"Launching with {bin_name}...")
            subprocess.Popen([exe, *flags], start_new_session=True)
            return

    print("No browser found. Open the URL above in your browser or Hidamari.")


def run_video_shuffle(video_dir: Path, interval: int, output: str) -> None:
    exts = {".mp4", ".webm", ".mkv", ".mov", ".gif"}
    files = [p for p in video_dir.iterdir() if p.is_file() and p.suffix.lower() in exts]
    if not files:
        sys.exit(f"No video files found in {video_dir}")

    player = shutil.which("mpvpaper") or shutil.which("mpv")
    if not player:
        sys.exit("Neither mpvpaper nor mpv is installed. Install with: sudo apt install mpv")

    print(f"Shuffling {len(files)} videos every {interval}s via {Path(player).name}...")
    last_file = None
    bag: list[Path] = []

    try:
        while True:
            if not bag:
                bag = [f for f in files if f != last_file] or list(files)
                random.shuffle(bag)
            current = bag.pop()
            last_file = current
            print(f"Now playing: {current.name}")

            if Path(player).name == "mpvpaper":
                cmd = [player, "-o", "no-audio loop", output, str(current)]
            else:
                cmd = [player, "--no-audio", "--loop=inf", "--fullscreen", str(current)]

            proc = subprocess.Popen(cmd)
            try:
                proc.wait(timeout=interval)
            except subprocess.TimeoutExpired:
                proc.terminate()
                try:
                    proc.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    proc.kill()
    except KeyboardInterrupt:
        print("\nStopped.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Random-ordered animated wallpapers for Ubuntu")
    parser.add_argument("--interval", type=int, default=60, help="Seconds per wallpaper before random switch (default: 60)")
    parser.add_argument("--speed", type=float, default=1.0, help="Animation speed multiplier (default: 1.0)")
    parser.add_argument("--hud", action="store_true", help="Show on-screen controls HUD (default: hidden for desktop mode)")
    parser.add_argument("--scene", choices=SCENES, help="Optional starting scene")
    parser.add_argument("--print-url", action="store_true", help="Only print the Hidamari URL without launching a browser")
    parser.add_argument("--videos", type=Path, help="Optional folder of .mp4/.webm/.gif files to shuffle via mpv/mpvpaper")
    parser.add_argument("--output", default="*", help="Monitor output name for mpvpaper (default: *)")
    args = parser.parse_args()

    if args.videos:
        run_video_shuffle(args.videos, args.interval, args.output)
    else:
        run_web_mode(args)


if __name__ == "__main__":
    main()

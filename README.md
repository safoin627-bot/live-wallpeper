# LiveWallpaper EXE

Lightweight Windows live wallpaper built with Python (`tkinter` + `WorkerW`) and compiled into a standalone `.exe` via GitHub Actions.

## Build on GitHub

1. Push `live_wallpaper.py`, `README.md`, and `.github/workflows/build.yml` to `main`.
2. Open the **Actions** tab and run **Build LiveWallpaper EXE** (or wait for the push build).
3. Download the `LiveWallpaper-windows-x64` artifact, extract `LiveWallpaper.exe`, and run it.

## Stop the Wallpaper

Because it runs without a tray icon, end `LiveWallpaper.exe` from **Task Manager**.

import ctypes
import math
import random
import time
import tkinter as tk

user32 = ctypes.windll.user32


def attach_to_desktop(hwnd: int) -> None:
    progman = user32.FindWindowW("Progman", None)
    user32.SendMessageTimeoutW(
        progman, 0x052C, 0, 0, 0, 1000, ctypes.byref(ctypes.c_ulong())
    )

    workerw = 0

    def enum_cb(top_handle, _):
        nonlocal workerw
        shell_view = user32.FindWindowExW(top_handle, 0, "SHELLDLL_DefView", None)
        if shell_view:
            workerw = user32.FindWindowExW(0, top_handle, "WorkerW", None)
        return True

    enum_windows_proc = ctypes.WINFUNCTYPE(
        ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p
    )
    user32.EnumWindows(enum_windows_proc(enum_cb), 0)

    if workerw:
        user32.SetParent(hwnd, workerw)


def main() -> None:
    root = tk.Tk()
    root.overrideredirect(True)

    width = root.winfo_screenwidth()
    height = root.winfo_screenheight()
    root.geometry(f"{width}x{height}+0+0")

    canvas = tk.Canvas(
        root, width=width, height=height, bg="#0b1020", highlightthickness=0
    )
    canvas.pack(fill="both", expand=True)

    root.update_idletasks()
    hwnd = user32.GetParent(root.winfo_id()) or root.winfo_id()
    attach_to_desktop(hwnd)

    dots = [
        {
            "x": random.uniform(0, width),
            "y": random.uniform(0, height),
            "r": random.uniform(2, 6),
            "speed": random.uniform(0.3, 1.2),
            "phase": random.uniform(0, math.tau),
        }
        for _ in range(45)
    ]

    items = [
        canvas.create_oval(
            d["x"] - d["r"],
            d["y"] - d["r"],
            d["x"] + d["r"],
            d["y"] + d["r"],
            fill="#38bdf8",
            outline="",
        )
        for d in dots
    ]

    start_time = time.time()

    def animate() -> None:
        elapsed = time.time() - start_time
        for dot, item in zip(dots, items):
            dx = math.sin(elapsed * dot["speed"] + dot["phase"]) * 0.8
            dy = math.cos(elapsed * dot["speed"] * 0.7 + dot["phase"]) * 0.5
            dot["x"] = (dot["x"] + dx) % width
            dot["y"] = (dot["y"] + dy) % height
            canvas.coords(
                item,
                dot["x"] - dot["r"],
                dot["y"] - dot["r"],
                dot["x"] + dot["r"],
                dot["y"] + dot["r"],
            )
        root.after(33, animate)

    animate()
    root.mainloop()


if __name__ == "__main__":
    main()

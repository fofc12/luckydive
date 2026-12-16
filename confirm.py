"""LuckyDive: a quiet confirmation strip on the active monitor."""

import ctypes
import tkinter as tk
from tkinter import font

import win32api
import win32con
import win32gui


def confirm(title, detail):
    user = ctypes.windll.user32
    # This thread only displays buttons. Keep the Chinese IME in other apps untouched.
    ctypes.windll.imm32.ImmDisableIME(0)
    user.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
    active = win32gui.GetForegroundWindow()
    monitor = win32api.MonitorFromWindow(active, 2)
    left, top, right, bottom = win32api.GetMonitorInfo(monitor)["Work"]
    scale = (user.GetDpiForWindow(active) or 96) / 96

    def px(x):
        return round(x * scale)

    width = min(472, int((right - left) / scale) - 24)
    height = 66
    bg = "#202632"
    root = tk.Tk()
    root.withdraw()
    root.title("DSH · 操作确认")
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    root.configure(bg=bg)
    x = (left + right - px(width)) // 2
    y = bottom - px(height + 18)
    root.geometry(f"{px(width)}x{px(height)}+0+0")
    canvas = tk.Canvas(root, bg=bg, highlightthickness=0, bd=0)
    canvas.pack(fill="both", expand=True)

    def face(size, weight="normal"):
        return font.Font(
            root=root, family="Microsoft YaHei UI", size=-px(size), weight=weight
        )

    heading, small, label = face(14, "bold"), face(12), face(13)

    def box(a, b, c, d, r, color, tag):
        xy = [
            a + r,
            b,
            c - r,
            b,
            c,
            b,
            c,
            b + r,
            c,
            d - r,
            c,
            d,
            c - r,
            d,
            a + r,
            d,
            a,
            d,
            a,
            d - r,
            a,
            b + r,
            a,
            b,
        ]
        return canvas.create_polygon(
            *map(px, xy), smooth=True, splinesteps=16, fill=color, tags=tag
        )

    def text(x, y, s, f, color, anchor="center", tag="text"):
        return canvas.create_text(
            px(x), px(y), anchor=anchor, text=s, font=f, fill=color, tags=tag
        )

    box(14, 16, 48, 50, 12, "#303D54", "mark")
    for i, h in enumerate((5, 13, 20, 11, 6)):
        canvas.create_line(
            px(23 + i * 4),
            px(33 - h / 2),
            px(23 + i * 4),
            px(33 + h / 2),
            width=px(2),
            capstyle="round",
            fill="#A3C5FF",
        )
    text(60, 21, title, heading, "#F7F9FF", "w")
    preview = " ".join(detail.split())
    available = px(width - 244)
    if small.measure(preview) > available:
        preview = preview[: max(1, width // 4)]
        while preview and small.measure(preview + "…") > available:
            preview = preview[:-1]
        preview += "…"
    text(60, 44, preview, small, "#BBC5D5", "w")
    accepted = False

    def finish(allow):
        nonlocal accepted
        accepted = allow
        root.quit()

    def button(start, end, word, key, yes):
        tag = "accept" if yes else "cancel"
        base, hover, fg = (
            ("#BCD7FF", "#D8E8FF", "#142A4D")
            if yes
            else ("#303846", "#404B5D", "#E1E7F0")
        )
        rect = box(start, 16, end, 50, 10, base, tag)
        text(start + 10, 33, word, label, fg, "w", tag)
        text(end - 10, 33, key, small, fg if yes else "#A9B5C8", "e", tag)

        def highlight(over):
            canvas.itemconfigure(rect, fill=hover if over else base)
            canvas.config(cursor="hand2" if over else "")

        canvas.tag_bind(tag, "<Enter>", lambda _: highlight(True))
        canvas.tag_bind(tag, "<Leave>", lambda _: highlight(False))
        canvas.tag_bind(tag, "<ButtonRelease-1>", lambda _: finish(yes))

    button(width - 166, width - 89, "取消", "Esc", False)
    button(width - 80, width - 14, "确认", "Y", True)

    def key(e):
        if user.GetKeyState(17) & 0x8000 or user.GetKeyState(18) & 0x8000:
            return
        if e.keycode in (27, 78):
            finish(False)
        if e.keycode == 89:
            finish(True)

    root.bind_all("<KeyPress>", key)
    root.protocol("WM_DELETE_WINDOW", lambda: finish(False))
    root.after(75000, lambda: finish(False))
    root.attributes("-alpha", 0)
    root.deiconify()
    root.update_idletasks()
    hwnd = win32gui.GetParent(root.winfo_id()) or root.winfo_id()
    ctypes.windll.imm32.ImmAssociateContextEx(hwnd, None, 1)
    if __name__ == "__main__":
        flags = win32gui.GetWindowLong(hwnd, win32con.GWL_EXSTYLE)
        win32gui.SetWindowLong(
            hwnd,
            win32con.GWL_EXSTYLE,
            (flags & ~win32con.WS_EX_TOOLWINDOW) | win32con.WS_EX_APPWINDOW,
        )
    win32gui.SetWindowPos(
        hwnd,
        win32con.HWND_TOPMOST,
        x,
        y,
        px(width),
        px(height),
        win32con.SWP_SHOWWINDOW,
    )
    region = win32gui.CreateRoundRectRgn(
        0, 0, px(width) + 1, px(height) + 1, px(32), px(32)
    )
    win32gui.SetWindowRgn(hwnd, region, True)
    root.attributes("-alpha", 0.98)
    if __name__ == "__main__" or (
        active and "DeepSeek Harness" in win32gui.GetWindowText(active)
    ):
        canvas.focus_force()
    root.mainloop()
    root.destroy()
    return accepted


if __name__ == "__main__":
    print(confirm("新建便签并打开记事本", "明天下午三点，讨论项目计划。"))

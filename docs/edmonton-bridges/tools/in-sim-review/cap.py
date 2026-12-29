import ctypes as C
from ctypes import wintypes as W
import sys

from PIL import Image

u = C.windll.user32
g = C.windll.gdi32
u.SetProcessDPIAware()
for f in (
    u.GetWindowDC,
    g.CreateCompatibleDC,
    g.CreateCompatibleBitmap,
    g.SelectObject,
):
    f.restype = C.c_void_p


def hwnd():
    r = []

    @C.WINFUNCTYPE(C.c_bool, C.c_void_p, C.c_void_p)
    def cb(h, _):
        b = C.create_unicode_buffer(200)
        u.GetWindowTextW(C.c_void_p(h), b, 200)
        if b.value.startswith(
            "Microsoft Flight Simulator 2024 -"
        ) and u.IsWindowVisible(C.c_void_p(h)):
            r.append(h)
        return True

    u.EnumWindows(cb, 0)
    return r[0]


def grab():
    h = C.c_void_p(hwnd())
    R = W.RECT()
    u.GetWindowRect(h, C.byref(R))
    w, t = R.right - R.left, R.bottom - R.top
    d = C.c_void_p(u.GetWindowDC(h))
    m = C.c_void_p(g.CreateCompatibleDC(d))
    b = C.c_void_p(g.CreateCompatibleBitmap(d, w, t))
    g.SelectObject(m, b)
    ok = u.PrintWindow(h, m, 2)
    buf = C.create_string_buffer(w * t * 4)
    hd = (C.c_uint32 * 10)(40, w, (-t) & 0xFFFFFFFF, 1 | (32 << 16), 0, 0, 0, 0, 0, 0)
    g.GetDIBits(m, b, 0, t, buf, hd, 0)
    g.DeleteObject(b)
    g.DeleteDC(m)
    u.ReleaseDC(h, d)
    return Image.frombuffer("RGB", (w, t), buf, "raw", "BGRX", 0, 1)


if __name__ == "__main__":
    i = grab()
    print(i.size, i.convert("L").getextrema())
    i.resize((i.width // 4, i.height // 4)).save("cap.jpg")

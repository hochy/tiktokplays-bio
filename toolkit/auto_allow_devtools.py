import ctypes
import time
import os
import sys

os.environ["DISPLAY"] = ":0"
try:
    x11 = ctypes.CDLL("libX11.so.6")
    xtst = ctypes.CDLL("libXtst.so.6")
except Exception:
    sys.exit(0)

class XImage(ctypes.Structure):
    _fields_ = [
        ("width", ctypes.c_int),
        ("height", ctypes.c_int),
        ("xoffset", ctypes.c_int),
        ("format", ctypes.c_int),
        ("data", ctypes.c_char_p),
        ("byte_order", ctypes.c_int),
        ("bitmap_unit", ctypes.c_int),
        ("bitmap_bit_order", ctypes.c_int),
        ("bitmap_pad", ctypes.c_int),
        ("depth", ctypes.c_int),
        ("bytes_per_line", ctypes.c_int),
        ("bits_per_pixel", ctypes.c_int),
        ("red_mask", ctypes.c_ulong),
        ("green_mask", ctypes.c_ulong),
        ("blue_mask", ctypes.c_ulong),
    ]

x11.XOpenDisplay.restype = ctypes.c_void_p
x11.XDefaultRootWindow.restype = ctypes.c_ulong
x11.XGetImage.restype = ctypes.POINTER(XImage)
x11.XGetPixel.restype = ctypes.c_ulong

display = x11.XOpenDisplay(None)
if not display:
    sys.exit(1)

root = x11.XDefaultRootWindow(display)

def check_and_click():
    # Check pixel at Allow button center (1120, 305)
    btn_img = x11.XGetImage(display, root, 1120, 305, 1, 1, 0xFFFFFFFF, 2)
    if btn_img:
        px = x11.XGetPixel(btn_img, 0, 0)
        r = (px >> 16) & 0xFF
        g = (px >> 8) & 0xFF
        b = px & 0xFF
        x11.XDestroyImage(btn_img)
        # Pink Allow button on current Chrome theme (e.g. R=255, G=217, B=223)
        if r > 230 and 190 <= g <= 235 and 200 <= b <= 240:
            print(f"Detected Chrome Allow button (R={r}, G={g}, B={b})! Clicking at (1120, 305)...", flush=True)
            xtst.XTestFakeMotionEvent(display, -1, 1120, 305, 0)
            x11.XFlush(display)
            time.sleep(0.05)
            xtst.XTestFakeButtonEvent(display, 1, True, 0)
            x11.XFlush(display)
            time.sleep(0.05)
            xtst.XTestFakeButtonEvent(display, 1, False, 0)
            x11.XFlush(display)
            print("Clicked Allow successfully!", flush=True)
            time.sleep(0.5)
            return True
    return False

if __name__ == "__main__":
    print("DevTools Auto-Allow watcher running...", flush=True)
    try:
        while True:
            check_and_click()
            time.sleep(0.2)
    except KeyboardInterrupt:
        pass
    finally:
        x11.XCloseDisplay(display)

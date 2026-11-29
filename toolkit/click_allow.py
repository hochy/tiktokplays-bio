import ctypes
import time
import os
import sys

os.environ["DISPLAY"] = ":0"
try:
    x11 = ctypes.CDLL("libX11.so.6")
    xtst = ctypes.CDLL("libXtst.so.6")
except Exception as e:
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
    sys.exit(0)

root = x11.XDefaultRootWindow(display)

def check_and_click():
    # Prompt background check at (850, 150) -> Dark grey background of "Allow remote debugging?" modal
    # In Chrome dark theme, the modal header at (850, 150) is dark grey: R,G,B around 30..45
    bg_img = x11.XGetImage(display, root, 850, 150, 1, 1, 0xFFFFFFFF, 2)
    is_modal = False
    if bg_img:
        px = x11.XGetPixel(bg_img, 0, 0)
        r = (px >> 16) & 0xFF
        g = (px >> 8) & 0xFF
        b = px & 0xFF
        x11.XDestroyImage(bg_img)
        if 25 <= r <= 45 and 25 <= g <= 45 and 25 <= b <= 45:
            is_modal = True

    # Allow button check at (1115, 310) -> Blue button
    btn_img = x11.XGetImage(display, root, 1115, 310, 1, 1, 0xFFFFFFFF, 2)
    is_btn = False
    if btn_img:
        px = x11.XGetPixel(btn_img, 0, 0)
        r = (px >> 16) & 0xFF
        g = (px >> 8) & 0xFF
        b = px & 0xFF
        x11.XDestroyImage(btn_img)
        if r < 60 and g > 70 and b > 110:
            is_btn = True

    if is_modal or is_btn:
        print(f"Allow prompt confirmed (modal={is_modal}, btn={is_btn}). Clicking...")
        xtst.XTestFakeMotionEvent(display, -1, 1115, 310, 0)
        x11.XFlush(display)
        time.sleep(0.05)
        xtst.XTestFakeButtonEvent(display, 1, True, 0)
        x11.XFlush(display)
        time.sleep(0.05)
        xtst.XTestFakeButtonEvent(display, 1, False, 0)
        x11.XFlush(display)
        print("Clicked Allow successfully.")
        return True
    return False

if __name__ == "__main__":
    for _ in range(5):
        if check_and_click():
            break
        time.sleep(0.3)
    x11.XCloseDisplay(display)

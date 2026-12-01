"""Download buttons for the GitHub README (two large PNGs)."""

from __future__ import annotations

import os

from PIL import Image, ImageDraw, ImageFont

OUT = r"D:\AI\sandbox\protey-site\assets"
FONT_B = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_R = r"C:\Windows\Fonts\segoeui.ttf"
W, H, R = 900, 240, 46


def rgb(h: str):
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def button(c1: str, c2: str, title: str, sub: str, icon: str) -> Image.Image:
    img = Image.new("RGBA", (W + 24, H + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # soft shadow
    d.rounded_rectangle((14, 16, W + 10, H + 12), radius=R, fill=(0, 0, 0, 110))
    # gradient body
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(H):
        t = y / (H - 1)
        gd.line([(0, y), (W, y)], fill=lerp(rgb(c1), rgb(c2), t) + (255,))
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, W - 1, H - 1), radius=R, fill=255)
    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    body.paste(grad, (0, 0), mask)
    # top highlight
    hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(hl).rounded_rectangle((2, 2, W - 3, int(H * 0.55)), radius=R,
                                         fill=(255, 255, 255, 26))
    body.alpha_composite(hl)
    # icon circle
    cx, cy, r = 108, H // 2, 62
    gd2 = ImageDraw.Draw(body)
    gd2.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 34))
    draw_icon(gd2, icon, cx, cy)
    # texts
    tx = 196
    f_title = ImageFont.truetype(FONT_B, 52)
    f_sub = ImageFont.truetype(FONT_R, 28)
    gd2.text((tx, H // 2 - 56), title, font=f_title, fill=(255, 255, 255, 255))
    gd2.text((tx, H // 2 + 24), sub, font=f_sub, fill=(255, 255, 255, 205))
    # arrow on the right
    ax, ay = W - 86, H // 2
    gd2.line((ax, ay, ax + 46, ay), fill=(255, 255, 255, 235), width=7)
    gd2.line((ax + 20, ay - 20, ax + 46, ay), fill=(255, 255, 255, 235), width=7)
    gd2.line((ax + 20, ay + 20, ax + 46, ay), fill=(255, 255, 255, 235), width=7)
    img.alpha_composite(body, (10, 8))
    return img


def draw_icon(d: ImageDraw.ImageDraw, name: str, cx: int, cy: int) -> None:
    white = (255, 255, 255, 255)
    if name == "android":
        # head
        d.rounded_rectangle((cx - 26, cy - 14, cx + 26, cy + 22), radius=18, fill=white)
        # eyes
        d.ellipse((cx - 15, cy - 6, cx - 6, cy + 3), fill=(0, 0, 0, 0))
        d.ellipse((cx + 6, cy - 6, cx + 15, cy + 3), fill=(0, 0, 0, 0))
        # antennae
        d.line((cx - 18, cy - 22, cx - 26, cy - 32), fill=white, width=5)
        d.line((cx + 18, cy - 22, cx + 26, cy - 32), fill=white, width=5)
    elif name == "windows":
        s, g = 20, 5
        for ox, oy in ((-s - g // 2, -s - g // 2), (g // 2, -s - g // 2),
                       (-s - g // 2, g // 2), (g // 2, g // 2)):
            d.rectangle((cx + ox, cy + oy, cx + ox + s, cy + oy + s), fill=white)


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    a = button("#4f93ff", "#2563eb", "Скачать для Android", "APK · 5.0 МБ · Android 8+", "android")
    w = button("#3b82f6", "#1e3fa8", "Скачать для Windows", "Установщик · 20.3 МБ · Win 10/11", "windows")
    a.save(os.path.join(OUT, "button_android.png"), "PNG")
    w.save(os.path.join(OUT, "button_windows.png"), "PNG")
    print("saved", a.size, w.size)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

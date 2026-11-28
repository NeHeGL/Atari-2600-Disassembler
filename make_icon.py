#!/usr/bin/env python3
"""Generate icon.png and icon.ico for Atari 2600 Disassembler (cartridge with DIS label)."""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 1024


def base(fill):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    p = int(S * 0.06)
    d.rounded_rectangle([p, p, S - p, S - p], radius=int(S * 0.19), fill=fill)
    return img, d


def font(size):
    for f in ("arialbd.ttf", "segoeuib.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def cartridge(label, accent):
    img, d = base((34, 26, 22, 255))
    # cartridge body
    d.rounded_rectangle([200, 170, 824, 860], radius=40, fill=(30, 30, 34, 255))
    d.rectangle([200, 760, 824, 860], fill=(24, 24, 28, 255))
    for x in range(250, 790, 60):  # grip ridges
        d.rectangle([x, 790, x + 30, 840], fill=(50, 50, 56, 255))
    # label with wood-grain stripes
    d.rounded_rectangle([250, 220, 774, 700], radius=24, fill=(150, 96, 52, 255))
    for i, y in enumerate(range(236, 690, 34)):
        d.line([(262, y), (762, y + (8 if i % 2 else -6))], fill=(128, 80, 42, 255), width=10)
    d.rounded_rectangle([290, 330, 734, 600], radius=20, fill=(20, 20, 24, 255))
    f = font(190)
    w = d.textlength(label, font=f)
    d.text(((S - w) / 2, 355), label, font=f, fill=accent)
    # rainbow stripe
    for i, c in enumerate([(230, 70, 50), (240, 150, 40), (240, 210, 60)]):
        d.rectangle([290, 620 + i * 22, 734, 636 + i * 22], fill=c + (255,))
    return img


def mesh():
    img, d = base((14, 20, 36, 255))
    cx, cy, rx, ry = 512, 520, 300, 360
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    col = (80, 220, 255, 255)
    pts = {}
    rows, cols = 9, 10
    for i in range(rows + 1):
        v = -1 + 2 * i / rows
        for j in range(cols + 1):
            u = -1 + 2 * j / cols
            # face-ish ovoid, slightly narrower at the chin
            w = math.sqrt(max(0.0, 1 - v * v)) * (0.85 + 0.15 * (-v))
            pts[i, j] = (cx + u * rx * w, cy + v * ry)
    for i in range(rows + 1):
        g.line([pts[i, j] for j in range(cols + 1)], fill=col, width=8)
    for j in range(cols + 1):
        g.line([pts[i, j] for i in range(rows + 1)], fill=col, width=8)
    for (i, j), p in pts.items():
        if 0 < i < rows:
            g.ellipse([p[0] - 13, p[1] - 13, p[0] + 13, p[1] + 13], fill=(200, 250, 255, 255))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)))
    img.alpha_composite(glow)
    return img


def blocks():
    img, d = base((10, 11, 18, 255))
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    g = ImageDraw.Draw(layer)
    c = 150
    shapes = [  # (cells, colour)
        ([(0, 0), (1, 0), (2, 0), (1, 1)], (200, 80, 255)),    # T
        ([(3, 1), (3, 2), (3, 3), (2, 3)], (255, 170, 40)),    # J
        ([(0, 2), (1, 2), (0, 3), (1, 3)], (255, 240, 60)),    # O
        ([(2, 1), (2, 2)], (60, 230, 255)),                    # part of I
    ]
    ox, oy = 212, 212
    for cells, col in shapes:
        for x, y in cells:
            x0, y0 = ox + x * c, oy + y * c
            g.rounded_rectangle([x0 + 10, y0 + 10, x0 + c - 10, y0 + c - 10], radius=22, outline=col + (255,), width=16)
            g.rounded_rectangle([x0 + 40, y0 + 40, x0 + c - 40, y0 + c - 40], radius=10, fill=col + (110,))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(18)))
    img.alpha_composite(layer)
    return img


def save(img, png, ico):
    img.resize((256, 256), Image.LANCZOS).save(png)
    img.save(ico, sizes=[(s, s) for s in (16, 24, 32, 48, 64, 128, 256)])


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    save(cartridge("DIS", (120, 200, 255, 255)), here / "icon.png", here / "icon.ico")
    print("wrote icon.png, icon.ico")

import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 1024
NAVY = (10, 18, 48)
DEEP = (5, 8, 28)
CREAM = (245, 230, 200)
ORANGE = (244, 114, 32)
TEAL = (32, 196, 182)
GOLD = (250, 190, 60)
RED = (220, 60, 60)


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def star(d, cx, cy, r, fill):
    pts = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        rad = r if i % 2 == 0 else r * 0.32
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill)


def main():
    img = Image.new("RGB", (S, S), DEEP)
    d = ImageDraw.Draw(img)
    # Patch body: layered rings for a stitched emblem feel.
    d.ellipse([32, 32, 992, 992], fill=ORANGE)
    d.ellipse([58, 58, 966, 966], fill=CREAM)
    d.ellipse([82, 82, 942, 942], fill=NAVY)
    # Stitch dashes around the inner ring.
    for i in range(72):
        a = 2 * math.pi * i / 72
        r1, r2 = 408, 424
        d.line(
            [512 + r1 * math.cos(a), 512 + r1 * math.sin(a),
             512 + r2 * math.cos(a), 512 + r2 * math.sin(a)],
            fill=CREAM, width=5,
        )
    # Stars.
    for cx, cy, r in [(250, 300, 22), (790, 270, 26), (700, 180, 16),
                      (320, 190, 15), (830, 430, 16), (190, 470, 15)]:
        star(d, cx, cy, r, GOLD)
    for cx, cy in [(210, 380), (760, 360), (650, 140), (420, 150), (860, 560), (170, 590)]:
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=CREAM)
    # Crescent moon, upper left.
    d.ellipse([205, 205, 385, 385], fill=GOLD)
    d.ellipse([262, 180, 420, 360], fill=NAVY)
    # Retro orbit ring sweeping behind the operator.
    d.arc([150, 330, 880, 760], start=195, end=345, fill=TEAL, width=14)
    d.ellipse([842, 452, 878, 488], fill=ORANGE, outline=CREAM, width=4)
    # Operator: bold robot head silhouette.
    d.rounded_rectangle([342, 330, 682, 640], radius=90, fill=CREAM)
    d.rounded_rectangle([372, 360, 652, 610], radius=70, fill=NAVY)
    # Antenna with signal beacon.
    d.line([512, 330, 512, 252], fill=CREAM, width=16)
    d.ellipse([482, 196, 542, 256], fill=RED, outline=CREAM, width=6)
    for r in (58, 88):
        d.arc([512 - r, 226 - r, 512 + r, 226 + r], start=300, end=420, fill=TEAL, width=7)
    # Ear dials.
    for x in (300, 682):
        d.rounded_rectangle([x, 440, x + 42, 540], radius=18, fill=ORANGE)
    # Eyes: two calm glowing slits, awake while the city sleeps.
    for cx in (452, 572):
        d.rounded_rectangle([cx - 42, 452, cx + 42, 486], radius=17, fill=TEAL)
        d.ellipse([cx - 10, 459, cx + 10, 479], fill=DEEP)
    # Mouth: a small waveform of monitored signals.
    pts = []
    for i, x in enumerate(range(442, 583, 20)):
        pts.append((x, 552 + (18 if i % 2 else -18)))
    d.line(pts, fill=GOLD, width=9, joint="curve")
    # Chest console arc with status lights.
    d.pieslice([330, 560, 694, 860], start=20, end=160, fill=ORANGE)
    d.pieslice([356, 586, 668, 860], start=20, end=160, fill=NAVY)
    for cx, col in [(442, TEAL), (512, GOLD), (582, RED)]:
        d.ellipse([cx - 17, 668, cx + 17, 702], fill=col, outline=CREAM, width=4)
    # Tiny sleeping skyline silhouettes flanking the console.
    for base_x, heights in [(150, (70, 110, 55)), (760, (55, 105, 75))]:
        x = base_x
        for h in heights:
            d.rectangle([x, 742 - h, x + 34, 742], fill=DEEP, outline=TEAL, width=3)
            d.rectangle([x + 11, 742 - h + 16, x + 23, 742 - h + 30], fill=GOLD)
            x += 40
    # Lettering.
    d.text((512, 152), "AUTONOMOUS", font=font(38), fill=CREAM, anchor="mm")
    d.rounded_rectangle([252, 730, 772, 826], radius=24, fill=ORANGE, outline=CREAM, width=6)
    d.text((512, 779), "NIGHT SHIFT", font=font(62), fill=DEEP, anchor="mm")
    d.text((512, 862), "OPERATOR · 00:00-06:00", font=font(32), fill=CREAM, anchor="mm")

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.png"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.png"
    img.save(path, "PNG", optimize=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Pixel-art dusk sea for the 27 November 2026 front page.

The lead is the Med Emre off Ibiza: a Malta-flagged tanker carrying
about 7,000 tonnes of diesel that keeled over on Wednesday night,
25 November 2026, with 17 crew aboard — one later died, six were
treated for hypothermia. By Friday 27 November the picture had
turned: the slick had gone, the cargo tanks were reported intact,
and the pollution-response vessel Clara Campoamor had the capsized
hull steadied under tow while a salvage plan was drawn up.

The picture is painted one pixel at a time on a 234 by 48 grid: a
graded dusk sky, a low sun sinking into the sea, the capsized hull
lying keel-up in the middle of the frame, and the orange-and-white
tug alongside it with a tow line made fast. It is scaled up with
NEAREST so every pixel stays crisp.

Deterministic: one fixed seed, no network, no clock.

Run:  python3 pixel.py
Writes scene.png beside this file: 936 by 192.
"""
import random

from PIL import Image, ImageDraw

W, H = 234, 48
SCALE = 4
SEED = 1127

PAL = {
    "deep": (10, 16, 40),
    "indigo": (38, 40, 88),
    "plum": (106, 56, 96),
    "rose": (188, 82, 78),
    "amber": (238, 138, 62),
    "sun_core": (255, 236, 160),
    "sun_glow": (255, 176, 84),
    "headland": (30, 30, 52),
    "sea_top": (52, 84, 118),
    "sea_mid": (36, 62, 96),
    "sea_deep": (22, 42, 74),
    "sea_dark": (14, 28, 54),
    "foam": (214, 228, 232),
    "sheen": (255, 196, 110),
    "hull_red": (148, 52, 40),
    "hull_dark": (96, 34, 28),
    "hull_pale": (206, 178, 150),
    "hull_grey": (74, 72, 70),
    "keel": (58, 52, 50),
    "tug_hull": (22, 28, 40),
    "tug_white": (232, 230, 224),
    "tug_orange": (232, 104, 40),
    "tug_dark": (40, 38, 44),
    "mast": (180, 176, 168),
    "gull": (24, 22, 34),
    "spark": (255, 220, 130),
}


def paint():
    rng = random.Random(SEED)
    img = Image.new("RGB", (W, H), PAL["deep"])
    pen = ImageDraw.Draw(img)

    def px(x, y, name):
        if 0 <= x < W and 0 <= y < H:
            img.putpixel((x, y), PAL[name])

    def band(y0, y1, name):
        pen.rectangle([0, y0, W - 1, y1], fill=PAL[name])

    def dither(y, first, second):
        for x in range(W):
            px(x, y, first if (x + y) % 2 == 0 else second)

    def blob(cx, cy, rx, ry, name):
        pen.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=PAL[name])

    def star(cx, cy, r, name):
        for dx in range(-r, r + 1):
            for dy in range(-r, r + 1):
                if abs(dx) + abs(dy) <= r:
                    px(cx + dx, cy + dy, name)

    # Dusk sky, indigo at the top warming to amber at the horizon.
    for y0, y1, name in [
        (0, 5, "deep"), (6, 9, "indigo"), (10, 13, "plum"),
        (14, 17, "rose"), (18, 20, "amber"),
    ]:
        band(y0, y1, name)
    dither(9, "indigo", "plum")
    dither(13, "plum", "rose")
    dither(17, "rose", "amber")

    # A few early stars, high up where the sky is still dark.
    for _ in range(22):
        x = rng.randint(0, W - 1)
        y = rng.randint(0, 5)
        px(x, y, "sun_core" if rng.random() < 0.3 else "foam")

    # The sun, low and wide over the water, left of centre.
    star(46, 18, 6, "sun_glow")
    star(46, 18, 3, "sun_core")
    px(46, 18, "sun_core")
    # A low headland on the far right, Ibiza itself, barely there.
    pen.rectangle([204, 18, 233, 21], fill=PAL["headland"])
    pen.rectangle([216, 15, 224, 21], fill=PAL["headland"])
    pen.rectangle([222, 17, 226, 21], fill=PAL["headland"])

    # The sea: bands that darken as they run down the frame, with a
    # dithered edge where each band meets the next.
    for y0, y1, name in [
        (21, 26, "sea_top"), (27, 33, "sea_mid"),
        (34, 40, "sea_deep"), (41, 47, "sea_dark"),
    ]:
        band(y0, y1, name)
    dither(26, "sea_top", "sea_mid")
    dither(33, "sea_mid", "sea_deep")
    dither(40, "sea_deep", "sea_dark")
    # The sun's reflection: broken vertical streaks on the water.
    for y in range(22, 46):
        if y % 3 == 0:
            continue
        half = 1 + (y - 21) // 8
        for dx in range(-half, half + 1):
            if rng.random() < 0.6:
                px(46 + dx, y, "sheen" if rng.random() < 0.7 else "sun_core")

    # Gulls, three small chevrons high in the sky.
    for gx, gy in [(150, 6), (162, 4), (172, 7)]:
        px(gx, gy, "gull")
        px(gx - 1, gy - 1, "gull")
        px(gx + 1, gy - 1, "gull")

    # The tug Clara Campoamor, holding station to the left of the
    # wreck: dark hull, white house, orange band, a mast and a funnel.
    pen.rectangle([72, 30, 106, 35], fill=PAL["tug_hull"])
    pen.rectangle([72, 30, 106, 31], fill=PAL["tug_orange"])
    pen.rectangle([80, 24, 98, 30], fill=PAL["tug_white"])
    pen.rectangle([82, 22, 86, 24], fill=PAL["tug_white"])
    pen.rectangle([92, 26, 96, 30], fill=PAL["tug_dark"])
    pen.rectangle([76, 18, 78, 24], fill=PAL["mast"])
    px(77, 17, "mast")
    pen.rectangle([100, 25, 103, 30], fill=PAL["tug_orange"])
    # Foam breaking at the tug's bow and stern.
    for fx in (70, 71, 107, 108):
        px(fx, 36, "foam")
    px(71, 37, "foam")
    px(107, 37, "foam")
    # The tow line, a dotted diagonal from the tug's stern to the
    # capsized hull, sagging a little as it crosses the water.
    for i in range(14):
        x = 107 + i
        y = 32 + i // 5
        if i % 2 == 0:
            px(x, y, "foam")

    # The Med Emre herself, lying keel-up: a long red hull with her
    # flat bottom to the sky, the keel a dark ridge along the top,
    # her bow low to the right and her stern lifting at the left.
    pen.rectangle([124, 28, 196, 36], fill=PAL["hull_red"])
    pen.rectangle([124, 28, 196, 29], fill=PAL["hull_pale"])
    pen.rectangle([124, 34, 196, 36], fill=PAL["hull_dark"])
    pen.rectangle([124, 27, 196, 28], fill=PAL["keel"])
    # The keel ridge is broken where the hull took the sea.
    for kx in (140, 141, 162, 163, 180):
        px(kx, 26, "keel")
    # A pale boot-top stripe and a darker waterline along her side.
    pen.rectangle([124, 31, 196, 32], fill=PAL["hull_pale"])
    # Her rudder and a propeller blade poking clear of the water.
    pen.rectangle([192, 24, 194, 28], fill=PAL["hull_grey"])
    px(195, 25, "hull_grey")
    px(196, 26, "hull_grey")
    # A stub of superstructure, awash and listing, near the stern.
    pen.rectangle([128, 25, 134, 28], fill=PAL["tug_white"])
    pen.rectangle([128, 25, 134, 26], fill=PAL["hull_dark"])
    # Foam and wash piling against the upturned hull.
    for _ in range(46):
        x = rng.randint(122, 198)
        y = rng.randint(36, 39)
        px(x, y, "foam" if rng.random() < 0.7 else "sea_top")
    # Her reflection, broken streaks of red in the water below.
    for y in range(38, 46):
        if y % 3 == 0:
            continue
        for x in range(130, 192, 4):
            if rng.random() < 0.4:
                px(x, y, "hull_red")

    # Wave crests scattered across the open water, front and back.
    for _ in range(70):
        x = rng.randint(0, W - 1)
        y = rng.randint(22, 47)
        if rng.random() < 0.5:
            px(x, y, "sea_top" if y < 33 else "foam")
    # A swell line rolling in from the right, under the headland.
    for x in range(200, 233):
        px(x, 44, "foam" if (x % 3) else "sea_mid")

    big = img.resize((W * SCALE, H * SCALE), Image.NEAREST)
    big.save("scene.png", format="PNG", optimize=True)
    print("wrote scene.png", big.size)


if __name__ == "__main__":
    paint()

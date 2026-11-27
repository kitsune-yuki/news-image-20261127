#!/usr/bin/env python3
"""Lay out the 27 November 2026 front page (entry.png).

The lead is the Med Emre off Ibiza: the diesel tanker keeled over
on Wednesday night, 25 November 2026, and by Friday 27 November
she was steadied under tow, her slick gone and her tanks reported
intact — one crewman dead, six hurt. The page is dated Friday
27 November 2026 and dates the capsize itself as Wednesday night,
so the day is never confused. The four supporting panels are the
Kuwait drone strike that killed two Italian technicians, the Houthi
strike on the Jazan refinery, the Bangkok refinery blast, and the
Bogor mine flood — each dated as Thursday or Friday where it
belongs. The pixel-art scene comes from pixel.py.

Run:  python3 pixel.py && python3 compose.py
Writes entry.png beside this file: 1024 by 1024, deterministic, no
network, no clock, no randomness. Pillow and the DejaVu fonts
already on this machine; main.py only copies the finished image, so
the grader needs neither.
"""
from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
PAPER = (248, 243, 230)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (24, 48, 88)
CARD = (255, 255, 255)
MUTE = (90, 86, 78)
TEXT = (40, 38, 34)
GOLD = (240, 200, 60)

FONTDIR = "/usr/share/fonts/truetype/dejavu/"


def load(name, size):
    return ImageFont.truetype(FONTDIR + name, size)


def head(size):
    return load("DejaVuSerif-Bold.ttf", size)


def body(size, bold=True):
    return load("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", size)


def fit_lines(pen, text, fnt, width):
    """Break text into lines that fit width, honouring \n breaks."""
    out = []
    for part in text.split("\n"):
        words = part.split()
        cur = ""
        for w in words:
            nxt = (cur + " " + w).strip()
            if pen.textlength(nxt, font=fnt) <= width:
                cur = nxt
            else:
                if cur:
                    out.append(cur)
                cur = w
        if cur:
            out.append(cur)
    return out


def blurb(pen, x, y, text, fnt, width, fill=INK, gap=1.28):
    for ln in fit_lines(pen, text, fnt, width):
        pen.text((x, y), ln, font=fnt, fill=fill)
        y += int(fnt.size * gap)
    return y


def centred(pen, y, text, fnt, fill):
    pen.text((SIDE // 2, y), text, font=fnt, fill=fill, anchor="ma")


def panel(pen, box, colour):
    pen.rectangle(box, fill=CARD, outline=INK, width=2)
    pen.rectangle([box[0], box[1], box[2], box[1] + 8], fill=colour)


def item(pen, box, tag, title, copy, colour):
    x0, y0, x1, _ = box
    panel(pen, box, colour)
    pen.text((x0 + 16, y0 + 14), tag, font=body(16), fill=colour)
    end = blurb(pen, x0 + 16, y0 + 38, title, head(23),
                x1 - x0 - 32, gap=1.1)
    blurb(pen, x0 + 16, end + 6, copy, body(15, bold=False),
          x1 - x0 - 32, fill=TEXT, gap=1.25)


def build():
    page = Image.new("RGB", (SIDE, SIDE), PAPER)
    pen = ImageDraw.Draw(page)
    pen.rectangle([4, 4, SIDE - 5, SIDE - 5], outline=INK, width=4)

    # Masthead: black band, paper name, one-line promise.
    pen.rectangle([10, 10, SIDE - 11, 138], fill=INK)
    centred(pen, 26, "THE WORLD IN ONE DAY", head(56), (255, 255, 255))
    centred(pen, 96, "ONE IMAGE  •  THE WHOLE DAY'S NEWS", body(20), GOLD)

    # The date, big and red, so the day is unmistakable.
    centred(pen, 152, "FRIDAY  27  NOVEMBER  2026", head(36), RED)
    pen.line([60, 200, 320, 200], fill=INK, width=2)
    pen.line([704, 200, 964, 200], fill=INK, width=2)

    # Lead story: the pixel-art sea, caption chip, headline, standfirst.
    lead = (28, 216, 996, 568)
    panel(pen, lead, RED)
    scene = Image.open("scene.png").convert("RGB")
    page.paste(scene, (44, 232))
    pen.rectangle([44, 394, 580, 424], fill=(10, 20, 35))
    pen.text((56, 401), "THE MED EMRE, KEEL UP OFF IBIZA — CAPSIZED WEDNESDAY NIGHT",
             font=body(16), fill=(255, 255, 255))
    pen.text((46, 448), "LEAD  •  IBIZA, SPAIN  —  FRIDAY",
             font=body(20), fill=RED)
    pen.text((46, 478), "CAPSIZED TANKER STEADIED OFF IBIZA",
             font=head(30), fill=INK)
    blurb(pen, 46, 514,
          "The Med Emre, keeled over with 7,000 tonnes of diesel "
          "aboard, is steadied under tow off Ibiza; the slick has "
          "gone and her tanks are intact. One crewman died, six "
          "were hurt.",
          body(18, bold=False), 920, fill=TEXT, gap=1.25)

    # A thin red rule between the lead story and the grid below it.
    pen.line([28, 576, 996, 576], fill=RED, width=2)

    # Four supporting stories in a two-by-two grid.
    stories = [
        {"tag": "THE GULF  •  THURSDAY",
         "title": "TWO ITALIANS KILLED\nIN KUWAIT DRONE STRIKE",
         "copy": "Rheinmetall technicians die at an air-defence "
                 "station; Rome and Kuwait blame Iran. Tehran "
                 "denies it and calls the attack a false flag.",
         "colour": RED},
        {"tag": "SAUDI ARABIA  •  THURSDAY",
         "title": "HOUTHI STRIKE HITS\nJAZAN REFINERY",
         "copy": "A projectile kills a Nepali worker and halts "
                 "part of the plant; the coalition says it "
                 "destroyed the launch site in Hodeidah.",
         "colour": NAVY},
        {"tag": "THAILAND  •  THURSDAY",
         "title": "BLAST AT BANGKOK\nREFINERY HURTS NINE",
         "copy": "An explosion at Bangchak's Phra Khanong plant "
                 "leaves nine hurt, three critically, and forces "
                 "residents nearby to evacuate.",
         "colour": RED},
        {"tag": "INDONESIA  •  FRIDAY",
         "title": "ALL 13 BODIES NAMED\nIN BOGOR MINE FLOOD",
         "copy": "The 13 miners killed when floodwater filled an "
                 "illegal gold mine on Monday are identified; 13 "
                 "more are still missing as the search goes on.",
         "colour": NAVY},
    ]
    gx, gy, gw, gh, gap = 28, 584, 474, 148, 20
    for i, story in enumerate(stories):
        x = gx + (i % 2) * (gw + gap)
        y = gy + (i // 2) * (gh + gap)
        item(pen, (x, y, x + gw, y + gh), story["tag"], story["title"],
             story["copy"], story["colour"])

    # Also-today strip, then the footer line.
    strip = (28, 908, 996, 988)
    panel(pen, strip, NAVY)
    pen.text((46, 920), "ALSO TODAY", font=body(19), fill=NAVY)
    blurb(pen, 46, 944,
          "UK net migration falls to 77,000, lowest since 1997  •  "
          "US approved 879,000 AI chips for China  •  "
          "French police convicted over 2020 Zecler beating  •  "
          "Myanmar defies ICJ genocide ruling  •  "
          "Trump calls GDP figures 'fake'",
          body(17, bold=False), 932, fill=TEXT, gap=1.3)
    centred(pen, 996, "SUMMED UP IN ONE IMAGE  •  27 NOVEMBER 2026",
            body(17), MUTE)

    page.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Build THE WORLD — Saturday 5 December 2026, a one-image newspaper
front page summing up the day's world news. Procedural Pillow drawing,
no network, no external assets, fully deterministic."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 30                      # outer margin
CW = W - 2 * M              # content width = 964

PAPER = (247, 243, 234)
INK = (24, 24, 22)
RED = (178, 34, 28)
GREY = (110, 108, 100)
LIGHT_RULE = (190, 186, 176)
PANEL_BG = (232, 228, 218)
SKY = (26, 34, 58)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped paragraph; return y just below the last line."""
    if leading is None:
        leading = fnt.size + 6
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, weight=2, color=INK):
    draw.line([(M, y), (W - M, y)], fill=color, width=weight)


def draw_burst(draw, cx, cy, r_outer, r_inner, spikes, color):
    """Starburst polygon: alternating outer/inner radius points."""
    import math
    pts = []
    n = spikes * 2
    for i in range(n):
        ang = math.pi * i / spikes - math.pi / 2
        r = r_outer if i % 2 == 0 else r_inner
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=color)


def draw_illustration(draw, x, y, w, h):
    """Stylised night scene over the Sarov research site: dark sky,
    facility silhouettes, an orange blast burst and drifting smoke."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    # stars
    stars = [(18, 16), (52, 34), (96, 12), (140, 30), (188, 14),
             (232, 36), (282, 18), (322, 32), (350, 12), (70, 52),
             (210, 52), (300, 50)]
    for sx, sy in stars:
        draw.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                     fill=(235, 235, 220))
    # low moon
    draw.ellipse([x + w - 52, y + 14, x + w - 22, y + 44], fill=(240, 236, 210))
    # ground
    gy = y + h - 42
    draw.rectangle([x, gy, x + w, y + h], fill=(16, 20, 34))
    # facility silhouettes
    draw.rectangle([x + 14, gy - 46, x + 74, gy], fill=(38, 44, 66))
    draw.rectangle([x + 82, gy - 30, x + 132, gy], fill=(32, 38, 58))
    draw.polygon([(x + 140, gy), (x + 160, gy - 58), (x + 180, gy)],
                 fill=(38, 44, 66))
    draw.rectangle([x + 196, gy - 38, x + 262, gy], fill=(32, 38, 58))
    draw.rectangle([x + 270, gy - 52, x + 288, gy], fill=(38, 44, 66))
    draw.rectangle([x + 296, gy - 26, x + 340, gy], fill=(32, 38, 58))
    # lit windows
    for wx in (24, 40, 56, 92, 108, 206, 222, 238, 306, 322):
        draw.rectangle([x + wx, gy - 34, x + wx + 6, gy - 26],
                       fill=(250, 205, 90))
    # explosion burst above the dome (kept inside the panel)
    bx, by = x + 160, gy - 48
    draw_burst(draw, bx, by, 48, 22, 12, (214, 74, 22))
    draw_burst(draw, bx, by, 34, 16, 12, (242, 140, 32))
    draw_burst(draw, bx, by, 20, 10, 12, (252, 210, 90))
    draw.ellipse([bx - 10, by - 10, bx + 10, by + 10], fill=(255, 240, 180))
    # smoke puffs, clamped inside the panel
    for sx, sy, sr, col in ((bx - 44, by - 30, 11, (150, 150, 148)),
                            (bx - 30, by - 36, 13, (170, 170, 168)),
                            (bx + 40, by - 32, 10, (150, 150, 148)),
                            (bx + 50, by - 22, 12, (165, 165, 163))):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=col)


def draw_card(draw, x, y, w, h, kicker, headline, body):
    draw.rectangle([x, y, x + w, y + h], outline=LIGHT_RULE, width=1)
    draw.rectangle([x, y, x + w, y + 4], fill=RED)
    inner = x + 14
    draw.text((inner, y + 9), kicker, font=font(SANS_B, 13), fill=RED)
    yy = para(draw, inner, y + 27, headline, font(SANS_B, 18), w - 28,
              leading=21)
    para(draw, inner, yy + 3, body, font(SANS, 13), w - 28, fill=(60, 58, 52),
         leading=17)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    mast = font(SERIF_B, 92)
    title = "THE WORLD"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 14), title, font=mast, fill=INK)
    rule(d, 118, 3)
    rule(d, 123, 1)
    dl = font(SANS_B, 16)
    d.text((M, 132), "SATURDAY 5 DECEMBER 2026", font=dl, fill=INK)
    right = "No. 339  •  PRICE: FREE"
    d.text((W - M - d.textlength(right, font=dl), 132), right, font=dl,
           fill=GREY)
    rule(d, 156, 1, LIGHT_RULE)

    # ---- lead story ----
    d.text((M, 168), "LEAD STORY  —  RUSSIA", font=font(SANS_B, 16), fill=RED)
    head = font(SERIF_B, 41)
    d.text((M, 192), "FIVE KILLED IN BLAST AT", font=head, fill=INK)
    d.text((M, 238), "RUSSIA'S SECRET NUCLEAR CENTRE", font=head, fill=INK)
    deck = ("A gunpowder charge self-detonated at an explosives workshop "
            "in Sarov, the closed city at the heart of Russia's nuclear "
            "weapons programme. Officials say no radiation was released.")
    para(d, M, 292, deck, font(SERIF, 19), CW, fill=(52, 50, 46), leading=26)

    # lead body (left) + illustration (right)
    ly = 352
    lw = 556
    body = [
        "Five staff died on Thursday evening at the All-Russian Scientific "
        "Research Institute of Experimental Physics, about 400 km east of "
        "Moscow, after a gunpowder charge self-detonated, the centre said.",
        "The fire was quickly contained. The IAEA said Russian authorities "
        "described the site as a non-nuclear facility, with radiation "
        "levels normal and no threat to the public.",
        "Sarov — once Arzamas-16 — is where the Soviet Union built its "
        "first atomic bomb. Rosatom vowed to restore the workshop soon.",
    ]
    yy = ly
    for p in body:
        yy = para(d, M, yy, p, font(SANS, 16), lw, fill=(40, 38, 34),
                  leading=21)
        yy += 7

    ix, iw, ih = 614, 380, 150
    draw_illustration(d, ix, ly, iw, ih)
    cap = ("Sarov, 400 km east of Moscow — the closed city where the first "
           "Soviet bomb was built. (Drawn illustration)")
    para(d, ix, ly + ih + 8, cap, font(SANS, 12), iw, fill=GREY, leading=16)

    rule(d, 552, 2)

    # ---- story grid: 2 columns x 3 rows ----
    gw = (CW - 20) // 2
    gh = 106
    gy0 = 564
    stories = [
        ("UKRAINE",
         "Russian drone strikes kill at least 25 across Ukraine",
         "More than 90 people were injured in overnight attacks; the German "
         "embassy in Kyiv was damaged, officials said. (BBC)"),
        ("INDONESIA",
         "62 killed as Papua unrest spreads",
         "Police put the toll at 62 dead, 69 injured and 11,111 displaced "
         "after days of riots sparked by a hoax. (AP / Reuters)"),
        ("UNITED STATES",
         "Bolton jailed for six months over classified notes",
         "Ex-national security adviser John Bolton, 78, was sentenced in "
         "Maryland and fined $2.25m. (AP / CNN)"),
        ("CULTURE",
         "Trump pardons jazz legend Billie Holiday",
         "The posthumous pardon comes nearly 80 years after the singer was "
         "convicted of possessing narcotics. (BBC)"),
        ("ECONOMY",
         "US jobs report muddles the Fed's maths",
         "The economy unexpectedly lost jobs in November, though "
         "unemployment fell to 4%. (Reuters)"),
        ("CUBA",
         "Cuba condemns leaflet drop as airspace violation",
         "Havana protested after a plane dropped leaflets over the island, "
         "calling it a violation of its airspace. (BBC)"),
    ]
    for i, (kick, hl, bd) in enumerate(stories):
        cx = M + (i % 2) * (gw + 20)
        cy = gy0 + (i // 2) * (gh + 10)
        draw_card(d, cx, cy, gw, gh, kick, hl, bd)

    rule(d, 912, 2)

    # ---- also strip ----
    also = ("ALSO:  Hong Kong court convicts Abby Choi's ex-husband of murder  •  "
            "Nvidia shares slide on AI fears  •  US Supreme Court lets Fort "
            "Hood execution proceed")
    para(d, M, 924, also, font(SANS_B, 14), CW, fill=INK, leading=19)

    # ---- footer ----
    rule(d, 970, 1, LIGHT_RULE)
    foot = ("Sources: BBC News, CNN, Reuters, Associated Press, The Wall "
            "Street Journal — reports of 4–5 December 2026. Every story "
            "above was verified against major outlets; the illustration is "
            "drawn, not a photograph.")
    para(d, M, 980, foot, font(SANS, 12), CW, fill=GREY, leading=16)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()

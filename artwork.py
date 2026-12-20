#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Paint "Deny Everything: The Cat on the Keyboard".

One frame, one joke, drawn as large as the canvas allows:

A grey tabby is sitting squarely on a computer keyboard, caught in
the act.  One front paw is still planted on the keys -- and one key
is still held down, so the monitor behind her fills with line after
line of home-row gibberish that ends in a single letter repeated to
the edge of the screen.  The cat herself has turned to face us with
the most innocent expression she owns: eyes wide and round, brows
lifted, mouth a tiny surprised o.  Who, me?  The screen says
otherwise.

Everything is drawn with Pillow on a canvas twice the final size
and then reduced to 1024 x 1024.  The gibberish comes from a
fixed-seed generator, so rebuilding gives the identical bytes.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

SS = 2                       # supersample factor
SIZE = 1024
W = SIZE * SS

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

# ------------------------------------------------------------------ palette
WALL_TOP = (253, 236, 205)   # warm cream wall
WALL_LOW = (246, 211, 168)
DESK     = (172, 122, 78)    # wooden desk
DESK_DK  = (138, 94, 56)

BEZEL    = (46, 50, 60)      # monitor frame
SCR_TOP  = (18, 40, 48)      # screen glow, upper
SCR_LOW  = (10, 24, 32)      # screen glow, lower
SCR_BAR  = (30, 58, 66)      # screen title bar
TXT_GRN  = (116, 255, 176)   # typed gibberish
TXT_DIM  = (74, 184, 126)
TXT_AMB  = (255, 199, 96)    # one amber line
TXT_HELD = (198, 255, 128)   # the held-down key's line

KB_BASE  = (56, 58, 70)      # keyboard body
KB_FRONT = (40, 42, 52)
KEY      = (233, 231, 225)   # keycaps
KEY_SH   = (198, 194, 186)
KEY_INK  = (122, 120, 114)   # key legends
KEY_HOT  = (255, 213, 92)    # the key still being pressed

FUR      = (171, 175, 188)   # grey tabby coat
FUR_DK   = (110, 114, 130)   # stripes / shading
FUR_LT   = (241, 241, 243)   # muzzle, chest, paws
PINK     = (242, 156, 158)   # ears / nose
IRIS     = (94, 186, 116)
INK      = (52, 42, 38)


def X(v):
    return int(round(v * SS))


def box(x0, y0, x1, y1):
    return [X(x0), Y0(y0), X(x1), Y0(y1)]


def Y0(v):
    return int(round(v * SS))


def lerp(a, b, t):
    return a + (b - a) * t


def vgrad(img, top, low):
    """Vertical two-stop gradient filling the whole canvas."""
    d = ImageDraw.Draw(img)
    for i in range(img.height):
        t = i / max(1, img.height - 1)
        c = tuple(int(lerp(top[k], low[k], t)) for k in range(3))
        d.line([(0, i), (img.width, i)], fill=c)


def gibberish(rng, clusters):
    """Home-row mash, the way a cat types it."""
    pool = "asdfghjkl;qwertyuiopzxcvbnm"
    parts = []
    for _ in range(clusters):
        n = rng.randint(3, 7)
        parts.append("".join(rng.choice(pool) for _ in range(n)))
    return " ".join(parts)


# ------------------------------------------------------------------ scene
def paint():
    img = Image.new("RGB", (W, W), WALL_TOP)
    vgrad(img, WALL_TOP, WALL_LOW)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- desk ------------------------------------------------------
    d.rectangle(box(0, 688, SIZE, SIZE), fill=DESK)
    d.rectangle(box(0, 688, SIZE, 706), fill=DESK_DK)
    for gx in (120, 420, 760):
        d.line([X(gx), Y0(760), X(gx + 60), Y0(760)], fill=DESK_DK,
               width=X(3))
        d.line([X(gx + 200), Y0(850), X(gx + 270), Y0(850)],
               fill=DESK_DK, width=X(3))

    # ---- monitor ---------------------------------------------------
    d.rounded_rectangle(box(64, 52, 960, 508), radius=X(30),
                        fill=BEZEL)
    scr = Image.new("RGB", (X(832), Y0(388)), SCR_LOW)
    vgrad(scr, SCR_TOP, SCR_LOW)
    img.paste(scr, (X(96), Y0(84)))
    d.rounded_rectangle(box(96, 84, 928, 472), radius=X(14),
                        outline=(90, 110, 116), width=X(3))
    # title bar with three plain dots (no words anywhere up here)
    d.rectangle(box(96, 84, 928, 130), fill=SCR_BAR)
    for i, c in enumerate(((232, 110, 100), (240, 196, 92),
                           (120, 210, 130))):
        cx = 126 + i * 40
        d.ellipse(box(cx - 11, 96, cx + 11, 118), fill=c)

    # gibberish the cat typed, glowing on the screen
    rng = random.Random(20261220)
    font = ImageFont.truetype(MONO, X(29))
    lines = [
        (gibberish(rng, 5), TXT_GRN),
        (gibberish(rng, 5), TXT_DIM),
        (gibberish(rng, 4) + " ;;::;; " + gibberish(rng, 2), TXT_AMB),
        (gibberish(rng, 5), TXT_GRN),
        (gibberish(rng, 5), TXT_DIM),
    ]
    ly = 152
    for text, colour in lines:
        d.text((X(124), Y0(ly)), text, font=font, fill=colour)
        ly += 47
    # the last line: one key, held down by one paw, still going
    d.text((X(124), Y0(ly)), "c" * 33, font=font, fill=TXT_HELD)
    cur_x = 124 + 33 * 18          # block cursor after the c's
    d.rectangle(box(cur_x, ly + 4, cur_x + 17, ly + 34), fill=TXT_HELD)

    # monitor stand, mostly hiding behind the keyboard
    d.polygon([ (X(462), Y0(508)), (X(562), Y0(508)),
                (X(588), Y0(596)), (X(436), Y0(596)) ], fill=BEZEL)
    d.ellipse(box(368, 580, 656, 630), fill=BEZEL)

    # ---- keyboard --------------------------------------------------
    kb_back_l, kb_back_r, kb_back_y = 130, 894, 646
    kb_front_l, kb_front_r, kb_front_y = 54, 970, 956

    def kb_point(u, v):
        """u: 0..1 across, v: 0 at the back edge, 1 at the front."""
        lx = lerp(kb_back_l, kb_front_l, v)
        rx = lerp(kb_back_r, kb_front_r, v)
        y = lerp(kb_back_y, kb_front_y, v)
        return (lerp(lx, rx, u), y)

    shadow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    ds.polygon([(X(70), Y0(972)), (X(954), Y0(972)),
                (X(990), Y0(1006)), (X(34), Y0(1006))],
               fill=(60, 30, 10, 90))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
                                    shadow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    d.polygon([tuple(map(X, kb_point(0, 0))), tuple(map(X, kb_point(1, 0))),
               tuple(map(X, kb_point(1, 1))), tuple(map(X, kb_point(0, 1)))],
              fill=KB_BASE)
    d.polygon([(X(kb_front_l), Y0(kb_front_y)),
               (X(kb_front_r), Y0(kb_front_y)),
               (X(kb_front_r), Y0(990)), (X(kb_front_l), Y0(990))],
              fill=KB_FRONT)

    rows = ["QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
    legend = ImageFont.truetype(MONO, X(25))
    for r, letters in enumerate(rows):
        v0 = 0.10 + r * 0.235
        v1 = v0 + 0.175
        for i, ch in enumerate(letters):
            u0 = 0.045 + i * 0.0935
            u1 = u0 + 0.080
            pts = [kb_point(u0, v0), kb_point(u1, v0),
                   kb_point(u1, v1), kb_point(u0, v1)]
            cx = sum(p[0] for p in pts) / 4
            cy = sum(p[1] for p in pts) / 4
            fill = KEY
            if r == 2 and i == 2:      # the C key, still held down
                fill = KEY_HOT
            d.polygon([(X(px), Y0(py)) for px, py in pts], fill=fill)
            d.polygon([(X(px), Y0(py)) for px, py in pts],
                      outline=KEY_SH, width=X(2))
            tw = d.textlength(ch, font=legend)
            d.text((X(cx) - tw / 2, Y0(cy - 13)), ch, font=legend,
                   fill=KEY_INK)
    # a long space bar along the front, partly under the cat
    pts = [kb_point(0.30, 0.845), kb_point(0.70, 0.845),
           kb_point(0.70, 0.965), kb_point(0.30, 0.965)]
    d.polygon([(X(px), Y0(py)) for px, py in pts], fill=KEY)
    d.polygon([(X(px), Y0(py)) for px, py in pts], outline=KEY_SH,
              width=X(2))

    # glow pooling on the held key
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    dg = ImageDraw.Draw(glow)
    dg.ellipse(box(206, 786, 398, 932), fill=(255, 213, 92, 100))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
                                    glow).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")

    # one keycap has popped off and lies tilted beside the board
    cap = Image.new("RGBA", (X(72), Y0(72)), (0, 0, 0, 0))
    dc = ImageDraw.Draw(cap)
    dc.rounded_rectangle([0, 0, X(72), Y0(72)], radius=X(10), fill=KEY,
                         outline=KEY_SH, width=X(3))
    cap = cap.rotate(24, expand=True, resample=Image.BICUBIC)
    img.paste(cap, (X(838), Y0(908)), cap)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- the cat ---------------------------------------------------
    # soft shadow where she sits on the keys
    d.ellipse(box(300, 812, 724, 916), fill=(30, 26, 30, 70))

    # tail, curled round her right side across the keys
    tail = [(700, 872), (806, 892), (884, 866), (908, 800)]
    d.line([(X(a), Y0(b)) for a, b in tail], fill=FUR, width=X(52),
           joint="curve")
    for tx, ty in ((806, 888), (872, 856)):
        d.arc(box(tx - 30, ty - 30, tx + 30, ty + 30), 300, 120,
              fill=FUR_DK, width=X(9))
    d.ellipse(box(884, 772, 934, 824), fill=FUR_LT)   # tail tip

    # body and haunches
    d.ellipse(box(322, 736, 478, 902), fill=FUR_DK)   # haunch shading
    d.ellipse(box(546, 736, 702, 902), fill=FUR_DK)
    d.ellipse(box(330, 512, 694, 898), fill=FUR)
    d.ellipse(box(404, 636, 620, 898), fill=FUR_LT)   # chest / belly
    for sx in (356, 668):                              # side stripes
        for k in range(3):
            yy = 620 + k * 52
            d.arc(box(sx - 34, yy - 20, sx + 34, yy + 30), 80, 260,
                  fill=FUR_DK, width=X(9))

    # the planted paw, stretched out sideways onto the glowing key
    d.line([X(424), Y0(738), X(310), Y0(834)], fill=FUR, width=X(60),
           joint="curve")
    d.ellipse(box(238, 806, 368, 890), fill=FUR_LT)
    for tx in (266, 296, 326):                         # toe lines
        d.arc(box(tx - 15, 812, tx + 15, 856), 300, 130, fill=FUR_DK,
              width=X(5))
    # the tucked paw, resting on the keys in front of her belly
    d.ellipse(box(548, 812, 676, 892), fill=FUR_LT)
    for tx in (578, 610, 642):
        d.arc(box(tx - 15, 818, tx + 15, 862), 300, 130, fill=FUR_DK,
              width=X(5))

    # ears
    d.polygon([(X(388), Y0(292)), (X(360), Y0(150)), (X(496), Y0(232))],
              fill=FUR)
    d.polygon([(X(636), Y0(292)), (X(664), Y0(150)), (X(528), Y0(232))],
              fill=FUR)
    d.polygon([(X(396), Y0(262)), (X(382), Y0(182)), (X(466), Y0(232))],
              fill=PINK)
    d.polygon([(X(628), Y0(262)), (X(642), Y0(182)), (X(558), Y0(232))],
              fill=PINK)

    # head
    d.ellipse(box(352, 226, 672, 546), fill=FUR)
    for sx in (-1, 1):                                 # cheek tufts
        base_x = 512 + sx * 148
        for k in range(3):
            yy = 420 + k * 34
            d.polygon([(X(base_x), Y0(yy)),
                       (X(base_x + sx * 34), Y0(yy + 14)),
                       (X(base_x), Y0(yy + 28))], fill=FUR)
    for k, sx in enumerate((-30, 0, 30)):              # forehead stripes
        d.line([X(512 + sx), Y0(238), X(512 + sx * 1.25), Y0(282)],
               fill=FUR_DK, width=X(11))
    d.ellipse(box(428, 442, 596, 540), fill=FUR_LT)    # muzzle

    # raised brows -- pure innocence
    d.arc(box(404, 306, 492, 344), 200, 330, fill=INK, width=X(8))
    d.arc(box(532, 306, 620, 344), 210, 340, fill=INK, width=X(8))

    # wide caught-in-the-act eyes, pupils tipped up at us
    for cx in (450, 574):
        d.ellipse(box(cx - 44, 348, cx + 44, 432), fill=(255, 255, 255))
        d.ellipse(box(cx - 27, 356, cx + 27, 424), fill=IRIS)
        d.ellipse(box(cx - 14, 364, cx + 14, 416), fill=INK)
        d.ellipse(box(cx - 16, 362, cx - 2, 380), fill=(255, 255, 255))

    # nose and the tiniest surprised mouth
    d.rounded_rectangle(box(495, 452, 529, 478), radius=X(9), fill=PINK)
    d.line([X(512), Y0(478), X(512), Y0(492)], fill=INK, width=X(5))
    d.ellipse(box(500, 494, 524, 520), fill=INK)       # small o
    d.ellipse(box(506, 500, 518, 514), fill=(146, 84, 80))

    # whiskers
    for s in (-1, 1):
        for k, dy in enumerate((-8, 8, 24)):
            x0 = 512 + s * 62
            x1 = 512 + s * (168 + (k % 2) * 22)
            d.line([X(x0), Y0(468 + dy), X(x1), Y0(458 + dy * 2)],
                   fill=(90, 84, 84), width=X(4))

    return img.resize((SIZE, SIZE), Image.LANCZOS)


def main():
    out = os.environ.get("ARTWORK_OUTPUT", "entry.png")
    paint().save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()

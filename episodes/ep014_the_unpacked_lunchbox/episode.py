"""Episode 014: The unpacked lunchbox (Years 3-4, English, Vocabulary: the prefixes un-, re-
and dis- change a word's meaning).

Setting: a timber picnic table at the beach on a sunny morning. Mabel's note on the closed
lunchbox says "unpack". Ivy is hungry; Otto thinks unpack means pack it more and squashes the
lid down. A prefix is a small part at the front of a word that changes what it means, like
footy boots: tie, untie, retie. Un and dis mean not, or the opposite; re means again. Test:
cover the prefix (pack means put things in), add un back (the opposite), so unpack means take
things out. It's B. Proof a second way: do it, and out come a sandwich, a mandarin and an
apple. Funny moment: Otto asks to re-eat lunch before eating it once.

True sizes (K = 16 px per cm): squirrel sitting 20 cm, hedgehog 12 cm tall and 20 cm long.
Child's lunchbox about 22 cm by 15 cm by 7 cm; a sandwich half (triangle) about 10 cm a side;
mandarin about 6 cm across; small apple about 7 cm across. The table is a little nearer the
camera than the characters' backs, drawn at up to 10% larger.
"""
import math

import cairo

import render as R
import rig14 as rig
from render import W, INK, OCHRE, SAGE, ellipse, rrect, text, src, prog, lerp, ease, sparkles, NOW
import kit
from kit import Line

K = 16.0                       # px per cm (foreground characters)
SQ_S = K / 10.4                # squirrel scale (20 cm sitting)
BR_S = 0.95 * K / 10.4         # hedgehog scale (12 cm tall, 20 cm long)
NEAR = 1.0
FEET = 1690
OTTO_X, BR_X, IVY_X = 215, 540, 865
GREEN = "#6E8460"

NEARM = 1.1                    # table, slightly nearer
SOIL_Y = 1262                  # top surface of the picnic table
BOX_X = 540                    # the lunchbox (centre)
BOX_W, BOX_H = 22 * K * NEARM, 11 * K * NEARM   # 22 cm wide; 7 cm deep box plus lid, seen a little from above
HOLE_Y = SOIL_Y - 24 - BOX_H   # top edge of the box (food comes out here)
FOOD_XS = [190, 845, 965]      # where the sandwich, mandarin and apple are set down
PURPLE = "#8C7BA8"


CASE_NO = 14
RULE = "A prefix at the front changes the meaning."
SETTING = "a picnic table at the beach on a sunny morning"
SENTENCE_LIMIT = 10

LINES = [
    Line("B", "Case open!", gap=0.4),                                          # 0
    Line("I", "Hey! That's not fair! I'm hungry, and lunch is still packed!", gap=0.6),  # 1
    Line("O", "Mabel's note says unpack. What does that mean?", gap=0.6),      # 2
    Line("N", "Today's case: how do un, re and dis change words?", gap=0.6,
         say="Today's case: how do un, ree, and dis, change words?"),          # 3
    Line("N", "These small parts are called prefixes.", gap=0.6),              # 4
    Line("N", "A prefix sits at the front of a word.", gap=0.6),               # 5
    Line("N", "It changes what the word means.", gap=0.8),                     # 6
    Line("N", "It's like your footy boots. Tie, untie, retie!", gap=0.6),      # 7
    Line("N", "Un and dis mean not, or the opposite.", gap=0.6),               # 8
    Line("N", "Re means again.", gap=0.8, say="Ree means again."),             # 9
    Line("O", "Unpack means pack it more! I just know it!", gap=0.6),          # 10
    Line("I", "Hmm. Is that really what un means?", gap=0.6),                  # 11
    Line("B", "Let's not guess. Let's test.", gap=0.6),                        # 12
    Line("B", "Can you point to the prefix on the note?", gap=3.5),            # 13
    Line("B", "What do you think unpack means?", gap=0.6),                     # 14
    Line("N", "A. Put more in.", gap=0.6),                                     # 15
    Line("N", "B. Take things out.", gap=0.6),                                 # 16
    Line("N", "Pause and think.", gap=5.0),                                    # 17
    Line("B", "First, cover the prefix. Now we see pack.", gap=0.8),           # 18
    Line("N", "Pack means put things in.", gap=0.8),                           # 19
    Line("B", "Next, put un back on the front.", gap=0.8),                     # 20
    Line("N", "Un means the opposite. The opposite of in is out.", gap=0.8),   # 21
    Line("N", "It's B! Unpack means take things out!", gap=0.6),               # 22
    Line("O", "Oh! I was squashing it shut!", gap=0.6),                        # 23
    Line("B", "Let's check. Let's unpack the lunchbox.", gap=1.4),             # 24
    Line("N", "Out come a sandwich, a mandarin and an apple!", gap=0.6),       # 25
    Line("I", "A prefix at the front changes the meaning.", gap=0.6),          # 26
    Line("B", "Case solved!", gap=1.7),                                        # 27
    Line("O", "Yum! Can I re-eat lunch? Lunch again!", gap=0.5,
         say="Yum! Can I ree-eat lunch? Lunch again!"),                        # 28
    Line("I", "Otto! You haven't eaten it once yet!", gap=0.6),                # 29
    Line("N", "Remember. A prefix at the front changes the meaning.", gap=0.9),  # 30
    Line("N", "Say it with me. A prefix at the front changes the meaning.", gap=2.2),  # 31
    Line("N", "Try it at home. Tie a shoelace. Untie it. Retie it!", gap=0.9),  # 32
    Line("N", "Next case: rhyming pairs, like cat, hat and mat.", gap=0.6),    # 33
]

STRIP_HIDDEN = {3, 27, 30}
CHILD_TURN = 31
STAMP_LINE = 27
OPEN_LINE = 0
CUT = [(0, 3), (18, 23), (26, 27), (31, 31), (33, 33)]


# ---------------------------------------------------------------- props
def letter(ctx, s, x, base, size, col=INK, a=1.0):
    """One glyph centred on x, sitting on a shared baseline (so digits line up)."""
    if a <= 0:
        return
    ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    xb, yb, tw, th, xa, _ = ctx.text_extents(s)
    ctx.move_to(x - tw / 2 - xb, base)
    src(ctx, col, a)
    ctx.show_text(s)


def badge(ctx, x, y, s, a, col=INK, r=26):
    if a <= 0:
        return
    ellipse(ctx, x, y + 2, r, r, "#000000", 0.12 * a)
    ellipse(ctx, x, y, r, r, "#FFFFFF", 0.97 * a)
    ctx.set_line_width(3)
    src(ctx, "#E3D6BF", a)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.stroke()
    text(ctx, s, x, y + 1, r * 1.15, col, a)



def rrect_path(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def word_t(ep, i, j, n):
    s, e = ep.s(i), ep.e(i)
    return s + (j + 0.25) / n * (e - s)


def window(T, s, e, fin=0.35, fout=0.4):
    return prog(T, s, s + fin) * (1 - prog(T, e - fout, e))


def sandwich(ctx, x, y, a=1.0, k=K * NEARM):
    """Half a Vegemite sandwich, a triangle about 10 cm a side; (x, y) is where it sits."""
    if a <= 0:
        return
    d = 10 * k
    rig.soft_shadow(ctx, x, y + 2, d * 0.55, 0.08 * d, 0.25 * a)
    for dy, col in ((0, "#D9B27C"), (-0.09 * d, "#3B2A1E"), (-0.13 * d, "#EED9B0")):
        ctx.move_to(x - d / 2, y + dy)
        ctx.line_to(x + d / 2, y + dy)
        ctx.line_to(x - d / 2 + 0.08 * d, y + dy - 0.62 * d)
        ctx.close_path()
        src(ctx, col, a)
        ctx.fill()
    ctx.set_line_width(max(2, d * 0.03))
    src(ctx, "#C9965A", a)
    ctx.move_to(x - d / 2, y - 0.13 * d)
    ctx.line_to(x - d / 2 + 0.08 * d, y - 0.75 * d)
    ctx.line_to(x + d / 2, y - 0.13 * d)
    ctx.stroke()


def mandarin(ctx, x, y, a=1.0, k=K * NEARM):
    """Mandarin about 6 cm across; (x, y) is where it sits."""
    if a <= 0:
        return
    r = 3.0 * k
    rig.soft_shadow(ctx, x, y + 2, r * 1.05, 0.22 * r, 0.25 * a)
    rig.ball(ctx, x, y - r * 0.9, r, r * 0.9, "#E8892F", a)
    ellipse(ctx, x + r * 0.1, y - r * 1.78, r * 0.14, r * 0.08, "#6E8460", a)
    ellipse(ctx, x + r * 0.35, y - r * 1.82, r * 0.28, r * 0.1, "#7FA36A", a)


def apple(ctx, x, y, a=1.0, k=K * NEARM):
    """Small red apple about 7 cm across; (x, y) is where it sits."""
    if a <= 0:
        return
    r = 3.5 * k
    rig.soft_shadow(ctx, x, y + 2, r * 1.05, 0.22 * r, 0.25 * a)
    rig.ball(ctx, x - r * 0.28, y - r * 0.95, r * 0.7, r * 0.95, "#C2443A", a)
    rig.ball(ctx, x + r * 0.28, y - r * 0.95, r * 0.7, r * 0.95, "#C2443A", a)
    rrect(ctx, x - 3, y - r * 2.05, 6, r * 0.35, 3, "#6B4A2E", a)
    ellipse(ctx, x + r * 0.28, y - r * 1.95, r * 0.28, r * 0.11, "#7FA36A", a)


FOODS = (sandwich, mandarin, apple)


def box_tilt(ep, T):
    """Small wobble angle of the lunchbox (radians): Otto squashing the lid after line 10."""
    w = 0.0
    for t0, dur, amp in ((ep.e(10) - 0.1, 0.9, 0.03),):
        if t0 <= T <= t0 + dur:
            u = (T - t0) / dur
            w += amp * math.sin(u * math.pi * 6) * (1 - u)
    return w


def squash_times(ep):
    t0 = ep.e(10) - 0.1
    return [t0 + 0.05, t0 + 0.35, t0 + 0.65]


def lid_open(ep, T):
    """0 clipped shut, 1 hinged open (from "unpack" in line 24), closed again for the loop."""
    t = word_t(ep, 24, 3, 6)
    return ease(prog(T, t, t + 0.6)) * (1 - prog(T, ep.e(33) + 0.1, ep.total - 0.6))


def food_pos(ep, T, j):
    """(x, y, alpha) of food j: lifted out over the rim in line 24 to 25, back in for the loop."""
    t0 = word_t(ep, 24, 3, 6) + 0.7 + j * 0.55
    p = ease(prog(T, t0, t0 + 0.8))
    back = prog(T, ep.e(33) + 0.1, ep.total - 0.6)
    if p <= 0 or back >= 1:
        return None
    x = lerp(BOX_X + (j - 1) * 60, FOOD_XS[j], p)
    y = lerp(HOLE_Y + 40, SOIL_Y + 2, p) - 120 * math.sin(math.pi * p)
    return x, y, (1 - back) * min(1.0, p * 4)


def lunchbox(ctx, x, base, a=1.0, tilt=0.0, lid=0.0, note=True):
    """Blue plastic lunchbox 22 cm wide with a hinged lid, two clips and Mabel's note."""
    if a <= 0:
        return
    w, h = BOX_W, BOX_H
    rig.soft_shadow(ctx, x, base + 2, w * 0.56, 14, 0.28 * a)
    ctx.save()
    ctx.translate(x, base)
    ctx.rotate(tilt)
    # lid: flat on top when shut, standing up on its hinge at the back when open
    lh = lerp(40, 150, lid)
    rrect(ctx, -w / 2 - 8, -h - lh + 6, w + 16, lh, 16, "#8DB3CF" if lid > 0.5 else "#5E8FB4", a)
    if lid > 0.5:
        rrect(ctx, -w / 2 + 10, -h - lh + 22, w - 20, lh - 34, 12, "#A9C7DC", a)
    rrect(ctx, -w / 2, -h, w, h, 18, "#6E9FC4", a)
    rrect(ctx, -w / 2, -h, w, 20, 8, "#5E8FB4", 0.7 * a)
    rrect(ctx, w / 2 - 30, -h, 30, h, 12, "#5A88AB", 0.5 * a)
    # two clips, open once the lid is up
    for cx_ in (-w * 0.3, w * 0.3):
        rrect(ctx, cx_ - 26, -h - 6 + 30 * lid, 52, 34, 8, "#F2C85B", a)
    ctx.restore()
    if note:
        nx, ny = x - w / 2 + 70, base - h * 0.42
        ctx.save()
        ctx.translate(nx, ny)
        ctx.rotate(-0.06 + tilt)
        rrect(ctx, -66, -40, 132, 84, 8, "#FFF7E2", a)
        rrect(ctx, -18, -50, 36, 16, 3, "#E6DCC4", 0.9 * a)
        word2(ctx, (("un", OCHRE), ("pack", INK)), 0, 8, 34, a)
        text(ctx, "Mabel", 0, 30, 16, "#9C7429", a)
        ctx.restore()


def word2(ctx, parts, x, base, size, a=1.0):
    """Draw a word in coloured parts (prefix, rest), centred on x, on one baseline."""
    if a <= 0:
        return
    ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    widths = [ctx.text_extents(p_)[4] for p_, _ in parts]
    cx = x - sum(widths) / 2
    for (p_, col), wd in zip(parts, widths):
        ctx.move_to(cx, base)
        src(ctx, col, a)
        ctx.show_text(p_)
        cx += wd


# ---------------------------------------------------------------- background
def beach(ctx, T, ep):
    """A beach on a sunny morning: sky, sea, sand, a flag, and a timber picnic table."""
    g = cairo.LinearGradient(0, 0, 0, 760)
    g.add_color_stop_rgb(0, *R.rgb("#CFE4EE"))
    g.add_color_stop_rgb(1, *R.rgb("#EAF2F0"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 760)
    ctx.fill()
    ellipse(ctx, 880, 640, 70, 70, "#FFF1C9", 0.9)
    drift = NOW[0] * 4
    ellipse(ctx, 160 + (drift % 300), 660, 80, 20, "#FFFFFF", 0.8)
    # sea with soft wave lines
    rrect(ctx, 0, 740, W, 200, 0, "#8FBFCB")
    for k_ in range(3):
        y_ = 780 + k_ * 50
        ctx.set_line_width(4)
        src(ctx, "#C8E2E6", 0.8)
        ctx.move_to(0, y_)
        for xx in range(0, W + 40, 40):
            ctx.line_to(xx, y_ + 6 * math.sin(xx / 60 + NOW[0] * 0.8 + k_))
        ctx.stroke()
    ellipse(ctx, 540, 945, 700, 26, "#F4EEDC", 0.9)
    # sand
    g = cairo.LinearGradient(0, 940, 0, 1920)
    g.add_color_stop_rgb(0, *R.rgb("#EEDDB8"))
    g.add_color_stop_rgb(1, *R.rgb("#E2CC9F"))
    ctx.set_source(g)
    ctx.rectangle(0, 940, W, 980)
    ctx.fill()
    # red and yellow flag (swim between the flags), far right
    rrect(ctx, 1000, 820, 8, 260, 3, "#9C8467")
    rrect(ctx, 1008, 826, 56, 20, 0, "#D4493A")
    rrect(ctx, 1008, 846, 56, 20, 0, "#F2C85B")
    # the timber picnic table
    rrect(ctx, 30, SOIL_Y - 40, 1020, 60, 18, "#C89B6A")
    for k_ in range(5):
        rrect(ctx, 30 + k_ * 204, SOIL_Y - 38, 2, 56, 0, "#A97C52", 0.6)
    rrect(ctx, 30, SOIL_Y + 18, 1020, 1440 - SOIL_Y - 18, 10, "#A97C52")
    for k_ in range(4):
        rrect(ctx, 30, SOIL_Y + 50 + k_ * 36, 1020, 2, 0, "#946A44", 0.7)
    ellipse(ctx, 540, 1720, 500, 90, "#D9C08E", 0.6)


# ---------------------------------------------------------------- scene
def scene(ctx, ep, T):
    beach(ctx, T, ep)
    lunchbox(ctx, BOX_X, SOIL_Y - 24, 1.0, box_tilt(ep, T), lid_open(ep, T))
    for j in range(3):
        p = food_pos(ep, T, j)
        if p:
            FOODS[j](ctx, p[0], p[1], p[2])
    rig.squirrel(ctx, OTTO_X, FEET, SQ_S, OCHRE, f=1, seed=2.0)
    rig.bramble(ctx, BR_X, FEET, BR_S, f=1)
    rig.squirrel(ctx, IVY_X, FEET, SQ_S, SAGE, f=-1, seed=0.7)


# ---------------------------------------------------------------- cues, poses, foley
def cues(ep):
    by = SOIL_Y - 24 - BOX_H / 2
    note = (BOX_X - BOX_W / 2 + 70, SOIL_Y - 24 - BOX_H * 0.42)
    return [
        ("lens", ep.s(2) - 0.1, ep.e(2) + 0.5, note[0], note[1], 300, 860, 120, 2.6),
        ("ring", ep.s(11) - 0.1, ep.e(11) + 0.5, BOX_X, by - 20, 280, 200),
        ("zoom", word_t(ep, 24, 3, 6) - 0.3, ep.e(24) + 0.6, BOX_X, by, 1.2),
        ("ring", ep.s(25) - 0.1, ep.e(25) + 0.5, 580, SOIL_Y - 40, 470, 90),
    ]


def foley(ep):
    S, E = ep.s, ep.e
    out = [("whoosh", S(3) - 0.3), ("whoosh", S(4) - 0.3), ("whoosh", S(15) - 0.3)]
    out += [("step", t) for t in squash_times(ep)]
    out.append(("snip", word_t(ep, 24, 3, 6)))
    out += [("pop", word_t(ep, 24, 3, 6) + 1.5 + j * 0.55) for j in range(3)]
    out.append(("step", S(27) + 0.5))
    out.append(("whoosh", S(30) - 0.3))
    return out


def poses(ep, T):
    S, E = ep.s, ep.e
    top = (BOX_X, HOLE_Y)
    note = (BOX_X - BOX_W / 2 + 70, SOIL_Y - 24 - BOX_H * 0.42)

    def during(i, pre=0.2, post=0.6):
        return S(i) - pre <= T <= E(i) + post

    def ramp(t0):
        return prog(T, t0, t0 + 0.5)

    B = {"face": 1}
    O = {"face": 1}
    I = {"face": -1}
    if during(1, 0.1, 0.4):
        I.update(expr="sad", point=(BOX_X + 120, SOIL_Y - 120), amt=ramp(S(1)))
    if during(2, 0.1, 0.4):
        O.update(expr="think", point=(note[0], note[1] - 20), amt=ramp(S(2)))
    if during(7, 0.2, 0.4):
        O["expr"] = I["expr"] = "happy"
    if during(10, 0.1, 0.9):
        O.update(expr="happy", point=(BOX_X - 140, HOLE_Y - 20), amt=ramp(S(10)))
    if during(11, 0.1, 0.5):
        I.update(expr="think", point=(BOX_X + 120, SOIL_Y - 120), amt=ramp(S(11)))
    if S(12) - 0.2 <= T <= E(13) + 3.9:
        B["expr"] = "think" if T < S(13) else "happy"
    if during(13, 0.1, 3.4):
        B.update(point=(note[0] + 20, note[1] - 10), amt=ramp(S(13)))
    if S(14) <= T <= E(17) + 5.0:
        O["expr"] = I["expr"] = "think"
    if S(18) - 0.2 <= T <= E(21) + 0.6:
        B["expr"] = "happy"
        O["expr"] = I["expr"] = "think"
    if during(18, 0.1, 0.6):
        B.update(point=(note[0] + 20, note[1] - 10), amt=ramp(S(18)))
    if during(22, 0.2, 0.3):
        I["expr"] = "happy"
    if during(23, 0.2, 0.8):
        O["expr"] = "surprise"
    if S(24) - 0.2 <= T <= E(26) + 0.4:
        B["expr"] = O["expr"] = I["expr"] = "happy"
    if during(24, 0.1, 0.4):
        B.update(point=(top[0] + 60, top[1] - 20), amt=ramp(S(24)))
    if T >= S(27) - 0.2:
        B["expr"] = O["expr"] = I["expr"] = "happy"
        hop = (T - S(27)) / 0.55
        if 0 <= hop <= 1:
            O["jump"] = 42 * math.sin(math.pi * hop)
    if during(28, 0.1, 0.3):
        O.update(point=(FOOD_XS[0], SOIL_Y - 30), amt=ramp(S(28)))
    if during(29, 0.2, 0.4):
        I["expr"] = "surprise"
    if during(33, 0.1, 0.5):
        I["expr"] = "surprise"
    return {"B": B, "O": O, "I": I}


# ---------------------------------------------------------------- cards
def card(ctx, x, y, w, h, a, col="#FFFFFF", op=0.95):
    rig.soft_shadow(ctx, x + w / 2, y + h + 6, w * 0.5, 16, 0.18 * a)
    rrect(ctx, x, y, w, h, 40, col, op * a)


def tick(ctx, x, y, a, col=GREEN):
    ellipse(ctx, x, y, 36, 36, col, a)
    ctx.set_line_width(9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    src(ctx, "#FFFFFF", a)
    ctx.move_to(x - 16, y)
    ctx.line_to(x - 4, y + 13)
    ctx.line_to(x + 18, y - 13)
    ctx.stroke()


def tick_box(ctx, x0, y0, w, h, pk):
    ctx.set_line_width(10)
    src(ctx, GREEN, pk)
    rrect_path(ctx, x0, y0, w, h, 40)
    ctx.stroke()
    tick(ctx, x0 + w - 56, y0 + 60, pk)


def chip(ctx, s, x, y, col, a, w=150, h=84, size=54):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 28, col, a)
    text(ctx, s, x, y, size, "#FFFFFF", a)


def arrow(ctx, x, y0, y1, a, col=INK):
    """Fat arrow from y0 to y1 (up or down)."""
    if a <= 0:
        return
    ctx.set_line_width(12)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    src(ctx, col, a)
    ctx.move_to(x, y0)
    ctx.line_to(x, y1)
    ctx.stroke()
    d = 1 if y1 > y0 else -1
    ctx.move_to(x - 26, y1 - d * 26)
    ctx.line_to(x, y1 + d * 6)
    ctx.line_to(x + 26, y1 - d * 26)
    ctx.stroke()


def mini_box(ctx, x, y, a, open_=False):
    rrect(ctx, x - 70, y - 40, 140, 70, 14, "#6E9FC4", a)
    if open_:
        rrect(ctx, x - 74, y - 100, 148, 56, 12, "#A9C7DC", a)
    else:
        rrect(ctx, x - 74, y - 52, 148, 20, 8, "#5E8FB4", a)


def pause_ring(ctx, ep, T, a):
    S, E = ep.s, ep.e
    g0, g1 = E(17) + 0.2, E(17) + 4.9
    ra = a * window(T, S(17), S(18) + 0.3, 0.3, 0.4)
    if ra <= 0:
        return
    cx, cy = W / 2, 520
    ellipse(ctx, cx, cy, 52, 52, "#FFFFFF", 0.95 * ra)
    ctx.set_line_width(10)
    src(ctx, "#E3D6BF", ra)
    ctx.arc(cx, cy, 38, 0, 2 * math.pi)
    ctx.stroke()
    f = R.clamp((T - g0) / (g1 - g0))
    if f > 0:
        src(ctx, "#F2C85B", ra)
        ctx.arc(cx, cy, 38, -math.pi / 2, -math.pi / 2 + 2 * math.pi * f)
        ctx.stroke()
    if f >= 1:
        ctx.set_line_width(7)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        src(ctx, GREEN, ra)
        ctx.move_to(cx - 16, cy)
        ctx.line_to(cx - 4, cy + 12)
        ctx.line_to(cx + 18, cy - 14)
        ctx.stroke()


def cards(ctx, ep, T):
    S, E = ep.s, ep.e
    # Today's case title (read word for word)
    a = window(T, S(3) - 0.3, E(3) + 0.9)
    if a > 0:
        card(ctx, 70, 140, 940, 420, a)
        rrect(ctx, 120, 184, 60, 46, 8, OCHRE, a)
        rrect(ctx, 120, 176, 28, 14, 5, OCHRE, a)
        text(ctx, "Today's case", 560, 210, 46, "#9C7429", a)
        word2(ctx, (("How do ", INK), ("un", OCHRE), (", ", INK), ("re", SAGE)), W / 2, 360, 78, a)
        word2(ctx, (("and ", INK), ("dis", PURPLE), (" change words?", INK)), W / 2, 460, 70, a)
    # prefixes: at the front; footy boots tie, untie, retie; what un, dis and re mean
    a = window(T, S(4) - 0.2, E(9) + 0.9)
    if a > 0:
        card(ctx, 70, 140, 940, 420, a)
        text(ctx, "Prefixes", W / 2, 200, 56, "#9C7429", a)
        b = a * prog(T, S(5), S(5) + 0.4)
        word2(ctx, (("un", OCHRE), (" + pack = ", INK), ("un", OCHRE), ("pack", INK)), W / 2, 305, 64, b)
        b = a * prog(T, word_t(ep, 7, 5, 8), word_t(ep, 7, 5, 8) + 0.3)
        word2(ctx, (("tie", INK),), 250, 405, 62, b)
        b = a * prog(T, word_t(ep, 7, 6, 8), word_t(ep, 7, 6, 8) + 0.3)
        word2(ctx, (("un", OCHRE), ("tie", INK)), W / 2, 405, 62, b)
        b = a * prog(T, word_t(ep, 7, 7, 8), word_t(ep, 7, 7, 8) + 0.3)
        word2(ctx, (("re", SAGE), ("tie", INK)), 830, 405, 62, b)
        dim = 1 - 0.55 * prog(T, S(8) - 0.2, S(8) + 0.2)
        if dim < 1:
            rrect(ctx, 130, 350, 820, 80, 30, "#FFFFFF", (1 - dim) * a)
        b = a * prog(T, S(8), S(8) + 0.4)
        chip(ctx, "un", 180, 490, OCHRE, b, w=120, h=70, size=44)
        chip(ctx, "dis", 320, 490, PURPLE, b, w=130, h=70, size=44)
        text(ctx, "= not", 480, 490, 44, INK, b)
        b = a * prog(T, S(9), S(9) + 0.4)
        chip(ctx, "re", 680, 490, SAGE, b, w=120, h=70, size=44)
        text(ctx, "= again", 850, 490, 44, INK, b)
    # A or B
    aA = window(T, S(15) - 0.2, E(22) + 0.6)
    if aA > 0:
        aA2 = aA * prog(T, S(15) - 0.2, S(15) + 0.2)
        aB = aA * prog(T, S(16) - 0.2, S(16) + 0.2)
        picked = prog(T, S(22) + 0.1, S(22) + 0.5)
        aA2 = aA2 * (1 - 0.5 * picked)
        card(ctx, 70, 150, 450, 300, aA2)
        ellipse(ctx, 134, 210, 38, 38, OCHRE, aA2)
        text(ctx, "A", 134, 212, 48, "#FFFFFF", aA2)
        mini_box(ctx, 300, 330, aA2)
        arrow(ctx, 420, 240, 320, aA2)
        text(ctx, "Put more in", 295, 400, 50, INK, aA2)
        card(ctx, 560, 150, 450, 300, aB)
        ellipse(ctx, 624, 210, 38, 38, SAGE, aB)
        text(ctx, "B", 624, 212, 48, "#FFFFFF", aB)
        mini_box(ctx, 785, 330, aB, open_=True)
        arrow(ctx, 905, 320, 230, aB)
        text(ctx, "Take things out", 785, 400, 46, INK, aB)
        if picked > 0:
            tick_box(ctx, 560, 150, 450, 300, picked * aB)
        pause_ring(ctx, ep, T, aA)
        # the word under test: cover the prefix, then put it back
        wa = aA * window(T, S(18) - 0.1, E(22) + 0.3)
        if wa > 0:
            rrect(ctx, 340, 470, 400, 110, 40, "#FFFFFF", 0.95 * wa)
            word2(ctx, (("un", OCHRE), ("pack", INK)), W / 2, 545, 64, wa)
            cov = ease(prog(T, word_t(ep, 18, 1, 7), word_t(ep, 18, 1, 7) + 0.4)) * \
                (1 - ease(prog(T, word_t(ep, 20, 2, 7), word_t(ep, 20, 2, 7) + 0.4)))
            if cov > 0:
                ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
                ctx.set_font_size(64)
                wu = ctx.text_extents("un")[4]
                wt = ctx.text_extents("unpack")[4]
                x0 = W / 2 - wt / 2
                rrect(ctx, x0 - 10, 490, wu + 20, 74, 14, "#E8D49A", wa * cov)
    # recap
    ra = window(T, S(30) - 0.3, S(33) - 0.1, 0.5, 0.5)
    if ra > 0:
        card(ctx, 30, 130, 1020, 1010, ra, "#FBF6EC", 1.0)
        rrect(ctx, 300, 160, 480, 110, 50, OCHRE, ra)
        text(ctx, "Remember", W / 2, 215, 62, "#FFFFFF", ra)
        r1 = ra * prog(T, S(30) + 0.3, S(30) + 0.9)
        rrect(ctx, 100, 300, 880, 340, 36, "#FFFFFF", 0.95 * r1)
        chip(ctx, "un", 350, 400, OCHRE, r1)
        chip(ctx, "re", 540, 400, SAGE, r1)
        chip(ctx, "dis", 730, 400, PURPLE, r1)
        text(ctx, "A prefix at the front", W / 2, 525, 56, INK, r1)
        text(ctx, "changes the meaning.", W / 2, 595, 56, INK, r1)
        r2 = ra * prog(T, S(32), S(32) + 0.6)
        rrect(ctx, 100, 670, 880, 340, 36, "#FFFFFF", 0.95 * r2)
        text(ctx, "Try it at home:", W / 2, 730, 50, "#9C7429", r2)
        text(ctx, "Tie a shoelace.", W / 2, 810, 54, INK, r2)
        word2(ctx, (("Un", OCHRE), ("tie it. ", INK), ("Re", SAGE), ("tie it!", INK)), W / 2, 900, 54, r2)
    # teaser
    ta = window(T, S(33) - 0.1, ep.total - 1.0, 0.4, 0.5)
    if ta > 0:
        card(ctx, 140, 170, 800, 460, ta)
        rrect(ctx, 330, 200, 420, 100, 46, SAGE, ta)
        text(ctx, "Next case", W / 2, 250, 54, "#FFFFFF", ta)
        for k_, (w_, col) in enumerate((("cat", OCHRE), ("hat", SAGE), ("mat", PURPLE))):
            chip(ctx, w_, W / 2 + (k_ - 1) * 220, 420, col, ta, w=180, h=110, size=66)
        text(ctx, "rhyming pairs", W / 2, 565, 50, INK, ta)

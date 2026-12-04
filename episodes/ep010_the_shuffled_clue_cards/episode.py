"""Episode 010: The shuffled clue cards (Years 1 to 2, Maths, Representing whole numbers:
ordering two-digit numbers).

Setting: the school library reading rug, morning. Pip made a treasure hunt with four clue
cards (15, 18, 23 and 31). They fell off the noticeboard and lie shuffled on the rug. In
order means smallest to biggest, like ticket numbers at the deli. Otto looks at the ones
and puts 31 first ("one is smallest!"). Test: look at the tens first: 15 and 18 have one
ten, 23 has two, 31 has three; five is less than eight, so 15, 18, 23, 31. Second proof:
find each number on a number line from 10 to 40. Funny moment: the last clue says the
treasure is tidy-up time.

True sizes (K = 16 px per cm): squirrel sitting 20 cm, hedgehog 12 cm tall and 20 cm long.
Clue cards are 6 x 4 inch index cards (15.2 x 10.2 cm), drawn 160 x 240 px. A deli ticket
is about 5 cm wide (shown enlarged as a picture on a card).
"""
import math

import cairo

import render as R
import rig14 as rig
from render import W, INK, OCHRE, SAGE, ellipse, rrect, text, src, prog, lerp, ease, sparkles, NOW
import kit
from kit import Line

K = 16.0                       # px per cm
SQ_S = K / 10.4                # squirrel scale (20 cm sitting)
BR_S = 0.95 * K / 10.4         # hedgehog scale (12 cm tall, 20 cm long)
NEAR = 1.0
FEET = 1690
OTTO_X, BR_X, IVY_X = 215, 540, 865
GREEN = "#6E8460"
RUG = (540, 1040)              # middle of the round reading rug
CARD_W, CARD_H = 160, 240      # 6 x 4 inch index card
CARD_Y = 1000
SLOTS = [240, 440, 640, 840]
NUMS = [15, 18, 23, 31]
START = {23: (250, 985, -0.16), 31: (452, 1022, 0.10), 15: (628, 975, -0.05), 18: (842, 1015, 0.14)}
OTTO_ORDER = [31, 23, 15, 18]  # Otto sorts by the ones
LINE_Y = 1255                  # number line 10 to 40
NL_X0, NL_X1 = 120, 960


def nl_x(n):
    return NL_X0 + (n - 10) / 30 * (NL_X1 - NL_X0)


CASE_NO = 10
RULE = "Look at the tens first."
SETTING = "the school library"
SENTENCE_LIMIT = 8

LINES = [
    Line("B", "Case open!", gap=0.4),                                          # 0
    Line("O", "Oh no! Pip's clue cards got shuffled!", gap=0.6),               # 1
    Line("I", "Now we can't find the treasure.", gap=0.7),                     # 2
    Line("N", "Today's case: the shuffled clue cards.", gap=0.7),              # 3
    Line("N", "In order means smallest to biggest.", gap=0.7),                 # 4
    Line("N", "Like ticket numbers at the deli.", gap=1.0),                    # 5
    Line("N", "Pip's treasure hunt has four clue cards.", gap=0.6),            # 6
    Line("N", "Which card comes first?", gap=0.8),                             # 7
    Line("O", "Easy! One is smallest. Thirty-one goes first!", gap=0.6),       # 8
    Line("I", "Hmm. Thirty-one sounds like a big number.", gap=0.6),           # 9
    Line("O", "But one is the smallest!", gap=0.8),                            # 10
    Line("B", "Let's not guess. Let's test.", gap=0.8),                        # 11
    Line("B", "Point to the card you think is smallest.", gap=3.5),            # 12
    Line("B", "Which card should go first?", gap=0.8),                         # 13
    Line("N", "A. Fifteen first.", gap=0.6),                                   # 14
    Line("N", "B. Thirty-one first.", gap=0.6),                                # 15
    Line("N", "Pause and think.", gap=5.0),                                    # 16
    Line("N", "Look at the tens first.", gap=1.0),                             # 17
    Line("N", "Fifteen and eighteen have one ten.", gap=0.8),                  # 18
    Line("N", "Twenty-three has two. Thirty-one has three.", gap=0.8),         # 19
    Line("N", "Five is less than eight. So fifteen first.", gap=1.0),          # 20
    Line("N", "It's A! Fifteen first.", gap=0.6),                              # 21
    Line("O", "Oh! I looked at the ones first!", gap=0.8),                     # 22
    Line("B", "Let's check another way.", gap=0.6),                            # 23
    Line("N", "Find each number on the number line.", gap=0.6),                # 24
    Line("N", "Fifteen, eighteen, twenty-three, thirty-one.", gap=0.8),        # 25
    Line("I", "Smallest to biggest! Same order!", gap=0.8),                    # 26
    Line("B", "Case solved!", gap=1.9),                                        # 27
    Line("O", "The last clue says... tidy-up time!", gap=0.6),                 # 28
    Line("I", "Ha! Pip is very sneaky.", gap=0.8),                             # 29
    Line("N", "Remember. Look at the tens first.", gap=0.9),                   # 30
    Line("N", "Say it with me. Look at the tens first.", gap=2.2),             # 31
    Line("N", "Try it at home. Put family ages in order.", gap=0.9),           # 32
    Line("N", "Next case: the fair test.", gap=0.6),                           # 33
]

STRIP_HIDDEN = {3, 27, 30}
CHILD_TURN = 31
STAMP_LINE = 27
OPEN_LINE = 0
CUT = [(0, 3), (8, 10), (17, 22), (27, 27), (31, 31), (33, 33)]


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


PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)],
        4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
        6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}


def dice(ctx, x, y, s, n, a=1.0):
    """A dice face (picture on a card); (x, y) is its middle, s its width."""
    if a <= 0:
        return
    rig.soft_shadow(ctx, x + 4, y + s / 2, s * 0.45, s * 0.06, 0.16 * a)
    rrect(ctx, x - s / 2, y - s / 2, s, s, s * 0.18, "#D9CDB8", a)
    rrect(ctx, x - s / 2 + 4, y - s / 2 + 4, s - 8, s - 8, s * 0.16, "#FFFFFF", a)
    for px, py in PIPS[n]:
        ellipse(ctx, x + px * s * 0.27, y + py * s * 0.27, s * 0.09, s * 0.09, INK, a)


def clue_card(ctx, x, y, n, a=1.0, rot=0.0, sc=1.0, tens=0.0):
    """A 6 x 4 inch clue card standing portrait; tens > 0 colours the tens digit ochre."""
    if a <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(sc, sc)
    w, h = CARD_W, CARD_H
    rig.soft_shadow(ctx, 6, h / 2 + 4, w * 0.48, 12, 0.20 * a)
    rrect(ctx, -w / 2, -h / 2, w, h, 12, "#FBF1DC", a)
    ctx.set_line_width(4)
    src(ctx, "#D9C49A", a)
    ctx.rectangle(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24)
    ctx.stroke()
    # little paw print at the top: it's one of Pip's clues
    ellipse(ctx, 0, -h / 2 + 46, 13, 11, "#C9A97A", a)
    for dx, dy in ((-15, -14), (-5, -22), (5, -22), (15, -14)):
        ellipse(ctx, dx, -h / 2 + 46 + dy, 5, 5, "#C9A97A", a)
    t, o = str(n)[0], str(n)[1]
    col = "#C98A1E" if tens > 0.5 else INK
    letter(ctx, t, -26, 40, 92, INK, a * (1 - tens))
    letter(ctx, t, -26, 40, 92, "#C98A1E", a * tens)
    letter(ctx, o, 28, 40, 92, INK, a)
    if tens > 0:
        rrect(ctx, -56, 52, 60, 8, 4, "#C98A1E", a * tens)
    ctx.restore()


def deli_ticket(ctx, x, y, n, a=1.0):
    """A deli queue ticket (picture on a card)."""
    if a <= 0:
        return
    rig.soft_shadow(ctx, x + 3, y + 48, 66, 8, 0.14 * a)
    rrect(ctx, x - 70, y - 46, 140, 92, 10, "#FFFFFF", a)
    rrect(ctx, x - 70, y - 46, 140, 22, 10, "#D9634F", a)
    letter(ctx, str(n), x, y + 32, 50, INK, a)


# ---------------------------------------------------------------- background
def library(ctx, T, ep):
    """School library: a window, bookshelves, a noticeboard and a round reading rug."""
    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgb(0, *R.rgb("#F1E6D2"))
    g.add_color_stop_rgb(1, *R.rgb("#E9DBC2"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 700)
    ctx.fill()
    # window with morning sky (left)
    rrect(ctx, 50, 120, 250, 330, 14, "#B89A76")
    rrect(ctx, 66, 136, 218, 298, 8, "#CFE4EE")
    ellipse(ctx, 230, 200, 34, 34, "#FFF4D6", 0.9)
    drift = NOW[0] * 4
    ellipse(ctx, 66 + (90 + drift) % 220, 300, 50, 14, "#FFFFFF", 0.8)
    rrect(ctx, 172, 136, 6, 298, 0, "#B89A76")
    rrect(ctx, 66, 282, 218, 6, 0, "#B89A76")
    # cork noticeboard with four empty pins (middle)
    rrect(ctx, 360, 150, 360, 250, 12, "#8E6F52")
    rrect(ctx, 374, 164, 332, 222, 8, "#C9A274")
    for k in range(4):
        ellipse(ctx, 418 + k * 82, 230, 9, 9, "#D9634F")
        ellipse(ctx, 415 + k * 82, 227, 3, 3, "#FFFFFF", 0.7)
    # bookshelf (right)
    rrect(ctx, 770, 110, 270, 560, 10, "#9C7B5B")
    cols = ["#6E8460", "#C9473F", "#E1B54F", "#5F7FA0", "#B07A9E", "#D98B4F", "#7FA3A0"]
    for r_ in range(4):
        y0 = 130 + r_ * 134
        rrect(ctx, 786, y0, 238, 116, 4, "#7B5E44")
        x = 794
        k = r_ * 3
        while x < 1010:
            bw = 18 + (k * 7) % 14
            bh = 80 + (k * 13) % 30
            rrect(ctx, x, y0 + 116 - bh, bw, bh, 3, cols[k % len(cols)])
            x += bw + 3
            k += 1
    # low shelf with picture books (left, under the window)
    rrect(ctx, 40, 500, 300, 170, 10, "#9C7B5B")
    rrect(ctx, 54, 514, 272, 142, 4, "#7B5E44")
    for k in range(9):
        rrect(ctx, 62 + k * 29, 560 - (k % 3) * 8, 24, 96 + (k % 3) * 8, 3, cols[(k + 2) % len(cols)])
    # carpet floor
    g = cairo.LinearGradient(0, 680, 0, 1920)
    g.add_color_stop_rgb(0, *R.rgb("#9FB0B8"))
    g.add_color_stop_rgb(1, *R.rgb("#8A9CA5"))
    ctx.set_source(g)
    ctx.rectangle(0, 680, W, 1240)
    ctx.fill()
    rrect(ctx, 0, 676, W, 10, 0, "#B59E84")
    # round reading rug
    x, y = RUG
    ellipse(ctx, x, y + 8, 500, 250, "#6F7F87", 0.35)
    ellipse(ctx, x, y, 500, 245, "#E3C98F")
    ellipse(ctx, x, y, 440, 212, "#F0DCAE")
    ctx.set_line_width(6)
    src(ctx, "#D9B873")
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.48)
    ctx.arc(0, 0, 470, 0, 2 * math.pi)
    ctx.restore()
    ctx.stroke()


# ---------------------------------------------------------------- the clue cards
def word_t(ep, i, j, n):
    s, e = ep.s(i), ep.e(i)
    return s + (j + 0.25) / n * (e - s)


def card_place(ep, T, n):
    """Where card n lies at time T: shuffled, then Otto's order, then smallest to biggest."""
    S, E = ep.s, ep.e
    x0, y0, r0 = START[n]
    x1 = SLOTS[OTTO_ORDER.index(n)]
    x2 = SLOTS[NUMS.index(n)]
    t1 = S(8) + 0.6
    t2 = S(21) + 0.4
    if T < t1:
        return x0, y0, r0
    if T < t2:
        p = ease(prog(T, t1, t1 + 1.2))
        return lerp(x0, x1, p), lerp(y0, CARD_Y, p) - 40 * math.sin(math.pi * p), lerp(r0, 0, p)
    p = ease(prog(T, t2, t2 + 1.2))
    return lerp(x1, x2, p), CARD_Y - 40 * math.sin(math.pi * p), 0.0


def tens_on(ep, T, n):
    """The tens digit lights up while the narrator talks about it."""
    S, E = ep.s, ep.e
    if S(17) - 0.1 <= T <= E(21) + 0.6:
        if n in (15, 18):
            return prog(T, S(18), S(18) + 0.3) if T < S(19) else 1.0
        if n == 23:
            return prog(T, word_t(ep, 19, 0, 6), word_t(ep, 19, 0, 6) + 0.3)
        return prog(T, word_t(ep, 19, 4, 6), word_t(ep, 19, 4, 6) + 0.3)
    return 0.0


def number_line(ctx, ep, T):
    """Second proof: a number line from 10 to 40 with a dot for each card."""
    S, E = ep.s, ep.e
    a = window(T, S(24) - 0.2, E(26) + 0.8)
    if a <= 0:
        return
    rrect(ctx, NL_X0 - 40, LINE_Y - 64, NL_X1 - NL_X0 + 80, 128, 24, "#FFFFFF", 0.92 * a)
    ctx.set_line_width(6)
    src(ctx, INK, a)
    ctx.move_to(NL_X0, LINE_Y)
    ctx.line_to(NL_X1, LINE_Y)
    ctx.stroke()
    for v in range(10, 41):
        big = v % 10 == 0
        ctx.set_line_width(4 if big else 2)
        src(ctx, INK, a * (1 if big else 0.5))
        ctx.move_to(nl_x(v), LINE_Y - (18 if big else 9))
        ctx.line_to(nl_x(v), LINE_Y + (18 if big else 9))
        ctx.stroke()
        if big:
            letter(ctx, str(v), nl_x(v), LINE_Y + 54, 36, "#7A6A58", a)
    for k, n in enumerate(NUMS):
        t = word_t(ep, 25, k, 4)
        b = a * prog(T, t, t + 0.25)
        ellipse(ctx, nl_x(n), LINE_Y, 13, 13, "#C98A1E", b)
        badge(ctx, nl_x(n), LINE_Y - 40, str(n), b, GREEN, r=24)


# ---------------------------------------------------------------- scene
def scene(ctx, ep, T):
    library(ctx, T, ep)
    for n in sorted(NUMS, key=lambda m: 0 if T < ep.s(8) else 1):
        x, y, r = card_place(ep, T, n)
        clue_card(ctx, x, y, n, 1.0, r, tens=tens_on(ep, T, n))
    number_line(ctx, ep, T)
    rig.squirrel(ctx, OTTO_X, FEET, SQ_S, OCHRE, f=1, seed=2.0)
    rig.bramble(ctx, BR_X, FEET, BR_S, f=1)
    rig.squirrel(ctx, IVY_X, FEET, SQ_S, SAGE, f=-1, seed=0.7)


# ---------------------------------------------------------------- cues, poses, foley
def cues(ep):
    return [
        ("ring", ep.s(1) - 0.1, ep.e(2) + 0.5, RUG[0], CARD_Y, 450, 200),
        ("zoom", ep.s(8) - 0.2, ep.e(10) + 0.5, 540, 1150, 1.1),
        ("ring", ep.s(12) - 0.1, ep.e(12) + 3.8, RUG[0], CARD_Y, 450, 200),
        ("ring", ep.s(18) - 0.1, ep.e(18) + 0.4, 740, CARD_Y, 200, 150),
        ("ring", ep.s(19) - 0.1, ep.e(19) + 0.4, 340, CARD_Y, 200, 150),
        ("ring", ep.s(22) - 0.1, ep.e(22) + 0.6, RUG[0], CARD_Y, 450, 200),
        ("zoom", ep.s(28) - 0.4, ep.e(29) + 0.6, 540, 1300, 1.12),
    ]


def foley(ep):
    S = ep.s
    out = [("whoosh", S(3) - 0.3), ("whoosh", S(4) - 0.3), ("whoosh", S(14) - 0.3)]
    out += [("step", S(8) + 0.6), ("step", S(21) + 0.4)]
    out += [("pop", word_t(ep, 25, k, 4)) for k in range(4)]
    out.append(("step", S(27) + 0.5))
    out.append(("whoosh", S(28) - 0.3))
    return out


def poses(ep, T):
    S, E = ep.s, ep.e

    def during(i, pre=0.2, post=0.6):
        return S(i) - pre <= T <= E(i) + post

    def ramp(t0):
        return prog(T, t0, t0 + 0.5)

    B = {"face": 1}
    O = {"face": 1}
    I = {"face": -1}
    if T < S(3):
        O["expr"] = I["expr"] = "sad"
    if during(1, 0.1, 0.3):
        O.update(point=(380, 1060), amt=ramp(S(1)))
    if during(2, 0.1, 0.4):
        I.update(point=(700, 1060), amt=ramp(S(2)))
    if S(8) - 0.3 <= T <= E(8) + 0.4:
        O.update(expr="happy", point=(300, 1080), amt=ramp(S(8) - 0.3))
    if during(9, 0.2, 0.4):
        I.update(expr="think", point=(720, 1060), amt=ramp(S(9) - 0.2))
    if during(10, 0.2, 0.6):
        O["expr"] = "think"
    if S(11) - 0.2 <= T <= E(12) + 3.8:
        B["expr"] = "think" if T < S(12) else "happy"
    if S(12) - 0.1 <= T <= E(12) + 3.6:
        B.update(point=(640, 1090), amt=ramp(S(12) - 0.1))
    if S(13) <= T <= S(17):
        O["expr"] = I["expr"] = "think"
    if during(17, 0.2, 0.6):
        B["expr"] = "think"
    if S(18) - 0.1 <= T <= E(20) + 0.4:
        B.update(expr="happy", point=(640, 1090), amt=ramp(S(18) - 0.1))
    if during(21, 0.2, 0.3):
        I["expr"] = "happy"
    if during(22, 0.2, 0.8):
        O["expr"] = "surprise"
        O["scratch"] = prog(T, S(22) - 0.1, S(22) + 0.4) * (1 - prog(T, E(22) + 0.3, E(22) + 0.8))
    if S(23) - 0.2 <= T <= E(26) + 0.4:
        B["expr"] = "think" if T < S(26) else "happy"
        O["expr"] = I["expr"] = "think" if T < S(26) else "happy"
    if T >= S(27) - 0.2:
        B["expr"] = O["expr"] = I["expr"] = "happy"
        hop = (T - S(27)) / 0.55
        if 0 <= hop <= 1:
            O["jump"] = 42 * math.sin(math.pi * hop)
    if S(28) - 0.3 <= T <= E(28) + 0.4:
        O["expr"] = "surprise"
    if during(33, 0.1, 0.5):
        I["expr"] = "surprise"
    return {"B": B, "O": O, "I": I}


# ---------------------------------------------------------------- cards
def word_chip(ctx, s, x, y, a, col=INK, bg="#FFFFFF", size=46):
    w = 40 + 0.56 * size * len(s)
    rrect(ctx, x - w / 2, y - 36, w, 72, 36, bg, 0.97 * a)
    text(ctx, s, x, y + 1, size, col, a)



def card(ctx, x, y, w, h, a, col="#FFFFFF", op=0.95):
    rig.soft_shadow(ctx, x + w / 2, y + h + 6, w * 0.5, 16, 0.18 * a)
    rrect(ctx, x, y, w, h, 40, col, op * a)


def window(T, s, e, fin=0.35, fout=0.4):
    return prog(T, s, s + fin) * (1 - prog(T, e - fout, e))


def tick_box(ctx, x0, y0, w, h, pk):
    ctx.set_line_width(10)
    src(ctx, GREEN, pk)
    ctx.new_sub_path()
    r = 40
    ctx.arc(x0 + w - r, y0 + r, r, -math.pi / 2, 0)
    ctx.arc(x0 + w - r, y0 + h - r, r, 0, math.pi / 2)
    ctx.arc(x0 + r, y0 + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()
    ctx.stroke()
    ellipse(ctx, x0 + w - 56, y0 + 60, 36, 36, GREEN, pk)
    ctx.set_line_width(9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    src(ctx, "#FFFFFF", pk)
    ctx.move_to(x0 + w - 72, y0 + 60)
    ctx.line_to(x0 + w - 60, y0 + 73)
    ctx.line_to(x0 + w - 38, y0 + 47)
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
        for k, s_ in enumerate(("The shuffled", "clue cards")):
            text(ctx, s_, W / 2, 330 + k * 92, 68, INK, a)
    # in order: smallest to biggest, like deli tickets
    a = window(T, S(4) - 0.2, E(5) + 0.9)
    if a > 0:
        card(ctx, 70, 140, 940, 420, a)
        text(ctx, "In order =", W / 2, 206, 50, "#9C7429", a)
        text(ctx, "smallest to biggest", W / 2, 268, 50, "#9C7429", a)
        b = a * prog(T, S(5) - 0.2, S(5) + 0.3)
        for k, n in enumerate((41, 42, 43)):
            deli_ticket(ctx, W / 2 - 190 + k * 190, 420, n, b)
    # A or B
    aA = window(T, S(14) - 0.2, E(21) + 0.6)
    if aA > 0:
        aA2 = aA * prog(T, S(14) - 0.2, S(14) + 0.2)
        aB = aA * prog(T, S(15) - 0.2, S(15) + 0.2)
        d = E(21) - S(21)
        picked = prog(T, S(21) + 0.2 * d, S(21) + 0.2 * d + 0.4)
        ak = aA2
        aB = aB * (1 - 0.5 * picked)
        card(ctx, 70, 150, 450, 300, aA2)
        ellipse(ctx, 134, 210, 38, 38, OCHRE, ak)
        text(ctx, "A", 134, 212, 48, "#FFFFFF", ak)
        text(ctx, "15 first", 295, 320, 76, INK, ak)
        card(ctx, 560, 150, 450, 300, aB)
        ellipse(ctx, 624, 210, 38, 38, SAGE, aB)
        text(ctx, "B", 624, 212, 48, "#FFFFFF", aB)
        text(ctx, "31 first", 785, 320, 76, INK, aB)
        if picked > 0:
            tick_box(ctx, 70, 150, 450, 300, picked * aA2)
        g0, g1 = E(16) + 0.2, E(16) + 4.9
        ra = aA * window(T, S(16), S(17) + 0.3, 0.3, 0.4)
        if ra > 0:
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
    # the last clue (funny moment)
    fa = window(T, S(28) - 0.2, E(29) + 0.6)
    if fa > 0:
        card(ctx, 190, 170, 700, 360, fa, "#FBF1DC", 1.0)
        text(ctx, "Clue 31", W / 2, 240, 46, "#9C7429", fa)
        fb = fa * prog(T, word_t(ep, 28, 3, 6), word_t(ep, 28, 3, 6) + 0.3)
        text(ctx, "The treasure is...", W / 2, 330, 54, INK, fa)
        text(ctx, "tidy-up time!", W / 2, 430, 66, INK, fb)
    # recap
    ra = window(T, S(30) - 0.3, S(33) - 0.1, 0.5, 0.5)
    if ra > 0:
        card(ctx, 30, 130, 1020, 1010, ra, "#FBF6EC", 1.0)
        rrect(ctx, 300, 160, 480, 110, 50, OCHRE, ra)
        text(ctx, "Remember", W / 2, 215, 62, "#FFFFFF", ra)
        r1 = ra * prog(T, S(30) + 0.3, S(30) + 0.9)
        rrect(ctx, 100, 300, 880, 320, 36, "#FFFFFF", 0.95 * r1)
        ctx.push_group()
        for k, n in enumerate(NUMS):
            clue_card(ctx, W / 2 - 270 + k * 180, 412, n, 1.0, 0.0, sc=0.6, tens=1.0)
        text(ctx, "Look at the tens first.", W / 2, 560, 58, INK)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(r1)
        r2 = ra * prog(T, S(32), S(32) + 0.6)
        rrect(ctx, 100, 650, 880, 350, 36, "#FFFFFF", 0.95 * r2)
        text(ctx, "Try it at home:", W / 2, 712, 50, "#9C7429", r2)
        text(ctx, "Put family ages in order.", W / 2, 790, 54, INK, r2)
        for k, n in enumerate((41, 38, 67, 35)):
            badge(ctx, W / 2 - 240 + k * 160, 905, str(n), r2, INK, r=46)
    # teaser
    ta = window(T, S(33) - 0.1, ep.total - 1.0, 0.4, 0.5)
    if ta > 0:
        card(ctx, 140, 170, 800, 460, ta)
        rrect(ctx, 330, 200, 420, 100, 46, SAGE, ta)
        text(ctx, "Next case", W / 2, 250, 54, "#FFFFFF", ta)
        paper_plane(ctx, W / 2 - 140, 430, ta, -0.15)
        paper_plane(ctx, W / 2 + 140, 430, ta, -0.15)
        text(ctx, "The fair test", W / 2, 580, 50, INK, ta)


def paper_plane(ctx, x, y, a, rot):
    """Teaser picture: two same paper planes (the next case is a fair test)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    for pts, col in ((((-90, 10), (100, -20), (-40, 40)), "#FFFFFF"), (((-90, 10), (100, -20), (-30, -40)), "#E8EEF2"),
                     (((-40, 40), (100, -20), (-20, 60)), "#D3DDE4")):
        ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path()
        src(ctx, col, a)
        ctx.fill_preserve()
        ctx.set_line_width(3)
        src(ctx, "#9AA9B3", a)
        ctx.stroke()
    ctx.restore()

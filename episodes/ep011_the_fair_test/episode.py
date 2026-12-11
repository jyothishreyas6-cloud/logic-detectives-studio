"""Episode 011: The fair test (Years 3 to 4, Science and Technology, Observations and
questions spark curiosity: fair testing, changing only one thing at a time).

Setting: the school hall on Paper Plane Day, morning. Otto's plane flew furthest (6 m) and
Ivy's flew 3 m. Otto says the paperclip on its nose did it, but he also used bigger paper
and threw it super hard: three changes at once. A fair test is like a race at the school
carnival: everyone starts at the same line. Test A changes only the paperclip; test B
changes all three, so we can't tell which helped. It's A. Proof by measuring: two planes,
same paper, same fold, same start line, same gentle throw; only one has a paperclip. No
paperclip: 4 m. Paperclip: 5 m. Funny moment: Otto wants to test lucky socks and a cape
next ("One thing at a time, Otto!").

True sizes: squirrel sitting 20 cm, hedgehog 12 cm tall and 20 cm long (K = 16 px per cm,
foreground). The hall floor is drawn in perspective (600 px per metre at the camera plane,
shrinking with distance), so planes far down the hall are small. A dart folded from A4 is
about 28 cm long; from A5 about 20 cm. A standard paperclip is about 3 cm.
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

# hall floor perspective: d metres from the camera plane, u metres across (0 = lane middle)
Y_H, Y0, D0, S0 = 430, 1560, 2.5, 600
START_D = 0.6                  # the blue start line


def f_d(d):
    return D0 / (D0 + d)


def P(x_m, u, h=0.0):
    """Screen point x_m metres past the start line, u metres across, h metres up."""
    f = f_d(START_D + x_m)
    return 540 + u * S0 * f, Y_H + (Y0 - Y_H) * f - h * S0 * f, f


OTTO_PLANE = (6.0, 0.5, 0.28)      # x metres, u, length metres (A4 dart, paperclip)
IVY_PLANE = (3.0, -0.45, 0.20)     # A5 dart, no paperclip
TEST = [(-0.25, 4.0, False), (0.25, 5.0, True)]   # (u, lands at x metres, paperclip)


CASE_NO = 11
RULE = "A fair test changes only one thing."
SETTING = "the school hall on Paper Plane Day"
SENTENCE_LIMIT = 10

LINES = [
    Line("B", "Case open!", gap=0.4),                                          # 0
    Line("O", "Yes! My paperclip plane flew the furthest!", gap=0.6),          # 1
    Line("I", "Hey! That's not fair! You threw super hard!", gap=0.7),         # 2
    Line("N", "Today's case: the fair test.", gap=0.7),                        # 3
    Line("N", "Fair means the same for everyone.", gap=0.6),                   # 4
    Line("N", "It's like a race at the school carnival.", gap=0.6),            # 5
    Line("N", "Everyone starts at the same line.", gap=1.0),                   # 6
    Line("N", "Otto thinks paperclips make planes fly further.", gap=0.6),     # 7
    Line("O", "I added a paperclip. I used bigger paper.", gap=0.5),           # 8
    Line("O", "And I threw it super hard!", gap=0.6),                          # 9
    Line("I", "Hmm. So which one made it fly further?", gap=0.6),              # 10
    Line("O", "Um... all of them?", gap=0.8),                                  # 11
    Line("B", "Let's not guess. Let's test.", gap=0.8),                        # 12
    Line("B", "Show me with your fingers. How many things changed?", gap=3.5), # 13
    Line("B", "Which test is fair?", gap=0.8),                                 # 14
    Line("N", "A. Change only the paperclip.", gap=0.6),                       # 15
    Line("N", "B. Change all three things.", gap=0.6),                         # 16
    Line("N", "Pause and think.", gap=5.0),                                    # 17
    Line("N", "A fair test changes only one thing.", gap=1.0),                 # 18
    Line("N", "Test B changes three things. We can't tell which helped.", gap=0.8),  # 19
    Line("N", "Test A changes only the paperclip. So we can tell.", gap=1.0),  # 20
    Line("N", "It's A! Change only the paperclip.", gap=0.6),                  # 21
    Line("O", "Oh! My big throw might have helped too!", gap=0.8),             # 22
    Line("B", "Let's try test A. We'll measure.", gap=0.6),                    # 23
    Line("N", "Two planes. Same paper. Same fold.", gap=0.6),                  # 24
    Line("N", "Only one plane has a paperclip.", gap=0.6),                     # 25
    Line("N", "Same start line. Same gentle throw.", gap=3.4),                 # 26
    Line("N", "No paperclip: four metres. Paperclip: five metres.", gap=0.8),  # 27
    Line("I", "Only the paperclip changed. So the paperclip helped!", gap=0.8),  # 28
    Line("B", "Case solved!", gap=1.9),                                        # 29
    Line("O", "Next test: lucky socks and a cape!", gap=0.5),                  # 30
    Line("I", "One thing at a time, Otto!", gap=0.8),                          # 31
    Line("N", "Remember. A fair test changes only one thing.", gap=0.9),       # 32
    Line("N", "Say it with me. A fair test changes only one thing.", gap=2.2), # 33
    Line("N", "Try it at home. Fold two paper planes. Change only one thing.", gap=0.9),  # 34
    Line("N", "Next case: living or non-living?", gap=0.6),                    # 35
]

STRIP_HIDDEN = {3, 29, 32}
CHILD_TURN = 33
STAMP_LINE = 29
OPEN_LINE = 0
CUT = [(0, 3), (18, 21), (24, 29), (33, 33), (35, 35)]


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



def plane(ctx, x, y, L, a=1.0, clip=False, trim="#D9634F", rot=0.0):
    """A paper dart seen from behind and above, nose pointing down the hall (up the screen).
    (x, y) is the middle of the plane, L its drawn length in px."""
    if a <= 0 or L <= 2:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    h = L * 0.62                     # foreshortened length
    w = L * 0.30                     # half wingspan
    rig.soft_shadow(ctx, 0, h * 0.42, w * 1.05, h * 0.12, 0.18 * a)
    for pts, col in ((((0, -h / 2), (-w, h / 2), (0, h * 0.36)), "#FFFFFF"),
                     (((0, -h / 2), (w, h / 2), (0, h * 0.36)), "#E8EEF2")):
        ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path()
        src(ctx, col, a)
        ctx.fill_preserve()
        ctx.set_line_width(max(1.5, L * 0.02))
        src(ctx, "#9AA9B3", a)
        ctx.stroke()
    # coloured wing tips so each plane is easy to tell apart
    for s_ in (-1, 1):
        ctx.move_to(s_ * w, h / 2)
        ctx.line_to(s_ * w * 0.62, h / 2 - h * 0.18)
        ctx.line_to(s_ * w * 0.55, h / 2 - h * 0.02)
        ctx.close_path()
        src(ctx, trim, a)
        ctx.fill()
    # centre fold (keel)
    ctx.set_line_width(max(2, L * 0.03))
    src(ctx, "#B9C5CD", a)
    ctx.move_to(0, -h / 2)
    ctx.line_to(0, h * 0.42)
    ctx.stroke()
    if clip:                         # a 3 cm paperclip on the nose
        c = L * 3.0 / 28.0 * 1.4
        ctx.set_line_width(max(1.5, L * 0.025))
        src(ctx, "#7E8A92", a)
        rrect_path(ctx, -c * 0.22, -h / 2 - c * 0.08, c * 0.44, c, c * 0.22)
        ctx.stroke()
        rrect_path(ctx, -c * 0.12, -h / 2 + c * 0.08, c * 0.24, c * 0.66, c * 0.12)
        ctx.stroke()
    ctx.restore()


def rrect_path(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def plane_at(ctx, x_m, u, length, a=1.0, clip=False, trim="#D9634F", h=0.0, rot=0.0):
    x, y, f = P(x_m, u, h)
    plane(ctx, x, y - length * S0 * f * 0.2, length * S0 * f, a, clip, trim, rot)


def flag(ctx, x_m, u, label, col, a):
    """A little marker flag standing where a plane landed."""
    if a <= 0:
        return
    x, y, f = P(x_m, u)
    x += 60 * f / 0.35
    hgt = 150 * f / 0.35
    ctx.set_line_width(4)
    src(ctx, "#6B5A48", a)
    ctx.move_to(x, y)
    ctx.line_to(x, y - hgt)
    ctx.stroke()
    rrect(ctx, x, y - hgt, 112, 56, 10, col, a)
    text(ctx, label, x + 56, y - hgt + 29, 36, "#FFFFFF", a)


# ---------------------------------------------------------------- background
def hall(ctx, T, ep):
    """School hall: high windows, a Paper Plane Day banner, timber floor with distance tape."""
    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgb(0, *R.rgb("#EAE3D3"))
    g.add_color_stop_rgb(1, *R.rgb("#DCD2BE"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 700)
    ctx.fill()
    # high windows with morning light
    for k in range(3):
        x0 = 90 + k * 330
        rrect(ctx, x0, 70, 240, 200, 12, "#B49C7E")
        rrect(ctx, x0 + 12, 82, 216, 176, 8, "#CFE4EE")
        drift = (NOW[0] * 5 + k * 70) % 216
        ellipse(ctx, x0 + 12 + drift, 190, 40, 12, "#FFFFFF", 0.75)
        rrect(ctx, x0 + 117, 82, 6, 176, 0, "#B49C7E")
    # bunting
    cols = ["#D9634F", "#E1B54F", "#6E8460", "#5F7FA0"]
    for k in range(14):
        x0 = 20 + k * 76
        ctx.move_to(x0, 300)
        ctx.line_to(x0 + 60, 300)
        ctx.line_to(x0 + 30, 350)
        ctx.close_path()
        src(ctx, cols[k % 4], 0.9)
        ctx.fill()
    ctx.set_line_width(3)
    src(ctx, "#8E7A62")
    ctx.move_to(0, 300)
    ctx.line_to(W, 300)
    ctx.stroke()
    # banner
    rrect(ctx, 240, 380, 600, 120, 18, "#FBF1DC")
    rrect(ctx, 240, 380, 600, 120, 18, "#E1B54F", 0.0)
    text(ctx, "Paper Plane Day", 540, 442, 60, "#9C7429")
    # timber floor in perspective
    yb = Y_H + (Y0 - Y_H) * f_d(10.0)
    rrect(ctx, 0, yb - 14, W, 14, 0, "#9C8468")
    g = cairo.LinearGradient(0, yb, 0, 1920)
    g.add_color_stop_rgb(0, *R.rgb("#C79A66"))
    g.add_color_stop_rgb(1, *R.rgb("#D9AE78"))
    ctx.set_source(g)
    ctx.rectangle(0, yb, W, 1920 - yb)
    ctx.fill()
    ctx.set_line_width(2)
    src(ctx, "#B88A58", 0.7)
    for k in range(-12, 13):
        x_far = 540 + k * 0.45 * S0 * f_d(10.0)
        x_near = 540 + k * 0.45 * S0 * f_d(-1.6)
        ctx.move_to(x_far, yb)
        ctx.line_to(x_near, 1920)
        ctx.stroke()
    # blue start line
    xl, y, _ = P(0, -1.3)
    xr, _, _ = P(0, 1.3)
    ctx.set_line_width(14)
    src(ctx, "#4F7FB0")
    ctx.move_to(xl, y)
    ctx.line_to(xr, y)
    ctx.stroke()
    # distance tape every metre down the left of the lane
    for m in range(1, 7):
        x0, y, f = P(m, -1.05)
        x1, _, _ = P(m, -0.75)
        ctx.set_line_width(max(3, 12 * f))
        src(ctx, "#F3E7C9")
        ctx.move_to(x0, y)
        ctx.line_to(x1, y)
        ctx.stroke()
        xt, _, _ = P(m, -1.32)
        text(ctx, f"{m} m", xt, y, 70 * f, "#6B5A48")


# ---------------------------------------------------------------- flights
def flight(ep, T, k):
    """Test plane k: (x metres, height metres, a) at time T."""
    u, land, clip = TEST[k]
    t0 = ep.e(26) + 0.2 + k * 1.7
    p = prog(T, t0, t0 + 1.4)
    if p <= 0:
        return 0.0, 0.0
    q = ease(p) if p < 1 else 1.0
    return land * q, 0.45 * math.sin(math.pi * q) * (1 - 0.3 * q)


def scene(ctx, ep, T):
    S, E = ep.s, ep.e
    hall(ctx, T, ep)
    # the first two planes stay where they landed
    plane_at(ctx, IVY_PLANE[0], IVY_PLANE[1], IVY_PLANE[2], 1.0, False, SAGE)
    plane_at(ctx, OTTO_PLANE[0], OTTO_PLANE[1], OTTO_PLANE[2], 1.0, True, OCHRE)
    # two test planes appear at the start line, then fly
    a = prog(T, S(24), S(24) + 0.5)
    if a > 0:
        for k, (u, land, clip) in enumerate(TEST):
            x_m, h = flight(ep, T, k)
            ca = a if clip else a
            show_clip = clip and T >= S(25)
            plane_at(ctx, x_m, u, 0.20, ca, show_clip, "#5F7FA0", h)
        b = prog(T, word_t(ep, 27, 2, 7), word_t(ep, 27, 2, 7) + 0.3)
        flag(ctx, TEST[0][1], TEST[0][0], "4 m", GREEN, b * window(T, S(27), ep.total - 1.2, 0.3, 0.4))
        b = prog(T, word_t(ep, 27, 6, 7), word_t(ep, 27, 6, 7) + 0.3)
        flag(ctx, TEST[1][1], TEST[1][0], "5 m", "#C98A1E", b * window(T, S(27), ep.total - 1.2, 0.3, 0.4))
    rig.squirrel(ctx, OTTO_X, FEET, SQ_S, OCHRE, f=1, seed=2.0)
    rig.bramble(ctx, BR_X, FEET, BR_S, f=1)
    rig.squirrel(ctx, IVY_X, FEET, SQ_S, SAGE, f=-1, seed=0.7)


def word_t(ep, i, j, n):
    s, e = ep.s(i), ep.e(i)
    return s + (j + 0.25) / n * (e - s)


# ---------------------------------------------------------------- cues, poses, foley
def cues(ep):
    ox, oy, _ = P(OTTO_PLANE[0], OTTO_PLANE[1])
    ix, iy, _ = P(IVY_PLANE[0], IVY_PLANE[1])
    tx, ty, _ = P(4.5, 0.0)
    return [
        ("ring", ep.s(1) - 0.1, ep.e(2) + 0.5, (ox + ix) / 2, (oy + iy) / 2 - 10, 190, 120),
        ("lens", ep.s(8) - 0.1, ep.e(8) + 0.4, ox, oy - 20, 790, 1090, 120, 3.0),
        ("zoom", ep.s(10) - 0.2, ep.e(11) + 0.5, 540, 1300, 1.1),
        ("zoom", ep.e(26) - 0.2, ep.e(27) + 0.6, 540, 1000, 1.12),
        ("ring", ep.s(28) - 0.1, ep.e(28) + 0.4, tx, ty - 10, 150, 90),
        ("zoom", ep.s(30) - 0.4, ep.e(31) + 0.6, 540, 1350, 1.12),
    ]


def foley(ep):
    S, E = ep.s, ep.e
    out = [("whoosh", S(3) - 0.3), ("whoosh", S(4) - 0.3), ("whoosh", S(15) - 0.3)]
    out += [("whoosh", E(26) + 0.2 + k * 1.7) for k in range(2)]
    out += [("pop", E(26) + 1.6 + k * 1.7) for k in range(2)]
    out += [("pop", word_t(ep, 27, 2, 7)), ("pop", word_t(ep, 27, 6, 7))]
    out.append(("step", S(29) + 0.5))
    out.append(("whoosh", S(30) - 0.3))
    return out


def poses(ep, T):
    S, E = ep.s, ep.e

    def during(i, pre=0.2, post=0.6):
        return S(i) - pre <= T <= E(i) + post

    def ramp(t0):
        return prog(T, t0, t0 + 0.5)

    ox, oy, _ = P(OTTO_PLANE[0], OTTO_PLANE[1])
    B = {"face": 1}
    O = {"face": 1}
    I = {"face": -1}
    if during(1, 0.1, 0.3):
        O.update(expr="happy", point=(ox, oy + 60), amt=ramp(S(1)))
    if during(2, 0.1, 0.4):
        I.update(expr="sad", point=(ox, oy + 60), amt=ramp(S(2)))
    if during(8, 0.2, 0.2) or during(9, 0.2, 0.4):
        O["expr"] = "happy"
    if during(10, 0.2, 0.4):
        I["expr"] = "think"
    if during(11, 0.2, 0.6):
        O["expr"] = "think"
        O["scratch"] = prog(T, S(11) - 0.1, S(11) + 0.4) * (1 - prog(T, E(11) + 0.2, E(11) + 0.6))
    if S(12) - 0.2 <= T <= E(13) + 3.4:
        B["expr"] = "think" if T < S(13) else "happy"
    if S(14) <= T <= S(18):
        O["expr"] = I["expr"] = "think"
    if during(18, 0.2, 0.6):
        B["expr"] = "think"
    if during(21, 0.2, 0.3):
        I["expr"] = "happy"
    if during(22, 0.2, 0.8):
        O["expr"] = "surprise"
    if S(23) - 0.2 <= T <= E(27) + 0.4:
        B["expr"] = "happy"
        O["expr"] = I["expr"] = "think" if T < S(27) else "happy"
    if S(27) - 0.1 <= T <= E(27) + 0.4:
        tx, ty, _ = P(4.5, 0.0)
        B.update(point=(tx + 60, ty + 80), amt=ramp(S(27) - 0.1))
    if during(28, 0.2, 0.4):
        I["expr"] = "happy"
    if T >= S(29) - 0.2:
        B["expr"] = O["expr"] = I["expr"] = "happy"
        hop = (T - S(29)) / 0.55
        if 0 <= hop <= 1:
            O["jump"] = 42 * math.sin(math.pi * hop)
    if during(31, 0.2, 0.4):
        O["expr"] = "surprise"
    if during(35, 0.1, 0.5):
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



def paperclip_icon(ctx, x, y, s, a, col="#6F7C85"):
    ctx.set_line_width(s * 0.09)
    src(ctx, col, a)
    rrect_path(ctx, x - s * 0.22, y - s / 2, s * 0.44, s, s * 0.22)
    ctx.stroke()
    rrect_path(ctx, x - s * 0.11, y - s * 0.32, s * 0.22, s * 0.64, s * 0.11)
    ctx.stroke()


def paper_icon(ctx, x, y, a):
    rrect(ctx, x - 70, y - 70, 100, 140, 6, "#FFFFFF", a)
    ctx.set_line_width(3)
    src(ctx, "#9AA9B3", a)
    ctx.rectangle(x - 70, y - 70, 100, 140)
    ctx.stroke()
    rrect(ctx, x + 10, y + 1, 70, 100, 6, "#E8EEF2", a)
    ctx.rectangle(x + 10, y + 1, 70, 100)
    ctx.stroke()


def throw_icon(ctx, x, y, a):
    ctx.set_line_width(12)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    src(ctx, "#C98A1E", a)
    ctx.arc(x - 10, y + 40, 70, -math.pi * 0.95, -math.pi * 0.2)
    ctx.stroke()
    ex, ey = x - 10 + 70 * math.cos(-math.pi * 0.2), y + 40 + 70 * math.sin(-math.pi * 0.2)
    ctx.move_to(ex - 26, ey - 14)
    ctx.line_to(ex + 4, ey + 2)
    ctx.line_to(ex - 8, ey + 30)
    ctx.stroke()
    for k in range(3):
        ctx.set_line_width(6)
        ctx.move_to(x - 70, y - 30 + k * 26)
        ctx.line_to(x - 110, y - 30 + k * 26)
        ctx.stroke()


def tile(ctx, x, y, n, a):
    rrect(ctx, x - 130, y - 120, 260, 240, 30, "#FBF1DC", a)
    badge(ctx, x - 100, y - 92, str(n), a, "#9C7429", r=24)


def cards(ctx, ep, T):
    S, E = ep.s, ep.e
    # Today's case title (read word for word)
    a = window(T, S(3) - 0.3, E(3) + 0.9)
    if a > 0:
        card(ctx, 70, 140, 940, 420, a)
        rrect(ctx, 120, 184, 60, 46, 8, OCHRE, a)
        rrect(ctx, 120, 176, 28, 14, 5, OCHRE, a)
        text(ctx, "Today's case", 560, 210, 46, "#9C7429", a)
        text(ctx, "The fair test", W / 2, 370, 84, INK, a)
    # fair = the same for everyone, like a carnival race
    a = window(T, S(4) - 0.2, E(6) + 0.9)
    if a > 0:
        card(ctx, 70, 140, 940, 420, a)
        text(ctx, "Fair = the same", W / 2, 200, 50, "#9C7429", a)
        text(ctx, "for everyone", W / 2, 258, 50, "#9C7429", a)
        b = a * prog(T, S(5) - 0.2, S(5) + 0.3)
        rrect(ctx, 150, 310, 780, 220, 20, "#D9785B", b)
        for k in range(1, 4):
            rrect(ctx, 150, 310 + k * 55 - 2, 780, 4, 0, "#FFFFFF", b)
        c = a * prog(T, S(6) - 0.2, S(6) + 0.3)
        rrect(ctx, 236, 310, 10, 220, 0, "#FFFFFF", c)
        for k, col in enumerate(("#5F7FA0", "#E1B54F", "#6E8460", "#B07A9E")):
            ellipse(ctx, 270, 337 + k * 55, 20, 20, col, c)
    # Otto's three changes (stays while the viewer counts)
    a = window(T, S(8) - 0.2, E(13) + 3.3)
    if a > 0:
        card(ctx, 50, 140, 980, 420, a)
        text(ctx, "Otto changed...", W / 2, 200, 50, "#9C7429", a)
        t1 = word_t(ep, 8, 3, 8)
        t2 = word_t(ep, 8, 7, 8)
        t3 = word_t(ep, 9, 4, 6)
        for k, t_ in enumerate((t1, t2, t3)):
            b = a * prog(T, t_ - 0.1, t_ + 0.3)
            if b <= 0:
                continue
            x = 220 + k * 320
            tile(ctx, x, 400, k + 1, b)
            if k == 0:
                paperclip_icon(ctx, x, 410, 140, b)
            elif k == 1:
                paper_icon(ctx, x, 400, b)
            else:
                throw_icon(ctx, x + 20, 400, b)
    # A or B
    aA = window(T, S(15) - 0.2, E(21) + 0.6)
    if aA > 0:
        aA2 = aA * prog(T, S(15) - 0.2, S(15) + 0.2)
        aB = aA * prog(T, S(16) - 0.2, S(16) + 0.2)
        d = E(21) - S(21)
        picked = prog(T, S(21) + 0.2 * d, S(21) + 0.2 * d + 0.4)
        aB = aB * (1 - 0.5 * picked)
        card(ctx, 70, 150, 450, 300, aA2)
        ellipse(ctx, 134, 210, 38, 38, OCHRE, aA2)
        text(ctx, "A", 134, 212, 48, "#FFFFFF", aA2)
        paperclip_icon(ctx, 400, 230, 80, aA2)
        text(ctx, "Only the", 295, 320, 60, INK, aA2)
        text(ctx, "paperclip", 295, 392, 60, INK, aA2)
        card(ctx, 560, 150, 450, 300, aB)
        ellipse(ctx, 624, 210, 38, 38, SAGE, aB)
        text(ctx, "B", 624, 212, 48, "#FFFFFF", aB)
        for k in range(3):
            badge(ctx, 820 + k * 62, 212, str(k + 1), aB, "#9C7429", r=22)
        text(ctx, "All three", 785, 350, 66, INK, aB)
        if picked > 0:
            tick_box(ctx, 70, 150, 450, 300, picked * aA2)
        g0, g1 = E(17) + 0.2, E(17) + 4.9
        ra = aA * window(T, S(17), S(18) + 0.3, 0.3, 0.4)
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
    # funny moment: lucky socks and a cape
    fa = window(T, S(30) - 0.2, E(31) + 0.6)
    if fa > 0:
        card(ctx, 160, 160, 760, 380, fa, "#FBF1DC", 1.0)
        text(ctx, "Otto's next test?", W / 2, 230, 46, "#9C7429", fa)
        # sock
        ctx.save()
        ctx.translate(360, 380)
        rrect(ctx, -40, -90, 80, 120, 14, "#D9634F", fa)
        rrect(ctx, -40, -90, 80, 24, 10, "#FFFFFF", fa)
        rrect(ctx, -40, 10, 130, 60, 30, "#D9634F", fa)
        for k in range(3):
            ellipse(ctx, -12 + k * 34, 40, 8, 8, "#E1B54F", fa)
        ctx.restore()
        fb = fa * prog(T, word_t(ep, 30, 5, 7), word_t(ep, 30, 5, 7) + 0.3)
        text(ctx, "+", W / 2 + 10, 380, 80, INK, fb)
        ctx.move_to(640, 300)
        ctx.line_to(760, 300)
        ctx.line_to(800, 470)
        ctx.curve_to(740, 450, 660, 450, 600, 470)
        ctx.close_path()
        src(ctx, "#5F7FA0", fb)
        ctx.fill()
        ellipse(ctx, 700, 300, 64, 14, "#E1B54F", fb)
    # recap
    ra = window(T, S(32) - 0.3, S(35) - 0.1, 0.5, 0.5)
    if ra > 0:
        card(ctx, 30, 130, 1020, 1010, ra, "#FBF6EC", 1.0)
        rrect(ctx, 300, 160, 480, 110, 50, OCHRE, ra)
        text(ctx, "Remember", W / 2, 215, 62, "#FFFFFF", ra)
        r1 = ra * prog(T, S(32) + 0.3, S(32) + 0.9)
        rrect(ctx, 100, 300, 880, 340, 36, "#FFFFFF", 0.95 * r1)
        ctx.push_group()
        plane(ctx, 380, 410, 170, 1.0, False, "#5F7FA0")
        plane(ctx, 700, 410, 170, 1.0, True, "#5F7FA0")
        ctx.set_line_width(5)
        src(ctx, "#C98A1E")
        ctx.arc(700, 352, 34, 0, 2 * math.pi)
        ctx.stroke()
        text(ctx, "A fair test changes", W / 2, 535, 56, INK)
        text(ctx, "only one thing.", W / 2, 600, 56, INK)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(r1)
        r2 = ra * prog(T, S(34), S(34) + 0.6)
        rrect(ctx, 100, 670, 880, 340, 36, "#FFFFFF", 0.95 * r2)
        text(ctx, "Try it at home:", W / 2, 730, 50, "#9C7429", r2)
        text(ctx, "Fold two paper planes.", W / 2, 810, 54, INK, r2)
        text(ctx, "Change only one thing.", W / 2, 880, 54, INK, r2)
        ctx.push_group()
        plane(ctx, 430, 960, 90, 1.0, False, "#D9634F")
        plane(ctx, 650, 960, 90, 1.0, False, "#6E8460")
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(r2)
    # teaser
    ta = window(T, S(35) - 0.1, ep.total - 1.0, 0.4, 0.5)
    if ta > 0:
        card(ctx, 140, 170, 800, 460, ta)
        rrect(ctx, 330, 200, 420, 100, 46, SAGE, ta)
        text(ctx, "Next case", W / 2, 250, 54, "#FFFFFF", ta)
        leaf(ctx, W / 2 - 150, 420, ta)
        ellipse(ctx, W / 2 + 150, 440, 80, 52, "#9A9087", ta)
        ellipse(ctx, W / 2 + 128, 420, 30, 14, "#B8AFA6", ta)
        text(ctx, "?", W / 2, 420, 80, "#9C7429", ta)
        text(ctx, "Living or non-living?", W / 2, 580, 50, INK, ta)


def leaf(ctx, x, y, a):
    """Teaser picture: a gum leaf (living) beside a pebble (non-living)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.5)
    ctx.move_to(-100, 0)
    ctx.curve_to(-40, -50, 50, -40, 100, 0)
    ctx.curve_to(50, 40, -40, 50, -100, 0)
    src(ctx, GREEN, a)
    ctx.fill()
    ctx.set_line_width(4)
    src(ctx, "#A9BC97", a)
    ctx.move_to(-100, 0)
    ctx.line_to(96, 0)
    ctx.stroke()
    ctx.restore()

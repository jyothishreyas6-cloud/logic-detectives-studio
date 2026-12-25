"""Episode 013: The rattly mystery box (Years 1-2, Science and Technology, Observations and
questions spark curiosity: using our senses to work out what is in a mystery box).

Setting: the classroom science corner on a sunny morning. Pip has left a closed mystery box
on the low bench with a note: "No peeking!" Otto is cross that they can't peek. Senses are
how we notice things: we look, listen, touch and smell, like smelling a sausage sizzle
before you see it. We never taste mystery things. Otto rushes: "It's a cricket ball!"; Ivy
heard a rattle. Test without looking: listen (shake: a rattle of lots of little things, a
ball would go thud), then smell (nutty, not like leather). It's B: macadamia nuts. Proof a
second way: tip them out and look: six little macadamia nuts. Funny moment: Otto asks if he
can eat the clues ("Clues aren't snacks!").

True sizes (K = 16 px per cm): squirrel sitting 20 cm, hedgehog 12 cm tall and 20 cm long.
Macadamia nut in its shell about 2.5 cm across; cricket ball about 7.2 cm across (22.4 to
22.9 cm round); mystery box (a tissue-box sized carton) 24 cm by 14 cm with a 6 cm hand hole.
The bench is a little nearer the camera than the characters' backs, drawn at up to 10% larger.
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

NEARM = 1.1                    # bench, slightly nearer
SOIL_Y = 1262                  # top surface of the low bench
BOX_X = 540                    # the mystery box (centre)
BOX_W, BOX_H = 24 * K * NEARM, 14 * K * NEARM
HOLE_Y = SOIL_Y - 30 - BOX_H * 0.45
NUT_XS = [300, 380, 460, 620, 700, 780]   # where the six nuts stop after rolling out


CASE_NO = 13
RULE = "Use your senses to find clues."
SETTING = "the classroom science corner on a sunny morning"
SENTENCE_LIMIT = 8

LINES = [
    Line("B", "Case open!", gap=0.4),                                          # 0
    Line("O", "Hey! That's not fair! We can't peek!", gap=0.6),                # 1
    Line("I", "Pip's note says no peeking!", gap=0.6),                         # 2
    Line("N", "Today's case: what's in the mystery box?", gap=0.6),            # 3
    Line("N", "We can use our senses.", gap=0.6),                              # 4
    Line("N", "Senses are how we notice things.", gap=0.6),                    # 5
    Line("N", "We look, listen, touch and smell.", gap=0.6),                   # 6
    Line("N", "It's like a sausage sizzle! You smell it first!", gap=0.6),     # 7
    Line("N", "We never taste mystery things.", gap=0.8),                      # 8
    Line("O", "It's a cricket ball! I just know it!", gap=0.6),                # 9
    Line("I", "Hmm. Did you hear a rattle?", gap=0.6),                         # 10
    Line("B", "Let's not guess. Let's test.", gap=0.6),                        # 11
    Line("B", "Can you point to your ears and nose?", gap=3.0),                # 12
    Line("B", "What do you think is inside?", gap=0.6),                        # 13
    Line("N", "A. A cricket ball.", gap=0.6),                                  # 14
    Line("N", "B. Some macadamia nuts.", gap=0.6),                             # 15
    Line("N", "Pause and think.", gap=5.0),                                    # 16
    Line("B", "First, we listen. Shake, shake!", gap=1.2),                     # 17
    Line("N", "Rattle, rattle! Lots of little things.", gap=0.6),              # 18
    Line("N", "One ball would just go thud.", gap=0.8),                        # 19
    Line("B", "Next, we smell. Sniff, sniff.", gap=1.0),                       # 20
    Line("N", "It smells nutty! Not like leather.", gap=0.6),                  # 21
    Line("N", "It's B! Macadamia nuts!", gap=0.6),                             # 22
    Line("O", "Oh! Not a cricket ball at all!", gap=0.6),                      # 23
    Line("B", "Let's tip them out and look.", gap=1.4),                        # 24
    Line("N", "Look! Six little macadamia nuts!", gap=0.6),                    # 25
    Line("I", "Use your senses to find clues.", gap=0.6),                      # 26
    Line("B", "Case solved!", gap=1.7),                                        # 27
    Line("O", "Yum! Can I eat the clues?", gap=0.5),                           # 28
    Line("I", "Otto! Clues aren't snacks!", gap=0.6),                          # 29
    Line("N", "Remember. Use your senses to find clues.", gap=0.9),            # 30
    Line("N", "Say it with me. Use your senses to find clues.", gap=2.2),      # 31
    Line("N", "Try it at home. Hide a toy in a sock. Shake it. Feel it. Guess!", gap=0.9),  # 32
    Line("N", "Next case: un, re and dis change words.", gap=0.6,
         say="Next case: un, ree, and dis, change words."),                    # 33
]

STRIP_HIDDEN = {3, 27, 30}
CHILD_TURN = 31
STAMP_LINE = 27
OPEN_LINE = 0
CUT = [(0, 3), (17, 23), (26, 27), (31, 31), (33, 33)]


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


def macadamia(ctx, x, y, a=1.0, k=K * NEARM):
    """Macadamia nut in its shell, about 2.5 cm across; (x, y) is where it sits."""
    if a <= 0:
        return
    r = 1.25 * k
    rig.soft_shadow(ctx, x, y + 2, r * 1.1, 0.25 * r, 0.25 * a)
    rig.ball(ctx, x, y - r, r, r * 0.96, "#9A6A42", a)
    ctx.set_line_width(max(1.5, r * 0.09))
    src(ctx, "#6F4728", 0.7 * a)
    ctx.arc(x - r * 0.15, y - r, r * 0.55, -1.2, 0.9)
    ctx.stroke()
    ellipse(ctx, x + r * 0.42, y - r * 0.55, r * 0.16, r * 0.12, "#D8B68C", 0.85 * a)


def cricket_ball(ctx, x, y, a=1.0, k=K * NEARM):
    """Red leather cricket ball, about 7.2 cm across; (x, y) is where it sits."""
    if a <= 0:
        return
    r = 3.6 * k
    rig.soft_shadow(ctx, x, y + 2, r * 1.05, 0.22 * r, 0.25 * a)
    rig.ball(ctx, x, y - r, r, r, "#B23A2E", a)
    ctx.set_line_width(max(2, r * 0.07))
    src(ctx, "#F3E9DA", 0.9 * a)
    ctx.arc(x - r * 1.6, y - r, r * 1.55, -0.62, 0.62)
    ctx.stroke()
    ctx.set_line_width(max(1, r * 0.03))
    for s_ in (-1, 1):
        ctx.arc(x - r * 1.6 + s_ * r * 0.09, y - r, r * 1.55, -0.6, 0.6)
        ctx.stroke()


def box_tilt(ep, T):
    """Small wobble angle of the box (radians): Otto's bump after line 9, the shake at 17."""
    S, E = ep.s, ep.e
    w = 0.0
    for t0, dur, amp in ((E(9) - 0.1, 0.8, 0.035), (word_t(ep, 17, 3, 5), 1.6, 0.06),
                          (word_t(ep, 24, 2, 6), 1.4, 0.05)):
        if t0 <= T <= t0 + dur:
            u = (T - t0) / dur
            w += amp * math.sin(u * math.pi * 8) * (1 - u)
    return w


def rattle_times(ep):
    S, E = ep.s, ep.e
    out = []
    for t0, dur in ((E(9) - 0.1, 0.8), (word_t(ep, 17, 3, 5), 1.6)):
        out += [t0 + 0.06 + j * dur / 9 for j in range(8)]
    return out


def lid_open(ep, T):
    """0 closed, 1 lid lifted off and resting on the bench (from line 24)."""
    return ease(prog(T, word_t(ep, 24, 1, 6), word_t(ep, 24, 1, 6) + 0.8)) * \
        (1 - prog(T, ep.e(33) + 0.1, ep.total - 0.6))


def nut_pos(ep, T, j):
    """(x, y, alpha) of nut j: rolls out of the hand hole at line 24, stays until the loop."""
    t0 = word_t(ep, 24, 2, 6) + 0.25 + j * 0.12
    p = ease(prog(T, t0, t0 + 0.9))
    back = prog(T, ep.e(33) + 0.1, ep.total - 0.6)
    if p <= 0 or back >= 1:
        return None
    x = lerp(BOX_X, NUT_XS[j], p)
    y = lerp(HOLE_Y + 22, SOIL_Y + 2, min(1.0, p * 1.6))
    return x, y, 1 - back


def mystery_carton(ctx, x, base, a=1.0, tilt=0.0, lid=0.0, note=True):
    """Pip's mystery box: carton 24 cm by 14 cm, a 6 cm hand hole, a lid, a note."""
    if a <= 0:
        return
    w, h = BOX_W, BOX_H
    rig.soft_shadow(ctx, x, base + 2, w * 0.56, 14, 0.28 * a)
    ctx.save()
    ctx.translate(x, base)
    ctx.rotate(tilt)
    rrect(ctx, -w / 2, -h, w, h, 10, "#C79A66", a)
    rrect(ctx, -w / 2, -h, w, 18, 6, "#B98A57", 0.6 * a)
    rrect(ctx, w / 2 - 26, -h, 26, h, 8, "#B4834F", 0.5 * a)
    # hand hole with a dark inside
    hr = 3.0 * K * NEARM
    ellipse(ctx, 0, -h * 0.45, hr, hr * 0.92, "#3E2C1E", a)
    ellipse(ctx, 0, -h * 0.45 + hr * 0.25, hr * 0.85, hr * 0.55, "#2A1D13", 0.6 * a)
    ctx.set_line_width(4)
    src(ctx, "#A57A49", a)
    ctx.arc(0, -h * 0.45, hr, 0, 2 * math.pi)
    ctx.stroke()
    # lid: on the box, or lifted off and leaning on the bench to the right
    lx = lerp(0, w * 0.5 + 150, lid)
    ly = lerp(-h - 6, -24, lid)
    rrect(ctx, lx - w / 2 - 14 * (1 - lid) - 50 * lid, ly - 30 + 10 * lid,
          (w + 28) * (1 - lid) + 110 * lid, 34, 10, "#B4834F", a)
    ctx.restore()
    # Pip's note, taped to the front left
    if note:
        nx, ny = x - w / 2 + 6, base - h * 0.78
        ctx.save()
        ctx.translate(nx, ny)
        ctx.rotate(-0.08 + tilt)
        rrect(ctx, -60, -40, 120, 92, 8, "#FFF7E2", a)
        rrect(ctx, -18, -50, 36, 16, 3, "#E6DCC4", 0.9 * a)
        text(ctx, "No", 0, -12, 28, INK, a)
        text(ctx, "peeking!", 0, 18, 26, INK, a)
        text(ctx, "Pip", 0, 42, 18, "#9C7429", a)
        ctx.restore()


def wisps(ctx, x, y, a):
    """Three soft wavy smell lines rising from (x, y)."""
    if a <= 0:
        return
    ctx.set_line_width(6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ph = NOW[0] * 3.0
    for dx in (-36, 0, 36):
        src(ctx, "#E9D9B8", 0.85 * a)
        ctx.move_to(x + dx, y)
        for j in range(1, 13):
            yy = y - j * 9
            ctx.line_to(x + dx + 9 * math.sin(j * 0.7 + ph + dx), yy)
        ctx.stroke()


# ---------------------------------------------------------------- background
def science_corner(ctx, T, ep):
    """Classroom science corner on a sunny morning: window, pinboard, low timber bench."""
    g = cairo.LinearGradient(0, 0, 0, 1440)
    g.add_color_stop_rgb(0, *R.rgb("#F1E8D8"))
    g.add_color_stop_rgb(1, *R.rgb("#E8DCC6"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 1440)
    ctx.fill()
    # window with sky and a gum tree
    rrect(ctx, 590, 300, 380, 300, 12, "#E2D6C0")
    rrect(ctx, 606, 316, 348, 268, 6, "#BFDCEB")
    drift = NOW[0] * 4
    ellipse(ctx, 650 + (drift % 260), 380, 60, 18, "#FFFFFF", 0.8)
    for cx, cy, rr in ((880, 470, 70), (930, 420, 55), (830, 520, 50)):
        ellipse(ctx, cx, cy, rr, rr * 0.8, "#8FA77A", 0.9)
    rrect(ctx, 905, 480, 12, 104, 0, "#9C8467")
    rrect(ctx, 777, 316, 6, 268, 0, "#E2D6C0")
    # sunlight patch from the window
    ellipse(ctx, 760, 1000, 240, 90, "#FFF6DD", 0.45)
    # pinboard with children's drawings and a sign
    rrect(ctx, 90, 300, 440, 300, 14, "#C9A27A")
    rrect(ctx, 104, 314, 412, 272, 8, "#D9BC95")
    for px, py, col in ((130, 340, "#BFD6E0"), (270, 335, "#F2D7A0"), (400, 345, "#CFE0C0")):
        rrect(ctx, px, py, 100, 80, 4, col)
        ellipse(ctx, px + 50, py - 2, 7, 7, "#C46A55")
    rrect(ctx, 130, 470, 360, 84, 14, "#F2E6CC")
    text(ctx, "Science Corner", 310, 513, 40, "#6E8460")
    # skirting and carpet
    rrect(ctx, 0, 1430, W, 22, 0, "#CDBB9E")
    g = cairo.LinearGradient(0, 1450, 0, 1920)
    g.add_color_stop_rgb(0, *R.rgb("#A9B8BD"))
    g.add_color_stop_rgb(1, *R.rgb("#97A8AE"))
    ctx.set_source(g)
    ctx.rectangle(0, 1450, W, 470)
    ctx.fill()
    ellipse(ctx, 540, 1720, 500, 90, "#B9C6B0", 0.7)
    # the low timber bench
    rrect(ctx, 30, SOIL_Y - 40, 1020, 60, 18, "#C89B6A")
    rrect(ctx, 30, SOIL_Y + 18, 1020, 120, 10, "#A97C52")
    for k in range(3):
        rrect(ctx, 30, SOIL_Y + 44 + k * 32, 1020, 2, 0, "#946A44", 0.7)
    rrect(ctx, 60, SOIL_Y + 138, 30, 290, 6, "#946A44")
    rrect(ctx, 990, SOIL_Y + 138, 30, 290, 6, "#946A44")
    # a jar of pencils (far left) and a small pot plant (far right) on the bench
    rrect(ctx, 80, SOIL_Y - 150, 70, 120, 14, "#D7E4E8", 0.9)
    for dx, col in ((-14, "#C46A55"), (0, "#F2C85B"), (14, "#6E8460")):
        rrect(ctx, 115 + dx - 5, SOIL_Y - 210, 10, 90, 3, col)
    rrect(ctx, 945, SOIL_Y - 110, 90, 80, 12, "#C98F52")
    for dx, dy in ((-24, -150), (0, -175), (24, -150)):
        ellipse(ctx, 990 + dx, SOIL_Y + dy, 26, 40, "#7FA36A")


# ---------------------------------------------------------------- scene
def scene(ctx, ep, T):
    S, E = ep.s, ep.e
    science_corner(ctx, T, ep)
    mystery_carton(ctx, BOX_X, SOIL_Y - 24, 1.0, box_tilt(ep, T))
    wisps(ctx, BOX_X, HOLE_Y - 70, window(T, word_t(ep, 20, 3, 5), E(21) + 0.4))
    for j in range(6):
        p = nut_pos(ep, T, j)
        if p:
            macadamia(ctx, p[0], p[1], p[2])
    rig.squirrel(ctx, OTTO_X, FEET, SQ_S, OCHRE, f=1, seed=2.0)
    rig.bramble(ctx, BR_X, FEET, BR_S, f=1)
    rig.squirrel(ctx, IVY_X, FEET, SQ_S, SAGE, f=-1, seed=0.7)


# ---------------------------------------------------------------- cues, poses, foley
def cues(ep):
    by = SOIL_Y - 24 - BOX_H / 2
    note = (BOX_X - BOX_W / 2 + 6, SOIL_Y - 24 - BOX_H * 0.78)
    nut_y = SOIL_Y - 20
    return [
        ("lens", ep.s(2) - 0.1, ep.e(2) + 0.5, note[0], note[1], 300, 860, 120, 2.6),
        ("ring", ep.s(10) - 0.1, ep.e(10) + 0.5, BOX_X, by, 290, 190),
        ("zoom", word_t(ep, 17, 3, 5) - 0.3, ep.e(19) + 0.3, BOX_X, by + 60, 1.2),
        ("ring", ep.s(25) - 0.1, ep.e(25) + 0.5, BOX_X, nut_y, 330, 70),
    ]


def foley(ep):
    S, E = ep.s, ep.e
    out = [("whoosh", S(3) - 0.3), ("whoosh", S(4) - 0.3), ("whoosh", S(14) - 0.3)]
    out += [("snip", t) for t in rattle_times(ep)]
    out += [("pop", word_t(ep, 24, 2, 6) + 0.3 + j * 0.12) for j in range(0, 6, 2)]
    out.append(("step", S(27) + 0.5))
    out.append(("whoosh", S(30) - 0.3))
    return out


def poses(ep, T):
    S, E = ep.s, ep.e
    hole = (BOX_X, HOLE_Y)

    def during(i, pre=0.2, post=0.6):
        return S(i) - pre <= T <= E(i) + post

    def ramp(t0):
        return prog(T, t0, t0 + 0.5)

    B = {"face": 1}
    O = {"face": 1}
    I = {"face": -1}
    if during(1, 0.1, 0.4):
        O.update(expr="sad", point=(BOX_X - 120, SOIL_Y - 150), amt=ramp(S(1)))
    if during(2, 0.1, 0.4):
        I.update(expr="think", point=(BOX_X - BOX_W / 2 + 40, SOIL_Y - 200), amt=ramp(S(2)))
    if during(7, 0.2, 0.4):
        O["expr"] = I["expr"] = "happy"
    if during(9, 0.1, 0.6):
        O.update(expr="happy", point=(BOX_X - 100, SOIL_Y - 120), amt=ramp(S(9)))
    if during(10, 0.1, 0.5):
        I.update(expr="think", point=(BOX_X + 120, SOIL_Y - 120), amt=ramp(S(10)))
    if S(11) - 0.2 <= T <= E(12) + 3.4:
        B["expr"] = "think" if T < S(12) else "happy"
    if S(13) <= T <= E(16) + 5.0:
        O["expr"] = I["expr"] = "think"
    if S(17) - 0.2 <= T <= E(21) + 0.6:
        B["expr"] = "happy"
        O["expr"] = I["expr"] = "think"
    if during(17, 0.1, 1.2):
        B.update(point=(hole[0] + 40, hole[1] + 40), amt=ramp(S(17)))
    if during(20, 0.1, 0.6):
        B.update(point=(hole[0] + 40, hole[1]), amt=ramp(S(20)))
    if during(22, 0.2, 0.3):
        I["expr"] = "happy"
    if during(23, 0.2, 0.8):
        O["expr"] = "surprise"
    if S(24) - 0.2 <= T <= E(26) + 0.4:
        B["expr"] = O["expr"] = I["expr"] = "happy"
    if during(25, 0.1, 0.4):
        B.update(point=(NUT_XS[4], SOIL_Y - 20), amt=ramp(S(25)))
    if T >= S(27) - 0.2:
        B["expr"] = O["expr"] = I["expr"] = "happy"
        hop = (T - S(27)) / 0.55
        if 0 <= hop <= 1:
            O["jump"] = 42 * math.sin(math.pi * hop)
    if during(28, 0.1, 0.3):
        O.update(point=(NUT_XS[0], SOIL_Y - 20), amt=ramp(S(28)))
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


def cross(ctx, x, y, a):
    ellipse(ctx, x, y, 36, 36, "#C46A55", a)
    ctx.set_line_width(9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    src(ctx, "#FFFFFF", a)
    for s_ in (-1, 1):
        ctx.move_to(x - 13, y - 13 * s_)
        ctx.line_to(x + 13, y + 13 * s_)
    ctx.stroke()


def tick_box(ctx, x0, y0, w, h, pk):
    ctx.set_line_width(10)
    src(ctx, GREEN, pk)
    rrect_path(ctx, x0, y0, w, h, 40)
    ctx.stroke()
    tick(ctx, x0 + w - 56, y0 + 60, pk)


def icon_eye(ctx, x, y, a):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1.0, 0.55)
    ellipse(ctx, 0, 0, 58, 58, "#FFFFFF", a)
    ctx.set_line_width(7)
    src(ctx, INK, a)
    ctx.arc(0, 0, 58, 0, 2 * math.pi)
    ctx.stroke()
    ctx.restore()
    ellipse(ctx, x, y, 22, 22, "#6B8CA3", a)
    ellipse(ctx, x, y, 10, 10, INK, a)


def icon_ear(ctx, x, y, a):
    ellipse(ctx, x, y, 40, 56, "#E8B994", a)
    ellipse(ctx, x + 6, y, 22, 36, "#D39A76", a)
    ellipse(ctx, x + 10, y + 4, 10, 16, "#E8B994", a)


def icon_paw(ctx, x, y, a):
    if a <= 0:
        return
    ctx.push_group()
    rig.open_paw(ctx, x, y, 40, -math.pi / 2, "#C98F52")
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def icon_nose(ctx, x, y, a):
    ellipse(ctx, x, y, 44, 34, "#4A3F35", a)
    ellipse(ctx, x - 14, y + 6, 8, 7, "#2A231D", a)
    ellipse(ctx, x + 14, y + 6, 8, 7, "#2A231D", a)
    ellipse(ctx, x - 12, y - 12, 10, 6, "#FFFFFF", 0.4 * a)


def sausage_sizzle(ctx, x, y, a):
    """Sausage in a slice of bread, with a smell line."""
    rrect(ctx, x - 90, y - 30, 180, 80, 30, "#EBCB91", a)
    rrect(ctx, x - 82, y - 46, 164, 40, 20, "#9A4E2E", a)
    ctx.set_line_width(6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    src(ctx, "#C84A3A", a)
    ctx.move_to(x - 70, y - 30)
    ctx.curve_to(x - 30, y - 18, x + 20, y - 38, x + 70, y - 26)
    ctx.stroke()


def un_re_dis(ctx, x, y, a):
    for k_, (w_, col) in enumerate((("un", OCHRE), ("re", SAGE), ("dis", "#8C7BA8"))):
        cx = x + (k_ - 1) * 220
        rrect(ctx, cx - 90, y - 55, 180, 110, 30, col, a)
        text(ctx, w_, cx, y, 70, "#FFFFFF", a)


def cards(ctx, ep, T):
    S, E = ep.s, ep.e
    kc = 22.0                      # card pictures, px per cm
    # Today's case title (read word for word)
    a = window(T, S(3) - 0.3, E(3) + 0.9)
    if a > 0:
        card(ctx, 70, 140, 940, 420, a)
        rrect(ctx, 120, 184, 60, 46, 8, OCHRE, a)
        rrect(ctx, 120, 176, 28, 14, 5, OCHRE, a)
        text(ctx, "Today's case", 560, 210, 46, "#9C7429", a)
        text(ctx, "What's in the", W / 2, 340, 80, INK, a)
        text(ctx, "mystery box?", W / 2, 440, 80, INK, a)
    # senses: look, listen, touch, smell; like a sausage sizzle; never taste mystery things
    a = window(T, S(4) - 0.2, E(8) + 0.9)
    if a > 0:
        card(ctx, 70, 140, 940, 420, a)
        text(ctx, "Our senses", W / 2, 205, 56, "#9C7429", a)
        xs = (190, 423, 657, 890)
        for k_, (fn, lab) in enumerate(((icon_eye, "look"), (icon_ear, "listen"),
                                         (icon_paw, "touch"), (icon_nose, "smell"))):
            b = a * prog(T, word_t(ep, 6, 1 + k_, 6), word_t(ep, 6, 1 + k_, 6) + 0.3)
            dim = 1 - 0.6 * prog(T, S(7) - 0.2, S(7) + 0.2) * (k_ != 3)
            fn(ctx, xs[k_], 330, b * dim)
            text(ctx, lab, xs[k_], 430, 40, INK, b * dim)
        c = a * prog(T, word_t(ep, 7, 3, 9), word_t(ep, 7, 3, 9) + 0.3)
        sausage_sizzle(ctx, 890, 520, c)
        c = a * prog(T, S(8) - 0.1, S(8) + 0.3)
        rrect(ctx, 240, 480, 320, 64, 30, "#FBF1DC", c)
        text(ctx, "No tasting!", 400, 512, 38, "#C46A55", c)
    # A or B
    aA = window(T, S(14) - 0.2, E(22) + 0.6)
    if aA > 0:
        aA2 = aA * prog(T, S(14) - 0.2, S(14) + 0.2)
        aB = aA * prog(T, S(15) - 0.2, S(15) + 0.2)
        picked = prog(T, S(22) + 0.1, S(22) + 0.5)
        aA2 = aA2 * (1 - 0.5 * picked)
        card(ctx, 70, 150, 450, 300, aA2)
        ellipse(ctx, 134, 210, 38, 38, OCHRE, aA2)
        text(ctx, "A", 134, 212, 48, "#FFFFFF", aA2)
        cricket_ball(ctx, 320, 340, aA2, kc)
        text(ctx, "Cricket ball", 295, 395, 56, INK, aA2)
        card(ctx, 560, 150, 450, 300, aB)
        ellipse(ctx, 624, 210, 38, 38, SAGE, aB)
        text(ctx, "B", 624, 212, 48, "#FFFFFF", aB)
        for dx in (-60, 0, 60):
            macadamia(ctx, 800 + dx, 330 - (10 if dx == 0 else 0), aB, kc)
        text(ctx, "Macadamias", 785, 395, 56, INK, aB)
        if picked > 0:
            tick_box(ctx, 560, 150, 450, 300, picked * aB)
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
        # which sense is being used right now (a small badge under the cards)
        for li, fn, lab in ((17, icon_ear, "listen"), (20, icon_nose, "smell")):
            sa = aA * window(T, S(li) - 0.1, E(li + 1) + 0.3)
            if sa > 0:
                rrect(ctx, 400, 470, 280, 110, 40, "#FFFFFF", 0.95 * sa)
                fn(ctx, 470, 525, sa * 0.8)
                text(ctx, lab, 590, 525, 44, INK, sa)
    # recap
    ra = window(T, S(30) - 0.3, S(33) - 0.1, 0.5, 0.5)
    if ra > 0:
        card(ctx, 30, 130, 1020, 1010, ra, "#FBF6EC", 1.0)
        rrect(ctx, 300, 160, 480, 110, 50, OCHRE, ra)
        text(ctx, "Remember", W / 2, 215, 62, "#FFFFFF", ra)
        r1 = ra * prog(T, S(30) + 0.3, S(30) + 0.9)
        rrect(ctx, 100, 300, 880, 340, 36, "#FFFFFF", 0.95 * r1)
        ctx.push_group()
        icon_eye(ctx, 290, 420, 1.0)
        icon_ear(ctx, 450, 420, 1.0)
        icon_paw(ctx, 620, 420, 1.0)
        icon_nose(ctx, 790, 420, 1.0)
        text(ctx, "Use your senses", W / 2, 540, 56, INK)
        text(ctx, "to find clues.", W / 2, 605, 56, INK)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(r1)
        r2 = ra * prog(T, S(32), S(32) + 0.6)
        rrect(ctx, 100, 670, 880, 340, 36, "#FFFFFF", 0.95 * r2)
        text(ctx, "Try it at home:", W / 2, 730, 50, "#9C7429", r2)
        text(ctx, "Hide a toy in a sock.", W / 2, 810, 54, INK, r2)
        text(ctx, "Shake it. Feel it. Guess!", W / 2, 880, 54, INK, r2)
        ctx.push_group()
        rrect(ctx, 470, 935, 70, 50, 20, "#C9D9E6")
        rrect(ctx, 500, 950, 90, 40, 20, "#C9D9E6")
        icon_ear(ctx, 660, 960, 0.9)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(r2)
    # teaser
    ta = window(T, S(33) - 0.1, ep.total - 1.0, 0.4, 0.5)
    if ta > 0:
        card(ctx, 140, 170, 800, 460, ta)
        rrect(ctx, 330, 200, 420, 100, 46, SAGE, ta)
        text(ctx, "Next case", W / 2, 250, 54, "#FFFFFF", ta)
        un_re_dis(ctx, W / 2, 420, ta)
        text(ctx, "change words", W / 2, 565, 50, INK, ta)

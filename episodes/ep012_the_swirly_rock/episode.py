"""Episode 012: The swirly rock (Kindergarten, Science and Technology, Observations and
questions spark curiosity: living or non-living? A puzzle in the garden).

Setting: the school kitchen garden after rain, afternoon. Someone has nibbled the big
lettuce. Otto says only two rocks are there, and rocks can't eat. Ivy notices that the brown
rock has a swirly pattern. Living means alive: living things grow and need food, like you
eating Vegemite toast. Test: give each rock a lettuce leaf and watch quietly. The grey rock
stays still; the brown "rock" puts out its feelers: it's a garden snail (B). Proof a second
way: a checklist (Does it eat? Does it grow?). Funny moment: Otto offers the grey rock some
lettuce too ("Rocks don't get hungry!").

True sizes (K = 16 px per cm): squirrel sitting 20 cm, hedgehog 12 cm tall and 20 cm long.
Garden snail shell about 3.5 cm across (Cornu aspersum, 2.5 to 4 cm); river pebble 5 cm by
3.5 cm; cos lettuce about 25 cm tall; a single lettuce leaf about 9 cm. The garden bed is a
little nearer the camera than the characters' backs, drawn at up to 10% larger.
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

NEARM = 1.1                    # garden bed, slightly nearer
SOIL_Y = 1262                  # top of the soil in the raised bed
LET_X = 540                    # the nibbled lettuce
ROCK_X = 250                   # A: the grey pebble
SNAIL_X = 815                  # B: the brown "rock" (a snail in its shell)
LEAF_A = (128, SOIL_Y + 6)     # test leaves put down at line 16
LEAF_B = (960, SOIL_Y + 6)


CASE_NO = 12
RULE = "Living things grow and need food."
SETTING = "the school kitchen garden after rain"
SENTENCE_LIMIT = 8

LINES = [
    Line("B", "Case open!", gap=0.4),                                          # 0
    Line("I", "Hey! That's not fair! Our lettuce got nibbled!", gap=0.6),      # 1
    Line("O", "Not me! There are only rocks here!", gap=0.6),                  # 2
    Line("N", "Today's case: living or non-living?", gap=0.6),                 # 3
    Line("N", "Living means it is alive.", gap=0.6),                           # 4
    Line("N", "Living things grow and need food.", gap=0.6),                   # 5
    Line("N", "Like you! You eat Vegemite toast. You grow!", gap=0.6),         # 6
    Line("N", "A rock is non-living. It never eats.", gap=0.8),                # 7
    Line("O", "See? Just two rocks. Rocks can't eat!", gap=0.6),               # 8
    Line("I", "Hmm. This rock has a swirly pattern.", gap=0.6),                # 9
    Line("B", "Let's not guess. Let's test.", gap=0.6),                        # 10
    Line("B", "Can you point? Which rock might be living?", gap=3.0),          # 11
    Line("B", "Which one ate the lettuce?", gap=0.6),                          # 12
    Line("N", "A. The grey rock.", gap=0.6),                                   # 13
    Line("N", "B. The brown rock.", gap=0.6),                                  # 14
    Line("N", "Pause and think.", gap=5.0),                                    # 15
    Line("B", "Let's give each rock a lettuce leaf.", gap=0.6),                # 16
    Line("N", "Now we wait. We watch very quietly.", gap=2.6),                 # 17
    Line("N", "The grey rock stays still. It can't eat.", gap=0.6),            # 18
    Line("N", "The brown rock moves! Out come feelers!", gap=0.6),             # 19
    Line("N", "It's B! It's a snail!", gap=0.6),                               # 20
    Line("O", "Oh! It's not a rock at all!", gap=0.6),                         # 21
    Line("B", "Let's check our list.", gap=0.6),                               # 22
    Line("N", "Does it eat? Snail, yes. Rock, no.", gap=0.6),                  # 23
    Line("N", "Does it grow? Snail, yes. Rock, no.", gap=0.6),                 # 24
    Line("I", "Living things grow and need food.", gap=0.6),                   # 25
    Line("B", "Case solved!", gap=1.7),                                        # 26
    Line("O", "Here, rock. Have some lettuce too!", gap=0.5),                  # 27
    Line("I", "Otto! Rocks don't get hungry!", gap=0.6),                       # 28
    Line("N", "Remember. Living things grow and need food.", gap=0.9),         # 29
    Line("N", "Say it with me. Living things grow and need food.", gap=2.2),   # 30
    Line("N", "Try it at home. Find one living thing. Find one non-living thing.", gap=0.9),  # 31
    Line("N", "Next case: what's in the mystery box?", gap=0.6),               # 32
]

STRIP_HIDDEN = {3, 26, 29}
CHILD_TURN = 30
STAMP_LINE = 26
OPEN_LINE = 0
CUT = [(0, 3), (17, 21), (25, 26), (30, 30), (32, 32)]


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


def pebble(ctx, x, y, a=1.0, k=K * NEARM):
    """Grey river pebble, 5 cm by 3.5 cm; (x, y) is where it sits on the soil."""
    if a <= 0:
        return
    rig.soft_shadow(ctx, x, y + 2, 2.8 * k, 0.45 * k, 0.25 * a)
    rig.ball(ctx, x, y - 1.6 * k, 2.5 * k, 1.75 * k, "#9C9893", a)
    ellipse(ctx, x + 0.9 * k, y - 1.0 * k, 0.25 * k, 0.18 * k, "#86827D", 0.7 * a)


def snail(ctx, x, y, a=1.0, out=0.0, f=1, k=K * NEARM, munch=0.0):
    """Garden snail, shell 3.5 cm across; (x, y) is where it sits on the soil.
    out 0 = hiding in its shell (looks like a brown rock), 1 = body and feelers out."""
    if a <= 0:
        return
    sr = 1.75 * k
    rig.soft_shadow(ctx, x + f * out * 1.2 * k, y + 2, (2.0 + 1.6 * out) * k, 0.4 * k, 0.25 * a)
    if out > 0:
        body = "#B9A58E"
        L = out * 3.4 * k
        rrect(ctx, x - (sr if f < 0 else 0) - (L if f < 0 else 0) + (0 if f < 0 else -0.6 * k),
              y - 0.9 * k, L + sr + 0.6 * k, 0.9 * k, 0.45 * k, body, a)
        hx = x + f * (sr * 0.6 + L)
        hy = y - 0.95 * k - 0.15 * k * math.sin(munch * 12)
        ellipse(ctx, hx, hy, 0.6 * k, 0.55 * k, body, a)
        up = R.clamp((out - 0.4) / 0.6)
        if up > 0:
            ctx.set_line_width(3)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            src(ctx, "#9C876F", a)
            tips = []
            for dx, top in ((0.0, 1.9), (0.45, 1.6)):
                tx, ty = hx + f * (dx + 0.25) * k, hy - 0.3 * k - up * (top - 0.3) * k
                ctx.move_to(hx + f * dx * k, hy - 0.3 * k)
                ctx.line_to(tx, ty)
                tips.append((tx, ty))
            ctx.stroke()
            for tx, ty in tips:
                ellipse(ctx, tx, ty, 3.5, 3.5, "#7E6A55", a)
    sx, sy = x, y - sr * 0.95
    rig.ball(ctx, sx, sy, sr, sr * 0.95, "#A4774C", a)
    ctx.set_line_width(3.5)
    src(ctx, "#7A5330", 0.75 * a)
    ctx.move_to(sx, sy)
    for i in range(1, 60):
        th = i * 0.2
        rr = sr * 0.85 * i / 60
        ctx.line_to(sx + rr * math.cos(th), sy + rr * math.sin(th))
    ctx.stroke()


def leaf(ctx, x, y, L, a=1.0, rot=0.0, bites=0, col="#8DB872"):
    """A lettuce leaf lying flat-ish; (x, y) its middle, L its length in px."""
    if a <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.push_group()
    ctx.move_to(-L / 2, 0)
    ctx.curve_to(-L * 0.3, -L * 0.38, L * 0.3, -L * 0.42, L / 2, -L * 0.05)
    ctx.curve_to(L * 0.3, L * 0.22, -L * 0.3, L * 0.22, -L / 2, 0)
    src(ctx, col)
    ctx.fill()
    ctx.set_line_width(max(2, L * 0.03))
    src(ctx, "#C9DDB5")
    ctx.move_to(-L / 2, 0)
    ctx.line_to(L * 0.45, -L * 0.06)
    ctx.stroke()
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    for b in range(bites):
        bx = L * 0.38 - b * L * 0.14
        ctx.arc(bx, -L * 0.2, L * 0.07, 0, 2 * math.pi)
        ctx.fill()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def lettuce(ctx, x, y, a=1.0):
    """A cos lettuce about 25 cm tall growing in the bed, with nibbled holes."""
    k = K * NEARM
    rig.soft_shadow(ctx, x, y + 4, 9 * k, 1.2 * k, 0.25 * a)
    for dx, rot, L, col in ((-3.0, 0.75 - math.pi, 15, "#7FA36A"), (3.0, -0.75, 15, "#7FA36A"),
                            (-1.5, 1.1 - math.pi, 20, "#8DB872"), (1.5, -1.1, 20, "#8DB872"),
                            (0, -math.pi / 2, 23, "#A3C28A")):
        ctx.save()
        ctx.translate(x + dx * k, y - 1.0 * k)
        ctx.rotate(rot)
        leaf(ctx, L * k / 2, 0, L * k, a, 0, 3 if L == 15 and dx > 0 else 0, col)
        ctx.restore()


# ---------------------------------------------------------------- background
def kitchen_garden(ctx, T, ep):
    """School kitchen garden after rain: brick classroom wall, cloudy sky, timber raised bed."""
    g = cairo.LinearGradient(0, 0, 0, 520)
    g.add_color_stop_rgb(0, *R.rgb("#C9D3DA"))
    g.add_color_stop_rgb(1, *R.rgb("#E6E9E4"))
    ctx.set_source(g)
    ctx.rectangle(0, 0, W, 520)
    ctx.fill()
    drift = NOW[0] * 4
    for cx0, cy0, cw in ((180, 120, 150), (620, 90, 130), (980, 180, 110)):
        cx = (cx0 + drift) % 1320 - 120
        ellipse(ctx, cx, cy0, cw, cw * 0.32, "#FFFFFF", 0.7)
    # brick classroom wall with a window
    rrect(ctx, 0, 300, W, 420, 0, "#B97A5E")
    src(ctx, "#A86A50", 0.6)
    ctx.set_line_width(2)
    for r_ in range(11):
        yy = 300 + r_ * 38
        ctx.move_to(0, yy)
        ctx.line_to(W, yy)
        ctx.stroke()
        off = 0 if r_ % 2 else 45
        for c in range(13):
            xx = off + c * 90
            ctx.move_to(xx, yy)
            ctx.line_to(xx, yy + 38)
            ctx.stroke()
    rrect(ctx, 600, 360, 340, 230, 10, "#E9E2D4")
    rrect(ctx, 614, 374, 312, 202, 6, "#BFD6E0")
    rrect(ctx, 767, 374, 6, 202, 0, "#E9E2D4")
    # a little painted sign
    rrect(ctx, 130, 615, 360, 84, 14, "#F2E6CC")
    text(ctx, "Kitchen Garden", 310, 658, 40, "#6E8460")
    # wet lawn and paving
    g = cairo.LinearGradient(0, 720, 0, 1920)
    g.add_color_stop_rgb(0, *R.rgb("#9DB77F"))
    g.add_color_stop_rgb(1, *R.rgb("#8AA56E"))
    ctx.set_source(g)
    ctx.rectangle(0, 720, W, 1200)
    ctx.fill()
    # a raised timber bed of dark soil
    rrect(ctx, 30, SOIL_Y - 40, 1020, 60, 18, "#5E4636")
    rrect(ctx, 30, SOIL_Y + 18, 1020, 120, 10, "#9A7653")
    for k in range(5):
        rrect(ctx, 30, SOIL_Y + 18 + k * 24, 1020, 2, 0, "#836246", 0.8)
    # carrot tops and herbs at the back of the bed
    for tx in (90, 180, 900, 990):
        ctx.set_line_width(5)
        src(ctx, "#6E9858")
        for d in (-12, 0, 12):
            ctx.move_to(tx, SOIL_Y - 30)
            ctx.line_to(tx + d * 1.6, SOIL_Y - 90)
        ctx.stroke()
    # paving where the friends stand, with a rain puddle
    rrect(ctx, 0, 1500, W, 420, 0, "#CFC6B6")
    for k in range(7):
        rrect(ctx, 0, 1500 + k * 70, W, 3, 0, "#B9AF9E")
    ellipse(ctx, 905, 1790, 120, 26, "#B5C9D3", 0.8)
    ellipse(ctx, 880, 1784, 40, 7, "#FFFFFF", 0.5)
    # raindrops still on the bed edge
    for dx in (70, 330, 610, 760, 1000):
        ellipse(ctx, dx, SOIL_Y + 30, 6, 8, "#DCEBF2", 0.9)


# ---------------------------------------------------------------- scene
def snail_state(ep, T):
    """(out, x shift, munch) for the snail."""
    S, E = ep.s, ep.e
    out = ease(prog(T, E(17) + 0.4, E(17) + 2.6))
    if T > E(32) + 0.1:
        out *= 1 - prog(T, E(32) + 0.1, ep.total - 0.6)
    move = ease(prog(T, S(19), E(19))) * 40
    munch = max(0.0, T - E(19)) if S(20) - 0.3 <= T <= E(25) + 0.5 else 0.0
    return out, move, munch


def scene(ctx, ep, T):
    S, E = ep.s, ep.e
    kitchen_garden(ctx, T, ep)
    lettuce(ctx, LET_X, SOIL_Y)
    pebble(ctx, ROCK_X, SOIL_Y)
    out, move, munch = snail_state(ep, T)
    # silvery trail from the lettuce to the snail
    ctx.set_line_width(5)
    src(ctx, "#E7ECEF", 0.65)
    ctx.move_to(LET_X + 120, SOIL_Y + 4)
    ctx.curve_to(LET_X + 170, SOIL_Y + 10, SNAIL_X - 90, SOIL_Y + 2, SNAIL_X - 30, SOIL_Y + 4)
    ctx.stroke()
    # test leaves, put down at line 16 (and kept until the loop)
    la = prog(T, word_t(ep, 16, 5, 7), word_t(ep, 16, 5, 7) + 0.4) * (1 - prog(T, E(32), ep.total - 0.6))
    bites = 0 if T < S(20) else (1 if T < S(23) else 2)
    leaf(ctx, LEAF_A[0], LEAF_A[1], 9 * K * NEARM, la, 0.15)
    leaf(ctx, LEAF_B[0], LEAF_B[1], 9 * K * NEARM, la, -0.15, bites)
    # the funny moment: Otto's extra leaf for the grey rock
    fa = prog(T, word_t(ep, 27, 4, 6), word_t(ep, 27, 4, 6) + 0.4) * (1 - prog(T, S(29), S(29) + 0.4))
    leaf(ctx, ROCK_X + 95, SOIL_Y + 8, 6 * K * NEARM, fa, 0.3, 0, "#A3C28A")
    snail(ctx, SNAIL_X + move, SOIL_Y, 1.0, out, 1, munch=munch)
    rig.squirrel(ctx, OTTO_X, FEET, SQ_S, OCHRE, f=1, seed=2.0)
    rig.bramble(ctx, BR_X, FEET, BR_S, f=1)
    rig.squirrel(ctx, IVY_X, FEET, SQ_S, SAGE, f=-1, seed=0.7)


# ---------------------------------------------------------------- cues, poses, foley
def cues(ep):
    sy = SOIL_Y - 30
    return [
        ("ring", ep.s(1) - 0.1, ep.e(1) + 0.5, LET_X + 60, SOIL_Y - 170, 210, 200),
        ("ring", ep.s(8) - 0.1, ep.e(8) + 0.4, (ROCK_X + SNAIL_X) / 2, sy, 380, 80),
        ("lens", ep.s(9) - 0.1, ep.e(9) + 0.5, SNAIL_X, sy, 790, 900, 120, 3.0),
        ("zoom", ep.e(17) - 0.2, ep.s(19) - 0.1, SNAIL_X - 60, SOIL_Y - 60, 1.2),
        ("lens", ep.s(19), ep.e(21) + 0.4, SNAIL_X + 45, SOIL_Y - 28, 700, 860, 150, 3.0),
    ]


def foley(ep):
    S, E = ep.s, ep.e
    out = [("whoosh", S(3) - 0.3), ("whoosh", S(4) - 0.3), ("whoosh", S(13) - 0.3)]
    out += [("pop", word_t(ep, 16, 5, 7)), ("pop", E(17) + 0.6)]
    out += [("pop", word_t(ep, 23, 4, 7)), ("pop", word_t(ep, 24, 4, 7))]
    out.append(("step", S(26) + 0.5))
    out.append(("pop", word_t(ep, 27, 4, 6)))
    out.append(("whoosh", S(29) - 0.3))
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
    if during(1, 0.1, 0.4):
        I.update(expr="sad", point=(LET_X + 80, SOIL_Y - 120), amt=ramp(S(1)))
    if during(2, 0.1, 0.4):
        O["expr"] = "surprise"
    if during(6, 0.2, 0.4):
        O["expr"] = I["expr"] = "happy"
    if during(8, 0.1, 0.4):
        O.update(expr="happy", point=(ROCK_X + 20, SOIL_Y - 30), amt=ramp(S(8)))
    if during(9, 0.1, 0.5):
        I.update(expr="think", point=(SNAIL_X + 10, SOIL_Y - 30), amt=ramp(S(9)))
    if S(10) - 0.2 <= T <= E(11) + 3.4:
        B["expr"] = "think" if T < S(11) else "happy"
    if S(12) <= T <= E(15) + 5.0:
        O["expr"] = I["expr"] = "think"
    if S(16) - 0.2 <= T <= E(19) + 0.6:
        B["expr"] = "happy"
        O["expr"] = I["expr"] = "think"
    if during(18, 0.1, 0.3):
        B.update(point=(ROCK_X + 30, SOIL_Y - 20), amt=ramp(S(18)))
    if during(19, 0.1, 0.6):
        B.update(point=(SNAIL_X + 40, SOIL_Y - 20), amt=ramp(S(19)))
        O["expr"] = I["expr"] = "surprise"
    if during(20, 0.2, 0.3):
        I["expr"] = "happy"
    if during(21, 0.2, 0.8):
        O["expr"] = "surprise"
    if S(22) - 0.2 <= T <= E(25) + 0.4:
        B["expr"] = O["expr"] = I["expr"] = "happy"
    if T >= S(26) - 0.2:
        B["expr"] = O["expr"] = I["expr"] = "happy"
        hop = (T - S(26)) / 0.55
        if 0 <= hop <= 1:
            O["jump"] = 42 * math.sin(math.pi * hop)
    if during(27, 0.1, 0.3):
        O.update(point=(ROCK_X + 60, SOIL_Y - 10), amt=ramp(S(27)))
    if during(28, 0.2, 0.4):
        I["expr"] = "surprise"
    if during(32, 0.1, 0.5):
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


def toast(ctx, x, y, a):
    """Vegemite toast picture."""
    rrect(ctx, x - 80, y - 70, 160, 150, 40, "#C98F52", a)
    rrect(ctx, x - 64, y - 54, 128, 118, 30, "#E8C489", a)
    rrect(ctx, x - 56, y - 46, 112, 102, 26, "#4A2E1C", 0.9 * a)


def grow_arrow(ctx, x, y, a):
    ctx.set_line_width(12)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    src(ctx, GREEN, a)
    ctx.move_to(x, y + 70)
    ctx.line_to(x, y - 60)
    ctx.move_to(x - 34, y - 26)
    ctx.line_to(x, y - 62)
    ctx.line_to(x + 34, y - 26)
    ctx.stroke()


def mystery_box(ctx, x, y, a):
    rrect(ctx, x - 130, y - 70, 260, 170, 12, "#C79A66", a)
    rrect(ctx, x - 145, y - 100, 290, 50, 10, "#B4834F", a)
    text(ctx, "?", x, y + 25, 96, "#FFFFFF", a)


def cards(ctx, ep, T):
    S, E = ep.s, ep.e
    k2 = K * 2.4
    # Today's case title (read word for word)
    a = window(T, S(3) - 0.3, E(3) + 0.9)
    if a > 0:
        card(ctx, 70, 140, 940, 420, a)
        rrect(ctx, 120, 184, 60, 46, 8, OCHRE, a)
        rrect(ctx, 120, 176, 28, 14, 5, OCHRE, a)
        text(ctx, "Today's case", 560, 210, 46, "#9C7429", a)
        text(ctx, "Living or", W / 2, 340, 80, INK, a)
        text(ctx, "non-living?", W / 2, 440, 80, INK, a)
    # living = alive: grow and need food, like you with Vegemite toast; a rock never eats
    a = window(T, S(4) - 0.2, E(7) + 0.9)
    if a > 0:
        card(ctx, 70, 140, 940, 420, a)
        text(ctx, "Living = alive", W / 2, 205, 56, "#9C7429", a)
        b = a * prog(T, word_t(ep, 5, 2, 6), word_t(ep, 5, 2, 6) + 0.3)
        grow_arrow(ctx, 230, 400, b)
        text(ctx, "grow", 230, 505, 40, GREEN, b)
        b = a * prog(T, word_t(ep, 5, 5, 6), word_t(ep, 5, 5, 6) + 0.3)
        toast(ctx, 440, 390, b)
        text(ctx, "food", 440, 505, 40, "#9C7429", b)
        c = a * prog(T, S(7) - 0.1, S(7) + 0.3)
        rrect(ctx, 590, 290, 4, 220, 0, "#E3D6BF", c)
        pebble(ctx, 800, 450, c, k2)
        cross(ctx, 900, 330, c)
    # A or B
    aA = window(T, S(13) - 0.2, E(20) + 0.6)
    if aA > 0:
        aA2 = aA * prog(T, S(13) - 0.2, S(13) + 0.2)
        aB = aA * prog(T, S(14) - 0.2, S(14) + 0.2)
        picked = prog(T, S(20) + 0.1, S(20) + 0.5)
        aA2 = aA2 * (1 - 0.5 * picked)
        card(ctx, 70, 150, 450, 300, aA2)
        ellipse(ctx, 134, 210, 38, 38, OCHRE, aA2)
        text(ctx, "A", 134, 212, 48, "#FFFFFF", aA2)
        pebble(ctx, 330, 290, aA2, k2)
        text(ctx, "Grey rock", 295, 380, 62, INK, aA2)
        card(ctx, 560, 150, 450, 300, aB)
        ellipse(ctx, 624, 210, 38, 38, SAGE, aB)
        text(ctx, "B", 624, 212, 48, "#FFFFFF", aB)
        snail(ctx, 820, 290, aB, 0.0, 1, k2)
        text(ctx, "Brown rock", 785, 380, 62, INK, aB)
        if picked > 0:
            tick_box(ctx, 560, 150, 450, 300, picked * aB)
        g0, g1 = E(15) + 0.2, E(15) + 4.9
        ra = aA * window(T, S(15), S(16) + 0.3, 0.3, 0.4)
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
    # the checklist (proof a second way)
    a = window(T, S(22) - 0.2, E(25) + 0.8)
    if a > 0:
        card(ctx, 70, 130, 940, 470, a)
        snail(ctx, 660, 300, a, 0.6, -1, k2)
        pebble(ctx, 880, 300, a, k2)
        for r_, (q, li) in enumerate((("Eats?", 23), ("Grows?", 24))):
            y = 395 + r_ * 125
            b = a * prog(T, S(li) - 0.2, S(li) + 0.2)
            rrect(ctx, 100, y - 55, 880, 110, 24, "#FBF1DC", b)
            text(ctx, q, 260, y, 58, INK, b)
            tick(ctx, 640, y, a * prog(T, word_t(ep, li, 4, 7), word_t(ep, li, 4, 7) + 0.25))
            cross(ctx, 880, y, a * prog(T, word_t(ep, li, 6, 7), word_t(ep, li, 6, 7) + 0.25))
    # recap
    ra = window(T, S(29) - 0.3, S(32) - 0.1, 0.5, 0.5)
    if ra > 0:
        card(ctx, 30, 130, 1020, 1010, ra, "#FBF6EC", 1.0)
        rrect(ctx, 300, 160, 480, 110, 50, OCHRE, ra)
        text(ctx, "Remember", W / 2, 215, 62, "#FFFFFF", ra)
        r1 = ra * prog(T, S(29) + 0.3, S(29) + 0.9)
        rrect(ctx, 100, 300, 880, 340, 36, "#FFFFFF", 0.95 * r1)
        ctx.push_group()
        snail(ctx, 400, 460, 1.0, 1.0, -1, k2)
        grow_arrow(ctx, 560, 400, 1.0)
        toast(ctx, 750, 400, 1.0)
        text(ctx, "Living things grow", W / 2, 540, 56, INK)
        text(ctx, "and need food.", W / 2, 605, 56, INK)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(r1)
        r2 = ra * prog(T, S(31), S(31) + 0.6)
        rrect(ctx, 100, 670, 880, 340, 36, "#FFFFFF", 0.95 * r2)
        text(ctx, "Try it at home:", W / 2, 730, 50, "#9C7429", r2)
        text(ctx, "Find one living thing.", W / 2, 810, 54, INK, r2)
        text(ctx, "Find one non-living thing.", W / 2, 880, 54, INK, r2)
        ctx.push_group()
        leaf(ctx, 440, 965, 130, 1.0, -0.2)
        pebble(ctx, 650, 990, 1.0, K * 1.4)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(r2)
    # teaser
    ta = window(T, S(32) - 0.1, ep.total - 1.0, 0.4, 0.5)
    if ta > 0:
        card(ctx, 140, 170, 800, 460, ta)
        rrect(ctx, 330, 200, 420, 100, 46, SAGE, ta)
        text(ctx, "Next case", W / 2, 250, 54, "#FFFFFF", ta)
        mystery_box(ctx, W / 2, 430, ta)
        text(ctx, "What's in the mystery box?", W / 2, 580, 46, INK, ta)

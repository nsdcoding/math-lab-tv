"""Naive Bayes building blocks shared by the scenes of this video.

Colour roles (kept for the whole video):
  spam = ORANGE_ · real = BLUE_ · answer P(spam | words) = VIOLET · prior / cut-off / key rule = WARN ·
  traps = RED_ · counts / areas = AQUA
Running example (verify_numbers.py): 1,000 emails, 300 spam / 700 real; free 150|35, winner 60|7, urgent 90|70,
meeting 6|140. Boss email: urgent, free, meeting -> 9 : 7 -> 56.25 %.
Layout: content stays above y = -2.70 (subtitles) and out of x < -3.26, y > 2.98 (chapter label).
"""
from common import *

SPAM, REAL = ORANGE_, BLUE_
ANS = VIOLET
CARD_FILL = "#22221f"
WORDS = {  # word: (spam count of 300, real count of 700, spam frac, real frac, strength, points)
    "free": (150, 35, "1/2", "1/20", "×10", "+10"),
    "winner": (60, 7, "1/5", "1/100", "×20", "+13"),
    "urgent": (90, 70, "3/10", "1/10", "×3", "+5"),
    "meeting": (6, 140, "1/50", "1/5", "×1/10", "−10"),
}
WCOL = {"free": SPAM, "winner": SPAM, "urgent": SPAM, "meeting": REAL}


def fmt(n):
    return f"{n:,}" if isinstance(n, int) else f"{n:g}"


def word_tile(word, color=WARN, size=34):
    """An evidence word as a bold rounded tile (upper case)."""
    return pill(word.upper(), color, size)


def email_card(subject_words, body=None, sender="Boss", w=None, size=32, hl=()):
    """An email card: 'From: <sender>' header and a subject line built word by word.
    card.words[i] are the Text pieces of the subject; card.find(w) returns the first word piece starting with w."""
    hdr = T(f"From: {sender}", 22, MUTED)
    lines = subject_words if isinstance(subject_words[0], (list, tuple)) else [subject_words]
    words, rws = VGroup(), VGroup()
    for ln in lines:
        r = T(" ".join(ln), size, INK)          # one Text per line keeps a common baseline
        k = 0
        for x in ln:
            piece = r[k:k + len(x)]
            piece.text = x
            words.add(piece); k += len(x)
        rws.add(r)
    rws.arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    rows = VGroup(hdr, rws)
    if body:
        b = T(body, 24, INK2)
        rows.add(b)
    rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    W = w or rows.width + 0.8
    box = card(W, rows.height + 0.6, INK2)
    rows.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.4)
    env = VGroup(Rectangle(width=0.42, height=0.28).set_stroke(MUTED, 2),
                 VMobject().set_points_as_corners([LEFT * 0.21 + UP * 0.14, DOWN * 0.02, RIGHT * 0.21 + UP * 0.14]).set_stroke(MUTED, 2))
    env.move_to(box.get_corner(UR) + LEFT * 0.42 + DOWN * 0.32)
    for x in env.get_family(): x.qa_ignore = True
    g = VGroup(box, rows, env)
    g.box, g.words, g.hdr = box, words, hdr

    def find(wd):
        for x in words:
            if x.text.strip(":,.!?").lower().startswith(wd.lower()):
                return x
        raise KeyError(wd)
    g.find = find
    return g


def underline(mob, color=WARN, width=4):
    l = Line(mob.get_corner(DL) + DOWN * 0.08, mob.get_corner(DR) + DOWN * 0.08).set_stroke(color, width)
    l.qa_ignore = True
    return l


def spam_meter(length=9.0, title="chance it's spam", value=30, step=10):
    """Horizontal 0–100 % meter with a violet pointer and a live % label.
    Returns (group, tracker). Pointer at tracker value (percent)."""
    m = meter(length=length, title=title, step=step)
    v = ValueTracker(value)
    nl = m.nl

    def mk():
        x = v.get_value()
        tri = Triangle(fill_opacity=1, stroke_width=0, color=ANS).scale(0.17).rotate(PI)
        tri.move_to(nl.n2p(x) + UP * 0.42)
        stem = Line(tri.get_bottom(), nl.n2p(x), stroke_width=4, color=ANS)
        lab = TB((f"{x:.1f}%" if 99 < x < 100 else f"{x:.0f}%"), 34, ANS).next_to(tri, UP, buff=0.1)
        g = VGroup(stem, tri, lab)
        for q in g.get_family(): q.qa_ignore = True
        return g
    ptr = always_redraw(mk)
    g = VGroup(m, ptr)
    g.m, g.nl, g.ptr = m, nl, ptr
    return g, v


def cutoff(meter_g, pct, color=WARN, label=None):
    nl = meter_g.nl
    ln = DashedLine(nl.n2p(pct) + UP * 0.02, nl.n2p(pct) + UP * 0.95, color=color, stroke_width=3)
    ln.qa_ignore = True
    g = VGroup(ln)
    if label:
        t = T(label, 22, color, weight=BOLD).next_to(ln, UP, buff=0.16)
        g.add(t)
    return g


def zone_bar(meter_g, pct=50):
    """Tinted halves under the meter: left 'real' (blue), right 'spam' (orange)."""
    nl = meter_g.nl
    a = Rectangle(width=nl.n2p(pct)[0] - nl.n2p(0)[0], height=0.14, stroke_width=0, fill_color=REAL, fill_opacity=0.55)
    a.move_to(nl.n2p(0), aligned_edge=LEFT)
    b = Rectangle(width=nl.n2p(100)[0] - nl.n2p(pct)[0], height=0.14, stroke_width=0, fill_color=SPAM, fill_opacity=0.55)
    b.move_to(nl.n2p(pct), aligned_edge=LEFT)
    for x in (a, b): x.qa_ignore = True
    return VGroup(a, b)


def tally_axes(y_max, step, x_len=4.2, y_len=3.6, title="emails"):
    """Two-column chart: spam (x=1) and real (x=2)."""
    g = xy_axes([0, 3, 1], [0, y_max, step], x_len, y_len, None, title, x_labels={}, font_size=22, y_vertical=True)
    ax = g.ax
    l1 = T("spam", 26, SPAM, weight=BOLD).next_to(ax.c2p(1, 0), DOWN, buff=0.18)
    l2 = T("real", 26, REAL, weight=BOLD).next_to(ax.c2p(2, 0), DOWN, buff=0.18)
    g.add(l1, l2)
    g.cols = VGroup(l1, l2)
    return g


def tally_bar(ax, x, v, color, width=0.95):
    return bar(ax, x, v, color, width=width)


def bar_label(b, v, color, size=30):
    return TB(fmt(v), size, color).next_to(b, UP, buff=0.12)


def odds_text(a, b, size=48, color=INK):
    """'a : b' with spam number orange and real number blue."""
    g = VGroup(TB(str(a), size, SPAM), TB(":", size, INK2), TB(str(b), size, REAL)).arrange(RIGHT, buff=0.18)
    return g


def strength_line(length=10.0):
    """Number line of clue strengths on a log scale: 1/10 … 20."""
    nl = NumberLine(x_range=[-1.2, 1.4, 1], length=length, include_ticks=False, include_tip=False, color=INK2, stroke_width=3)
    labs = VGroup()
    ticks = VGroup()
    for v, s in [(0.1, "1/10"), (1, "1"), (3, "3"), (10, "10"), (20, "20")]:
        x = np.log10(v)
        tk = Line(nl.n2p(x) + DOWN * 0.1, nl.n2p(x) + UP * 0.1).set_stroke(INK2, 3)
        ticks.add(tk)
        labs.add(T(s, 24, INK2).next_to(tk, DOWN, buff=0.12))
    g = VGroup(nl, ticks, labs)
    g.nl = nl
    g.p = lambda v: nl.n2p(np.log10(v))
    return g


def points_axes(lo=-20, hi=30, step=10, x_len=8.0, y_len=4.0, n=5, title="points"):
    g = xy_axes([0, n, 1], [lo, hi, step], x_len, y_len, None, title, x_labels={}, font_size=22)
    return g


def pbar(ax, x, a, b, color, width=0.9):
    """Bar spanning a..b on the y axis (for running totals)."""
    lo, hi = min(a, b), max(a, b)
    r = Rectangle(width=width, height=max(1e-3, ax.c2p(0, hi)[1] - ax.c2p(0, lo)[1]), stroke_width=0,
                  fill_color=color, fill_opacity=0.9)
    return r.move_to(ax.c2p(x, lo), aligned_edge=DOWN)


def env_dot(color, s=0.15):
    """A tiny envelope square (one email)."""
    return Square(s, stroke_width=0, fill_color=color, fill_opacity=0.95)


def email_field(n_spam=300, n_real=700, cols=40, cell=0.17, spam_first=True):
    """1,000 emails as a 40 × 25 grid of small squares; spam squares (orange) fill the first rows."""
    g = VGroup()
    g.spam, g.real = VGroup(), VGroup()
    for k in range(n_spam + n_real):
        c, r = k % cols, k // cols
        is_spam = k < n_spam
        sq = env_dot(INK2, cell * 0.8).move_to(RIGHT * c * cell + DOWN * r * cell)
        g.add(sq)
        (g.spam if is_spam else g.real).add(sq)
    return g


def def_card(title, words, color=WARN, w=None, size=30):
    t = TB(title, size + 2, color)
    d = T(words, size - 2, INK)
    rows = VGroup(t, d).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    box = card(w or rows.width + 0.7, rows.height + 0.55, color)
    rows.move_to(box)
    return VGroup(box, rows)


def the_title():
    return title_card("NAIVE BAYES", "how spam filters decide", VIOLET)


def highlight(*mobs, color=None):
    """Owner preference (Naive Bayes): no moving underlines, braces, rings or glints. Emphasis comes from the
    narration and from new objects appearing; a highlight is a calm hold."""
    return Wait(0.1)


pulse = Indicate = Wiggle = lambda *a, **k: Wait(0.1)


def mini_cm():
    """Tiny 2x2 confusion grid for the card cue."""
    cols = [AQUA, BLUE_, ORANGE_, AQUA]
    return VGroup(*[Square(0.4, stroke_color=c, stroke_width=3, fill_color=c, fill_opacity=0.3) for c in cols]).arrange_in_grid(2, 2, buff=0.06)


def spam_grid(size=0.9):
    """The confusion-matrix video's spam grid: 270 · 30 / 10 · 690 (rows: really spam / really real; cols: to spam / to inbox)."""
    vals = [(270, AQUA), (30, BLUE_), (10, ORANGE_), (690, AQUA)]
    cells = VGroup()
    for v, c in vals:
        b = RoundedRectangle(corner_radius=0.12, width=1.7, height=1.0, stroke_color=c, stroke_width=3,
                             fill_color=interpolate_color(ManimColor(CARD_FILL), ManimColor(c), 0.16), fill_opacity=1)
        b.qa_container = True
        cells.add(VGroup(b, TB(str(v), 40, c).move_to(b)))
    cells.arrange_in_grid(2, 2, buff=0.1)
    ch = VGroup(T("to spam", 22, INK2).next_to(cells[0], UP, buff=0.15), T("to inbox", 22, INK2).next_to(cells[1], UP, buff=0.15))
    rh = VGroup(T("spam", 22, SPAM).next_to(cells[0], LEFT, buff=0.2), T("real", 22, REAL).next_to(cells[2], LEFT, buff=0.2))
    g = VGroup(cells, ch, rh).scale(size)
    g.cells = cells
    return g


def needle_axis(length=9.0):
    """Horizontal suspicion axis: not spam ← → spam, with a needle pointer driven by a tracker in -1..1."""
    nl = NumberLine(x_range=[-1, 1, 0.5], length=length, include_tip=False, color=INK2, stroke_width=3, tick_size=0.08)
    l = T("not spam", 26, REAL, weight=BOLD).next_to(nl.n2p(-1), DOWN, buff=0.25)
    r = T("spam", 26, SPAM, weight=BOLD).next_to(nl.n2p(1), DOWN, buff=0.25)
    v = ValueTracker(0)

    def mk():
        tri = Triangle(fill_opacity=1, stroke_width=0, color=VIOLET).scale(0.18).rotate(PI).move_to(nl.n2p(v.get_value()) + UP * 0.35)
        tri.qa_ignore = True
        return tri
    p = always_redraw(mk)
    g = VGroup(nl, l, r, p)
    g.nl, g.ptr = nl, p
    return g, v


def word_table(words=("free", "winner", "urgent", "meeting"), bar_w=2.3, row_h=0.78):
    """Table: word tile | spam share bar + 'a of 300 = f' | real share bar + 'b of 700 = f'.
    Each share bar sits on its own 0–1 scale (share of that pile). Returns group with .rows[w] = (tile, sbar, slab, rbar, rlab)."""
    hdr = VGroup(T("word", 24, MUTED), T("in spam (of 300)", 24, SPAM, weight=BOLD), T("in real (of 700)", 24, REAL, weight=BOLD))
    xs = [-5.6, -3.9, 1.3]          # tile centre, spam track start, real track start
    hdr[0].move_to([xs[0], 0, 0])
    hdr[1].move_to([xs[1], 0, 0], aligned_edge=LEFT)
    hdr[2].move_to([xs[2], 0, 0], aligned_edge=LEFT)
    g = VGroup(hdr)
    g.rows = {}
    for i, w in enumerate(words):
        y = -(i + 1) * row_h
        sc, rc, sf, rf, *_ = WORDS[w]
        tile = word_tile(w, WCOL[w], 28).move_to([xs[0], y, 0])
        def mk(x0, frac_v, color, txt):
            track = Line([x0, y, 0], [x0 + bar_w, y, 0]).set_stroke(GRID, 14)
            track.qa_ignore = True
            b = Line([x0, y, 0], [x0 + max(0.02, bar_w * frac_v), y, 0]).set_stroke(color, 14)
            b.qa_ignore = True
            lab = T(txt, 26, color, weight=BOLD).next_to(track, RIGHT, buff=0.2)
            return track, b, lab
        st, sb, sl = mk(xs[1], sc / 300, SPAM, f"{sc} → {sf}")
        rt, rb, rl = mk(xs[2], rc / 700, REAL, f"{rc} → {rf}")
        row = VGroup(tile, st, sb, sl, rt, rb, rl)
        g.add(row)
        g.rows[w] = row
    return g


def boss_email(size=34):
    return email_card([["URGENT:", "free", "lunch"], ["at", "the", "team", "meeting,", "12:00"]], sender="Boss", size=size)


def folder(name, color, n=None, w=2.6):
    box = card(w, 1.05, color)
    tab = RoundedRectangle(corner_radius=0.08, width=0.9, height=0.28, stroke_color=color, stroke_width=2.5,
                           fill_color=CARD_FILL, fill_opacity=1).next_to(box, UP, buff=-0.06).align_to(box, LEFT).shift(RIGHT * 0.2)
    tab.qa_ignore = True
    t = T(name, 30, color, weight=BOLD).move_to(box).shift(LEFT * 0.35 if n is not None else 0)
    g = VGroup(tab, box, t)
    g.box, g.t = box, t
    if n is not None:
        c = T(str(n), 28, INK2).move_to(box).align_to(box, RIGHT).shift(LEFT * 0.3)
        g.add(c); g.n = c
    return g

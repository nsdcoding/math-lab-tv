"""Matrix helpers for the matrix-multiplication video (built on common.py)."""
from common import *

CELL_FILL = "#22221f"
CELL_EDGE = "#4a4a46"

# running example
A_VALS = [[4, 1, 2], [2, 3, 1]]                 # baskets: rows Maya, Leo; cols apples, bread, milk
B_VALS = [[1, 2], [3, 2], [2, 1]]               # prices: rows apples, bread, milk; cols Corner, Market
R_VALS = [[11, 12], [13, 11]]
BA_VALS = [[8, 7, 4], [16, 9, 8], [10, 5, 5]]
ITEMS = ["apples", "bread", "milk"]
SHOPPERS = ["Maya", "Leo"]
SHOPS = ["Corner", "Market"]


class Mat(VGroup):
    """A grid of numbered cells with square brackets.
    m.cell[i][j] (box), m.num[i][j] (text), m.row(i), m.col(j), m.br (brackets)."""

    def __init__(self, vals, color=INK, cell=0.8, fs=40, gap=0.08, edge=CELL_EDGE, show=True, **kw):
        super().__init__(**kw)
        self.R, self.C = len(vals), len(vals[0])
        self.vals = vals
        self.color = color
        self.cs = cell
        self.cell, self.num = [], []
        grid = VGroup()
        for i in range(self.R):
            rc, rn = [], []
            for j in range(self.C):
                b = RoundedRectangle(corner_radius=0.08, width=cell, height=cell, stroke_color=edge, stroke_width=2,
                                     fill_color=CELL_FILL, fill_opacity=1)
                b.qa_container = True
                b.move_to(RIGHT * j * (cell + gap) + DOWN * i * (cell + gap))
                v = vals[i][j]
                t = VectorizedPoint(b.get_center()) if v is None else TB(str(v), fs, color).move_to(b)
                rc.append(b); rn.append(t)
                grid.add(b, t)
            self.cell.append(rc); self.num.append(rn)
        self.grid = grid
        h = self.R * cell + (self.R - 1) * gap + 0.16
        w = self.C * cell + (self.C - 1) * gap
        top = grid.get_top()[1] + 0.08; bot = top - h
        xl = grid.get_left()[0] - 0.12; xr = grid.get_right()[0] + 0.12
        lb = VMobject().set_points_as_corners([[xl + 0.14, top, 0], [xl, top, 0], [xl, bot, 0], [xl + 0.14, bot, 0]])
        rb = VMobject().set_points_as_corners([[xr - 0.14, top, 0], [xr, top, 0], [xr, bot, 0], [xr - 0.14, bot, 0]])
        self.br = VGroup(lb, rb).set_stroke(color, 4)
        self.add(grid, self.br)

    def row(self, i):
        return VGroup(*[VGroup(self.cell[i][j], self.num[i][j]) for j in range(self.C)])

    def col(self, j):
        return VGroup(*[VGroup(self.cell[i][j], self.num[i][j]) for i in range(self.R)])

    def boxes_row(self, i):
        return VGroup(*self.cell[i])

    def boxes_col(self, j):
        return VGroup(*[self.cell[i][j] for i in range(self.R)])

    def nums(self):
        return VGroup(*[n for r in self.num for n in r])


def tint(boxes, color, width=4):
    """Animations that tint cell borders (never fill over the numbers)."""
    return [b.animate.set_stroke(color, width) for b in boxes]


def untint(boxes):
    return [b.animate.set_stroke(CELL_EDGE, 2) for b in boxes]


def row_labels(m, labels, color=INK2, fs=26, buff=0.3):
    g = VGroup()
    for i, s in enumerate(labels):
        t = T(s, fs, color).next_to(m.cell[i][0], LEFT, buff=buff + 0.15)
        g.add(t)
    # right-align
    xr = min(t.get_right()[0] for t in g)
    for t in g:
        t.shift(RIGHT * (xr - t.get_right()[0]))
    return g


def col_labels(m, labels, color=INK2, fs=26, buff=0.22):
    g = VGroup()
    for j, s in enumerate(labels):
        g.add(T(s, fs, color).next_to(m.cell[0][j], UP, buff=buff + 0.08))
    y = max(t.get_bottom()[1] for t in g)
    for t in g:
        t.shift(UP * (y - t.get_bottom()[1]))
    return g


def shape_tag(r, c, color=INK2, fs=34, inner=None):
    """'r × c' text; returns VGroup(r, ×, c) so parts can be coloured."""
    a = TB(str(r), fs, color); x = T("×", fs, MUTED); b = TB(str(c), fs, color)
    return VGroup(a, x, b).arrange(RIGHT, buff=0.14)


def shape_eq(s1, s2, fs=56, c1=BLUE_, c2=ORANGE_):
    """'(r1 × c1) · (r2 × c2)' with parts: g.r1, g.k1, g.k2, g.c2."""
    p = lambda s: T(s, fs, MUTED)
    r1 = TB(str(s1[0]), fs, c1); x1 = T("×", fs, MUTED); k1 = TB(str(s1[1]), fs, c1)
    r2 = TB(str(s2[0]), fs, c2); x2 = T("×", fs, MUTED); k2 = TB(str(s2[1]), fs, c2)
    g = VGroup(p("("), r1, x1, k1, p(")"), T("·", fs, INK), p("("), r2, x2, k2, p(")")).arrange(RIGHT, buff=0.16)
    g.r1, g.k1, g.k2, g.c2 = r1, k1, r2, k2
    return g


def item_icon(kind, s=0.42, color=INK2):
    """Tiny line icons for apples / bread / milk."""
    if kind == "apples":
        body = Circle(radius=s * 0.5).set_stroke(color, 3)
        stem = Line(body.get_top(), body.get_top() + UP * s * 0.25 + RIGHT * s * 0.08).set_stroke(color, 3)
        leaf = Ellipse(width=s * 0.35, height=s * 0.16).set_stroke(AQUA, 3).next_to(stem, RIGHT, buff=0).shift(UP * s * 0.05)
        return VGroup(body, stem, leaf)
    if kind == "bread":
        loaf = RoundedRectangle(corner_radius=s * 0.22, width=s * 1.2, height=s * 0.7).set_stroke(color, 3)
        cuts = VGroup(*[Line(UP * s * 0.18, DOWN * s * 0.18).set_stroke(color, 2).shift(RIGHT * k * s * 0.3) for k in (-1, 0, 1)])
        cuts.move_to(loaf)
        return VGroup(loaf, cuts)
    # milk carton
    box = Rectangle(width=s * 0.6, height=s * 0.75).set_stroke(color, 3)
    roof = Polygon(box.get_corner(UL), box.get_corner(UR), box.get_top() + UP * s * 0.3).set_stroke(color, 3)
    return VGroup(box, roof)


def shopper(name, color=BLUE_, h=1.2):
    p = person(color, h, fill=0.25)
    t = T(name, 30, color, weight=BOLD).next_to(p, DOWN, buff=0.2)
    return VGroup(p, t)


def shopfront(name, color=ORANGE_, w=3.0, h=2.0):
    body = Rectangle(width=w, height=h).set_stroke(INK2, 3)
    aw = VGroup(*[Rectangle(width=w / 6, height=0.38).set_stroke(width=0).set_fill(color if k % 2 == 0 else BG, 1)
                  for k in range(6)]).arrange(RIGHT, buff=0).next_to(body, UP, buff=0)
    for r in aw:
        r.qa_ignore = True
    door = Rectangle(width=0.6, height=0.95).set_stroke(INK2, 3).align_to(body, DOWN).shift(RIGHT * w * 0.25)
    win = Rectangle(width=0.9, height=0.6).set_stroke(INK2, 3).move_to(body.get_center() + LEFT * w * 0.2 + DOWN * 0.15)
    sign = pill(name, color, 26).next_to(aw, UP, buff=0.15)
    return VGroup(body, aw, door, win, sign)


def eq_line(parts, fs=40):
    """Arrange a list of (text, color) as one line of Inter text pieces."""
    g = VGroup(*[TB(s, fs, c) if b else T(s, fs, c) for s, c, b in parts]).arrange(RIGHT, buff=0.16)
    return g


def P(s, c=INK, b=False):
    return (s, c, b)


def code_card(lines, w=None, fs=34):
    ts = VGroup(*[Text(l, font="DejaVu Sans Mono", font_size=fs, color=c) for l, c in lines]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    box = card(w or ts.width + 0.9, ts.height + 0.7, MUTED)
    ts.move_to(box)
    return VGroup(box, ts)


def topic_title():
    t = title_card("MATRIX MULTIPLICATION", "for machine learning, a visual guide", size=88)
    if t.width > 12:
        t.scale_to_fit_width(12)
    return t


def list_card(vals, color=BLUE_, title=None, w=3.6):
    """Shopping-list card: three item icons with counts beneath."""
    box = card(w, 1.7, color)
    cols = VGroup()
    for k, v in enumerate(vals):
        ic = item_icon(ITEMS[k])
        n = TB(str(v), 40, color)
        cols.add(VGroup(ic, n).arrange(DOWN, buff=0.18))
    cols.arrange(RIGHT, buff=0.55).move_to(box)
    g = VGroup(box, cols); g.box, g.cols = box, cols
    return g


def price_row(vals, color=ORANGE_):
    """Three price tags (icon + $n) in a row."""
    g = VGroup()
    for k, v in enumerate(vals):
        ic = item_icon(ITEMS[k], 0.34)
        n = TB(f"${v}", 32, color)
        g.add(VGroup(ic, n).arrange(DOWN, buff=0.14))
    return g.arrange(RIGHT, buff=0.32)


def defbox(term, words, color=INK, fs=32):
    """Definition card: bold coloured term = plain words."""
    a = T(term, fs, color, weight=BOLD); e = T("=", fs, MUTED); b = T(words, fs, INK)
    row = VGroup(a, e, b).arrange(RIGHT, buff=0.22)
    box = card(row.width + 0.7, row.height + 0.5, color)
    row.move_to(box)
    return VGroup(box, row)


def item_header(m, color=INK2, fs=24, icons=True):
    """Item names (+ icons) above the columns of a 1 x 3 row matrix."""
    g = VGroup()
    for j, s in enumerate(ITEMS):
        t = T(s, fs, color)
        if icons:
            t = VGroup(item_icon(s, 0.36), t).arrange(DOWN, buff=0.12)
        t.next_to(m.cell[0][j], UP, buff=0.22)
        g.add(t)
    y = max(t.get_bottom()[1] for t in g)
    for t in g:
        t.shift(UP * (y - t.get_bottom()[1]))
    return g


def item_side(m, color=INK2, fs=24):
    """Item names to the left of a 3 x n matrix's rows."""
    return row_labels(m, ITEMS, color, fs)


def match_meter(value, color=VIOLET, r=1.0, label="how well they match"):
    """Half-circle meter with a needle at value in [0, 1] (no numbers)."""
    track = Arc(radius=r, start_angle=PI, angle=-PI).set_stroke(GRID, 14)
    fill = Arc(radius=r, start_angle=PI, angle=-PI * value).set_stroke(color, 14)
    ang = PI - PI * value
    needle = Line(ORIGIN, 0.82 * r * np.array([np.cos(ang), np.sin(ang), 0])).set_stroke(INK, 5)
    hub = Dot(radius=0.07, color=INK)
    lab = T(label, 24, INK2).next_to(track, DOWN, buff=0.3)
    g = VGroup(track, fill, needle, hub, lab); g.lab = lab
    return g

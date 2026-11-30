import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *


def mini_table(vals, color, cell=0.42, fs=18):
    return Mat(vals, color, cell=cell, fs=fs, gap=0.05)


def gear(r=1.9, teeth=12, color=MUTED):
    pts = []
    for k in range(teeth * 4):
        a = 2 * PI * k / (teeth * 4)
        rr = r + 0.28 if (k % 4) in (1, 2) else r
        pts.append([rr * np.cos(a), rr * np.sin(a), 0])
    g = Polygon(*pts).set_stroke(color, 4)
    return g


class S03Why(Base):
    CHAPTER = "Why It Matters"

    def construct(self):
        # ── s019 ──
        self.at("s019", 0.0)
        q = TB("Why this one operation?", 60, INK).move_to(UP * 0.4)
        self.play(FadeIn(q, shift=UP * 0.3), run_time=0.7)

        # ── s020 everything is a table ──
        self.at("s020", 0.0)
        data = mini_table([[5, 2, 7], [1, 8, 3], [6, 4, 9], [2, 2, 5]], BLUE_, cell=0.75, fs=32)
        data.move_to(LEFT * 0.2 + DOWN * 0.1)
        rl = T("rows = examples", 28, BLUE_).next_to(data, LEFT, buff=0.5)
        cl = T("columns = features", 28, BLUE_).next_to(data, UP, buff=0.35)
        self.play(FadeOut(q, shift=UP * 0.3), run_time=0.4)
        self.play(FadeIn(data.grid, lag_ratio=0.05), Create(data.br), run_time=1.0)
        self.play(FadeIn(rl), FadeIn(cl), run_time=0.5)
        self.play(*tint(data.boxes_row(1), BLUE_), run_time=0.5)
        self.play(*untint(data.boxes_row(1)), *tint(data.boxes_col(2), BLUE_), run_time=0.5)
        self.play(*untint(data.boxes_col(2)), run_time=0.3)

        # ── s021 photo / customers / sentence ──
        self.at("s021", 0.0)
        self.play(FadeOut(VGroup(data, rl, cl)), run_time=0.4)
        cards = VGroup()
        rng = np.random.default_rng(3)
        # photo: 5 x 5 brightness grid
        pv = [[int(v) for v in rng.integers(0, 10, 5)] for _ in range(5)]
        pg = VGroup()
        for i in range(5):
            for j in range(5):
                v = pv[i][j]
                sq = Square(0.46).set_stroke(GRID, 1).set_fill(interpolate_color(ManimColor(BG), ManimColor(INK), v / 9 * 0.8), 1)
                sq.qa_container = True
                n = T(str(v), 18, BG if v > 5 else INK).move_to(sq)
                sq.move_to(RIGHT * j * 0.48 + DOWN * i * 0.48); n.move_to(sq)
                pg.add(sq, n)
        cust = Mat([[34, 12, 3], [51, 4, 8], [27, 19, 1]], BLUE_, cell=0.62, fs=24, gap=0.06)
        ch = VGroup(*[T(s, 18, INK2) for s in ("age", "visits", "buys")])
        for j, t in enumerate(ch):
            t.next_to(cust.cell[0][j], UP, buff=0.14)
        words = ["the", "cat", "sat"]
        sent = VGroup()
        for w in words:
            wt = T(w, 24, INK, weight=BOLD)
            vec = Mat([[round(float(x), 1) for x in rng.uniform(-1, 1, 3)]], VIOLET, cell=0.62, fs=16, gap=0.05)
            sent.add(VGroup(wt, T("→", 24, MUTED), vec).arrange(RIGHT, buff=0.18))
        sent.arrange(DOWN, buff=0.28, aligned_edge=RIGHT)
        for content, title in ((pg, "a photo"), (VGroup(ch, cust), "customers"), (sent, "a sentence")):
            box = card(4.15, 4.3)
            tt = T(title, 30, INK, weight=BOLD).move_to(box.get_top() + DOWN * 0.42)
            content.move_to(box.get_center() + DOWN * 0.15)
            il = T("illustration", 18, MUTED).move_to(box.get_bottom() + UP * 0.3)
            cards.add(VGroup(box, tt, content, il))
        cards.arrange(RIGHT, buff=0.3).move_to(UP * 0.1)
        for k, w in enumerate(["photo", "spreadsheet", "sentence"]):
            idx = word_index("s021", w)
            self.until(word_time("s021", idx) - 0.2)
            self.play(FadeIn(cards[k], shift=UP * 0.3), run_time=0.7)

        # ── s022 weights ──
        self.at("s022", 0.0)
        D = Mat([[5, 2, 7], [1, 8, 3]], BLUE_, cell=0.8, fs=34).move_to(LEFT * 4.2 + UP * 0.2)
        W = Mat([[1, 4], [2, 0], [3, 1]], ORANGE_, cell=0.8, fs=34).move_to(RIGHT * 4.2 + UP * 0.2)
        dl = T("data", 30, BLUE_, weight=BOLD).next_to(D, DOWN, buff=0.35)
        wl = T("weights", 30, ORANGE_, weight=BOLD).next_to(W, DOWN, buff=0.35)
        self.play(FadeOut(cards), run_time=0.4)
        self.play(FadeIn(D), FadeIn(dl), run_time=0.5)
        self.play(FadeIn(W, shift=LEFT * 0.6), FadeIn(wl), run_time=0.7)

        # ── s023 data meets weights -> result ──
        self.at("s023", 0.0)
        Rm = Mat([[None, None], [None, None]], VIOLET, cell=0.8, fs=34).move_to(UP * 0.2)
        rlab = T("result", 30, VIOLET, weight=BOLD).next_to(Rm, DOWN, buff=0.35)
        self.play(VGroup(D, dl).animate.shift(RIGHT * 0.9), VGroup(W, wl).animate.shift(LEFT * 0.9), run_time=0.7)
        self.play(FadeIn(Rm, scale=0.6), FadeIn(rlab), run_time=0.6)
        self.play(*tint(Rm.boxes_row(0) + Rm.boxes_row(1), VIOLET), run_time=0.5)

        # ── s024 share of the work (illustration) ──
        self.at("s024", 0.0)
        self.play(FadeOut(VGroup(D, dl, W, wl, Rm, rlab)), run_time=0.4)
        nl = NumberLine(x_range=[0, 100, 10], length=11, color=INK2, stroke_width=3, include_tip=False, tick_size=0.09)
        nl.move_to(DOWN * 0.6)
        nums = VGroup(*[T(f"{v}", 22, INK2).next_to(nl.n2p(v), DOWN, buff=0.16) for v in range(0, 101, 10)])
        ttl = T("share of the computing (illustration)", 24, MUTED).next_to(nums, DOWN, buff=0.22).align_to(nl, LEFT)
        mm = Rectangle(width=nl.n2p(88)[0] - nl.n2p(0)[0], height=0.8).set_stroke(width=0).set_fill(VIOLET, 0.9)
        mm.move_to(nl.n2p(0), aligned_edge=DL).shift(UP * 0.12)
        oth = Rectangle(width=nl.n2p(100)[0] - nl.n2p(88)[0], height=0.8).set_stroke(width=0).set_fill(MUTED, 0.6)
        oth.next_to(mm, RIGHT, buff=0)
        lm = T("matrix multiplication", 30, VIOLET, weight=BOLD).next_to(mm, UP, buff=0.25)
        lo = T("everything else", 24, MUTED).next_to(oth, UP, buff=0.25).align_to(oth, RIGHT)
        lm.align_to(mm, LEFT)
        self.play(Create(nl), FadeIn(nums), FadeIn(ttl), run_time=0.7)
        self.play(GrowFromEdge(mm, LEFT), run_time=1.0)
        self.play(FadeIn(lm), GrowFromEdge(oth, LEFT), FadeIn(lo), run_time=0.6)

        # ── s025 engine room ──
        self.at("s025", 0.0)
        gr = gear(1.9).move_to(UP * 0.3)
        core = Mat(R_VALS, VIOLET, cell=0.8, fs=34).move_to(gr)
        self.play(FadeOut(VGroup(nl, nums, ttl, mm, oth, lm, lo)), run_time=0.4)
        self.play(Create(gr), FadeIn(core, scale=0.7), run_time=0.9)
        self.play(Rotate(gr, PI / 6), run_time=1.4)

        # ── s026 you already did it ──
        self.at("s026", 0.0)
        R = Mat(R_VALS, VIOLET, cell=1.6, fs=56).move_to(RIGHT * 0.5 + UP * 0.1)
        rl2 = row_labels(R, SHOPPERS, BLUE_, 30); cl2 = col_labels(R, SHOPS, ORANGE_, 28)
        self.play(FadeOut(gr), ReplacementTransform(core, R), run_time=0.8)
        self.play(FadeIn(rl2), FadeIn(cl2), run_time=0.5)
        self.play(Indicate(R.grid, color=VIOLET, scale_factor=1.05), run_time=0.8)
        self.finish()

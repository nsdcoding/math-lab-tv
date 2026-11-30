import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *


def chef(color=INK2, h=0.8):
    p = person(color, h, fill=0.2)
    hat = RoundedRectangle(corner_radius=0.06, width=h * 0.38, height=h * 0.2).set_stroke(color, 3).next_to(p[1], UP, buff=0.02)
    return VGroup(p, hat)


def chip_icon(s=2.4, color=VIOLET):
    body = RoundedRectangle(corner_radius=0.12, width=s, height=s).set_stroke(color, 4).set_fill(CELL_FILL, 1)
    body.qa_container = True
    pins = VGroup()
    for k in range(6):
        off = -s / 2 + (k + 0.5) * s / 6
        for d in (UP, DOWN):
            pins.add(Line(d * s / 2 + RIGHT * off, d * (s / 2 + 0.25) + RIGHT * off).set_stroke(color, 3))
        for d in (LEFT, RIGHT):
            pins.add(Line(d * s / 2 + UP * off, d * (s / 2 + 0.25) + UP * off).set_stroke(color, 3))
    return VGroup(pins, body)


class S10Speed(Base):
    CHAPTER = "Built for Speed"

    def construct(self):
        # ── s133 how can a computer keep up? ──
        self.at("s133", 0.0)
        big = TB("6,422,528", 64, WARN).move_to(UP * 0.6)
        sub = T("multiplications, one layer, one batch", 28, INK2).next_to(big, DOWN, buff=0.3)
        self.play(FadeIn(big), FadeIn(sub), run_time=0.6)
        q = TB("How does a computer keep up?", 44, INK).move_to(DOWN * 1.6)
        self.play(FadeIn(q, shift=UP * 0.2), run_time=0.5)

        # ── s134 does Maya's total need Leo's? ──
        self.at("s134", 0.0)
        self.play(FadeOut(VGroup(big, sub, q)), run_time=0.4)
        R = Mat(R_VALS, VIOLET, cell=1.3, fs=52, gap=0.9).move_to(LEFT * 1.4 + UP * 0.2)
        rl = row_labels(R, SHOPPERS, BLUE_, 28); cl = col_labels(R, SHOPS, ORANGE_, 26)
        self.play(FadeIn(R), FadeIn(rl), FadeIn(cl), run_time=0.6)
        arr = Arrow(R.cell[0][0].get_bottom(), R.cell[1][0].get_top(), buff=0.12, color=MUTED, stroke_width=5)
        ques = T("does Leo wait for Maya?", 26, MUTED).move_to(RIGHT * 4.2 + UP * 0.2)
        self.play(GrowArrow(arr), FadeIn(ques), run_time=0.6)

        # ── s135 no: each cell needs only its row and column ──
        self.at("s135", 0.0)
        x = cross(RED_, 0.22).move_to(arr).shift(RIGHT * 0.45)
        self.play(Create(x), run_time=0.4)
        self.play(FadeOut(VGroup(arr, x, ques)), run_time=0.4)
        tags = VGroup()
        for i in range(2):
            for j in range(2):
                tags.add(T(f"row {i + 1} · col {j + 1}", 20, INK2).next_to(R.cell[i][j], DOWN, buff=0.12))
        self.play(LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.2), run_time=1.0)
        self.play(*tint([c for r in R.cell for c in r], AQUA), run_time=0.5)

        # ── s136 all at the same time ──
        self.at("s136", 0.0)
        workers = VGroup(*[person(AQUA, 0.6, 0.3).next_to(R.cell[i][j], RIGHT, buff=0.15) for i in range(2) for j in range(2)])
        self.play(LaggedStart(*[FadeIn(w, scale=0.5) for w in workers], lag_ratio=0.05), run_time=0.6)
        tm = VGroup(T("one at a time:", 26, INK2), TB("4 steps", 30, MUTED), T("all at once:", 26, INK2), TB("1 step", 30, AQUA)
                    ).arrange_in_grid(2, 2, buff=(0.3, 0.2), col_alignments="rl").move_to(RIGHT * 4.4 + UP * 0.2)
        self.play(FadeIn(tm[:2]), run_time=0.4)
        self.play(FadeIn(tm[2:]), *[Indicate(w, color=AQUA) for w in workers], run_time=0.8)

        # ── s137 a few brilliant chefs ──
        self.at("s137", 0.0)
        self.play(FadeOut(VGroup(R, rl, cl, tags, workers, tm)), run_time=0.4)
        chefs = VGroup(*[chef(ORANGE_, 0.9) for _ in range(8)]).arrange_in_grid(2, 4, buff=(0.45, 0.4)).move_to(LEFT * 3.6 + UP * 0.4)
        ct = T("normal processor: a few powerful cores", 24, ORANGE_).next_to(chefs, DOWN, buff=0.45)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in chefs], lag_ratio=0.1), FadeIn(ct), run_time=1.0)

        # ── s138 a stadium full of people ──
        self.at("s138", 0.0)
        grid = VGroup(*[Dot(radius=0.033, color=AQUA) for _ in range(40 * 24)]).arrange_in_grid(24, 40, buff=0.06)
        grid.move_to(RIGHT * 3.6 + UP * 0.75)
        gt = T("graphics chip: thousands of simple cores", 22, AQUA).next_to(grid, DOWN, buff=0.35)
        ct.align_to(gt, DOWN)
        self.play(FadeIn(grid, lag_ratio=0.0005), FadeIn(gt), run_time=1.4)
        so = T("shape only", 20, MUTED).next_to(grid, UP, buff=0.2)
        self.play(FadeIn(so), run_time=0.3)

        # ── s139 the stadium wins ──
        self.at("s139", 0.0)
        self.play(FadeOut(VGroup(chefs, ct, grid, gt, so)), run_time=0.4)
        axg = xy_axes([0, 3, 1], [0, 10, 2], 6.5, 3.6, None, "cells done per tick", x_labels={}, font_size=22, y_vertical=True)
        axg.move_to(LEFT * 1.0 + UP * 0.35)
        ax = axg.ax
        b1 = bar(ax, 0.75, 1, ORANGE_, 1.1); b2 = bar(ax, 2.25, 9.5, AQUA, 1.1)
        l1 = T("few cores", 22, ORANGE_).next_to(ax.c2p(0.75, 0), DOWN, buff=0.18)
        l2 = T("thousands of cores", 22, AQUA).next_to(ax.c2p(2.25, 0), DOWN, buff=0.18)
        il = T("illustration", 20, MUTED).next_to(axg, RIGHT, buff=0.5).align_to(ax, UP)
        self.play(Create(ax), FadeIn(axg.labs), FadeIn(axg.yt), FadeIn(l1), FadeIn(l2), FadeIn(il), run_time=0.6)
        self.play(GrowFromEdge(b1, DOWN), run_time=0.5)
        self.play(GrowFromEdge(b2, DOWN), run_time=1.0)

        # ── s140 special circuits multiply a whole block at once ──
        self.at("s140", 0.0)
        self.play(FadeOut(VGroup(ax, axg.labs, axg.yt, b1, b2, l1, l2, il)), run_time=0.4)
        cells = VGroup(*[Square(0.36).set_stroke(GRID, 2).set_fill(CELL_FILL, 1) for _ in range(64)]).arrange_in_grid(8, 8, buff=0.06)
        cells.move_to(UP * 0.3)
        self.play(FadeIn(cells, lag_ratio=0.01), run_time=0.7)
        def tile(ti, tj):
            return VGroup(*[cells[(ti * 4 + a) * 8 + tj * 4 + b] for a in range(4) for b in range(4)])
        tl = T("one tile, one step", 26, VIOLET, weight=BOLD).next_to(cells, RIGHT, buff=0.6)
        for n, (ti, tj) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
            t_ = tile(ti, tj)
            self.play(t_.animate.set_fill(VIOLET, 0.85), run_time=0.45)
            if n == 0:
                self.play(FadeIn(tl), run_time=0.3)

        # ── s141 tiles stream through like cars through toll booths ──
        self.at("s141", 0.0)
        self.play(FadeOut(tl), cells.animate.set_fill(CELL_FILL, 1), run_time=0.4)
        self.play(cells.animate.move_to(LEFT * 4.6 + UP * 0.3).scale(0.7), run_time=0.6)
        booths = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.7, height=1.0).set_stroke(INK2, 3) for _ in range(4)]
                        ).arrange(DOWN, buff=0.2).move_to(UP * 0.3)
        bt = T("special circuits", 22, INK2).next_to(booths, UP, buff=0.25)
        out = VGroup(*[Square(0.36 * 0.7).set_stroke(GRID, 2).set_fill(VIOLET, 0.85) for _ in range(64)]).arrange_in_grid(8, 8, buff=0.06 * 0.7)
        out.move_to(RIGHT * 4.6 + UP * 0.3)
        self.play(FadeIn(booths), FadeIn(bt), run_time=0.5)
        for (ti, tj) in [(0, 0), (0, 1), (1, 0), (1, 1)]:
            src = tile(ti, tj)
            dst = VGroup(*[out[(ti * 4 + a) * 8 + tj * 4 + b] for a in range(4) for b in range(4)])
            mover = src.copy().set_fill(VIOLET, 0.85)
            self.play(mover.animate.move_to(booths[ti * 2 + tj]), run_time=0.35)
            self.play(ReplacementTransform(mover, dst), run_time=0.45)

        # ── s142 built for row · column ──
        self.at("s142", 0.0)
        self.play(FadeOut(VGroup(cells, booths, bt, out)), run_time=0.5)
        ch = chip_icon(2.4).move_to(UP * 0.5)
        mini = VGroup(Mat([[4, 1, 2]], BLUE_, cell=0.42, fs=20, gap=0.05), TB("·", 36, INK),
                      Mat([[1], [3], [2]], ORANGE_, cell=0.42, fs=20, gap=0.05)).arrange(RIGHT, buff=0.15).move_to(ch)
        cap = T("built for row · column", 34, VIOLET, weight=BOLD).next_to(ch, DOWN, buff=0.6)
        self.play(FadeIn(ch), run_time=0.6)
        self.play(FadeIn(mini), run_time=0.5)
        self.play(FadeIn(cap, shift=UP * 0.2), run_time=0.5)
        self.until(self.ch["t1"] - 0.6)
        self.play(FadeOut(VGroup(ch, mini, cap)), run_time=0.4)
        self.finish()

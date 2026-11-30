import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *


def chat_bubble(s=1.0):
    b = RoundedRectangle(corner_radius=0.4 * s, width=3.2 * s, height=1.9 * s).set_stroke(VIOLET, 5).set_fill(CELL_FILL, 1)
    tail = Polygon(b.get_bottom() + LEFT * 0.7 * s, b.get_bottom() + LEFT * 0.2 * s,
                   b.get_bottom() + LEFT * 0.95 * s + DOWN * 0.55 * s).set_stroke(VIOLET, 5).set_fill(CELL_FILL, 1)
    dots_ = VGroup(*[Dot(radius=0.13 * s, color=VIOLET) for _ in range(3)]).arrange(RIGHT, buff=0.35 * s).move_to(b)
    return VGroup(tail, b, dots_)


class S01Hook(Base):
    CHAPTER = "Two Shopping Lists"

    def construct(self):
        # ── s001 Maya and Leo ──
        self.at("s001", 0.0)
        maya = shopper("Maya", BLUE_, 1.3).move_to(LEFT * 1.6 + UP * 0.3)
        leo = shopper("Leo", BLUE_, 1.3).move_to(RIGHT * 1.6 + UP * 0.3)
        self.play(FadeIn(maya, shift=UP * 0.3), FadeIn(leo, shift=UP * 0.3), run_time=0.8)
        self.play(Wiggle(maya[0]), Wiggle(leo[0]), run_time=0.9)

        # ── s002 Maya's list ──
        self.at("s002", 0.0)
        self.play(maya.animate.scale(0.8).move_to(LEFT * 5.5 + UP * 1.25),
                  leo.animate.scale(0.8).move_to(LEFT * 5.5 + DOWN * 1.15), run_time=0.8)
        lm = list_card(A_VALS[0]).move_to(LEFT * 2.6 + UP * 1.25)
        self.play(FadeIn(lm.box), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in lm.cols], lag_ratio=0.35), run_time=1.4)
        # ── s003 Leo's list ──
        self.at("s003", 0.0)
        ll = list_card(A_VALS[1]).move_to(LEFT * 2.6 + DOWN * 1.15)
        self.play(FadeIn(ll.box), LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in ll.cols], lag_ratio=0.35), run_time=1.4)

        # ── s004 two shops ──
        self.at("s004", 0.0)
        sc = shopfront("Corner Shop", ORANGE_, 2.7, 1.5).move_to(RIGHT * 1.85 + UP * 1.0)
        sm = shopfront("Big Market", ORANGE_, 2.7, 1.5).move_to(RIGHT * 5.15 + UP * 1.0)
        self.play(Create(sc[0]), FadeIn(sc[1:4]), FadeIn(sc[4], shift=DOWN * 0.2), run_time=1.0)
        self.until(word_time("s004", word_index("s004", "Big")) - 0.2)
        self.play(Create(sm[0]), FadeIn(sm[1:4]), FadeIn(sm[4], shift=DOWN * 0.2), run_time=1.0)
        # ── s005 Corner prices ──
        self.at("s005", 0.3)
        pc = price_row([r[0] for r in B_VALS]).next_to(sc, DOWN, buff=0.45)
        for k in range(3):
            self.play(FadeIn(pc[k], shift=DOWN * 0.2), run_time=0.45)
            self.wait(0.6)
        # ── s006 Market prices ──
        self.at("s006", 0.3)
        pm = price_row([r[1] for r in B_VALS]).next_to(sm, DOWN, buff=0.45)
        for k in range(3):
            self.play(FadeIn(pm[k], shift=DOWN * 0.2), run_time=0.45)
            self.wait(0.6)
        # ── s007 which shop? ──
        self.at("s007", 0.0)
        q = TB("?", 90, WARN).move_to(RIGHT * 0.1 + UP * 0.05)
        self.play(FadeIn(q, scale=0.4), run_time=0.4)
        self.play(Indicate(q, color=WARN, scale_factor=1.25), run_time=0.8)

        # ── s008 cost chart: Maya ──
        self.at("s008", 0.0)
        axg = xy_axes([0, 6, 1], [0, 14, 2], 8.4, 3.8, None, "total cost ($)", x_labels={}, font_size=22, y_vertical=True)
        axg.move_to(RIGHT * 0.4 + UP * 0.75)
        ax = axg.ax
        self.play(FadeOut(VGroup(maya, leo, lm, ll, sc, sm, pc, pm, q)), run_time=0.5)
        self.play(Create(ax), FadeIn(axg.labs), FadeIn(axg.yt), run_time=0.7)
        xs = [1, 2, 4, 5]
        vals = [R_VALS[0][0], R_VALS[0][1], R_VALS[1][0], R_VALS[1][1]]
        bars, vlabs, xl = VGroup(), VGroup(), VGroup()
        for x, v, s in zip(xs, vals, ["Corner", "Market", "Corner", "Market"]):
            b = bar(ax, x, v, BLUE_, width=1.0)
            bars.add(b)
            vlabs.add(TB(str(v), 34, INK).next_to(b, UP, buff=0.14))
            xl.add(T(s, 22, INK2).next_to(ax.c2p(x, 0), DOWN, buff=0.16))
        who = VGroup(T("Maya", 26, BLUE_, weight=BOLD).next_to(VGroup(xl[0], xl[1]), DOWN, buff=0.16),
                     T("Leo", 26, BLUE_, weight=BOLD).next_to(VGroup(xl[2], xl[3]), DOWN, buff=0.16))
        self.play(FadeIn(xl[:2]), FadeIn(who[0]), run_time=0.4)
        for k in (0, 1):
            self.play(GrowFromEdge(bars[k], DOWN), run_time=0.6)
            self.play(FadeIn(vlabs[k], shift=UP * 0.15), run_time=0.3)
        # ── s009 Leo ──
        self.at("s009", 0.0)
        self.play(FadeIn(xl[2:]), FadeIn(who[1]), run_time=0.4)
        for k in (2, 3):
            self.play(GrowFromEdge(bars[k], DOWN), run_time=0.6)
            self.play(FadeIn(vlabs[k], shift=UP * 0.15), run_time=0.3)
        # ── s010 split up: cheaper bars violet ──
        self.at("s010", 0.2)
        self.play(bars[0].animate.set_fill(VIOLET), bars[3].animate.set_fill(VIOLET),
                  bars[1].animate.set_fill(BLUE_, 0.35), bars[2].animate.set_fill(BLUE_, 0.35), run_time=0.7)
        s1 = pill("saves $1", VIOLET, 24).next_to(vlabs[0], UP, buff=0.2)
        s2 = pill("saves $2", VIOLET, 24).next_to(vlabs[3], UP, buff=0.2)
        self.until(word_time("s010", word_index("s010", "saves")) - 0.1)
        self.play(FadeIn(s1, shift=UP * 0.2), run_time=0.4)
        self.until(word_time("s010", word_index("s010", "Leo")))
        self.play(FadeIn(s2, shift=UP * 0.2), run_time=0.4)

        # ── s011 four sums -> 2 x 2 table ──
        self.at("s011", 0.0)
        R = Mat(R_VALS, VIOLET, cell=1.6, fs=56).move_to(RIGHT * 0.5 + UP * 0.1)
        rl = row_labels(R, SHOPPERS, BLUE_, 30); cl = col_labels(R, SHOPS, ORANGE_, 28)
        self.play(FadeOut(VGroup(ax, axg.labs, axg.yt, xl, who, s1, s2)), FadeOut(bars),
                  FadeIn(VGroup(*[c for r in R.cell for c in r])),
                  *[ReplacementTransform(vlabs[k], R.num[k // 2][k % 2]) for k in range(4)], run_time=1.0)
        self.add(R.grid)   # re-add so the numbers draw above their cells
        self.play(Create(R.br), FadeIn(rl), FadeIn(cl), run_time=0.6)

        # ── s012 a million shoppers ──
        self.at("s012", 0.0)
        big = VGroup(*[Square(0.3).set_stroke(VIOLET, 1.5, opacity=0.4)
                       for _ in range(44 * 15)]).arrange_in_grid(15, 44, buff=0.0).move_to(DOWN * 0.15)
        tag = pill("shape only", MUTED, 22).move_to(RIGHT * 5.3 + UP * 2.8)
        self.play(FadeOut(VGroup(rl, cl)), run_time=0.3)
        self.play(FadeOut(R, scale=3.0), LaggedStart(*[FadeIn(s) for s in big], lag_ratio=0.0008), run_time=1.6)
        self.play(FadeIn(tag), run_time=0.4)
        # ── s013 AI does this billions of times ──
        self.at("s013", 0.0)
        cb = chat_bubble(1.1).move_to(UP * 0.1)
        self.play(big.animate.set_stroke(opacity=0.12), FadeOut(tag), run_time=0.6)
        self.play(FadeIn(cb, scale=0.6), run_time=0.6)
        for _ in range(2):
            self.play(LaggedStart(*[Indicate(d, color=WARN, scale_factor=1.4) for d in cb[2]], lag_ratio=0.25), run_time=1.0)

        # ── s014 title card ──
        self.at("s014", 0.0)
        title = topic_title()
        self.play(FadeOut(cb), FadeOut(big), run_time=0.6)
        self.until(word_time("s014", word_index("s014", "matrix")) - 0.2)
        self.play(FadeIn(title[0], scale=0.9), run_time=0.8)
        self.play(FadeIn(title[1], shift=UP * 0.2), run_time=0.6)
        self.finish()

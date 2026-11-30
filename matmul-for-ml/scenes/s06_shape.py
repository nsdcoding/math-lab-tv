import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *


def quiz(s1, s2, fs=60):
    g = shape_eq(s1, s2, fs=fs)
    box = card(g.width + 1.0, g.height + 0.8, MUTED)
    g.move_to(box)
    return VGroup(box, g)


class S06Shape(Base):
    CHAPTER = "The Shape Rule"

    def construct(self):
        # ── s069 shapes side by side ──
        self.at("s069", 0.0)
        ta = shape_tag(2, 3, BLUE_, 56); tb = shape_tag(3, 2, ORANGE_, 56)
        tags = VGroup(ta, tb).arrange(RIGHT, buff=2.0).move_to(UP * 0.5)
        la = T("baskets", 28, BLUE_).next_to(ta, DOWN, buff=0.3)
        lb = T("prices", 28, ORANGE_).next_to(tb, DOWN, buff=0.3)
        self.play(FadeIn(ta, shift=RIGHT * 0.3), FadeIn(la), run_time=0.6)
        self.play(FadeIn(tb, shift=LEFT * 0.3), FadeIn(lb), run_time=0.6)

        # ── s070 write them next to each other ──
        self.at("s070", 0.0)
        eq = shape_eq((2, 3), (3, 2), fs=84).move_to(UP * 1.2)
        self.play(FadeOut(VGroup(la, lb)), ReplacementTransform(ta, VGroup(eq.r1, eq[2], eq.k1)),
                  ReplacementTransform(tb, VGroup(eq.k2, eq[8], eq.c2)), FadeIn(VGroup(eq[0], eq[4], eq[5], eq[6], eq[10])), run_time=0.9)

        # ── s071 inside numbers must match ──
        self.at("s071", 0.0)
        self.play(eq.k1.animate.set_color(WARN), eq.k2.animate.set_color(WARN), run_time=0.5)
        br = Brace(VGroup(eq.k1, eq.k2), DOWN, color=WARN, buff=0.25)
        bt = T("must match", 34, WARN, weight=BOLD).next_to(br, DOWN, buff=0.15)
        self.play(GrowFromCenter(br), FadeIn(bt), run_time=0.6)

        # ── s072 every item needs a price ──
        self.at("s072", 0.0)
        top = VGroup(eq, br, bt)
        self.play(top.animate.scale(0.55).move_to(UP * 2.45 + RIGHT * 1.5), run_time=0.7)
        colA = Mat([[v] for v in A_VALS[0]], BLUE_, cell=0.85, fs=40).move_to(LEFT * 2.2 + DOWN * 0.45)
        colB = Mat([[r[0]] for r in B_VALS], ORANGE_, cell=0.85, fs=40).move_to(RIGHT * 0.2 + DOWN * 0.45)
        side = row_labels(colA, ITEMS, INK2, 24)
        ha = T("Maya's items", 24, BLUE_, weight=BOLD).next_to(colA, UP, buff=0.25)
        hb = T("shop's prices", 24, ORANGE_, weight=BOLD).next_to(colB, UP, buff=0.25)
        self.play(FadeIn(colA), FadeIn(side), FadeIn(ha), run_time=0.6)
        self.play(FadeIn(colB), FadeIn(hb), run_time=0.6)
        links = VGroup(*[Line(colA.cell[i][0].get_right() + RIGHT * 0.14, colB.cell[i][0].get_left() + LEFT * 0.14).set_stroke(WARN, 4)
                         for i in range(3)])
        self.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.35), run_time=1.2)
        one = T("one price for every item", 28, WARN).next_to(colB, RIGHT, buff=0.6)
        self.play(FadeIn(one, shift=LEFT * 0.2), run_time=0.5)

        # ── s073 a shop with only two prices ──
        self.at("s073", 0.0)
        colB2 = Mat([[1], [3]], ORANGE_, cell=0.85, fs=40)
        colB2.move_to(colB.get_top(), aligned_edge=UP)
        self.play(FadeOut(one), FadeOut(links[2]), ReplacementTransform(colB, colB2), run_time=0.8)

        # ── s074 milk has nothing to pair with ──
        self.at("s074", 0.0)
        self.play(*tint([colA.cell[2][0]], RED_, 5), run_time=0.4)
        np_ = pill("no price!", RED_, 28).move_to([colB2.get_center()[0] + 0.3, colA.cell[2][0].get_y(), 0])
        self.play(FadeIn(np_, scale=1.3), run_time=0.4)
        x = cross(RED_, 0.22).next_to(np_, RIGHT, buff=0.3)
        self.play(Create(x), run_time=0.4)

        # ── s075 back to three prices ──
        self.at("s075", 0.0)
        colB3 = Mat([[r[0]] for r in B_VALS], ORANGE_, cell=0.85, fs=40).move_to(colB2.get_top(), aligned_edge=UP)
        self.play(FadeOut(VGroup(np_, x)), *untint([colA.cell[2][0]]), ReplacementTransform(colB2, colB3), run_time=0.7)
        self.play(Create(links[2]), run_time=0.4)
        self.play(br.animate.set_color(AQUA), bt.animate.set_color(AQUA), run_time=0.6)

        # ── s076 outside numbers give the answer's shape ──
        self.at("s076", 0.0)
        self.play(FadeOut(VGroup(colA, colB3, side, ha, hb, links)), run_time=0.4)
        self.play(top.animate.scale(1 / 0.55).move_to(UP * 1.4), run_time=0.7)
        self.play(eq.r1.animate.set_color(VIOLET), eq.c2.animate.set_color(VIOLET), run_time=0.4)
        ans = VGroup(T("→", 72, MUTED), shape_tag(2, 2, VIOLET, 84)).arrange(RIGHT, buff=0.35).next_to(eq, RIGHT, buff=0.4)
        if ans.get_right()[0] > 6.6:
            VGroup(top, ans).shift(LEFT * (ans.get_right()[0] - 6.6))
        self.play(FadeIn(ans, shift=LEFT * 0.3), run_time=0.6)

        # ── s077 two shoppers by two shops ──
        self.at("s077", 0.0)
        Rm = Mat(R_VALS, VIOLET, cell=1.0, fs=44, gap=0.16).next_to(ans, DOWN, buff=1.4)
        rl = row_labels(Rm, SHOPPERS, BLUE_, 26); cl = col_labels(Rm, SHOPS, ORANGE_, 22)
        self.play(FadeIn(Rm, shift=UP * 0.2), FadeIn(rl), FadeIn(cl), run_time=0.7)

        # ── s078 general rule ──
        self.at("s078", 0.0)
        self.play(FadeOut(VGroup(top, ans, Rm, rl, cl)), run_time=0.5)
        gen = MathTex(r"(", r"n", r"\times", r"k", r")", r"\cdot", r"(", r"k", r"\times", r"m", r")", r"\;\to\;",
                      r"(", r"n", r"\times", r"m", r")", font_size=110).move_to(UP * 1.5)
        if gen.width > 12: gen.scale_to_fit_width(12)
        for k_ in (1, 13): gen[k_].set_color(BLUE_)
        for k_ in (9, 15): gen[k_].set_color(ORANGE_)
        for k_ in (3, 7): gen[k_].set_color(WARN)
        self.play(Write(gen), run_time=1.6)
        self.play(Indicate(VGroup(gen[3], gen[7]), color=WARN), run_time=0.8)

        # ── s079 plain words ──
        self.at("s079", 0.0)
        cards_ = VGroup(defcard("n", "how many rows of data", BLUE_, 30, w=8.4),
                        defcard("m", "how many outputs you want", ORANGE_, 30, w=8.4),
                        defcard("k", "shared, then used up by the adding", WARN, 30, w=8.4)).arrange(DOWN, buff=0.25).move_to(DOWN * 1.0)
        for n, kw in enumerate(["n", "m", "k"]):
            idx = [q for q, x in enumerate(SEGS["s079"]["text"].split()) if x.strip(",.").lower() == kw][0]
            self.until(word_time("s079", idx) - 0.15)
            self.play(FadeIn(cards_[n], shift=UP * 0.2), run_time=0.5)

        # ── s080 count the work: 4 cells × 3 multiplications ──
        self.at("s080", 0.0)
        self.play(FadeOut(VGroup(gen, cards_)), run_time=0.5)
        axg = xy_axes([0, 5, 1], [0, 4, 1], 5.0, 3.6, "answer cell", "multiplication", x_labels={1: "1", 2: "2", 3: "3", 4: "4"},
                      font_size=24, y_vertical=True)
        axg.move_to(LEFT * 2.8 + UP * 0.15)
        ax = axg.ax
        self.play(Create(ax), FadeIn(axg.labs), FadeIn(axg.xt), FadeIn(axg.yt), run_time=0.7)
        dots_ = VGroup(*[dot(WARN, 0.16).move_to(ax.c2p(c, r)) for c in range(1, 5) for r in range(1, 4)])
        self.until(word_time("s080", word_index("s080", "each")) - 0.1)
        self.play(LaggedStart(*[FadeIn(d, scale=0.4) for d in dots_[:3]], lag_ratio=0.25), run_time=0.8)
        self.until(word_time("s080", word_index("s080", "four")) - 0.1)
        self.play(LaggedStart(*[FadeIn(d, scale=0.4) for d in dots_[3:]], lag_ratio=0.08), run_time=1.2)
        tally = VGroup(T("4 cells", 40, VIOLET, weight=BOLD), T("× 3 multiplications", 36, INK),
                       T("= 12", 56, WARN, weight=BOLD)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 0.4)
        self.until(word_time("s080", word_index("s080", "twelve")) - 0.3)
        self.play(FadeIn(tally, shift=LEFT * 0.2), run_time=0.6)

        # ── s081 work = n × k × m ──
        self.at("s081", 0.0)
        wk = VGroup(T("work", 36, INK2), T("=", 36, MUTED), TB("n × k × m", 44, WARN)).arrange(RIGHT, buff=0.25)
        wk.next_to(tally, DOWN, buff=0.6).align_to(tally, LEFT)
        self.play(FadeIn(wk, shift=UP * 0.2), run_time=0.6)
        self.play(Indicate(wk[2], color=WARN), run_time=0.8)

        # ── s082 quiz 1 ──
        self.at("s082", 0.0)
        self.play(FadeOut(VGroup(ax, axg.labs, axg.xt, axg.yt, dots_, tally, wk)), run_time=0.5)
        q1 = quiz((3, 4), (4, 5)).move_to(UP * 0.5)
        self.play(FadeIn(q1, scale=0.9), run_time=0.6)
        # ── s083 works: 3 × 5 ──
        self.at("s083", 0.0)
        g1 = q1[1]
        self.play(g1.k1.animate.set_color(AQUA), g1.k2.animate.set_color(AQUA), run_time=0.4)
        ok = VGroup(check(AQUA, 0.4), T("→", 52, MUTED), shape_tag(3, 5, VIOLET, 60)).arrange(RIGHT, buff=0.3).next_to(q1, DOWN, buff=0.4)
        self.play(FadeIn(ok, shift=UP * 0.2), run_time=0.6)

        # ── s084 quiz 2 ──
        self.at("s084", 0.0)
        q2 = quiz((2, 3), (2, 3)).move_to(UP * 0.5)
        self.play(FadeOut(VGroup(q1, ok)), FadeIn(q2, scale=0.9), run_time=0.6)
        # ── s085 doesn't match ──
        self.at("s085", 0.0)
        g2 = q2[1]
        self.until(word_time("s085", word_index("s085", "three")) - 0.1)
        self.play(g2.k1.animate.set_color(RED_), g2.k2.animate.set_color(RED_), q2[0].animate.set_stroke(RED_), run_time=0.5)
        nx = VGroup(cross(RED_, 0.28), T("doesn't fit", 36, RED_, weight=BOLD)).arrange(RIGHT, buff=0.35).next_to(q2, DOWN, buff=0.45)
        self.play(FadeIn(nx, shift=UP * 0.2), run_time=0.5)
        # ── s086 park it ──
        self.at("s086", 0.0)
        self.play(FadeOut(nx), q2.animate.scale(0.5).move_to(RIGHT * 5.0 + UP * 2.4), run_time=0.8)
        self.until(self.ch["t1"] - 0.6)
        self.play(FadeOut(q2), run_time=0.4)
        self.finish()

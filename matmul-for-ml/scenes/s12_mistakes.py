import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *


def mtitle(n, text, color=RED_):
    num = step_chip(n, text, color, 34)
    return num


class S12Mistakes(Base):
    CHAPTER = "Common Mistakes"

    def construct(self):
        # ── s155 the mistakes almost everyone makes ──
        self.at("s155", 0.0)
        t = TB("Common mistakes", 60, RED_).move_to(UP * 0.4)
        self.play(FadeIn(t, shift=UP * 0.2), run_time=0.6)

        # ── s156 mistake 1: cell by cell ──
        self.at("s156", 0.0)
        m1 = mtitle(1, "multiplying cell by cell").move_to(UP * 2.4)
        self.play(FadeOut(t), FadeIn(m1, shift=DOWN * 0.2), run_time=0.6)

        # ── s157 multiply the numbers in the same position ──
        self.at("s157", 0.0)
        r1 = Mat([A_VALS[0]], BLUE_, cell=0.9, fs=44, gap=0.25).move_to(LEFT * 1.9 + UP * 1.05)
        r2 = Mat([[1, 3, 2]], ORANGE_, cell=0.9, fs=44, gap=0.25).move_to(LEFT * 1.9 + DOWN * 0.35)
        l1 = T("Maya's basket", 24, BLUE_).next_to(r1, LEFT, buff=0.35)
        l2 = T("Corner prices", 24, ORANGE_).next_to(r2, LEFT, buff=0.35)
        self.play(FadeIn(r1), FadeIn(l1), run_time=0.5)
        self.play(FadeIn(r2), FadeIn(l2), run_time=0.5)
        arrs = VGroup(*[Arrow(r2.cell[0][j].get_bottom(), r2.cell[0][j].get_bottom() + DOWN * 0.6, buff=0.08, color=RED_, stroke_width=4,
                              max_tip_length_to_length_ratio=0.3) for j in range(3)])
        r3 = Mat([[4, 3, 4]], RED_, cell=0.9, fs=44, gap=0.25).next_to(r2, DOWN, buff=0.75)
        self.until(word_time("s157", word_index("s157", "Maya's")) - 0.2)
        self.play(LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.3), run_time=0.8)
        self.play(FadeIn(r3), run_time=0.5)

        # ── s158 never added up ──
        self.at("s158", 0.0)
        no = VGroup(cross(RED_, 0.2), T("three separate costs", 26, RED_)).arrange(RIGHT, buff=0.25).next_to(r3, RIGHT, buff=0.5)
        self.play(FadeIn(no), run_time=0.5)
        yes = VGroup(T("add them up:", 28, INK2), TB("4 + 3 + 4 = 11", 40, VIOLET)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        yes.move_to(RIGHT * 3.6 + UP * 0.6)
        self.until(word_time("s158", word_index("s158", "isn't")) - 0.3)
        self.play(FadeIn(yes, shift=LEFT * 0.2), run_time=0.6)

        # ── s159 code: * vs @ ──
        self.at("s159", 0.0)
        self.play(FadeOut(VGroup(r1, r2, r3, l1, l2, arrs, no, yes)), run_time=0.5)
        mono = lambda s, c: Text(s, font="DejaVu Sans Mono", font_size=44, color=c)
        rows = VGroup(VGroup(mono("a * b", RED_), T("→  cell by cell", 32, INK)).arrange(RIGHT, buff=0.6),
                      VGroup(mono("a @ b", VIOLET), T("→  matrix multiplication", 32, INK)).arrange(RIGHT, buff=0.6)
                      ).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        box = card(rows.width + 1.2, rows.height + 1.0, MUTED)
        rows.move_to(box)
        cc = VGroup(box, rows).move_to(UP * 0.2)
        gen = T("in a lot of code (generic)", 22, MUTED).next_to(cc, DOWN, buff=0.3)
        self.play(FadeIn(cc), FadeIn(gen), run_time=0.6)
        self.until(word_time("s159", word_index("s159", "star")) - 0.2)
        self.play(Indicate(rows[0], color=RED_, scale_factor=1.05), run_time=0.8)
        self.until(word_time("s159", word_index("s159", "at")) - 0.2)
        self.play(Indicate(rows[1], color=VIOLET, scale_factor=1.05), run_time=0.8)

        # ── s160 mistake 2: ignoring the shapes ──
        self.at("s160", 0.0)
        m2 = mtitle(2, "ignoring the shapes").move_to(UP * 2.4)
        self.play(FadeOut(VGroup(cc, gen)), ReplacementTransform(m1, m2), run_time=0.6)

        # ── s161 shapes side by side ──
        self.at("s161", 0.0)
        se = shape_eq((2, 3), (3, 2), fs=72).move_to(UP * 0.6)
        se.k1.set_color(WARN); se.k2.set_color(WARN)
        self.play(FadeIn(se), run_time=0.6)
        ans = VGroup(T("→", 60, MUTED), shape_tag(2, 2, VIOLET, 72)).arrange(RIGHT, buff=0.3).next_to(se, RIGHT, buff=0.35)
        VGroup(se, ans).move_to(UP * 0.6)
        br = Brace(VGroup(se.k1, se.k2), DOWN, color=WARN, buff=0.2)
        bt = T("inside: must match", 26, WARN).next_to(br, DOWN, buff=0.12)
        self.until(word_time("s161", word_index("s161", "inside")) - 0.2)
        self.play(GrowFromCenter(br), FadeIn(bt), run_time=0.6)
        self.until(word_time("s161", word_index("s161", "outside")) - 0.2)
        self.play(se.r1.animate.set_color(VIOLET), se.c2.animate.set_color(VIOLET), FadeIn(ans, shift=LEFT * 0.2), run_time=0.6)

        # ── s162 shape errors: check first ──
        self.at("s162", 0.0)
        err = pill("error: shapes do not match", RED_, 28).move_to(DOWN * 1.9)
        self.play(FadeIn(err, shift=UP * 0.2), run_time=0.5)
        rule = T("rule of thumb", 22, MUTED).next_to(err, RIGHT, buff=0.4)
        self.play(FadeIn(rule), run_time=0.4)
        self.until(word_time("s162", word_index("s162", "checking")) - 0.2)
        okp = VGroup(check(AQUA, 0.3), T("check the shapes first", 28, AQUA, weight=BOLD)).arrange(RIGHT, buff=0.3).move_to(err)
        self.play(ReplacementTransform(err, okp), FadeOut(rule), run_time=0.7)

        # ── s163 mistake 3: assuming order doesn't matter ──
        self.at("s163", 0.0)
        m3 = mtitle(3, "assuming A B = B A").move_to(UP * 2.4)
        self.play(FadeOut(VGroup(se, ans, br, bt, okp)), ReplacementTransform(m2, m3), run_time=0.6)

        # ── s164 2 × 2 totals vs 3 × 3 nonsense ──
        self.at("s164", 0.0)
        AB = Mat(R_VALS, VIOLET, cell=0.8, fs=38, gap=0.12).move_to(LEFT * 3.2 + DOWN * 0.1)
        BA = Mat(BA_VALS, MUTED, cell=0.8, fs=38, gap=0.12).move_to(RIGHT * 2.8 + DOWN * 0.1)
        for r in BA.num:
            for n in r:
                n.set_opacity(0.55)
        la = VGroup(TB("A B", 32, VIOLET), T("totals", 24, VIOLET)).arrange(RIGHT, buff=0.3).next_to(AB, UP, buff=0.3)
        lb = VGroup(TB("B A", 32, MUTED), T("nonsense", 24, MUTED)).arrange(RIGHT, buff=0.3).next_to(BA, UP, buff=0.3)
        self.play(FadeIn(AB), FadeIn(la), run_time=0.5)
        self.until(word_time("s164", word_index("s164", "B")) + 0.2)
        self.play(FadeIn(BA), FadeIn(lb), run_time=0.6)

        # ── s165 say the sentence ──
        self.at("s165", 0.0)
        self.play(FadeOut(VGroup(AB, BA, la, lb)), run_time=0.4)
        bub = RoundedRectangle(corner_radius=0.4, width=8.6, height=1.5).set_stroke(INK2, 3).set_fill(CELL_FILL, 1)
        bub.qa_container = True
        tail = Polygon(bub.get_bottom() + LEFT * 2.0, bub.get_bottom() + LEFT * 1.4, bub.get_bottom() + LEFT * 2.3 + DOWN * 0.5).set_stroke(INK2, 3)
        txt = VGroup(T("rows = shoppers,", 34, BLUE_, weight=BOLD), T("columns = shops", 34, ORANGE_, weight=BOLD)).arrange(RIGHT, buff=0.3).move_to(bub)
        sb = VGroup(bub, tail, txt).move_to(UP * 0.4)
        self.play(FadeIn(sb, scale=0.9), run_time=0.6)
        ck = check(AQUA, 0.4).next_to(bub, RIGHT, buff=0.4)
        self.until(word_time("s165", word_index("s165", "If")) - 0.2)
        self.play(Create(ck), run_time=0.5)

        # ── s166 bonus: nothing mysterious ──
        self.at("s166", 0.0)
        bonus = step_chip("+", "bonus: it's not mysterious", WARN, 34).move_to(UP * 2.4)
        self.play(FadeOut(VGroup(sb, ck)), ReplacementTransform(m3, bonus), run_time=0.6)
        cell = RoundedRectangle(corner_radius=0.2, width=9.0, height=2.0).set_stroke(VIOLET, 4).set_fill(CELL_FILL, 1)
        cell.qa_container = True
        inside = VGroup(T("4×1 + 1×3 + 2×2", 48, INK), T("=", 48, MUTED), TB("11", 64, VIOLET)).arrange(RIGHT, buff=0.35).move_to(cell)
        one = T("one cell = one dot product", 28, VIOLET).next_to(cell, DOWN, buff=0.3)
        small = Mat([[11]], VIOLET, cell=0.8, fs=38).move_to(UP * 0.2)
        self.play(FadeIn(small), run_time=0.4)
        self.until(word_time("s166", word_index("s166", "every")) - 0.2)
        self.play(ReplacementTransform(small, VGroup(cell, inside)), run_time=0.9)
        self.play(FadeIn(one), run_time=0.4)
        self.until(self.ch["t1"] - 0.6)
        self.play(FadeOut(VGroup(bonus, cell, inside, one)), run_time=0.4)
        self.finish()

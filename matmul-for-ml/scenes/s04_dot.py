import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *


class S04Dot(Base):
    CHAPTER = "Lists and Dot Products"

    def construct(self):
        # ── s027 Maya's list returns ──
        self.at("s027", 0.0)
        lm = list_card(A_VALS[0]).move_to(UP * 0.3)
        mt = T("Maya", 32, BLUE_, weight=BOLD).next_to(lm, UP, buff=0.3)
        self.play(FadeIn(lm, shift=UP * 0.3), FadeIn(mt), run_time=0.8)

        # ── s028 the list becomes a row ──
        self.at("s028", 0.0)
        row = Mat([A_VALS[0]], BLUE_, cell=1.25, fs=52).move_to(UP * 0.1)
        hdr = item_header(row, INK2, 24)
        self.play(FadeOut(mt), ReplacementTransform(lm.box, row.br), *[ReplacementTransform(lm.cols[k][1], row.num[0][k]) for k in range(3)],
                  *[ReplacementTransform(lm.cols[k][0], hdr[k][0]) for k in range(3)], run_time=1.0)
        self.add(row.grid)
        self.play(FadeIn(VGroup(*[h[1] for h in hdr])), run_time=0.5)

        # ── s029 vector ──
        self.at("s029", 0.0)
        dv = defbox("vector", "an ordered list of numbers", BLUE_).move_to(DOWN * 1.7)
        self.play(FadeIn(dv, shift=UP * 0.2), run_time=0.7)

        # ── s030 order matters ──
        self.at("s030", 0.0)
        for k, w in enumerate(["apples", "bread", "milk"]):
            idx = [i for i, x in enumerate(SEGS["s030"]["text"].split()) if x.strip(",.").lower() == w][0]
            self.until(word_time("s030", idx) - 0.15)
            self.play(*tint([row.cell[0][k]], WARN), Indicate(hdr[k], color=WARN, scale_factor=1.1), run_time=0.5)
            self.play(*untint([row.cell[0][k]]), run_time=0.25)

        # ── s031 Corner prices: a column ──
        self.at("s031", 0.0)
        self.play(FadeOut(dv), VGroup(row, hdr).animate.shift(LEFT * 2.6), run_time=0.6)
        colm = Mat([[r[0]] for r in B_VALS], ORANGE_, cell=1.0, fs=48).move_to(RIGHT * 3.2 + DOWN * 0.1)
        cl = T("Corner Shop prices", 28, ORANGE_, weight=BOLD).next_to(colm, UP, buff=0.3)
        self.play(FadeIn(colm, shift=LEFT * 0.4), FadeIn(cl), run_time=0.8)

        # ── s032 match up the pairs: row stands up next to the column ──
        self.at("s032", 0.0)
        colA = Mat([[v] for v in A_VALS[0]], BLUE_, cell=0.9, fs=44).move_to(LEFT * 3.2 + UP * 0.45)
        colB = Mat([[r[0]] for r in B_VALS], ORANGE_, cell=0.9, fs=44).move_to(LEFT * 1.0 + UP * 0.45)
        side = row_labels(colA, ITEMS, INK2, 26)
        ha = T("Maya buys", 26, BLUE_, weight=BOLD).next_to(colA, UP, buff=0.3)
        hb = T("Corner price", 26, ORANGE_, weight=BOLD).next_to(colB, UP, buff=0.3)
        self.play(FadeOut(hdr), FadeOut(cl), ReplacementTransform(row, colA), ReplacementTransform(colm, colB), run_time=1.0)
        self.add(colA.grid, colB.grid)
        self.play(FadeIn(side), FadeIn(ha), FadeIn(hb), run_time=0.5)
        links = VGroup(*[Line(colA.cell[i][0].get_right() + RIGHT * 0.14, colB.cell[i][0].get_left() + LEFT * 0.14)
                         .set_stroke(WARN, 4) for i in range(3)])
        self.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.3), run_time=0.9)

        # ── s033–s035 the three products ──
        prods = VGroup()
        for i, sid in enumerate(["s033", "s034", "s035"]):
            a, b = A_VALS[0][i], B_VALS[i][0]
            line = VGroup(TB(str(a), 40, BLUE_), T("×", 40, MUTED), TB(f"${b}", 40, ORANGE_),
                          T("=", 40, MUTED), TB(f"${a * b}", 40, WARN)).arrange(RIGHT, buff=0.2)
            line.move_to([1.0, colA.cell[i][0].get_y(), 0], aligned_edge=LEFT)
            prods.add(line)
            self.at(sid, 0.0)
            self.play(*tint([colA.cell[i][0], colB.cell[i][0]], WARN), run_time=0.3)
            self.play(FadeIn(line[:3], shift=RIGHT * 0.2), run_time=0.5)
            self.play(FadeIn(line[3:], shift=RIGHT * 0.2), run_time=0.4)
            self.play(*untint([colA.cell[i][0], colB.cell[i][0]]), run_time=0.3)

        # ── s036 add them up: stacked blocks ──
        self.at("s036", 0.0)
        axg = xy_axes([0, 1, 1], [0, 12, 2], 1.2, 3.1, None, "dollars", x_labels={}, font_size=20, y_vertical=True)
        axg.move_to(RIGHT * 5.7 + UP * 0.45)
        ax = axg.ax
        self.play(Create(ax), FadeIn(axg.labs), FadeIn(axg.yt), run_time=0.5)
        y0 = 0
        blocks = VGroup()
        cols_ = [AQUA, "#147a57", AQUA]
        for i, v in enumerate([4, 3, 4]):
            r = Rectangle(width=0.8, height=ax.c2p(0, v)[1] - ax.c2p(0, 0)[1]).set_stroke(BG, 2).set_fill(cols_[i], 0.95)
            r.move_to(ax.c2p(0.5, y0), aligned_edge=DOWN)
            y0 += v
            blocks.add(r)
            self.play(ReplacementTransform(prods[i][4].copy(), r), run_time=0.6)
        tot = TB("$11", 44, VIOLET).next_to(blocks, UP, buff=0.18)
        self.until(word_time("s036", word_index("s036", "eleven")) - 0.15)
        self.play(FadeIn(tot, scale=1.4), blocks.animate.set_fill(VIOLET, 0.9), run_time=0.6)

        # ── s037 dot product definition ──
        self.at("s037", 0.0)
        dd = defbox("dot product", "multiply matching pairs, then add them up", VIOLET, 30).move_to(DOWN * 2.05)
        self.play(FadeIn(dd, shift=UP * 0.2), run_time=0.7)

        # ── s038 notation with a dot ──
        self.at("s038", 0.0)
        everything = VGroup(colA, colB, side, ha, hb, links, prods, ax, axg.labs, axg.yt, blocks, tot)
        self.play(FadeOut(everything), dd.animate.move_to(DOWN * 1.9), run_time=0.6)
        f = VGroup(T("[4, 1, 2]", 56, BLUE_, weight=BOLD), TB("·", 72, WARN), T("[1, 3, 2]", 56, ORANGE_, weight=BOLD),
                   T("=", 56, MUTED), TB("11", 60, VIOLET)).arrange(RIGHT, buff=0.35).move_to(UP * 1.0)
        self.play(FadeIn(f, shift=UP * 0.2), run_time=0.7)
        arr = Arrow(f[1].get_bottom() + DOWN * 0.95, f[1].get_bottom() + DOWN * 0.15, buff=0, color=WARN, stroke_width=5,
                    max_tip_length_to_length_ratio=0.25)
        al = T("dot product", 28, WARN, weight=BOLD).next_to(arr, DOWN, buff=0.15)
        self.play(GrowArrow(arr), FadeIn(al), run_time=0.6)

        # ── s039 bar profiles: basket vs prices ──
        self.at("s039", 0.0)
        self.play(FadeOut(VGroup(f, arr, al, dd)), run_time=0.5)
        bx = xy_axes([0, 3, 1], [0, 4, 1], 6.6, 3.6, None, "amount", x_labels={}, font_size=22)
        bx.move_to(LEFT * 3.0 + UP * 0.25)
        B = bx.ax
        xl = VGroup(*[T(s, 24, INK2).next_to(B.c2p(k + 0.5, 0), DOWN, buff=0.18) for k, s in enumerate(ITEMS)])
        leg = VGroup(VGroup(Square(0.25).set_stroke(width=0).set_fill(BLUE_, 1), T("how many she buys", 22, BLUE_)).arrange(RIGHT, buff=0.15),
                     VGroup(Square(0.25).set_stroke(width=0).set_fill(ORANGE_, 1), T("Corner price ($)", 22, ORANGE_)).arrange(RIGHT, buff=0.15)
                     ).arrange(RIGHT, buff=0.5).next_to(bx, UP, buff=0.3).shift(RIGHT * 0.4)
        def bars_for(vals):
            return VGroup(*[bar(B, k + 0.33, v, BLUE_, width=0.5) for k, v in enumerate(vals)])
        bb = bars_for(A_VALS[0])
        pb = VGroup(*[bar(B, k + 0.67, B_VALS[k][0], ORANGE_, width=0.5) for k in range(3)])
        self.play(Create(B), FadeIn(bx.labs), FadeIn(bx.yt), FadeIn(xl), FadeIn(leg), run_time=0.7)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bb], lag_ratio=0.2),
                  LaggedStart(*[GrowFromEdge(b, DOWN) for b in pb], lag_ratio=0.2), run_time=1.2)

        # ── s040 Maya: big apples meet a small price ──
        self.at("s040", 0.0)
        rp = VGroup(T("lots of apples", 30, BLUE_, weight=BOLD), T("× cheap apples", 30, ORANGE_, weight=BOLD),
                    T("= a small cost", 30, WARN, weight=BOLD)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(RIGHT * 3.6 + UP * 1.2)
        tm = VGroup(T("Maya's total", 28, INK2), TB("$11", 48, VIOLET)).arrange(RIGHT, buff=0.3).next_to(rp, DOWN, buff=0.6).align_to(rp, LEFT)
        self.play(bb[1:].animate.set_fill(opacity=0.3), pb[1:].animate.set_fill(opacity=0.3), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rp], lag_ratio=0.5), run_time=1.6)
        self.play(bb.animate.set_fill(opacity=0.9), pb.animate.set_fill(opacity=0.9), FadeIn(tm), run_time=0.6)

        # ── s041 Leo: lots of bread meets an expensive price ──
        self.at("s041", 0.0)
        lb = bars_for(A_VALS[1])
        leg2 = VGroup(Square(0.25).set_stroke(width=0).set_fill(BLUE_, 1), T("how many he buys", 22, BLUE_)).arrange(RIGHT, buff=0.15)
        leg2.move_to(leg[0], aligned_edge=LEFT)
        rp2 = VGroup(T("lots of bread", 30, BLUE_, weight=BOLD), T("× pricey bread", 30, ORANGE_, weight=BOLD),
                     T("= 3 × 3 = 9", 30, WARN, weight=BOLD)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(rp, aligned_edge=UL)
        tl = VGroup(T("Leo's total", 28, INK2), TB("2 + 9 + 2 = $13", 40, VIOLET)).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to(tm, aligned_edge=UL)
        self.play(FadeOut(rp), FadeOut(tm), ReplacementTransform(bb, lb), ReplacementTransform(leg[0], leg2), run_time=0.8)
        self.play(lb[0].animate.set_fill(opacity=0.3), lb[2].animate.set_fill(opacity=0.3),
                  pb[0].animate.set_fill(opacity=0.3), pb[2].animate.set_fill(opacity=0.3), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rp2], lag_ratio=0.5), run_time=1.6)
        self.play(lb.animate.set_fill(opacity=0.9), pb.animate.set_fill(opacity=0.9), FadeIn(tl), run_time=0.6)

        # ── s042 a neuron will ask: how well does this match? ──
        self.at("s042", 0.0)
        mm = match_meter(0.82, VIOLET, 1.05).move_to(RIGHT * 4.0 + DOWN * 1.0)
        self.play(FadeOut(rp2), tl.animate.shift(UP * 1.6), run_time=0.5)
        self.play(FadeIn(mm[:2]), FadeIn(mm[3:]), run_time=0.5)
        nd = mm[2]
        nd.rotate(PI * 0.82, about_point=mm[3].get_center())
        self.add(nd)
        self.play(Rotate(nd, -PI * 0.82, about_point=mm[3].get_center()), run_time=1.0)
        self.until(self.seg_end("s042") - 0.6)
        self.play(FadeOut(VGroup(mm, tl, B, bx.labs, bx.yt, xl, leg[1], leg2, lb, pb)), run_time=0.5)
        self.finish()

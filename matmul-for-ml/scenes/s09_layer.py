import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *

IN_Y = [1.45, 0.0, -1.45]
OUT_Y = [0.95, -0.95]
X_IN, X_PORT, X_OUT = -4.3, -3.15, 0.9


def node(val, color, r=0.38, fs=34):
    c = Circle(radius=r).set_stroke(color, 4).set_fill(CELL_FILL, 1)
    c.qa_container = True
    t = TB("" if val is None else str(val), fs, color).move_to(c) if val is not None else VectorizedPoint(c.get_center())
    return VGroup(c, t)


def block(w, h, color, label, fs=30):
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(color, 3).set_fill(color, 0.18)
    r.qa_container = True
    t = TB(label, fs, color).move_to(r)
    return VGroup(r, t)


class S09Layer(Base):
    CHAPTER = "One Layer, One Multiplication"

    def build_net(self):
        ins = VGroup(*[node(None, BLUE_).move_to([X_IN, y, 0]) for y in IN_Y])
        outs = VGroup(*[node(None, VIOLET, 0.45).move_to([X_OUT, y, 0]) for y in OUT_Y])
        lines, wl = VGroup(), VGroup()
        for i, y in enumerate(IN_Y):
            for j in range(2):
                dy = 0.2 if j == 0 else -0.2
                st = np.array([X_PORT, y + dy, 0])
                en = outs[j][0].get_center()
                d = (en - st) / np.linalg.norm(en - st)
                ln = Line(st, en - d * 0.5).set_stroke(ORANGE_, 3, opacity=0.8)
                lines.add(ln)
                w = TB(str(B_VALS[i][j]), 24, ORANGE_).move_to([X_PORT - 0.32, y + dy, 0])
                wl.add(w)
        stubs = VGroup(*[Line(ins[i][0].get_right(), [X_PORT - 0.6, IN_Y[i], 0]).set_stroke(ORANGE_, 3, opacity=0.8) for i in range(3)])
        inl = VGroup(*[T(f"input {i + 1}", 24, INK2).next_to(ins[i], LEFT, buff=0.3) for i in range(3)])
        outl = VGroup(*[T(f"output {j + 1}", 24, INK2).next_to(outs[j], RIGHT, buff=0.3) for j in range(2)])
        return ins, outs, lines, wl, stubs, inl, outl

    def construct(self):
        # ── s107 a tiny network ──
        self.at("s107", 0.0)
        ins, outs, lines, wl, stubs, inl, outl = self.build_net()
        self.play(LaggedStart(*[FadeIn(n, scale=0.6) for n in ins], lag_ratio=0.2), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(n, scale=0.6) for n in outs], lag_ratio=0.2), run_time=0.6)
        self.play(Create(stubs), LaggedStart(*[Create(l) for l in lines], lag_ratio=0.1), run_time=1.2)
        # ── s108 three in, two out ──
        self.at("s108", 0.0)
        self.until(word_time("s108", word_index("s108", "three")) - 0.1)
        self.play(FadeIn(inl, shift=RIGHT * 0.2), run_time=0.5)
        self.until(word_time("s108", word_index("s108", "two")) - 0.1)
        self.play(FadeIn(outl, shift=LEFT * 0.2), run_time=0.5)
        # ── s109 each line carries a weight ──
        self.at("s109", 0.0)
        wq = VGroup(*[TB("w", 24, ORANGE_).move_to(w) for w in wl])
        self.play(LaggedStart(*[FadeIn(w, scale=0.5) for w in wq], lag_ratio=0.12), run_time=1.2)
        self.play(LaggedStart(*[ShowPassingFlash(l.copy().set_stroke(WARN, 6), time_width=0.5) for l in lines], lag_ratio=0.1), run_time=1.2)

        # ── s110 Maya's basket goes in ──
        self.at("s110", 0.0)
        vals = VGroup(*[TB(str(v), 34, BLUE_).move_to(ins[i][0]) for i, v in enumerate(A_VALS[0])])
        self.play(LaggedStart(*[FadeIn(v, scale=1.4) for v in vals], lag_ratio=0.25), run_time=1.0)
        mt = T("Maya's basket", 26, BLUE_, weight=BOLD).next_to(ins, UP, buff=0.3)
        self.play(FadeIn(mt), run_time=0.4)

        # ── s111 prices as weights ──
        self.at("s111", 0.0)
        self.until(word_time("s111", word_index("s111", "Corner")) - 0.2)
        self.play(*[ReplacementTransform(wq[k], wl[k]) for k in range(0, 6, 2)],
                  *[lines[k].animate.set_stroke(WARN, 4, 1) for k in range(0, 6, 2)], run_time=0.7)
        self.until(word_time("s111", word_index("s111", "Big")) - 0.2)
        self.play(*[ReplacementTransform(wq[k], wl[k]) for k in range(1, 6, 2)],
                  *[lines[k].animate.set_stroke(WARN, 4, 1) for k in range(1, 6, 2)],
                  *[lines[k].animate.set_stroke(ORANGE_, 3, 0.8) for k in range(0, 6, 2)], run_time=0.7)
        self.play(*[lines[k].animate.set_stroke(ORANGE_, 3, 0.8) for k in range(1, 6, 2)], run_time=0.4)

        # ── s112 each output: every input times its weight, added up ──
        self.at("s112", 0.0)
        calc = VGroup(T("4 × 1  +  1 × 3  +  2 × 2", 25, INK), T("= 4 + 3 + 4", 25, WARN)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        calc.move_to([4.85, 2.05, 0])
        for k, i in enumerate([0, 2, 4]):
            self.play(ShowPassingFlash(lines[i].copy().set_stroke(WARN, 7), time_width=0.6),
                      Indicate(vals[k], color=WARN, scale_factor=1.3), Indicate(wl[i], color=WARN, scale_factor=1.4), run_time=0.7)
        self.play(FadeIn(calc), run_time=0.5)

        # ── s113 dot product: 11 and 12 ──
        self.at("s113", 0.0)
        o1 = TB("11", 36, VIOLET).move_to(outs[0][0]); o2 = TB("12", 36, VIOLET).move_to(outs[1][0])
        self.play(FadeIn(o1, scale=1.4), run_time=0.5)
        self.until(word_time("s113", word_index("s113", "two")) - 0.1)
        self.play(*[ShowPassingFlash(lines[i].copy().set_stroke(WARN, 7), time_width=0.6) for i in (1, 3, 5)], run_time=0.6)
        self.play(FadeIn(o2, scale=1.4), run_time=0.5)

        # ── s114 neuron = a dot product ──
        self.at("s114", 0.0)
        dn = defbox("neuron (at its core)", "a dot product of inputs and its weights", VIOLET, 26).move_to(DOWN * 2.25)
        self.play(FadeOut(calc), FadeIn(dn, shift=UP * 0.2), run_time=0.6)
        self.play(Indicate(outs[0][0], color=VIOLET), Indicate(outs[1][0], color=VIOLET), run_time=0.8)

        # ── s114a pattern detector: neuron 1 likes bread ──
        self.at("s114a", 0.0)
        mm = match_meter(11 / 14, VIOLET, 0.9, "how well it matches").move_to([4.7, 0.6, 0])
        tagm = T("Maya 4, 1, 2  →  11", 26, BLUE_).next_to(mm, DOWN, buff=0.3)
        self.play(FadeIn(mm), FadeIn(tagm), run_time=0.6)
        vals2 = VGroup(*[TB(str(v), 34, BLUE_).move_to(ins[i][0]) for i, v in enumerate(A_VALS[1])])
        o1b = TB("13", 36, VIOLET).move_to(outs[0][0])
        mt2 = T("Leo's basket (bread-heavy)", 26, BLUE_, weight=BOLD).move_to(mt)
        tagl = T("Leo 2, 3, 1  →  13", 26, BLUE_).move_to(tagm)
        self.until(word_time("s114a", word_index("s114a", "lines")) - 0.2)
        self.play(*[ReplacementTransform(vals[i], vals2[i]) for i in range(3)], ReplacementTransform(mt, mt2),
                  ReplacementTransform(o1, o1b), FadeOut(o2), run_time=0.7)
        self.play(Rotate(mm[2], -PI * (13 - 11) / 14, about_point=mm[3].get_center()),
                  mm[1].animate.become(Arc(radius=0.9, start_angle=PI, angle=-PI * 13 / 14, arc_center=mm[0].get_arc_center()).set_stroke(VIOLET, 14)),
                  ReplacementTransform(tagm, tagl), run_time=0.8)
        pd = pill("a little pattern detector", VIOLET, 26).next_to(tagl, DOWN, buff=0.35)
        self.until(word_time("s114a", word_index("s114a", "pattern")) - 0.3)
        self.play(FadeIn(pd, shift=UP * 0.2), run_time=0.5)

        # ── s115 weights fly out into the matrix B ──
        self.at("s115", 0.0)
        vals3 = VGroup(*[TB(str(v), 34, BLUE_).move_to(ins[i][0]) for i, v in enumerate(A_VALS[0])])
        o1c = TB("11", 36, VIOLET).move_to(outs[0][0])
        self.play(FadeOut(VGroup(mm, tagl, pd, dn)), *[ReplacementTransform(vals2[i], vals3[i]) for i in range(3)],
                  ReplacementTransform(mt2, mt), ReplacementTransform(o1b, o1c), FadeIn(o2), run_time=0.6)
        W = Mat(B_VALS, ORANGE_, cell=0.8, fs=38, gap=0.34).move_to([4.6, 0.2, 0])
        wcl = col_labels(W, ["1", "2"], VIOLET, 24)
        wcl.add(T("neuron", 22, VIOLET).next_to(wcl, UP, buff=0.12))
        self.play(*[ReplacementTransform(wl[2 * i + j].copy(), W.num[i][j]) for i in range(3) for j in range(2)],
                  FadeIn(VGroup(*[c for r in W.cell for c in r])), run_time=1.2)
        self.add(W.grid)
        self.play(Create(W.br), FadeIn(wcl), run_time=0.5)
        bl = TB("B", 36, ORANGE_).next_to(W, DOWN, buff=0.3)
        self.play(FadeIn(bl), run_time=0.3)

        # ── s116 the whole layer: input row × weight matrix ──
        self.at("s116", 0.0)
        net = VGroup(ins, outs, lines, wl, stubs, inl, outl, vals3, o1c, o2, mt)
        self.play(FadeOut(net), FadeOut(wcl), FadeOut(bl), run_time=0.5)
        row = Mat([A_VALS[0]], BLUE_, cell=0.8, fs=38, gap=0.12)
        res = Mat([R_VALS[0]], VIOLET, cell=0.8, fs=38, gap=0.18)
        eqn = VGroup(row, TB("·", 60, INK), W.copy(), T("=", 48, MUTED), res).arrange(RIGHT, buff=0.4).move_to(UP * 0.3)
        self.play(FadeIn(eqn[0]), FadeIn(eqn[1]), ReplacementTransform(W, eqn[2]), run_time=0.8)
        self.play(FadeIn(eqn[3]), FadeIn(eqn[4], shift=LEFT * 0.2), run_time=0.6)
        rl = T("input row", 24, BLUE_).next_to(row, DOWN, buff=0.3)
        wlab = T("prices", 24, ORANGE_).next_to(eqn[2], DOWN, buff=0.3)
        ol = T("layer outputs", 24, VIOLET).next_to(res, DOWN, buff=0.3)
        self.play(FadeIn(rl), FadeIn(wlab), FadeIn(ol), run_time=0.5)

        # ── s117 learned weights ──
        self.at("s117", 0.0)
        wlab2 = T("learned weights", 24, ORANGE_).move_to(wlab)
        self.until(word_time("s117", word_index("s117", "learned")) - 0.2)
        self.play(ReplacementTransform(wlab, wlab2), run_time=0.6)
        self.until(word_time("s117", word_index("s117", "identical.")) - 0.3)
        self.play(Indicate(eqn[1], color=WARN, scale_factor=1.5), run_time=0.7)

        # ── s118 + a number, then a bend ──
        self.at("s118", 0.0)
        self.play(FadeOut(VGroup(eqn, rl, wlab2, ol)), run_time=0.5)
        b1 = block(4.0, 1.5, VIOLET, "multiply", 44)
        b2 = block(2.4, 1.0, INK2, "+ a number", 26)
        curve = FunctionGraph(lambda x: max(0.0, x) * 0.6, x_range=[-0.4, 0.4]).set_stroke(AQUA, 4)
        b3r = RoundedRectangle(corner_radius=0.1, width=2.4, height=1.0).set_stroke(INK2, 3).set_fill(INK2, 0.12)
        b3r.qa_container = True
        b3t = T("bend", 26, INK2, weight=BOLD)
        VGroup(b3t, curve).arrange(RIGHT, buff=0.25).move_to(b3r)
        b3 = VGroup(b3r, b3t, curve)
        pipe = VGroup(b1, b2, b3).arrange(RIGHT, buff=1.0).move_to(UP * 0.4)
        a1 = Arrow(b1.get_right(), b2.get_left(), buff=0.12, color=MUTED, stroke_width=4)
        a2 = Arrow(b2.get_right(), b3.get_left(), buff=0.12, color=MUTED, stroke_width=4)
        self.play(FadeIn(b1, scale=0.8), run_time=0.6)
        self.until(word_time("s118", word_index("s118", "extra")) - 0.3)
        self.play(GrowArrow(a1), FadeIn(b2), run_time=0.6)
        self.until(word_time("s118", word_index("s118", "bend")) - 0.3)
        self.play(GrowArrow(a2), FadeIn(b3), run_time=0.6)
        hv = T("heavy lifting", 30, VIOLET, weight=BOLD).next_to(b1, DOWN, buff=0.4)
        qk = T("quick steps", 26, INK2).next_to(VGroup(b2, b3), DOWN, buff=0.4)
        self.until(word_time("s118", word_index("s118", "quick")) - 0.3)
        self.play(FadeIn(qk), run_time=0.5)
        self.until(word_time("s118", word_index("s118", "heavy")) - 0.3)
        self.play(FadeIn(hv), Indicate(b1, color=VIOLET, scale_factor=1.05), run_time=0.8)

        # ── s119 lots of inputs at once ──
        self.at("s119", 0.0)
        self.play(FadeOut(VGroup(pipe, a1, a2, hv, qk)), run_time=0.5)
        names = ["Maya", "Leo", "Sam"]
        rows_v = A_VALS + [[1, 2, 3]]
        q = VGroup(*[Mat([v], BLUE_, cell=0.72, fs=34, gap=0.18) for v in rows_v]).arrange(DOWN, buff=0.45).move_to(LEFT * 3.0 + UP * 0.2)
        ql = VGroup(*[T(n, 26, BLUE_, weight=BOLD).next_to(q[k], LEFT, buff=0.35) for k, n in enumerate(names)])
        for k in range(2):
            self.play(FadeIn(q[k], shift=RIGHT * 0.4), FadeIn(ql[k]), run_time=0.5)

        # ── s120 Sam ──
        self.at("s120", 0.0)
        qh = VGroup(*[T(s, 18, INK2).next_to(q[0].cell[0][j], UP, buff=0.18) for j, s in enumerate(ITEMS)])
        self.play(FadeIn(q[2], shift=RIGHT * 0.4), FadeIn(ql[2]), FadeIn(qh), run_time=0.6)
        self.play(Indicate(q[2], color=BLUE_, scale_factor=1.06), run_time=0.8)

        # ── s121 stack into a batch ──
        self.at("s121", 0.0)
        X = Mat(rows_v, BLUE_, cell=0.72, fs=34, gap=0.18).move_to(LEFT * 3.6 + UP * 0.1)
        xl = row_labels(X, names, BLUE_, 24)
        xh = VGroup(*[T(s, 18, INK2).next_to(X.cell[0][j], UP, buff=0.18) for j, s in enumerate(ITEMS)])
        xb = T("batch  3 × 3", 26, BLUE_, weight=BOLD).next_to(X, DOWN, buff=0.35)
        self.play(*[ReplacementTransform(q[k].row(0), X.row(k)) for k in range(3)], *[FadeOut(q[k].br) for k in range(3)],
                  ReplacementTransform(ql, xl), ReplacementTransform(qh, xh), run_time=0.9)
        self.add(X.grid)
        self.play(Create(X.br), FadeIn(xb), run_time=0.5)

        # ── s122 slide the batch across the weights ──
        self.at("s122", 0.0)
        Wb = Mat(B_VALS, ORANGE_, cell=0.72, fs=34, gap=0.16).move_to(RIGHT * 0.3 + UP * 0.1)
        wb_l = T("weights  3 × 2", 26, ORANGE_, weight=BOLD).next_to(Wb, DOWN, buff=0.35).align_to(xb, DOWN)
        dot_ = TB("·", 60, INK).move_to([(X.get_right()[0] + Wb.get_left()[0]) / 2, X.get_y(), 0])
        RR = Mat([[None, None]] * 3, VIOLET, cell=0.72, fs=34, gap=0.16).move_to(RIGHT * 3.6 + UP * 0.1)
        eq2 = T("=", 48, MUTED).move_to([(Wb.get_right()[0] + RR.get_left()[0]) / 2, X.get_y(), 0])
        self.play(FadeIn(Wb), FadeIn(wb_l), FadeIn(dot_), FadeIn(RR), FadeIn(eq2), run_time=0.7)

        # ── s123 every row meets every column ──
        self.at("s123", 0.0)
        RV = [[11, 12], [13, 11], [13, 9]]
        res_nums = VGroup()
        for i in range(3):
            self.play(*tint(X.boxes_row(i), WARN), run_time=0.25)
            for j in range(2):
                n = TB(str(RV[i][j]), 34, VIOLET).move_to(RR.cell[i][j])
                self.play(*tint(Wb.boxes_col(j), WARN), FadeIn(n, scale=1.3), run_time=0.35)
                self.play(*untint(Wb.boxes_col(j)), run_time=0.15)
                res_nums.add(n)
            self.play(*untint(X.boxes_row(i)), run_time=0.2)
        rs = VGroup(T("(3 × 3) · (3 × 2)  →", 26, INK2), TB("3 × 2", 28, VIOLET)).arrange(RIGHT, buff=0.2)
        rs.next_to(RR, UP, buff=0.35)
        rs.shift(LEFT * max(0, rs.get_right()[0] - 6.6))
        self.play(FadeIn(rs), run_time=0.5)

        # ── s124 Sam: 13 and only 9 ──
        self.at("s124", 0.0)
        self.play(*tint(RR.boxes_row(2), WARN), *tint(X.boxes_row(2), BLUE_), run_time=0.5)
        ck = check(AQUA, 0.3).next_to(RR.cell[2][1], RIGHT, buff=0.3)
        self.until(word_time("s124", word_index("s124", "nine")) - 0.2)
        self.play(Create(ck), Indicate(res_nums[5], color=AQUA, scale_factor=1.4), run_time=0.6)

        # ── s125 batch -> layer = one multiplication ──
        self.at("s125", 0.0)
        self.play(*untint(RR.boxes_row(2)), *untint(X.boxes_row(2)), FadeOut(ck), run_time=0.4)
        bl2 = pill("a batch through a layer  =  one matrix multiplication", VIOLET, 28).move_to(UP * 2.55)
        self.play(FadeIn(bl2, shift=DOWN * 0.2), run_time=0.6)

        # ── s126 handwritten digits, 28 × 28 ──
        self.at("s126", 0.0)
        self.play(FadeOut(VGroup(X, xl, xh, xb, Wb, wb_l, dot_, RR, res_nums, eq2, rs, bl2)), run_time=0.5)
        N = 28; cs = 0.125
        axg = xy_axes([0, 28, 7], [0, 28, 7], N * cs, N * cs, "pixel column", "pixel row", font_size=20, y_vertical=True)
        axg.move_to(LEFT * 2.0 + UP * 0.15)
        ax = axg.ax
        # a hand-drawn "7" (illustration)
        def ink(c, r):
            top = (19 <= r <= 21) and (6 <= c <= 21)
            diag = abs((c - 21) + (20 - r) * 0.55) < 1.3 and 4 <= r <= 21
            return top or diag
        px = VGroup()
        for r in range(N):
            for c in range(N):
                on = ink(c, r)
                sq = Square(cs * 0.92).set_stroke(width=0).set_fill(INK if on else GRID, 0.95 if on else 0.6)
                sq.move_to(ax.c2p(c + 0.5, r + 0.5))
                px.add(sq)
        il = T("illustration", 20, MUTED).next_to(axg, RIGHT, buff=0.4).align_to(ax, UP)
        self.play(Create(ax), FadeIn(axg.labs), FadeIn(axg.xt), FadeIn(axg.yt), run_time=0.6)
        self.play(FadeIn(px, lag_ratio=0.0005), FadeIn(il), run_time=1.2)
        dim = TB("28 × 28 pixels", 32, INK).move_to(RIGHT * 4.0 + DOWN * 0.3)
        self.play(FadeIn(dim), run_time=0.5)

        # ── s127 one photo = one long row of 784 numbers ──
        self.at("s127", 0.0)
        Lrow = 12.0
        self.qa_mute(px)
        self.play(FadeOut(VGroup(ax, axg.labs, axg.xt, axg.yt, il)), FadeOut(dim), run_time=0.4)
        target = VGroup()
        for k, sq in enumerate(px):
            t = sq.copy().set(width=Lrow / 784 * 0.95, height=0.5).move_to([-Lrow / 2 + (k + 0.5) * Lrow / 784, 0.2, 0])
            target.add(t)
        self.play(Transform(px, target), run_time=1.6)
        cnt = VGroup(TB("784", 44, BLUE_), T("numbers in one row", 30, INK)).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.9)
        self.play(FadeIn(cnt), run_time=0.5)

        # ── s128 a batch of 64: 64 × 784 ──
        self.at("s128", 0.0)
        Xb = block(3.4, 2.4, BLUE_, "64 × 784", 32).move_to(LEFT * 4.6 + UP * 0.3)
        xbl = T("64 photos", 24, BLUE_).next_to(Xb, DOWN, buff=0.25)
        self.play(FadeOut(cnt), ReplacementTransform(px, Xb[0]), run_time=1.0)
        self.play(FadeIn(Xb[1]), FadeIn(xbl), run_time=0.5)

        # ── s129 128 neurons: 784 × 128 ──
        self.at("s129", 0.0)
        Wbk = block(2.4, 3.4, ORANGE_, "784 × 128", 28).move_to(LEFT * 0.6 + UP * 0.3)
        wbl = T("128 neurons", 24, ORANGE_).next_to(Wbk, DOWN, buff=0.25)
        d2 = TB("·", 60, INK).move_to([(Xb.get_right()[0] + Wbk.get_left()[0]) / 2, Xb.get_y(), 0])
        self.until(word_time("s129", word_index("s129", "weight")) - 0.3)
        self.play(FadeIn(d2), FadeIn(Wbk, shift=LEFT * 0.3), FadeIn(wbl), run_time=0.7)
        inner = VGroup(T("784", 30, WARN, weight=BOLD), T("=", 30, MUTED), T("784", 30, WARN, weight=BOLD)).arrange(RIGHT, buff=0.2)
        inner.next_to(VGroup(Xb, Wbk), UP, buff=0.4)
        self.play(FadeIn(inner), run_time=0.5)

        # ── s130 answer 64 × 128 ──
        self.at("s130", 0.0)
        Rb = block(2.4, 2.4, VIOLET, "64 × 128", 30).move_to(RIGHT * 3.4 + UP * 0.3)
        e3 = T("=", 48, MUTED).move_to([(Wbk.get_right()[0] + Rb.get_left()[0]) / 2, Xb.get_y(), 0])
        rbl = T("128 outputs per photo", 24, VIOLET).next_to(Rb, DOWN, buff=0.25)
        ck2 = check(AQUA, 0.3).next_to(inner, RIGHT, buff=0.3)
        self.play(Create(ck2), FadeIn(e3), FadeIn(Rb, shift=LEFT * 0.3), run_time=0.7)
        self.play(FadeIn(rbl), run_time=0.5)

        # ── s131 over six million multiplications ──
        self.at("s131", 0.0)
        self.play(FadeOut(VGroup(xbl, wbl, rbl, inner, ck2)), run_time=0.4)
        f = T("64 × 784 × 128  =", 34, INK2).move_to(LEFT * 3.4 + DOWN * 1.75)
        vt = ValueTracker(0)
        num = always_redraw(lambda: TB(f"{int(vt.get_value()):,}", 44, WARN).next_to(f, RIGHT, buff=0.3))
        self.play(FadeIn(f), run_time=0.4)
        self.add(num)
        self.play(vt.animate.set_value(6_422_528), run_time=2.5, rate_func=rate_functions.ease_out_cubic)
        num.clear_updaters()
        ml = T("multiplications", 30, INK2).next_to(num, RIGHT, buff=0.3)
        self.play(FadeIn(ml), run_time=0.4)

        # ── s132 many layers (shape only) ──
        self.at("s132", 0.0)
        self.play(FadeOut(VGroup(Xb, Wbk, Rb, d2, e3, f, num, ml)), run_time=0.5)
        stack_ = VGroup()
        for k in range(9):
            b = RoundedRectangle(corner_radius=0.08, width=1.6 - k * 0.09, height=2.8 - k * 0.16).set_stroke(VIOLET, 2.5, opacity=1 - k * 0.09)
            b.move_to(LEFT * 5.0 + RIGHT * k * 1.25 + UP * 0.3)
            stack_.add(b)
        so = T("shape only", 22, MUTED).next_to(stack_, DOWN, buff=0.4)
        self.play(LaggedStart(*[FadeIn(b, shift=LEFT * 0.3) for b in stack_], lag_ratio=0.15), FadeIn(so), run_time=1.8)

        # ── s132a layers chain together ──
        self.at("s132a", 0.0)
        self.play(FadeOut(stack_), FadeOut(so), run_time=0.4)
        chain = VGroup(block(2.3, 1.1, BLUE_, "64 × 784", 26), block(2.3, 1.1, ORANGE_, "784 × 128", 26),
                       block(2.3, 1.1, VIOLET, "64 × 128", 26), block(2.3, 1.1, ORANGE_, "128 × 10", 26)).arrange(RIGHT, buff=0.9)
        chain.move_to(UP * 1.2)
        arrs = VGroup(*[Arrow(chain[k].get_right(), chain[k + 1].get_left(), buff=0.1, color=MUTED, stroke_width=4) for k in range(3)])
        self.play(LaggedStart(*[FadeIn(c) for c in chain[:3]], lag_ratio=0.3), LaggedStart(*[GrowArrow(a) for a in arrs[:2]], lag_ratio=0.3),
                  run_time=1.4)
        self.play(GrowArrow(arrs[2]), FadeIn(chain[3]), run_time=0.6)
        self.play(Indicate(chain[2], color=VIOLET, scale_factor=1.06), Indicate(chain[3], color=ORANGE_, scale_factor=1.06), run_time=0.9)

        # ── s132b → 64 × 10: ten scores per photo ──
        self.at("s132b", 0.0)
        eqs = VGroup(T("(64 × 128) · (128 × 10)  →", 30, INK2), TB("64 × 10", 34, VIOLET)).arrange(RIGHT, buff=0.25)
        eqs.next_to(chain, DOWN, buff=0.35)
        self.play(FadeIn(eqs), run_time=0.6)
        sc = [0.3, 0.2, 0.6, 0.4, 0.3, 0.5, 0.2, 3.6, 0.4, 0.9]
        axs = xy_axes([0, 10, 1], [0, 4, 2], 5.6, 1.35, "digit", "score", x_labels={}, font_size=18, y_vertical=True)
        axs.move_to(DOWN * 1.65 + LEFT * 1.2)
        a2_ = axs.ax
        dl = VGroup(*[T(str(d), 18, INK2).next_to(a2_.c2p(d + 0.5, 0), DOWN, buff=0.1) for d in range(10)])
        bars_ = VGroup(*[bar(a2_, d + 0.5, sc[d], VIOLET if d == 7 else MUTED, width=0.4) for d in range(10)])
        il2 = T("one photo's scores (illustration)", 20, MUTED).next_to(axs, RIGHT, buff=0.3).align_to(a2_, UP)
        self.until(word_time("s132b", word_index("s132b", "ten")) - 0.2)
        self.play(Create(a2_), FadeIn(axs.labs), FadeIn(axs.yt), FadeIn(dl), FadeIn(il2), run_time=0.6)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars_], lag_ratio=0.1), run_time=1.4)
        self.until(self.ch["t1"] - 0.6)
        self.play(FadeOut(VGroup(chain, arrs, eqs, a2_, axs.labs, axs.yt, axs.xt, dl, bars_, il2)), run_time=0.4)
        self.finish()

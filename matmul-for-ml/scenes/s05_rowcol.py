import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *

CS = 0.8  # cell size in the main layout


def pause_icon(s=0.5, color=WARN):
    c = Circle(radius=s).set_stroke(color, 4)
    bars = VGroup(*[RoundedRectangle(corner_radius=0.04, width=s * 0.22, height=s * 0.9).set_stroke(width=0).set_fill(color, 1)
                    for _ in range(2)]).arrange(RIGHT, buff=s * 0.25).move_to(c)
    return VGroup(c, bars)


class S05RowCol(Base):
    CHAPTER = "Row Meets Column"

    def construct(self):
        # ── s043 four empty answer cells ──
        self.at("s043", 0.0)
        E = Mat([[None, None], [None, None]], VIOLET, cell=1.3, fs=52).move_to(RIGHT * 0.4 + DOWN * 0.1)
        erl = row_labels(E, SHOPPERS, BLUE_, 30); ecl = col_labels(E, SHOPS, ORANGE_, 28)
        self.play(FadeIn(E, scale=0.8), run_time=0.7)
        self.play(FadeIn(erl), FadeIn(ecl), run_time=0.6)
        q = VGroup(*[TB("?", 48, MUTED).move_to(E.cell[i][j]) for i in range(2) for j in range(2)])
        self.play(LaggedStart(*[FadeIn(x, scale=0.5) for x in q], lag_ratio=0.2), run_time=1.0)

        # ── s044 stack the lists: A ──
        self.at("s044", 0.0)
        A = Mat(A_VALS, BLUE_, cell=1.0, fs=48).move_to(RIGHT * 0.3 + UP * 0.1)
        arl = row_labels(A, SHOPPERS, BLUE_, 30)
        self.play(FadeOut(VGroup(E, erl, ecl, q)), run_time=0.5)
        r0 = A.row(0).copy().shift(UP * 1.2 + LEFT * 2)
        self.play(FadeIn(arl[0]), FadeIn(r0, shift=RIGHT * 0.5), run_time=0.6)
        self.play(ReplacementTransform(r0, A.row(0)), run_time=0.6)
        r1 = A.row(1).copy().shift(DOWN * 1.2 + LEFT * 2)
        self.play(FadeIn(arl[1]), FadeIn(r1, shift=RIGHT * 0.5), run_time=0.6)
        self.play(ReplacementTransform(r1, A.row(1)), Create(A.br), run_time=0.6)

        # ── s045 matrix definition + braces ──
        self.at("s045", 0.0)
        dm = defbox("matrix", "a rectangle of numbers", INK, 30).move_to(DOWN * 2.15)
        self.play(FadeIn(dm, shift=UP * 0.2), run_time=0.6)
        bc = Brace(A, UP, color=INK2, buff=0.15); bct = T("3 columns", 26, INK2).next_to(bc, UP, buff=0.12)
        br_ = Brace(A, RIGHT, color=INK2, buff=0.15); brt = T("2 rows", 26, INK2).next_to(br_, RIGHT, buff=0.12)
        self.until(word_time("s045", word_index("s045", "two")) - 0.1)
        self.play(GrowFromCenter(br_), FadeIn(brt), run_time=0.5)
        self.play(GrowFromCenter(bc), FadeIn(bct), run_time=0.5)

        # ── s046 "2 × 3": rows first ──
        self.at("s046", 0.0)
        st = shape_tag(2, 3, BLUE_, 44).next_to(A, DOWN, buff=0.4)
        st.arrange(RIGHT, buff=0.35).next_to(A, DOWN, buff=0.4)
        tr = T("rows", 22, INK2).next_to(st[0], DOWN, buff=0.12).align_to(st[0], RIGHT)
        tc = T("columns", 22, INK2).next_to(st[2], DOWN, buff=0.12).align_to(st[2], LEFT)
        self.play(FadeOut(dm), run_time=0.3)
        self.play(FadeIn(st, shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(tr), Indicate(st[0], color=WARN), run_time=0.6)
        self.play(FadeIn(tc), Indicate(st[2], color=WARN), run_time=0.6)

        # ── s047 A = baskets ──
        self.at("s047", 0.0)
        la = TB("A = baskets", 40, BLUE_).next_to(VGroup(bc, bct), UP, buff=0.3)
        self.play(FadeIn(la, shift=DOWN * 0.2), run_time=0.6)

        # ── s048 prices stand up as columns: B ──
        self.at("s048", 0.0)
        grpA = VGroup(A, arl, bc, bct, br_, brt, st, tr, tc, la)
        self.play(FadeOut(VGroup(bc, bct, br_, brt, tr, tc)), run_time=0.3)
        self.play(VGroup(A, arl, st, la).animate.scale(0.8).move_to(LEFT * 3.4 + UP * 0.1), run_time=0.7)
        B = Mat(B_VALS, ORANGE_, cell=0.9, fs=44).move_to(RIGHT * 3.4 + UP * 0.45)
        self.play(LaggedStart(FadeIn(B.col(0), shift=UP * 0.3), FadeIn(B.col(1), shift=UP * 0.3), lag_ratio=0.4), run_time=1.0)
        self.add(B.grid)
        self.play(Create(B.br), run_time=0.4)

        # ── s049 B labels, 3 × 2, B = prices ──
        self.at("s049", 0.0)
        bil = row_labels(B, ITEMS, INK2, 24); bsl = col_labels(B, SHOPS, ORANGE_, 20)
        self.play(FadeIn(bil), run_time=0.5)
        self.play(FadeIn(bsl), run_time=0.5)
        stb = shape_tag(3, 2, ORANGE_, 36).next_to(B, DOWN, buff=0.35)
        lb = TB("B = prices", 32, ORANGE_).next_to(stb, RIGHT, buff=0.5)
        self.until(word_time("s049", word_index("s049", "three")) - 0.1)
        self.play(FadeIn(stb, shift=UP * 0.2), run_time=0.5)
        self.until(word_time("s049", word_index("s049", "B")) - 0.1)
        self.play(FadeIn(lb, shift=UP * 0.2), run_time=0.5)

        # ── s050 the classic layout ──
        self.at("s050", 0.0)
        A2 = Mat(A_VALS, BLUE_, cell=CS, fs=40).move_to([-1.75, -1.7, 0])
        B2 = Mat(B_VALS, ORANGE_, cell=CS, fs=40, gap=0.18).move_to([1.0, 0.75, 0])
        R2 = Mat([[None, None], [None, None]], VIOLET, cell=CS, fs=40, gap=0.18)
        R2.move_to([B2.get_center()[0], A2.get_center()[1], 0])
        arl2 = row_labels(A2, SHOPPERS, BLUE_, 26)
        ahd = VGroup(*[T(s, 20, INK2).next_to(A2.cell[0][j], UP, buff=0.2) for j, s in enumerate(ITEMS)])
        bil2 = row_labels(B2, ITEMS, INK2, 22)
        bsl2 = col_labels(B2, SHOPS, ORANGE_, 20)
        la2 = TB("A", 40, BLUE_).next_to(arl2, LEFT, buff=0.4)
        lb2 = TB("B", 40, ORANGE_).next_to(bsl2, UP, buff=0.2)
        self.play(FadeOut(VGroup(st, la, stb, lb)), run_time=0.3)
        self.play(ReplacementTransform(A, A2), ReplacementTransform(B, B2), ReplacementTransform(arl, arl2),
                  ReplacementTransform(bil, bil2), ReplacementTransform(bsl, bsl2), run_time=1.0)
        self.add(A2.grid, B2.grid)
        self.play(FadeIn(R2), FadeIn(ahd), FadeIn(la2), FadeIn(lb2), run_time=0.6)

        # ── s051 the rule ──
        self.at("s051", 0.0)
        rule = VGroup(T("answer cell =", 26, VIOLET, weight=BOLD),
                      VGroup(T("row of", 26, INK), TB("A", 28, BLUE_), T("·", 32, WARN), T("column of", 26, INK), TB("B", 28, ORANGE_)).arrange(RIGHT, buff=0.12)
                      ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        rbox = card(rule.width + 0.7, rule.height + 0.6, VIOLET)
        rule.move_to(rbox)
        ruleg = VGroup(rbox, rule).move_to([4.5, 1.2, 0])
        self.play(FadeIn(ruleg, shift=LEFT * 0.3), run_time=0.7)

        # ── s052–s059 the four cells ──
        calc_pos = [4.45, -1.45, 0]
        res_all = VGroup()
        prev = None
        cells = [(0, 0, "s052", "s053"), (0, 1, "s054", "s055"), (1, 0, "s056", "s057"), (1, 1, "s058", "s059")]
        for i, j, s_pick, s_sum in cells:
            self.at(s_pick, 0.0)
            anims = []
            if prev is not None:
                anims += untint(A2.boxes_row(prev[0])) + untint(B2.boxes_col(prev[1])) + untint([R2.cell[prev[0]][prev[1]]])
                anims += [FadeOut(prev[2])]
            self.play(*anims, *tint(A2.boxes_row(i), BLUE_), Indicate(arl2[i], color=BLUE_, scale_factor=1.1), run_time=0.6)
            self.until(word_time(s_pick, word_index(s_pick, "meets")) - 0.1)
            self.play(*tint(B2.boxes_col(j), ORANGE_), *tint([R2.cell[i][j]], WARN), run_time=0.6)
            self.at(s_sum, 0.0)
            terms = VGroup()
            for k in range(3):
                a, b = A_VALS[i][k], B_VALS[k][j]
                tk = VGroup(TB(str(a), 36, BLUE_), T("×", 30, MUTED), TB(str(b), 36, ORANGE_)).arrange(RIGHT, buff=0.08)
                terms.add(tk)
            plus = [T("+", 32, MUTED) for _ in range(2)]
            line1 = VGroup(terms[0], plus[0], terms[1], plus[1], terms[2]).arrange(RIGHT, buff=0.18)
            prods = [A_VALS[i][k] * B_VALS[k][j] for k in range(3)]
            line2 = VGroup(T("=", 32, MUTED), TB(" + ".join(str(p) for p in prods), 34, WARN), T("=", 32, MUTED),
                           TB(str(R_VALS[i][j]), 44, VIOLET)).arrange(RIGHT, buff=0.18)
            calc = VGroup(line1, line2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(calc_pos)
            for k in range(3):
                self.play(FadeIn(terms[k], shift=RIGHT * 0.15), *([FadeIn(plus[k - 1])] if k else []),
                          Indicate(A2.num[i][k], color=WARN, scale_factor=1.25), Indicate(B2.num[k][j], color=WARN, scale_factor=1.25),
                          run_time=0.55)
            self.play(FadeIn(line2[:2], shift=DOWN * 0.15), run_time=0.45)
            self.play(FadeIn(line2[2:]), run_time=0.4)
            res = TB(str(R_VALS[i][j]), 40, VIOLET).move_to(R2.cell[i][j])
            self.play(ReplacementTransform(line2[3].copy(), res), run_time=0.6)
            R2.num[i][j] = res
            res_all.add(res)
            prev = (i, j, calc)

        # ── s060 the same four totals ──
        self.at("s060", 0.0)
        self.play(*untint(A2.boxes_row(1)), *untint(B2.boxes_col(1)), *untint([R2.cell[1][1]]), FadeOut(prev[2]), run_time=0.5)
        self.play(*tint([c for r in R2.cell for c in r], VIOLET, 4), run_time=0.6)
        tot = VGroup(T("same totals as before", 26, INK2), check(AQUA, 0.3)).arrange(RIGHT, buff=0.25)
        tot.move_to([4.6, -1.45, 0])
        self.play(FadeIn(tot, shift=UP * 0.2), run_time=0.6)
        self.play(LaggedStart(*[Indicate(R2.num[i][j], color=VIOLET, scale_factor=1.3) for i in range(2) for j in range(2)],
                              lag_ratio=0.25), run_time=1.6)

        # ── s061 what each cell remembers ──
        self.at("s061", 0.0)
        self.play(FadeOut(tot), *untint([c for r in R2.cell for c in r]), run_time=0.4)
        self.play(*tint([R2.cell[0][1]], WARN), *tint(A2.boxes_row(0), BLUE_), Indicate(arl2[0], color=BLUE_, scale_factor=1.15), run_time=0.7)
        self.until(word_time("s061", word_index("s061", "column")) - 0.1)
        self.play(*tint(B2.boxes_col(1), ORANGE_), Indicate(bsl2[1], color=ORANGE_, scale_factor=1.15), run_time=0.7)

        # ── s062 row 2, column 1 = Leo at Corner ──
        self.at("s062", 0.0)
        self.play(*untint([R2.cell[0][1]]), *untint(A2.boxes_row(0)), *untint(B2.boxes_col(1)), run_time=0.4)
        self.play(*tint([R2.cell[1][0]], WARN), *tint(A2.boxes_row(1), BLUE_), *tint(B2.boxes_col(0), ORANGE_), run_time=0.6)
        rc = VGroup(T("row 2, column 1", 28, WARN, weight=BOLD), T("= Leo at the Corner Shop", 25, INK)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        rc.move_to(calc_pos)
        self.play(FadeIn(rc, shift=LEFT * 0.2), run_time=0.6)

        # ── s063 key in a lock: the row tips over and slides down the column ──
        self.at("s063", 0.0)
        self.play(FadeOut(rc), *untint([R2.cell[1][0]]), *untint(A2.boxes_row(1)), *untint(B2.boxes_col(0)), run_time=0.4)
        key = Mat([[v] for v in A_VALS[0]], BLUE_, cell=0.62, fs=32).move_to([3.7, -1.35, 0])
        lock = Mat([[r[0]] for r in B_VALS], ORANGE_, cell=0.62, fs=32).move_to([5.3, -1.35, 0])
        rowc = Mat([A_VALS[0]], BLUE_, cell=0.62, fs=32).move_to([4.5, -0.3, 0])
        self.qa_mute(rowc)   # only on screen briefly before it tips over into the key
        self.play(*tint(A2.boxes_row(0), BLUE_), *tint(B2.boxes_col(0), ORANGE_), FadeIn(rowc, shift=RIGHT * 0.3), run_time=0.6)
        self.play(FadeIn(lock, shift=UP * 0.2), run_time=0.5)
        self.qa_mute(rowc); self.qa_mute(key)   # in flight
        self.play(ReplacementTransform(rowc, key), run_time=1.0)
        self.qa_mute(key, False)
        links = VGroup(*[Line(key.cell[k][0].get_right() + RIGHT * 0.12, lock.cell[k][0].get_left() + LEFT * 0.12).set_stroke(WARN, 4)
                         for k in range(3)])
        self.play(LaggedStart(*[Create(l) for l in links], lag_ratio=0.3), run_time=0.7)
        self.play(Flash(R2.cell[0][0], color=VIOLET, flash_radius=0.6), Indicate(R2.num[0][0], color=VIOLET, scale_factor=1.3), run_time=0.7)

        # ── s064 every cell: one key, one lock ──
        self.at("s064", 0.0)
        self.play(FadeOut(VGroup(key, lock, links)), *untint(A2.boxes_row(0)), *untint(B2.boxes_col(0)), run_time=0.4)
        for i in range(2):
            for j in range(2):
                self.play(*tint(A2.boxes_row(i), BLUE_), *tint(B2.boxes_col(j), ORANGE_), *tint([R2.cell[i][j]], VIOLET), run_time=0.3)
                self.play(*untint(A2.boxes_row(i)), *untint(B2.boxes_col(j)), *untint([R2.cell[i][j]]), run_time=0.2)

        # ── s065 A B ──
        self.at("s065", 0.0)
        ab = VGroup(TB("A", 56, BLUE_), TB("B", 56, ORANGE_), T("=", 44, MUTED), TB("totals", 40, VIOLET)).arrange(RIGHT, buff=0.2)
        ab.move_to(calc_pos)
        self.play(FadeIn(ab[:2], shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(ab[2:], shift=LEFT * 0.2), run_time=0.5)
        times = T("A × B", 30, INK2).next_to(ab, DOWN, buff=0.3)
        self.until(word_time("s065", word_index("s065", "nothing")) - 0.3)
        nb = T("(nothing between them)", 24, MUTED).next_to(ab, DOWN, buff=0.3)
        self.play(FadeIn(nb), run_time=0.4)

        # ── s066 the formula ──
        self.at("s066", 0.0)
        layout = VGroup(A2, B2, R2, res_all, arl2, ahd, bil2, bsl2, la2, lb2, ruleg, ab, nb)
        self.play(FadeOut(layout), run_time=0.6)
        fm = MathTex(r"(AB)_{ij}", r"=", r"\sum_{k}", r"A_{ik}", r"\,B_{kj}", font_size=96)
        fm[0].set_color(VIOLET); fm[2].set_color(WARN); fm[3].set_color(BLUE_); fm[4].set_color(ORANGE_)
        fm.move_to(UP * 1.6)
        self.play(Write(fm), run_time=1.6)

        # ── s067 every symbol in plain words ──
        self.at("s067", 0.0)
        defs = [("i", "which shopper (row)", BLUE_), ("j", "which shop (column)", ORANGE_),
                ("k", "which item (walks along)", WARN), (r"\Sigma", "add them all up", WARN)]
        cards_ = VGroup()
        for sym, words, col in defs:
            d = defcard(sym, words, col, fs=28, w=5.6)
            cards_.add(d)
        cards_.arrange_in_grid(2, 2, buff=(0.4, 0.35)).move_to(DOWN * 0.9)
        keys = ["i", "j", "k", "sigma"]
        for n, kw in enumerate(keys):
            idx = [q for q, x in enumerate(SEGS["s067"]["text"].split()) if x.strip(",.").lower() == kw][0]
            self.until(word_time("s067", idx) - 0.15)
            self.play(FadeIn(cards_[n], shift=UP * 0.2), run_time=0.5)

        # ── s068 exactly what we did by hand ──
        self.at("s068", 0.0)
        Rf = Mat(R_VALS, VIOLET, cell=1.0, fs=44).move_to(DOWN * 0.7)
        rlf = row_labels(Rf, SHOPPERS, BLUE_, 26); clf = col_labels(Rf, SHOPS, ORANGE_, 20)
        self.play(FadeOut(cards_), fm.animate.scale(0.7).move_to(UP * 2.0), run_time=0.6)
        self.play(FadeIn(Rf), FadeIn(rlf), FadeIn(clf), run_time=0.6)
        ck = check(AQUA, 0.45).next_to(Rf, RIGHT, buff=0.6)
        self.play(Create(ck), run_time=0.5)

        # ── s068a try one yourself ──
        self.at("s068a", 0.0)
        self.play(FadeOut(VGroup(fm, Rf, rlf, clf, ck)), run_time=0.5)
        qr = Mat([A_VALS[0]], BLUE_, cell=0.9, fs=44).move_to(LEFT * 3.3 + UP * 0.2)
        qrh = VGroup(*[T(s, 22, INK2).next_to(qr.cell[0][j], UP, buff=0.2) for j, s in enumerate(ITEMS)])
        qrl = T("Maya", 28, BLUE_, weight=BOLD).next_to(qr, LEFT, buff=0.35)
        qc = Mat([[2], [1], [1]], ORANGE_, cell=0.9, fs=44).move_to(RIGHT * 0.3 + UP * 0.2)
        qcl = T("Big Market", 26, ORANGE_, weight=BOLD).next_to(qc, UP, buff=0.3)
        tag = T("bread now $1", 26, WARN, weight=BOLD).next_to(qc.cell[1][0], RIGHT, buff=0.35)
        dotm = TB("·", 72, INK).move_to((qr.get_right() + qc.get_left()) / 2)
        pz = pause_icon(0.55).move_to(RIGHT * 5.0 + UP * 0.2)
        pzt = T("pause and try", 26, WARN).next_to(pz, DOWN, buff=0.2)
        self.play(FadeIn(qr), FadeIn(qrh), FadeIn(qrl), FadeIn(dotm), run_time=0.6)
        self.play(FadeIn(qc), FadeIn(qcl), run_time=0.6)
        self.play(*tint([qc.cell[1][0]], WARN), FadeIn(tag, shift=LEFT * 0.2), Indicate(qc.num[1][0], color=WARN), run_time=0.8)
        self.play(FadeIn(pz, scale=0.6), FadeIn(pzt), run_time=0.5)

        # ── s068b answer: a tie ──
        self.at("s068b", 0.0)
        self.play(FadeOut(VGroup(pz, pzt)), run_time=0.3)
        l1 = VGroup(T("4 × 2  +  1 × 1  +  2 × 1", 36, INK), T("=  8 + 1 + 2  =", 36, WARN), TB("11", 52, VIOLET)).arrange(RIGHT, buff=0.3)
        l1.move_to(DOWN * 1.6)
        self.play(FadeIn(l1[0], shift=UP * 0.2), run_time=0.7)
        self.until(word_time("s068b", word_index("s068b", "eight")) - 0.1)
        self.play(FadeIn(l1[1]), run_time=0.5)
        self.until(word_time("s068b", word_index("s068b", "eleven.")) - 0.1)
        self.play(FadeIn(l1[2], scale=1.3), run_time=0.5)
        tie = VGroup(T("Corner", 28, ORANGE_, weight=BOLD), TB("11", 40, VIOLET), TB("=", 40, WARN), TB("11", 40, VIOLET),
                     T("Market", 28, ORANGE_, weight=BOLD)).arrange(RIGHT, buff=0.25)
        tie_c = card(tie.width + 0.8, tie.height + 0.5, WARN)
        tie.move_to(tie_c)
        tieg = VGroup(tie_c, tie).move_to(RIGHT * 4.3 + UP * 0.2)
        self.until(word_time("s068b", word_index("s068b", "tie.")) - 0.2)
        self.play(FadeOut(tag), FadeIn(tieg, scale=0.8), run_time=0.6)
        self.until(self.seg_end("s068b") - 1.0)
        two = TB("2", 44, ORANGE_).move_to(qc.num[1][0])
        self.play(*untint([qc.cell[1][0]]), ReplacementTransform(qc.num[1][0], two), run_time=0.6)
        self.until(self.ch["t1"] - 0.7)
        self.play(FadeOut(VGroup(qr, qrh, qrl, qc, two, qcl, dotm, l1, tieg)), run_time=0.5)
        self.finish()

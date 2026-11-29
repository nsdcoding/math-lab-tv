import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *


class S11Logs(Base):
    CHAPTER = "Why Computers Add Instead"

    def construct(self):
        # ── s130–s131 a long email ──
        self.at("s130", 0.0)
        hd = T("a practical problem", 34, INK, weight=BOLD).move_to(UP * 2.3)
        self.play(FadeIn(hd), run_time=0.4)
        self.at("s131", 0.0)
        nl = NumberLine(x_range=[0, 200, 50], length=10, include_tip=False, color=INK2, stroke_width=3).move_to(UP * 0.6)
        nums = VGroup(*[T(str(v), 22, INK2).next_to(nl.n2p(v), DOWN, buff=0.15) for v in range(0, 201, 50)])
        tl = T("words in the email", 24, MUTED).next_to(nums, DOWN, buff=0.2).align_to(nl, RIGHT)
        self.play(Create(nl), FadeIn(nums), FadeIn(tl), run_time=0.6)
        d3 = Dot(nl.n2p(3), radius=0.14, color=VIOLET)
        self.word("s131", "three")
        self.play(FadeIn(d3), FadeIn(T("3", 26, VIOLET, weight=BOLD).next_to(d3, UP, buff=0.15)), run_time=0.4)
        d200 = Dot(nl.n2p(200), radius=0.14, color=WARN)
        self.word("s131", "two")
        self.play(FadeIn(d200), FadeIn(T("200", 26, WARN, weight=BOLD).next_to(d200, UP, buff=0.15)), run_time=0.4)
        # ── s132 each likelihood small ──
        self.at("s132", 0.0)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not hd], run_time=0.4)
        fr = VGroup(*[T("1/100", 22, INK2) for _ in range(14)]).arrange(RIGHT, buff=0.12)
        times = T("× … (200 of them)", 24, INK2).next_to(fr, DOWN, buff=0.3)
        fr.move_to(UP * 1.0)
        self.word("s132", "hundred.")
        self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.1) for f in fr], lag_ratio=0.08), FadeIn(times), run_time=1.0)
        # ── s133 400 zeros ──
        self.at("s133", 0.0)
        zl = NumberLine(x_range=[0, 400, 100], length=10, include_tip=False, color=INK2, stroke_width=3).move_to(DOWN * 0.9)
        zn = VGroup(*[T(str(v), 22, INK2).next_to(zl.n2p(v), DOWN, buff=0.15) for v in range(0, 401, 100)])
        zt = T("zeros after the decimal point", 24, MUTED).next_to(zn, DOWN, buff=0.2).align_to(zl, RIGHT)
        self.play(Create(zl), FadeIn(zn), FadeIn(zt), run_time=0.6)
        zv = ValueTracker(0)
        mk = always_redraw(lambda: Triangle(fill_opacity=1, stroke_width=0, color=WARN).scale(0.15).rotate(PI).move_to(zl.n2p(zv.get_value()) + UP * 0.3))
        mk.qa_ignore = True
        self.add(mk)
        self.word("s133", "four")
        self.play(zv.animate.set_value(400), run_time=1.6, rate_func=rate_functions.ease_in_out_sine)
        res = T("0.000 … 0001  (about 400 zeros)", 30, WARN, weight=BOLD).move_to(DOWN * 0.0 + UP * 0.05)
        res.next_to(zl, UP, buff=0.75)
        self.play(FadeIn(res), run_time=0.4)
        # ── s134 the computer rounds to zero below ~308 ──
        self.at("s134", 0.0)
        red = Rectangle(width=zl.n2p(400)[0] - zl.n2p(308)[0], height=0.3, stroke_width=0, fill_color=RED_, fill_opacity=0.5)
        red.move_to(zl.n2p(308), aligned_edge=LEFT)
        red.qa_ignore = True
        rl = T("computer rounds to 0", 24, RED_, weight=BOLD).next_to(red, UP, buff=0.5).align_to(red, RIGHT)
        self.word("s134", "three")
        self.play(FadeIn(red), FadeOut(res), run_time=0.6)
        self.play(FadeIn(rl), run_time=0.4)
        # ── s135 0 vs 0 ──
        self.at("s135", 0.0)
        zz = VGroup(T("spam score = 0", 30, SPAM, weight=BOLD), T("real score = 0", 30, REAL, weight=BOLD), pill("0 / 0 = ?", RED_, 30)).arrange(RIGHT, buff=0.6)
        zz.move_to(UP * 1.0)
        self.play(FadeOut(VGroup(fr, times)), FadeIn(zz, lag_ratio=0.3), run_time=0.8)
        # ── s136 logarithms ──
        self.at("s136", 0.0)
        self.play(FadeOut(VGroup(zz, zl, zn, zt, red, rl, mk, hd)), run_time=0.5)
        self.remove(mk)
        lg = TB("LOGARITHMS", 64, WARN).move_to(UP * 1.6)
        self.word("s136", "Logarithms.")
        self.play(FadeIn(lg, shift=UP * 0.2), run_time=0.5)
        # ── s137 × becomes + ──
        self.at("s137", 0.0)
        r1 = T("×  becomes  +", 44, INK, weight=BOLD).next_to(lg, DOWN, buff=0.5)
        self.word("s137", "adding.")
        self.play(FadeIn(r1), run_time=0.5)
        r2 = T("multiply clue strengths  →  add up points", 30, INK2).next_to(r1, DOWN, buff=0.4)
        self.word("s137", "points.")
        self.play(FadeIn(r2), run_time=0.5)
        # ── s138 ladder: ×10 = 10 points ──
        self.at("s138", 0.0)
        self.play(FadeOut(VGroup(lg, r1, r2)), run_time=0.4)
        lad = xy_axes([0, 1, 1], [-20, 20, 10], 0.6, 3.8, None, "points", x_labels={}, font_size=22, y_vertical=True)
        lad.move_to(LEFT * 4.6 + DOWN * 0.1)
        self.play(FadeIn(lad), run_time=0.4)
        rungs = VGroup()
        for val, lab, col in [(20, "×100", SPAM), (10, "×10", SPAM), (0, "×1", INK2), (-10, "×1/10", REAL), (-20, "×1/100", REAL)]:
            t = T(f"{lab}  =  {val:+d} points" if val else f"{lab}  =  0 points", 26, col, weight=BOLD)
            t.next_to(lad.ax.c2p(1, val), RIGHT, buff=0.4)
            rungs.add(t)
        self.word("s138", "ten,")
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.15) for r in rungs], lag_ratio=0.15), run_time=1.2)
        # ── s139–s142 the four words and the prior as points ──
        self.at("s139", 0.0)
        pax = points_axes(-20, 30, 10, x_len=7.0, y_len=3.7, n=5).move_to(RIGHT * 2.6 + UP * 0.35)
        self.play(FadeOut(rungs), FadeIn(pax), run_time=0.5)
        self.play(FadeOut(lad), run_time=0.3)
        ax = pax.ax
        items = [("prior", -3.68, WARN, "s142", "minus"), ("free", 10, SPAM, "s139", "plus"), ("meeting", -10, REAL, "s140", "minus"),
                 ("winner", 13.01, SPAM, "s141", "thirteen."), ("urgent", 4.77, SPAM, "s141", "five.")]
        order = ["free", "meeting", "winner", "urgent", "prior"]
        xs = {"prior": 0.5, "urgent": 1.5, "free": 2.5, "meeting": 3.5, "winner": 4.5}
        bars = {}
        for name in order:
            nm, val, col, sid, w = next(x for x in items if x[0] == name)
            if name in ("free", "meeting", "prior"):
                self.at(sid, 0.0)
            self.word(sid, w)
            b = pbar(ax, xs[name], 0, val, col if name != "prior" else REAL, width=0.8)
            lab = T(name, 22, col, weight=BOLD).next_to(ax.c2p(xs[name], -20), DOWN, buff=0.15)
            vt = T(f"{round(val):+d}", 26, col, weight=BOLD).next_to(b, UP if val > 0 else DOWN, buff=0.1)
            bars[name] = VGroup(b, lab, vt)
            self.play(GrowFromEdge(b, DOWN if val > 0 else UP), FadeIn(lab), FadeIn(vt), run_time=0.6)
        rd = T("rounded", 22, MUTED).move_to(ax.c2p(4.5, -15))
        self.play(FadeIn(rd), run_time=0.3)
        # ── s143 the boss's email as a sum ──
        self.at("s143", 0.0)
        self.play(FadeOut(VGroup(pax, rd, *bars.values())), run_time=0.5)
        sax = xy_axes([0, 5, 1], [-20, 30, 10], 7.6, 3.8, None, "running total (points)", x_labels={}, font_size=22, y_vertical=True)
        sax.move_to(UP * 0.05 + LEFT * 2.2)
        ax = sax.ax
        zero = DashedLine(ax.c2p(0, 0), ax.c2p(5, 0), color=MUTED, stroke_width=2)
        zero.qa_ignore = True
        zl_ = T("even odds", 22, MUTED).next_to(ax.c2p(5, 0), RIGHT, buff=0.15)
        self.play(FadeIn(sax), Create(zero), FadeIn(zl_), run_time=0.6)
        steps = [("prior", -4, REAL, "Minus", 0), ("urgent", 5, SPAM, "five,", 0), ("free", 10, SPAM, "ten,", 0), ("meeting", -10, REAL, "minus", 1)]
        tot = 0
        for k, (nm, d, col, w, nth) in enumerate(steps):
            self.word("s143", w, nth=nth)
            b = pbar(ax, k + 0.5, tot, tot + d, col, width=0.75)
            lab = T(f"{nm}\n{d:+d}", 22, col, weight=BOLD).next_to(ax.c2p(k + 0.5, -20), DOWN, buff=0.12)
            tot += d
            self.play(GrowFromEdge(b, DOWN if d > 0 else UP), FadeIn(lab), run_time=0.5)
        self.word("s143", "Plus")
        fb = pbar(ax, 4.5, 0, 1, VIOLET, width=0.75)
        fl = T("total +1", 24, VIOLET, weight=BOLD).next_to(fb, UP, buff=0.12)
        self.play(GrowFromEdge(fb, DOWN), FadeIn(fl), run_time=0.6)
        # ── s144 positive leans spam ──
        self.at("s144", 0.0)
        up = T("above 0: leans spam", 24, SPAM, weight=BOLD).next_to(ax.c2p(5, 20), RIGHT, buff=0.2)
        dn = T("below 0: leans real", 24, REAL, weight=BOLD).next_to(ax.c2p(5, -12), RIGHT, buff=0.2)
        self.word("s144", "Positive")
        self.play(FadeIn(up), run_time=0.4)
        self.word("s144", "Negative")
        self.play(FadeIn(dn), run_time=0.4)
        # ── s145 the 90 % bar ≈ +10 ──
        self.at("s145", 0.0)
        bar90 = DashedLine(ax.c2p(0, 9.5), ax.c2p(5, 9.5), color=WARN, stroke_width=3)
        bar90.qa_ignore = True
        b9 = T("90% bar ≈ +10", 22, WARN, weight=BOLD).next_to(ax.c2p(5, 9.5), RIGHT, buff=0.15)
        self.word("s145", "ten")
        self.play(Create(bar90), FadeIn(b9), run_time=0.7)
        # ── s146 +1 vs +24 ──
        self.at("s146", 0.0)
        cmp_ = VGroup(pill("boss: +1 → inbox", REAL, 26), pill("free winner urgent: +24 → spam", SPAM, 26)).arrange(RIGHT, buff=0.4).move_to(UP * 2.35 + RIGHT * 0.6)
        self.word("s146", "one")
        self.play(FadeIn(cmp_[0]), run_time=0.4)
        self.word("s146", "twenty-four.")
        self.play(FadeIn(cmp_[1]), run_time=0.4)
        # ── s147 real filters add points for every word ──
        self.at("s147", 0.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.5)
        rng = np.random.default_rng(3)
        lax = xy_axes([0, 40, 10], [-6, 6, 3], 10.0, 3.0, None, "points", font_size=20, y_vertical=True).move_to(DOWN * 0.45)
        lxt = T("each bar = one word of a long email", 22, MUTED).next_to(lax, DOWN, buff=0.2).align_to(lax, RIGHT)
        lax.add(lxt)
        self.play(FadeIn(lax), run_time=0.4)
        vals = rng.normal(0.4, 2.2, 40).clip(-5.5, 5.5)
        bs = VGroup(*[pbar(lax.ax, i + 0.5, 0, v, SPAM if v > 0 else REAL, width=0.18) for i, v in enumerate(vals)])
        self.word("s147", "every")
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN if v > 0 else UP) for b, v in zip(bs, vals)], lag_ratio=0.05), run_time=2.0)
        sm = pill(f"add them all up: {vals.sum():+.0f} points", VIOLET, 28).move_to(UP * 2.35)
        self.play(FadeIn(sm), run_time=0.4)
        # ── s148 natural logs ──
        self.at("s148", 0.0)
        fn = pill("computers often use natural logs: same idea", INK2, 24).next_to(sm, DOWN, buff=0.2)
        self.play(FadeIn(fn), run_time=0.4)
        self.finish()

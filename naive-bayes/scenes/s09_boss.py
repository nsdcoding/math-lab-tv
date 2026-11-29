import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *

# (y_max, step) of the tally chart at each stage, so both bars stay readable as they shrink
STAGES = [(7000, 1000), (1000, 200), (500, 100), (10, 2)]


class S09Boss(Base):
    CHAPTER = "Classifying the Boss's Email"

    def chart(self, k, s, r):
        ym, st = STAGES[k]
        ax = tally_axes(ym, st, x_len=4.0, y_len=3.4, title="emails (imagine 10,000)").move_to(LEFT * 3.6 + DOWN * 0.2)
        b1 = tally_bar(ax.ax, 1, s, SPAM); b2 = tally_bar(ax.ax, 2, r, REAL)
        l1 = bar_label(b1, s, SPAM, 30); l2 = bar_label(b2, r, REAL, 30)
        return VGroup(ax, b1, b2, l1, l2)

    def step(self, old, k, s, r):
        new = self.chart(k, s, r)
        self.play(ReplacementTransform(old, new), run_time=0.9)
        return new

    def construct(self):
        # ── s094 the boss's email again ──
        self.at("s094", 0.0)
        em = boss_email(30).move_to(UP * 1.6)
        self.play(FadeIn(em, shift=UP * 0.2), run_time=0.6)
        # ── s095 only four words known ──
        self.at("s095", 0.0)
        ign = VGroup(*[em.find(w) for w in ("lunch", "at", "the", "team", "12:00")])
        self.word("s095", "ignored.")
        self.play(ign.animate.set_opacity(0.3), run_time=0.5)
        tiles = VGroup(*[word_tile(w, WCOL[w], 30) for w in ("urgent", "free", "meeting")]).arrange(RIGHT, buff=0.5).move_to(DOWN * 0.3)
        self.word("s095", "evidence")
        self.play(*[ReplacementTransform(em.find(w).copy(), t) for w, t in zip(("urgent", "free", "meeting"), tiles)], run_time=0.9)
        # ── s096–s097 imagine 10,000 emails ──
        self.at("s096", 0.0)
        self.play(FadeOut(em), tiles.animate.arrange(DOWN, buff=0.35).move_to(RIGHT * 0.9 + UP * 0.6), run_time=0.7)
        ch = self.chart(0, 3000, 7000)
        self.word("s096", "thousand")
        self.play(FadeIn(ch[0]), run_time=0.5)
        self.play(GrowFromEdge(ch[1], DOWN), GrowFromEdge(ch[2], DOWN), run_time=0.9)
        self.at("s097", 0.0)
        self.play(FadeIn(ch[3]), FadeIn(ch[4]), run_time=0.5)
        m, v = spam_meter(5.0, value=30, step=20)
        m.move_to(RIGHT * 3.4 + DOWN * 1.6)
        self.play(FadeIn(m.m), run_time=0.4)
        self.add(m.ptr)
        log = VGroup().move_to(RIGHT * 4.3 + UP * 1.9)
        def note(txt, col):
            t = T(txt, 23, col, weight=BOLD)
            if len(log):
                t.next_to(log[-1], DOWN, buff=0.16).align_to(log[-1], LEFT)
            else:
                t.move_to(np.array([2.15, 2.35, 0]), aligned_edge=LEFT)
            log.add(t)
            return FadeIn(t, shift=LEFT * 0.15)
        # ── word 1: urgent ──
        self.at("s098", 0.0)
        self.play(tiles[0].animate.set_fill(SPAM, 0.25), tiles[1:].animate.set_opacity(0.35), run_time=0.5)
        self.at("s099", 0.0)
        self.word("s099", "nine")
        ch = self.step(ch, 0, 900, 7000)
        self.play(note("spam: 3,000 × 3/10 = 900", SPAM), run_time=0.4)
        self.at("s100", 0.0)
        self.word("s100", "seven", nth=1)
        ch = self.step(ch, 1, 900, 700)
        self.play(note("real: 7,000 × 1/10 = 700", REAL), run_time=0.4)
        self.at("s101", 0.0)
        self.play(v.animate.set_value(56.25), run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        # ── word 2: free ──
        self.at("s102", 0.0)
        self.play(tiles[1].animate.set_opacity(1).set_fill(SPAM, 0.25), run_time=0.5)
        self.at("s103", 0.0)
        self.word("s103", "four")
        ch = self.step(ch, 1, 450, 700)
        self.play(note("spam: 900 × 1/2 = 450", SPAM), run_time=0.4)
        self.at("s104", 0.0)
        self.word("s104", "thirty-five.")
        ch = self.step(ch, 2, 450, 35)
        self.play(note("real: 700 × 1/20 = 35", REAL), run_time=0.4)
        self.at("s105", 0.0)
        self.word("s105", "ninety-three")
        self.play(v.animate.set_value(92.8), run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        # ── word 3: meeting ──
        self.at("s106", 0.0)
        self.play(tiles[2].animate.set_opacity(1).set_fill(REAL, 0.25), run_time=0.5)
        self.at("s107", 0.0)
        self.word("s107", "nine.")
        ch = self.step(ch, 2, 9, 35)
        self.play(note("spam: 450 × 1/50 = 9", SPAM), run_time=0.4)
        self.at("s108", 0.0)
        self.word("s108", "seven.")
        ch = self.step(ch, 3, 9, 7)
        self.play(note("real: 35 × 1/5 = 7", REAL), run_time=0.4)
        self.at("s109", 0.0)
        self.play(v.animate.set_value(56.25), run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        # ── s110–s111 9 vs 7 → 9/16 ──
        self.at("s110", 0.0)
        cap = pill("per 10,000 emails: 9 spam · 7 real look like this", INK2, 24).move_to(RIGHT * 2.6 + UP * 0.1)
        self.play(FadeOut(tiles), FadeOut(log), FadeIn(cap), run_time=0.6)
        self.at("s111", 0.0)
        ans = MathTex(r"{9 \over 9 + 7}", r"=", r"{9 \over 16}", r"=", r"56.25\%", font_size=56)
        ans[4].set_color(VIOLET)
        ans.next_to(cap, UP, buff=0.35)
        self.play(Write(ans), run_time=1.2)
        # ── s112 the number from the start ──
        self.at("s112", 0.0)
        bk = pill("the 56% from the start", VIOLET, 26).next_to(ans, UP, buff=0.3)
        self.play(FadeIn(bk, shift=DOWN * 0.15), run_time=0.5)
        # ── s113–s114 the same walk with odds ──
        self.at("s113", 0.0)
        self.play(FadeOut(VGroup(ch, cap, ans, bk, m)), run_time=0.5)
        self.remove(m.ptr)
        sl = strength_line(11.0)
        nl2 = NumberLine(x_range=[-1.2, 1.4, 1], length=11.0, include_ticks=False, include_tip=False, color=INK2, stroke_width=3)
        # odds track on a log scale: 3/7 … 90/7
        track = NumberLine(x_range=[-0.5, 1.2, 0.5], length=11.0, include_ticks=False, include_tip=False, color=INK2, stroke_width=3).move_to(UP * 0.2)
        P = lambda o: track.n2p(np.log10(o))
        ticks = VGroup()
        for o, lab in [(3 / 7, "3:7"), (1, "1:1"), (9 / 7, "9:7"), (90 / 7, "90:7")]:
            tk = Line(P(o) + DOWN * 0.1, P(o) + UP * 0.1).set_stroke(INK2, 3)
            ticks.add(VGroup(tk, T(lab, 26, INK2, weight=BOLD).next_to(tk, DOWN, buff=0.15)))
        tt = T("odds, spam : real", 24, MUTED).move_to(DOWN * 2.35).align_to(track, RIGHT)
        self.play(Create(track), FadeIn(ticks), FadeIn(tt), run_time=0.7)
        dot_ = Dot(P(3 / 7), radius=0.16, color=VIOLET)
        self.word("s113", "Start")
        self.play(FadeIn(dot_), run_time=0.4)
        path = VGroup()
        def hop(o_from, o_to, lab, col, up=1.0):
            a = CurvedArrow(P(o_from) + UP * 0.25, P(o_to) + UP * 0.25, angle=-PI / 3 if o_to > o_from else PI / 3, color=col, stroke_width=4)
            a.qa_ignore = True
            t = T(lab, 26, col, weight=BOLD).move_to((P(o_from) + P(o_to)) / 2 + UP * (up + (0.35 if o_to > o_from else -0.2)))
            path.add(a, t)
            return AnimationGroup(Create(a), FadeIn(t), dot_.animate.move_to(P(o_to)))
        self.word("s113", "Urgent")
        self.play(hop(3 / 7, 9 / 7, "urgent ×3", SPAM, 0.7), run_time=0.9)
        self.at("s114", 0.0)
        self.word("s114", "ten:")
        self.play(hop(9 / 7, 90 / 7, "free ×10", SPAM, 1.1), run_time=0.9)
        self.word("s114", "meeting")
        a = ArcBetweenPoints(P(90 / 7) + DOWN * 0.75, P(9 / 7) + DOWN * 0.75, angle=-PI / 4).set_stroke(REAL, 4)
        a.add_tip(tip_length=0.2)
        a.qa_ignore = True
        tmeet = T("meeting ×1/10", 26, REAL, weight=BOLD).move_to((P(90 / 7) + P(9 / 7)) / 2 + DOWN * 1.75)
        path.add(a, tmeet)
        self.play(Create(a), FadeIn(tmeet), dot_.animate.move_to(P(9 / 7)), run_time=0.9)
        # ── s115 order doesn't matter ──
        self.at("s115", 0.0)
        ords = VGroup(T("urgent × free × meeting", 28, INK2), T("meeting × urgent × free", 28, INK2), T("free × meeting × urgent", 28, INK2))
        ords.arrange(DOWN, buff=0.2).move_to(UP * 2.0 + LEFT * 2.6)
        eqs = T("all → 9 : 7", 32, VIOLET, weight=BOLD).next_to(ords, RIGHT, buff=0.6)
        self.word("s115", "order")
        self.play(FadeOut(path), run_time=0.4)
        self.play(FadeIn(ords, lag_ratio=0.3), run_time=0.8)
        self.play(FadeIn(eqs), run_time=0.4)
        # ── s116 free and meeting cancel ──
        self.at("s116", 0.0)
        self.play(FadeOut(VGroup(ords, eqs)), run_time=0.4)
        canc = MathTex(r"10", r"\times", r"\tfrac{1}{10}", r"=", r"1", font_size=64)
        canc[0].set_color(SPAM); canc[2].set_color(REAL)
        canc.move_to(UP * 2.1 + LEFT * 2.5)
        self.word("s116", "cancelled")
        self.play(Write(canc), run_time=0.8)
        left_ = MathTex(r"3:7", r"\times 3", r"=", r"9:7", font_size=56).next_to(canc, RIGHT, buff=1.0)
        left_[3].set_color(VIOLET)
        self.word("s116", "urgent,")
        self.play(Write(left_), run_time=0.8)
        self.finish()

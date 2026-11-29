import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *

rng = np.random.default_rng(5)
FREE_SPAM = sorted(rng.choice(300, 150, replace=False))
FREE_REAL = sorted(300 + rng.choice(700, 35, replace=False))


class S05OneWord(Base):
    CHAPTER = "One Word: Free"

    def construct(self):
        self.idle(auto_idle(self))
        # ── s045 an email with only 'free' ──
        self.at("s045", 0.0)
        em = email_card([["Get", "your", "free", "ticket", "before", "Friday"]], sender="someone", size=32).move_to(UP * 1.2)
        self.play(FadeIn(em, shift=UP * 0.2), run_time=0.6)
        others = VGroup(*[x for x in em.words if x.text != "free"])
        self.word("s045", "recognises")
        self.play(others.animate.set_opacity(0.3), run_time=0.5)
        self.word("s045", "free.")
        u = underline(em.find("free"), SPAM, 5)
        self.play(Create(u), em.find("free").animate.set_color(SPAM), run_time=0.5)
        # ── s046 easier: just count ──
        self.at("s046", 0.0)
        frm = MathTex(r"P(A\mid B)={P(B\mid A)\,P(A)\over P(B)}", font_size=50, color=MUTED).move_to(DOWN * 0.8 + LEFT * 2.8)
        self.word("s046", "formula,")
        self.play(FadeIn(frm), run_time=0.5)
        cnt = pill("just count", AQUA, 34).move_to(DOWN * 0.8 + RIGHT * 2.8)
        self.word("s046", "count.")
        self.play(frm.animate.set_opacity(0.25), FadeIn(cnt, shift=LEFT * 0.2), run_time=0.5)
        # ── s047 the 1,000 emails ──
        self.at("s047", 0.0)
        self.play(FadeOut(VGroup(em, u, frm, cnt)), run_time=0.4)
        cell = 0.15
        field = VGroup(*[Square(cell * 0.8, stroke_width=0, fill_color=(SPAM if k < 300 else REAL), fill_opacity=0.9)
                         .move_to(RIGHT * (k % 40) * cell + DOWN * (k // 40) * cell) for k in range(1000)])
        field.move_to(LEFT * 2.6 + UP * 0.3)
        k1 = T("spam rows: 300", 24, SPAM, weight=BOLD); k2 = T("real rows: 700", 24, REAL, weight=BOLD)
        VGroup(k1, k2).arrange(RIGHT, buff=0.6).next_to(field, DOWN, buff=0.3)
        self.play(FadeIn(field), FadeIn(k1), FadeIn(k2), run_time=0.7)
        self.word("s047", "contain")
        self.play(field.animate.set_opacity(0.18), run_time=0.6)
        # ── s048 150 spam, s049 35 real ──
        fs = VGroup(*[field[i] for i in FREE_SPAM]); fr = VGroup(*[field[i] for i in FREE_REAL])
        self.at("s048", 0.0)
        self.play(fs.animate.set_opacity(1.0), run_time=0.7)
        c1 = T("150 spam say free", 30, SPAM, weight=BOLD).move_to(RIGHT * 3.6 + UP * 1.9)
        self.play(FadeIn(c1, shift=LEFT * 0.2), run_time=0.4)
        self.at("s049", 0.0)
        self.play(fr.animate.set_opacity(1.0), run_time=0.6)
        c2 = T("35 real say free", 30, REAL, weight=BOLD).next_to(c1, DOWN, buff=0.35).align_to(c1, LEFT)
        self.play(FadeIn(c2, shift=LEFT * 0.2), run_time=0.4)
        # ── s050 185 together ──
        self.at("s050", 0.0)
        self.play(FadeOut(VGroup(k1, k2)), run_time=0.3)
        blk_s = fs.copy(); blk_r = fr.copy()
        tgt = VGroup(*[Square(0.2, stroke_width=0, fill_color=SPAM, fill_opacity=0.95) for _ in range(150)],
                     *[Square(0.2, stroke_width=0, fill_color=REAL, fill_opacity=0.95) for _ in range(35)])
        tgt.arrange_in_grid(rows=10, cols=19, buff=0.05, flow_order="dr").move_to(LEFT * 2.6 + UP * 0.2)
        self.play(FadeOut(field), Transform(blk_s, tgt[:150]), Transform(blk_r, tgt[150:]), run_time=1.2)
        tot = T("150 + 35 = 185 emails say free", 30, INK, weight=BOLD).next_to(tgt, DOWN, buff=0.35)
        self.word("s050", "eighty-five")
        self.play(FadeIn(tot, shift=UP * 0.15), run_time=0.5)
        self.play(highlight(c1, color=SPAM), run_time=0.8)
        # ── s051 150 / 185 ≈ 81 % ──
        self.at("s051", 0.0)
        fr_ = MathTex(r"{150 \over 185}", r"\approx", r"81\%", font_size=80)
        fr_[0][0:3].set_color(SPAM); fr_[2].set_color(VIOLET)
        fr_.move_to(RIGHT * 3.6 + DOWN * 0.7)
        self.play(Write(fr_[0]), run_time=0.8)
        self.word("s051", "eighty-one")
        self.play(FadeIn(fr_[1]), FadeIn(fr_[2]), run_time=0.5)
        # ── s052 30 % → 81 % ──
        self.at("s052", 0.0)
        self.play(FadeOut(VGroup(blk_s, blk_r, tot, c1, c2)), fr_.animate.scale(0.7).move_to(RIGHT * 4.6 + UP * 1.8), run_time=0.6)
        m, v = spam_meter(10.0, value=30)
        m.move_to(DOWN * 0.6)
        pr = pill("prior 30%", WARN, 24).move_to(m.nl.n2p(30) + UP * 1.6)
        self.play(FadeIn(m.m), FadeIn(pr), run_time=0.5)
        self.add(m.ptr)
        self.word("s052", "eighty-one.")
        arr = Arrow(m.nl.n2p(30) + UP * 1.0, m.nl.n2p(81) + UP * 1.0, buff=0.35, color=SPAM, stroke_width=5)
        arr.qa_ignore = True
        self.play(v.animate.set_value(81), GrowArrow(arr), run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        # ── s053 the same idea as the Bayes video ──
        self.at("s053", 0.0)
        self.play(FadeOut(VGroup(m.m, arr, pr, fr_)), run_time=0.5)
        self.remove(m.ptr)
        cue = card_cue("Bayes' Theorem Explained Simply", mini_bayes())
        self.play(FadeIn(cue, shift=LEFT * 0.3), run_time=0.5)
        def comp(a, b, ca, cb, res, title):
            ax = xy_axes([0, 2, 1], [0, 160, 40], 3.0, 2.6, None, "count", x_labels={}, font_size=20, y_vertical=True)
            b1 = bar(ax.ax, 0.6, a, ca, width=0.7); b2 = bar(ax.ax, 1.4, b, cb, width=0.7)
            l1 = T(str(a), 24, ca, weight=BOLD).next_to(b1, UP, buff=0.08); l2 = T(str(b), 24, cb, weight=BOLD).next_to(b2, UP, buff=0.08)
            t = T(title, 26, INK2, weight=BOLD).next_to(ax, UP, buff=0.3)
            r = pill(res, VIOLET, 28).next_to(ax, DOWN, buff=0.3)
            return VGroup(ax, b1, b2, l1, l2, t, r)
        L = comp(9, 99, ORANGE_, BLUE_, "9 vs 99 → 1 in 12", "screening test").move_to(LEFT * 3.3 + DOWN * 0.5)
        R = comp(150, 35, SPAM, REAL, "150 vs 35 → 81%", "the word free").move_to(RIGHT * 2.3 + DOWN * 0.5)
        self.word("s053", "Nine")
        self.play(FadeIn(L, shift=UP * 0.2), run_time=0.8)
        self.word("s053", "Here,")
        self.play(FadeIn(R, shift=UP * 0.2), run_time=0.8)
        same = pill("same idea: count both groups, compare", WARN, 26).move_to(UP * 2.2 + LEFT * 3.0)
        self.word("s053", "thirty-five")
        self.play(FadeIn(same, shift=DOWN * 0.15), run_time=0.5)
        # ── s054 a way that scales ──
        self.at("s054", 0.0)
        self.play(FadeOut(VGroup(L, cue, same)), R.animate.move_to(DOWN * 0.5), run_time=0.7)
        sc = T("next: a way that scales to many words", 28, INK2).move_to(UP * 2.4)
        self.play(FadeIn(sc), run_time=0.4)
        self.finish()

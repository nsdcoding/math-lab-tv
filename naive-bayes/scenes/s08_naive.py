import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *


def coin(col, lab):
    c = Circle(0.55).set_stroke(col, 4).set_fill(col, 0.25)
    t = TB(lab, 34, INK).move_to(c)
    c.qa_container = True
    return VGroup(c, t)


class S08Naive(Base):
    CHAPTER = "The Naive Assumption"

    def construct(self):
        self.idle(auto_idle(self))
        # ── s080 pretend words have nothing to do with each other ──
        self.at("s080", 0.0)
        ps = card(5.6, 3.6, SPAM).move_to(LEFT * 3.3 + DOWN * 0.2)
        pr = card(5.6, 3.6, REAL).move_to(RIGHT * 3.3 + DOWN * 0.2)
        ls = T("inside the spam pile", 26, SPAM, weight=BOLD).next_to(ps, UP, buff=0.15)
        lr = T("inside the real pile", 26, REAL, weight=BOLD).next_to(pr, UP, buff=0.15)
        self.play(FadeIn(ps), FadeIn(pr), FadeIn(ls), FadeIn(lr), run_time=0.6)
        tw = {}
        for side, box, col in (("s", ps, SPAM), ("r", pr, REAL)):
            for k, w in enumerate(WORDS):
                t = word_tile(w, col, 24)
                t.move_to(box.get_center() + np.array([(-1.2 if k % 2 == 0 else 1.2), (0.8 if k < 2 else -0.8), 0]))
                tw[(side, w)] = t
        self.word("s080", "pretend")
        self.play(LaggedStart(*[FadeIn(t) for t in tw.values()], lag_ratio=0.06), run_time=1.0)
        self.word("s080", "nothing")
        self.play(*[t.animate.shift(np.array([np.cos(i * 1.7), np.sin(i * 1.3), 0]) * 0.18) for i, t in enumerate(tw.values())], run_time=0.9)
        # ── s081 free tells nothing about winner ──
        self.at("s081", 0.0)
        self.play(FadeOut(VGroup(pr, lr, *[tw[("r", w)] for w in WORDS])), run_time=0.4)
        q1 = pill("says free?", SPAM, 28); q2 = pill("says winner?", SPAM, 28)
        VGroup(q1, q2).arrange(DOWN, buff=0.5).move_to(RIGHT * 3.4 + DOWN * 0.1)
        self.word("s081", "free")
        self.play(FadeIn(q1, shift=LEFT * 0.2), run_time=0.4)
        self.word("s081", "nothing")
        no = T("tells you nothing about", 24, INK2).move_to(VGroup(q1, q2))
        self.play(FadeIn(no), run_time=0.4)
        self.word("s081", "winner.")
        self.play(FadeIn(q2, shift=LEFT * 0.2), run_time=0.4)
        # ── s082 independence: two coins ──
        self.at("s082", 0.0)
        self.play(FadeOut(VGroup(ps, ls, q1, q2, no, *[tw[("s", w)] for w in WORDS])), run_time=0.4)
        a, b = coin(AQUA, "H"), coin(AQUA, "T")
        VGroup(a, b).arrange(RIGHT, buff=1.8).move_to(UP * 0.6)
        d = def_card("INDEPENDENT", "one tells you nothing about the other", AQUA, size=28).move_to(DOWN * 1.4)
        self.word("s082", "independence.")
        self.play(FadeIn(d, shift=UP * 0.2), run_time=0.5)
        self.word("s082", "coin")
        self.play(FadeIn(a), FadeIn(b), run_time=0.4)
        for _ in range(2):
            self.play(flipping(a), flipping(b), run_time=0.5)
        # ── s083 multiply ──
        self.at("s083", 0.0)
        m = MathTex(r"P(\text{H, H})", r"=", r"{1 \over 2}", r"\times", r"{1 \over 2}", r"=", r"{1 \over 4}", font_size=58)
        m[6].set_color(VIOLET)
        m.move_to(UP * 0.6)
        self.play(FadeOut(VGroup(a, b)), run_time=0.3)
        self.word("s083", "multiply")
        self.play(Write(m), run_time=1.0)
        rule = pill("independent → multiply", WARN, 30).move_to(UP * 2.1)
        self.play(FadeIn(rule), run_time=0.4)
        # ── s084 only single-word counts, then multiply ──
        self.at("s084", 0.0)
        self.play(FadeOut(VGroup(m, d)), run_time=0.4)
        f = MathTex(r"P(\text{urgent, free, meeting}\mid\text{spam})", r"\approx", font_size=46).move_to(UP * 0.7)
        g = MathTex(r"P(\text{urgent}\mid\text{spam})", r"\times", r"P(\text{free}\mid\text{spam})", r"\times",
                    r"P(\text{meeting}\mid\text{spam})", font_size=40).next_to(f, DOWN, buff=0.45)
        for k in (0, 2, 4): g[k].set_color(SPAM)
        self.word("s084", "combination,")
        self.play(Write(f), run_time=0.8)
        self.word("s084", "own,")
        self.play(Write(g), run_time=1.0)
        lab = T("each word's count on its own", 26, INK2).next_to(g, DOWN, buff=0.35)
        self.word("s084", "multiply.")
        self.play(FadeIn(lab), run_time=0.4)
        # ── s085 naive ──
        self.at("s085", 0.0)
        self.play(FadeOut(VGroup(f, g, lab, rule)), run_time=0.4)
        nv = pill("NAIVE = assumes the words are independent", VIOLET, 34).move_to(UP * 0.8)
        self.word("s085", "naive.")
        self.play(FadeIn(nv, shift=UP * 0.15), run_time=0.6)
        # ── s086 not true ──
        self.at("s086", 0.0)
        nt = pill("not true", RED_, 34).next_to(nv, DOWN, buff=0.45)
        self.play(FadeIn(nt, shift=UP * 0.15), run_time=0.5)
        # ── s087 words travel together ──
        self.at("s087", 0.0)
        self.play(VGroup(nv, nt).animate.scale(0.7).move_to(UP * 2.3), run_time=0.5)
        pairs = [("free", "winner", SPAM, LEFT * 3.4 + UP * 0.6), ("meeting", "tomorrow", REAL, RIGHT * 3.4 + UP * 0.6),
                 ("meeting", "agenda", REAL, RIGHT * 3.4 + DOWN * 1.0)]
        links = VGroup(); prs = VGroup()
        for k, (w1, w2, col, pos) in enumerate(pairs):
            t1 = word_tile(w1, col, 26); t2 = word_tile(w2, col, 26)
            VGroup(t1, t2).arrange(RIGHT, buff=1.3).move_to(pos)
            ln = Line(t1.get_right(), t2.get_left()).set_stroke(col, 4)
            prs.add(VGroup(t1, t2)); links.add(ln)
        self.word("s087", "winner")
        self.play(FadeIn(prs[0]), Create(links[0]), run_time=0.6)
        self.word("s087", "tomorrow,")
        self.play(FadeIn(prs[1]), Create(links[1]), run_time=0.6)
        self.word("s087", "agenda.")
        self.play(FadeIn(prs[2]), Create(links[2]), run_time=0.6)
        # ── s088 ignored on purpose ──
        self.at("s088", 0.0)
        self.word("s088", "groups.")
        self.play(*[highlight(l, color=INK2) for l in links], run_time=0.8)
        self.word("s088", "ignores")
        self.play(FadeOut(links), *[p[0].animate.shift(LEFT * 0.3) for p in prs], *[p[1].animate.shift(RIGHT * 0.3) for p in prs], run_time=0.7)
        ip = pill("ignored on purpose", INK2, 26).move_to(LEFT * 3.4 + DOWN * 1.0)
        self.play(FadeIn(ip), run_time=0.4)
        # ── s089 bookmark ──
        self.at("s089", 0.0)
        bk = pill("🔖 come back to this", WARN, 26) if False else pill("come back to this later", WARN, 26)
        bk.next_to(ip, DOWN, buff=0.35)
        self.word("s089", "costs")
        self.play(FadeIn(bk, shift=UP * 0.15), run_time=0.5)
        # ── s090–s093 the full rule ──
        self.at("s090", 0.0)
        self.play(FadeOut(VGroup(prs, ip, bk, nv, nt)), run_time=0.5)
        hd = T("the full rule", 32, INK, weight=BOLD).move_to(UP * 2.4)
        self.play(FadeIn(hd), run_time=0.4)
        self.at("s091", 0.0)
        sS = MathTex(r"\text{score(spam)}", r"=", r"P(\text{spam})", r"\times", r"P(w_1\mid\text{spam})", r"\times",
                     r"P(w_2\mid\text{spam})", r"\times \cdots", font_size=44).move_to(UP * 1.3)
        sS[0].set_color(SPAM); sS[2].set_color(WARN)
        self.play(Write(sS[:3]), run_time=0.8)
        self.word("s091", "times")
        self.play(Write(sS[3:]), run_time=1.0)
        lb = VGroup(T("prior", 22, WARN).next_to(sS[2], DOWN, buff=0.15), T("word 1, given spam", 22, INK2).next_to(sS[4], DOWN, buff=0.15),
                    T("word 2, given spam", 22, INK2).next_to(sS[6], DOWN, buff=0.15))
        self.play(FadeIn(lb), run_time=0.4)
        self.at("s092", 0.0)
        sR = MathTex(r"\text{score(real)}", r"=", r"P(\text{real})", r"\times", r"P(w_1\mid\text{real})", r"\times",
                     r"P(w_2\mid\text{real})", r"\times \cdots", font_size=44).move_to(DOWN * 0.15)
        sR[0].set_color(REAL); sR[2].set_color(WARN)
        self.play(Write(sR), run_time=1.4)
        self.at("s093", 0.0)
        self.word("s093", "bigger")
        win = pill("bigger score wins", INK2, 26).move_to(RIGHT * 4.8 + DOWN * 1.9)
        self.play(FadeIn(win), run_time=0.4)
        pp = MathTex(r"P(\text{spam}\mid\text{words})", r"=", r"{\text{score(spam)} \over \text{score(spam)} + \text{score(real)}}", font_size=42)
        pp[0].set_color(VIOLET)
        pp.move_to(LEFT * 1.6 + DOWN * 1.65)
        self.word("s093", "chance")
        self.play(Write(pp), run_time=1.2)
        self.finish()

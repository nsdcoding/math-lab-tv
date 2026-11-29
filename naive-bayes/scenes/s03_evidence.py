import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *


class S03Evidence(Base):
    CHAPTER = "Words Are Evidence"

    def construct(self):
        self.idle(auto_idle(self))
        # ── s016–s018 the promise from the confusion matrix video ──
        self.at("s016", 0.0)
        cue = card_cue("The Confusion Matrix Explained", mini_cm())
        frm = pill("from: The Confusion Matrix", INK2, 26).move_to(LEFT * 0.0 + UP * 2.1)
        self.play(FadeIn(cue, shift=LEFT * 0.3), run_time=0.6)
        self.word("s016", "puzzle")
        self.play(FadeIn(frm, shift=DOWN * 0.15), run_time=0.5)
        self.at("s017", 0.0)
        g = spam_grid(0.95).move_to(LEFT * 1.4 + DOWN * 0.2)
        self.play(FadeIn(g, shift=UP * 0.2), run_time=0.7)
        self.word("s017", "ninety-six")
        acc = pill("right 96 times in 100", VIOLET, 28).next_to(g, RIGHT, buff=0.7)
        self.play(FadeIn(acc, shift=LEFT * 0.2), run_time=0.5)
        self.word("s017", "card")
        self.play(highlight(cue.box, color=VIOLET), run_time=0.9)
        self.at("s018", 0.0)
        q = pill("but how does it decide?", WARN, 32).next_to(g, DOWN, buff=0.45).set_x(0)
        self.word("s018", "decide,")
        self.play(FadeIn(q, shift=UP * 0.15), run_time=0.5)
        self.until(self.seg_end("s018"))
        self.play(FadeOut(VGroup(g, acc, q, frm, cue)), run_time=0.5)

        # ── s019–s020 words jump out ──
        self.at("s019", 0.0)
        em = email_card([["Congratulations!", "You", "are", "a", "winner."], ["Claim", "your", "prize,", "free.", "Click", "here."]],
                        sender="unknown sender", size=32).move_to(UP * 0.6)
        self.play(FadeIn(em, shift=UP * 0.2), run_time=0.6)
        eye = VGroup(Ellipse(width=0.9, height=0.45).set_stroke(INK2, 3), Circle(0.12).set_fill(INK2, 1).set_stroke(width=0))
        eye.next_to(em, LEFT, buff=0.4)
        self.word("s019", "glance")
        self.play(FadeIn(eye), run_time=0.4)
        self.at("s020", 0.0)
        uls = VGroup()
        for w, key in [("Free.", "free."), ("Winner.", "winner."), ("Claim", "claim"), ("Click", "click")]:
            self.word("s020", w)
            u = underline(em.find(key.strip(".")), SPAM, 5); uls.add(u)
            self.play(Create(u), em.find(key.strip(".")).animate.set_color(SPAM), run_time=0.35)

        # ── s021 none proves anything ──
        self.at("s021", 0.0)
        self.play(FadeOut(VGroup(em, eye, uls)), run_time=0.4)
        f1 = email_card([["Want", "a", "free", "ticket", "for", "Saturday?"]], sender="Sam (friend)", size=28)
        f2 = email_card([["Urgent:", "your", "card", "expires", "soon"]], sender="your bank", size=28)
        VGroup(f1, f2).arrange(DOWN, buff=0.4).move_to(UP * 0.5)
        self.word("s021", "friend")
        self.play(FadeIn(f1, shift=RIGHT * 0.3), run_time=0.5)
        t1 = pill("real", REAL, 26).next_to(f1, RIGHT, buff=0.3)
        self.play(Create(underline(f1.find("free"), SPAM)), FadeIn(t1), run_time=0.5)
        self.word("s021", "bank")
        self.play(FadeIn(f2, shift=RIGHT * 0.3), run_time=0.5)
        t2 = pill("real", REAL, 26).next_to(f2, RIGHT, buff=0.3)
        self.play(Create(underline(f2.find("urgent"), SPAM)), FadeIn(t2), run_time=0.5)

        # ── s022 each word shifts suspicion ──
        self.at("s022", 0.0)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.4)
        na, v = needle_axis(10.0)
        na.move_to(DOWN * 0.9)
        self.play(FadeIn(na), run_time=0.5)
        tiles = {}
        for w, col, val, pos in [("free", SPAM, 0.35, LEFT * 4.5), ("winner", SPAM, 0.75, LEFT * 1.5),
                                 ("meeting", REAL, 0.2, RIGHT * 1.5), ("invoice", REAL, -0.25, RIGHT * 4.5)]:
            tiles[w] = word_tile(w, col, 28).move_to(pos + UP * 1.3)
        self.word("s022", "toward")
        self.play(FadeIn(tiles["free"], shift=DOWN * 0.2), v.animate.set_value(0.35), run_time=0.7)
        self.play(FadeIn(tiles["winner"], shift=DOWN * 0.2), v.animate.set_value(0.75), run_time=0.7)
        self.word("s022", "away")
        self.play(FadeIn(tiles["meeting"], shift=DOWN * 0.2), v.animate.set_value(0.2), run_time=0.7)
        self.play(FadeIn(tiles["invoice"], shift=DOWN * 0.2), v.animate.set_value(-0.25), run_time=0.7)

        # ── s023 every word is evidence ──
        self.at("s023", 0.0)
        hd = TB("every word is evidence", 52, WARN).move_to(UP * 2.4)
        self.word("s023", "clue.")
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
        self.play(highlight(*tiles.values()), run_time=0.9)

        # ── s024–s025 how much spam you usually get ──
        self.at("s024", 0.0)
        self.play(FadeOut(VGroup(na, hd, *tiles.values())), run_time=0.5)
        self.remove(na.ptr)
        ax = xy_axes([0, 10, 1], [0, 1, 1], 8.0, 0.8, "emails in a typical batch of 10", "type", x_labels={0: "0", 5: "5", 10: "10"}, font_size=22)
        ax.move_to(UP * 0.6)
        envs = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.6, height=0.42, stroke_width=0,
                                         fill_color=(SPAM if k < 3 else REAL), fill_opacity=0.9).move_to(ax.ax.c2p(k + 0.5, 0.5))
                        for k in range(10)])
        xl = VGroup(*[l for l in ax.labs if l.get_y() < ax.ax.get_bottom()[1]])
        self.play(FadeIn(ax.ax), FadeIn(xl), FadeIn(ax.xt), run_time=0.5)
        self.word("s024", "much")
        self.play(LaggedStart(*[FadeIn(e, shift=DOWN * 0.2) for e in envs], lag_ratio=0.08), run_time=1.0)
        cap = pill("before reading: how common is spam?", WARN, 28).move_to(UP * 2.3)
        self.play(FadeIn(cap), run_time=0.4)
        lab3 = T("3 in 10 spam", 30, SPAM, weight=BOLD).next_to(ax, DOWN, buff=0.4)
        self.play(FadeIn(lab3), run_time=0.4)
        self.at("s025", 0.0)
        ax2 = xy_axes([0, 100, 10], [0, 1, 1], 10.0, 0.5, "emails in a batch of 100", "type", font_size=20).move_to(UP * 0.4)
        xl2 = VGroup(*[l for l in ax2.labs if l.get_y() < ax2.ax.get_bottom()[1]])
        e2 = VGroup(*[Rectangle(width=0.085, height=0.32, stroke_width=0, fill_color=(SPAM if k == 0 else REAL), fill_opacity=0.9)
                      .move_to(ax2.ax.c2p(k + 0.5, 0.5)) for k in range(100)])
        self.play(FadeOut(VGroup(lab3, ax.ax, xl, ax.xt, envs)), run_time=0.4)
        self.play(FadeIn(ax2.ax), FadeIn(xl2), FadeIn(ax2.xt), run_time=0.5)
        self.word("s025", "nothing")
        self.play(FadeIn(e2, lag_ratio=0.01), run_time=0.8)
        lab1 = pill("1 in 100 spam: one suspicious word shouldn't convince you", REAL, 26).next_to(ax2, DOWN, buff=0.35)
        self.word("s025", "suspicious")
        self.play(FadeIn(lab1), run_time=0.5)

        # ── s026 callback to Bayes ──
        self.at("s026", 0.0)
        self.play(FadeOut(VGroup(cap, ax2.ax, xl2, ax2.xt, e2, lab1)), run_time=0.5)
        cue2 = card_cue("Bayes' Theorem Explained Simply", mini_bayes())
        self.play(FadeIn(cue2, shift=LEFT * 0.3), run_time=0.6)
        sq = VGroup(*[Square(0.2, stroke_width=0, fill_color=(ORANGE_ if k < 9 else BLUE_), fill_opacity=0.9) for k in range(108)])
        sq.arrange_in_grid(6, 18, buff=0.06).move_to(LEFT * 1.8 + DOWN * 0.1)
        self.word("s026", "positive")
        self.play(FadeIn(sq, lag_ratio=0.01), run_time=0.9)
        k1 = T("9 really have it", 28, ORANGE_, weight=BOLD); k2 = T("99 false alarms", 28, BLUE_, weight=BOLD)
        VGroup(k1, k2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(sq, RIGHT, buff=0.6)
        self.play(FadeIn(k1), FadeIn(k2), run_time=0.5)
        r12 = pill("1 in 12", VIOLET, 36).next_to(sq, DOWN, buff=0.4)
        self.word("s026", "twelve")
        self.play(FadeIn(r12, shift=UP * 0.15), run_time=0.5)
        self.word("s026", "rare.")
        self.play(highlight(k2, color=BLUE_), run_time=0.8)

        # ── s027 the prior ──
        self.at("s027", 0.0)
        self.play(FadeOut(VGroup(sq, k1, k2, r12, cue2)), run_time=0.5)
        d = def_card("PRIOR", "what you believe before the evidence", WARN, size=36).move_to(UP * 0.4)
        self.word("s027", "prior.")
        self.play(FadeIn(d, shift=UP * 0.2), run_time=0.6)
        self.word("s027", "before")
        self.play(highlight(d[1][1]), run_time=0.9)

        # ── s028 two jobs ──
        self.at("s028", 0.0)
        self.play(d.animate.scale(0.7).move_to(UP * 2.2), run_time=0.5)
        s1 = step_chip(1, "start at the prior", WARN, 34)
        s2 = step_chip(2, "each word pushes the needle", VIOLET, 34)
        VGroup(s1, s2).arrange(RIGHT, buff=1.0).move_to(UP * 0.6)
        na2, v2 = needle_axis(9.0)
        na2.move_to(DOWN * 1.3)
        v2.set_value(-0.3)
        self.word("s028", "Start")
        self.play(FadeIn(s1, shift=RIGHT * 0.2), FadeIn(na2), run_time=0.6)
        self.word("s028", "push")
        self.play(FadeIn(s2, shift=RIGHT * 0.2), run_time=0.5)
        for val in (0.2, 0.6, 0.35):
            self.play(v2.animate.set_value(val), run_time=0.6)
        self.finish()

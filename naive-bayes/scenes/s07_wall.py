import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *


def venn(names, cols, r=1.25, d=1.3):
    """Two or three overlapping word circles (outline only) with labels outside."""
    n = len(names)
    if n == 2:
        cs = [LEFT * d / 2, RIGHT * d / 2]
    else:
        cs = [np.array([np.cos(a), np.sin(a), 0]) * d * 0.62 for a in (PI / 2 + 0.0, PI / 2 + 2 * PI / 3, PI / 2 + 4 * PI / 3)]
    g = VGroup()
    labs = VGroup()
    for c, nm, col in zip(cs, names, cols):
        circ = Circle(r).set_stroke(col, 4).set_fill(col, 0.08).move_to(c)
        circ.qa_ignore = True
        g.add(circ)
        lab = word_tile(nm, col, 24)
        if n == 2:
            lab.move_to(c + UP * (r + 0.35) + np.sign(c[0]) * RIGHT * 0.55)
        else:
            out = c / (np.linalg.norm(c) + 1e-9)
            lab.move_to(c + out * (r + 0.45))
        labs.add(lab)
    return VGroup(g, labs)


class S07Wall(Base):
    CHAPTER = "Two Words and a Wall"

    def construct(self):
        self.idle(auto_idle(self))
        # ── s069 two words ──
        self.at("s069", 0.0)
        em = email_card([["You're", "a", "winner!", "Claim", "your", "free", "gift"]], sender="unknown", size=30).move_to(UP * 2.1)
        self.play(FadeIn(em, shift=DOWN * 0.2), run_time=0.6)
        self.word("s069", "two?")
        u1, u2 = underline(em.find("free"), SPAM), underline(em.find("winner"), SPAM)
        em.add(u1, u2)
        self.play(Create(u1), Create(u2),
                  em.find("free").animate.set_color(SPAM), em.find("winner").animate.set_color(SPAM), run_time=0.6)
        # ── s070 count again: both words ──
        self.at("s070", 0.0)
        vs = venn(["free", "winner"], [SPAM, SPAM], r=1.0, d=1.3).move_to(LEFT * 4.0 + DOWN * 0.5)
        vr = venn(["free", "winner"], [REAL, REAL], r=1.0, d=1.3).move_to(RIGHT * 4.0 + DOWN * 0.5)
        ts = T("spam pile (300)", 26, SPAM, weight=BOLD).next_to(vs, DOWN, buff=0.2)
        tr = T("real pile (700)", 26, REAL, weight=BOLD).next_to(vr, DOWN, buff=0.2)
        self.word("s070", "count")
        self.play(FadeIn(vs), FadeIn(vr), FadeIn(ts), FadeIn(tr), run_time=0.8)
        self.word("s070", "both")
        lens_s = Intersection(vs[0][0], vs[0][1]).set_fill(SPAM, 0.6).set_stroke(width=0)
        lens_r = Intersection(vr[0][0], vr[0][1]).set_fill(REAL, 0.6).set_stroke(width=0)
        lens_s.qa_ignore = lens_r.qa_ignore = True
        self.play(FadeIn(lens_s), FadeIn(lens_r), run_time=0.6)
        # ── s071 54 and 2 ──
        self.at("s071", 0.0)
        n54 = TB("54", 44, INK).move_to(lens_s); n2 = TB("2", 44, INK).move_to(lens_r)
        self.word("s071", "fifty-four")
        self.play(FadeIn(n54), run_time=0.4)
        self.word("s071", "two")
        self.play(FadeIn(n2), run_time=0.4)
        # ── s072 54/56 ──
        self.at("s072", 0.0)
        p = MathTex(r"{54 \over 54 + 2}", r"\approx", r"96\%", font_size=60)
        p[2].set_color(VIOLET)
        p.move_to(DOWN * 0.6)
        self.play(Write(p), run_time=0.9)
        # ── s073 tiny sample ──
        self.at("s073", 0.0)
        self.word("s073", "small")
        tiny = pill("only 2 emails!", RED_, 26).next_to(p, DOWN, buff=0.35)
        self.word("s073", "Two")
        self.play(FadeIn(tiny, shift=UP * 0.15), run_time=0.5)
        self.play(highlight(n2, color=RED_), run_time=0.8)
        # ── s074 three words ──
        self.at("s074", 0.0)
        self.play(FadeOut(VGroup(em, vs, vr, ts, tr, lens_s, lens_r, n54, n2, p, tiny)), run_time=0.5)
        names = ["urgent", "free", "meeting"]
        v3s = venn(names, [SPAM, SPAM, SPAM], r=0.8, d=1.05).move_to(LEFT * 3.4 + UP * 0.35)
        v3r = venn(names, [REAL, REAL, REAL], r=0.8, d=1.05).move_to(RIGHT * 3.4 + UP * 0.35)
        hd = T("the boss's email: urgent + free + meeting", 30, INK, weight=BOLD).move_to(UP * 2.45)
        self.play(FadeIn(hd), run_time=0.4)
        self.word("s074", "urgent,")
        self.play(FadeIn(v3s), FadeIn(v3r), run_time=0.8)
        # ── s075 one and one ──
        self.at("s075", 0.0)
        c_s = Dot(v3s[0].get_center(), radius=0.16, color=SPAM); c_r = Dot(v3r[0].get_center(), radius=0.16, color=REAL)
        o1 = TB("1", 40, SPAM).next_to(v3s, DOWN, buff=0.2); o2 = TB("1", 40, REAL).next_to(v3r, DOWN, buff=0.2)
        self.word("s075", "one")
        self.play(FadeIn(c_s), FadeIn(o1), run_time=0.5)
        self.word("s075", "real")
        self.play(FadeIn(c_r), FadeIn(o2), run_time=0.5)
        # ── s076 fifty-fifty on two emails ──
        self.at("s076", 0.0)
        ff = pill("1 vs 1 → 50%, built on 2 emails", RED_, 30).move_to(UP * 2.45)
        self.word("s076", "Fifty-fifty.")
        self.play(FadeOut(hd), FadeIn(ff, shift=UP * 0.15), run_time=0.5)
        # ── s077 real emails are long ──
        self.at("s077", 0.0)
        self.play(FadeOut(VGroup(v3s, v3r, c_s, c_r, o1, o2, ff, hd)), run_time=0.5)
        lines = ["Hi team, quick update on the project. The meeting tomorrow", "moves to Room 4. Please bring your notes, the budget", "draft and any questions. Lunch is free for everyone, and",
                 "the client call is urgent, so we start at nine sharp. I will", "share the agenda tonight. Thanks for all the hard work this", "week, it really shows. See you all tomorrow morning."]
        para = VGroup(*[T(l, 26, INK2) for l in lines]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        box = card(para.width + 0.7, para.height + 0.6, INK2)
        para.move_to(box)
        long_ = VGroup(box, para).move_to(UP * 0.4)
        self.word("s077", "fifty,")
        self.play(FadeIn(long_, shift=UP * 0.2), run_time=0.7)
        wc = pill("50 to 200 words", WARN, 28).next_to(long_, DOWN, buff=0.3)
        self.word("s077", "hundred.")
        self.play(FadeIn(wc), run_time=0.4)
        # ── s078 zero matches: the wall ──
        self.at("s078", 0.0)
        ax = tally_axes(2, 1, x_len=3.4, y_len=2.2, title="matching emails").move_to(RIGHT * 5.0 + DOWN * 0.3)
        self.play(long_.animate.scale(0.5).move_to(LEFT * 4.2 + UP * 0.9), FadeOut(wc), FadeIn(ax), run_time=0.8)
        z1 = TB("0", 40, SPAM).move_to(ax.ax.c2p(1, 0.5)); z2 = TB("0", 40, REAL).move_to(ax.ax.c2p(2, 0.5))
        self.word("s078", "zero,")
        self.play(FadeIn(z1), FadeIn(z2), run_time=0.5)
        wall = VGroup(*[Rectangle(width=0.9, height=0.42, stroke_color=RED_, stroke_width=2, fill_color="#3a2220", fill_opacity=1)
                        .move_to(RIGHT * (c * 0.92 + (0.46 if r % 2 else 0)) + UP * r * 0.44) for r in range(5) for c in range(3)])
        for b in wall: b.qa_container = True
        wall.move_to(RIGHT * 1.0 + DOWN * 0.95)
        wl = T("no data", 30, RED_, weight=BOLD).next_to(wall, UP, buff=0.2)
        self.word("s078", "nearly")
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in wall], lag_ratio=0.05), FadeIn(wl), run_time=1.0)
        # ── s079 a shortcut ──
        self.at("s079", 0.0)
        arc = CurvedArrow(wall.get_corner(UL) + LEFT * 0.2, wall.get_corner(UR) + RIGHT * 0.1, angle=-PI / 1.6,
                          color=WARN, stroke_width=5)
        arc.qa_ignore = True
        sc = T("shortcut?", 28, WARN, weight=BOLD).next_to(arc, UP, buff=0.12)
        self.word("s079", "shortcut.")
        self.play(FadeOut(wl), Create(arc), FadeIn(sc), run_time=0.8)
        self.finish()

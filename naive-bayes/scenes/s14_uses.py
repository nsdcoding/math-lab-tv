import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *


class S14Uses(Base):
    CHAPTER = "Where You'll Use It"

    def construct(self):
        # ── s174 four domains ──
        self.at("s174", 0.0)
        tiles = VGroup(*[domain_tile(t, c, w=2.6, h=1.1, size=34) for t, c in
                         (("ML", VIOLET), ("DS", AQUA), ("Finance", WARN), ("CS", BLUE_))]).arrange(RIGHT, buff=0.35).move_to(UP * 2.2)
        self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in tiles], lag_ratio=0.15), run_time=0.9)
        def focus(k):
            return AnimationGroup(*[t.animate.set_opacity(1 if i == k else 0.3) for i, t in enumerate(tiles)])
        # ── s175–s176 ML: the first model to beat ──
        self.at("s175", 0.0)
        self.play(focus(0), run_time=0.4)
        ax = xy_axes([0, 2, 1], [0, 100, 20], 3.6, 2.6, None, "accuracy on test emails (%)", x_labels={}, font_size=20, y_vertical=True)
        ax.move_to(LEFT * 3.4 + DOWN * 0.55)
        b1 = bar(ax.ax, 0.6, 94, VIOLET, width=0.6)
        l1 = T("naive\nBayes", 22, VIOLET, weight=BOLD).next_to(ax.ax.c2p(0.6, 0), DOWN, buff=0.12)
        sw = T("trains in seconds", 28, INK, weight=BOLD).move_to(RIGHT * 2.8 + UP * 0.4)
        base = pill("the first model to beat", VIOLET, 28).next_to(sw, DOWN, buff=0.35)
        self.word("s175", "first")
        self.play(FadeIn(ax), GrowFromEdge(b1, DOWN), FadeIn(l1), run_time=0.8)
        self.word("s175", "seconds,")
        self.play(FadeIn(sw), run_time=0.4)
        self.play(FadeIn(base), run_time=0.4)
        self.at("s176", 0.0)
        b2 = bar(ax.ax, 1.4, 95, INK2, width=0.6)
        l2 = T("big\nmodel", 22, INK2, weight=BOLD).next_to(ax.ax.c2p(1.4, 0), DOWN, buff=0.12)
        self.word("s176", "big,")
        self.play(GrowFromEdge(b2, DOWN), FadeIn(l2), run_time=0.7)
        il = T("illustration", 20, MUTED).next_to(ax, RIGHT, buff=0.2).align_to(ax, DOWN)
        wc = pill("worth checking", WARN, 26).next_to(base, DOWN, buff=0.35)
        self.word("s176", "important.")
        self.play(FadeIn(il), FadeIn(wc), run_time=0.4)
        # ── s177 DS: reviews and tickets ──
        self.at("s177", 0.0)
        self.play(FadeOut(VGroup(ax, b1, b2, l1, l2, sw, base, wc, il)), focus(1), run_time=0.5)
        bins = VGroup(*[card(2.6, 0.9, c) for c in (AQUA, RED_)]).arrange(RIGHT, buff=0.4)
        bl = VGroup(T("happy", 26, AQUA, weight=BOLD).move_to(bins[0]), T("unhappy", 26, RED_, weight=BOLD).move_to(bins[1]))
        rev = VGroup(bins, bl).move_to(LEFT * 3.4 + DOWN * 1.2)
        revs = VGroup(*[pill(t, INK2, 22) for t in ("“love it, fast delivery”", "“broken on arrival”", "“great value”")]).arrange(DOWN, buff=0.18).move_to(LEFT * 3.4 + UP * 0.55)
        self.word("s177", "reviews")
        self.play(FadeIn(rev), FadeIn(revs), run_time=0.6)
        for r, k in zip(revs, (0, 1, 0)):
            self.qa_mute(r)
            self.play(r.animate.scale(0.5).move_to(bins[k]).set_opacity(0), run_time=0.45)
            self.remove(r)
        tb = VGroup(*[card(2.0, 0.85, c) for c in (WARN, BLUE_, VIOLET)]).arrange(RIGHT, buff=0.25)
        tl = VGroup(*[T(t, 24, c, weight=BOLD).move_to(b) for t, c, b in zip(("billing", "delivery", "bugs"), (WARN, BLUE_, VIOLET), tb)])
        tix = VGroup(tb, tl).move_to(RIGHT * 3.4 + DOWN * 1.2)
        tt = T("support tickets", 26, INK2, weight=BOLD).move_to(RIGHT * 3.4 + UP * 0.55)
        self.word("s177", "tickets")
        self.play(FadeIn(tix), FadeIn(tt), run_time=0.6)
        # ── s178 finance: headlines and transactions ──
        self.at("s178", 0.0)
        self.play(FadeOut(VGroup(rev, tix, tt)), focus(2), run_time=0.5)
        hl = VGroup(pill("“profits beat forecasts”", AQUA, 24), pill("“shares fall after recall”", RED_, 24)).arrange(DOWN, buff=0.3).move_to(LEFT * 3.3 + UP * 0.2)
        self.word("s178", "headlines")
        self.play(FadeIn(hl, lag_ratio=0.3), run_time=0.7)
        na, v = needle_axis(4.5)
        na.move_to(LEFT * 3.3 + DOWN * 1.5)
        na[1].become(T("bad", 24, RED_, weight=BOLD).move_to(na[1])); na[2].become(T("good", 24, AQUA, weight=BOLD).move_to(na[2]))
        self.play(FadeIn(na), run_time=0.4)
        self.play(v.animate.set_value(0.6), run_time=0.6)
        self.play(v.animate.set_value(-0.5), run_time=0.6)
        tx = VGroup(*[T(t, 24, INK2) for t in ("COFFEE BAR 4.50  → food", "CITY METRO 2.80  → transport", "STREAMING 9.99  → subscriptions")]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        tx.move_to(RIGHT * 3.4 + DOWN * 0.3)
        self.word("s178", "transactions")
        self.play(FadeIn(tx, lag_ratio=0.3), run_time=0.8)
        # ── s179 CS: language detection, routing ──
        self.at("s179", 0.0)
        self.play(FadeOut(VGroup(hl, na, tx)), focus(3), run_time=0.5)
        self.remove(na.ptr)
        langs = VGroup(*[VGroup(pill(s_, INK2, 24), T("→ " + l, 26, BLUE_, weight=BOLD)).arrange(RIGHT, buff=0.3)
                         for s_, l in (("“where is the station?”", "English"), ("“¿dónde está la estación?”", "Spanish"), ("“où est la gare ?”", "French"))])
        langs.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(DOWN * 0.3)
        self.word("s179", "language")
        self.play(LaggedStart(*[FadeIn(l, shift=LEFT * 0.2) for l in langs], lag_ratio=0.3), run_time=1.2)
        # ── s180 same recipe ──
        self.at("s180", 0.0)
        self.play(FadeOut(langs), *[t.animate.set_opacity(1) for t in tiles], run_time=0.5)
        rc = pill("count words in labelled examples → each word pushes the needle", WARN, 28).move_to(DOWN * 0.2)
        self.play(FadeIn(rc, shift=UP * 0.15), run_time=0.6)
        self.finish()

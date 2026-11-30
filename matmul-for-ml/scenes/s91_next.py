import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *

NEXT_TOPIC = "Linear Regression"   # FILL from `channel.py refs <slug>` -> tease_next (confirmed at checkpoint 1)


def teaser_visual(k):
    """One visual per teaser segment, tied to the running example."""
    if k == 0:
        return TB("?", 120, WARN)
    if k == 1:
        p = Mat(B_VALS, ORANGE_, cell=0.6, fs=28, gap=0.12)
        t = Mat(R_VALS, VIOLET, cell=0.6, fs=28, gap=0.12)
        a = Arrow(LEFT * 0.6, RIGHT * 0.6, color=MUTED, stroke_width=5)
        g = VGroup(VGroup(p, T("prices", 24, ORANGE_)).arrange(DOWN, buff=0.25), a,
                   VGroup(t, T("totals", 24, VIOLET)).arrange(DOWN, buff=0.25)).arrange(RIGHT, buff=0.6)
        return g
    if k == 2:
        p = Mat([["?", "?"], ["?", "?"], ["?", "?"]], ORANGE_, cell=0.6, fs=28, gap=0.12)
        recs = VGroup()
        for n, v in enumerate([11, 12, 13, 11]):
            r = RoundedRectangle(corner_radius=0.06, width=1.5, height=0.62).set_stroke(INK2, 2).set_fill(CELL_FILL, 1)
            r.qa_container = True
            recs.add(VGroup(r, T(f"total ${v}", 20, INK).move_to(r)))
        recs.arrange_in_grid(2, 2, buff=0.2)
        return VGroup(VGroup(p, T("weights?", 24, ORANGE_)).arrange(DOWN, buff=0.25),
                      VGroup(recs, T("receipts", 24, INK2)).arrange(DOWN, buff=0.25)).arrange(RIGHT, buff=1.2)
    axg = xy_axes([0, 10, 2], [0, 10, 2], 4.4, 2.6, "x", "y", font_size=18, y_vertical=True)
    ax = axg.ax
    pts = [(1, 2.0), (2, 2.6), (3, 3.9), (4, 4.2), (5, 5.5), (6, 5.7), (7, 7.2), (8, 7.4), (9, 8.6)]
    ds = VGroup(*[dot(BLUE_, 0.09).move_to(ax.c2p(x, y)) for x, y in pts])
    ln = Line(ax.c2p(0.5, 1.4), ax.c2p(9.5, 9.0)).set_stroke(VIOLET, 4)
    back = VGroup(T("totals", 24, VIOLET), Arrow(LEFT * 0.5, RIGHT * 0.5, color=MUTED, stroke_width=4), T("weights", 24, ORANGE_)).arrange(RIGHT, buff=0.2)
    il = T("illustration", 18, MUTED)
    side = VGroup(back, il).arrange(DOWN, buff=0.3)
    return VGroup(VGroup(axg, ds, ln), side).arrange(RIGHT, buff=0.8)


class S91Next(Base):
    CHAPTER = "Next Time"

    def construct(self):
        lg = logo(1.1).move_to(UP * 1.1).scale(0.42).to_edge(UP, buff=0.32)   # carried over from Subscribe
        self.add(lg)
        segs = self.ch["segs"]
        prev = None
        for k, sid in enumerate(segs[:-1]):
            self.at(sid, 0.0)
            v = teaser_visual(k).move_to(UP * 0.3)
            if prev:
                self.play(FadeOut(prev), run_time=0.35)   # clear first: no cross-fade overlap
            self.play(FadeIn(v, shift=UP * 0.2), run_time=0.5)
            prev = v
            if k == len(segs) - 2:
                nx = chip(f"next:  {NEXT_TOPIC}", AQUA, 30).next_to(lg, DOWN, buff=0.3)
                self.play(FadeIn(nx, shift=DOWN * 0.2), run_time=0.6)
        # ── "I will see you in the next video." (word for word) ──
        self.at(segs[-1], 0.0)
        self.play(Indicate(nx, color=AQUA, scale_factor=1.08), run_time=1.0)
        self.finish()

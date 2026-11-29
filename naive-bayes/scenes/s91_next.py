import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *

NEXT_TOPIC = "Logistic Regression"


def teaser_visual(k):
    if k == 0:   # "here's a puzzle for next time"
        return VGroup(RoundedRectangle(corner_radius=0.2, width=1.4, height=1.4).set_stroke(VIOLET, 4), TB("?", 80, VIOLET)).arrange(ORIGIN)
    if k == 1:   # free and winner counted separately; learned together instead
        a = VGroup(word_tile("free", SPAM, 30), T("+10", 30, SPAM, weight=BOLD)).arrange(DOWN, buff=0.2)
        b = VGroup(word_tile("winner", SPAM, 30), T("+13", 30, SPAM, weight=BOLD)).arrange(DOWN, buff=0.2)
        row = VGroup(a, b).arrange(RIGHT, buff=1.2)
        t = T("what if the points were learned together?", 30, INK2).next_to(row, DOWN, buff=0.5)
        return VGroup(row, t)
    ax = xy_axes([-6, 6, 2], [0, 1, 0.5], 7.0, 2.6, "points", "probability", x_labels={v: f"{v:g}" for v in (-4, -2, 0, 2, 4, 6)}, font_size=20, y_vertical=True)
    curve = ax.ax.plot(lambda x: 1 / (1 + np.exp(-x)), x_range=[-6, 6], color=VIOLET, stroke_width=5)
    return VGroup(ax, curve)


class S91Next(Base):
    CHAPTER = "Next Time"

    def construct(self):
        lg = logo(1.1).move_to(UP * 1.1).scale(0.42).to_edge(UP, buff=0.32)   # carried over from Subscribe
        self.add(lg)
        segs = self.ch["segs"]
        prev = None
        for k, sid in enumerate(segs[:-1]):
            self.at(sid, 0.0)
            v = teaser_visual(k).move_to(DOWN * 0.3)
            self.play(*([FadeOut(prev)] if prev else []), FadeIn(v, shift=UP * 0.2), run_time=0.6)
            prev = v
            if k == len(segs) - 2:
                nx = chip(f"next:  {NEXT_TOPIC}", AQUA, 30).next_to(lg, DOWN, buff=0.3)
                self.play(FadeIn(nx, shift=DOWN * 0.2), run_time=0.6)
        # ── "I will see you in the next video." (word for word) ──
        self.at(segs[-1], 0.0)
        self.finish()

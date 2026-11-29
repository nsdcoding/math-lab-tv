import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *

STEPS = [("COUNT THE PILES", "prior = 300 : 700", WARN, "s192"),
         ("COUNT EACH WORD", "in each pile, +1 so nothing is zero", AQUA, "s193"),
         ("CLUE STRENGTH", "free ×10 · meeting ×1/10", SPAM, "s194"),
         ("ADD UP POINTS", "−4 + 5 + 10 − 10 = +1", VIOLET, "s195"),
         ("DRAW THE LINE", "90% bar ≈ +10 · the costlier mistake decides", BLUE_, "s196")]


class S16Recipe(Base):
    CHAPTER = "The Recipe"

    def construct(self):
        self.at("s191", 0.0)
        hd = TB("NAIVE BAYES: THE RECIPE", 44, INK).move_to(UP * 2.55)
        self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.6)
        rows = VGroup()
        for k, (h, e, col, _) in enumerate(STEPS):
            left = step_chip(k + 1, h, col, 30)
            right = T(e, 24, INK2)
            rows.add(VGroup(left, right))
        for r in rows:
            r[1].next_to(r[0], RIGHT, buff=0.5)
        rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        for r in rows:
            r[1].move_to([rows.get_left()[0] + 5.3 + r[1].width / 2, r[0].get_y(), 0])
        rows.move_to(DOWN * 0.45)
        box = card(rows.width + 0.8, rows.height + 0.6, INK2).move_to(rows)
        self.play(FadeIn(box), run_time=0.4)
        for r, (_, _, _, sid) in zip(rows, STEPS):
            self.at(sid, 0.0)
            self.play(FadeIn(r[0], shift=RIGHT * 0.2), run_time=0.45)
            self.play(FadeIn(r[1], shift=LEFT * 0.15), run_time=0.45)
        self.at("s197", 0.0)
        self.play(FadeOut(VGroup(box, rows)), run_time=0.5)
        l1 = T("Every word is a small piece of evidence.", 40, INK, weight=BOLD)
        l2 = T("On its own, it proves nothing.", 36, INK2)
        l3 = T("Added up, it tells you almost everything.", 40, VIOLET, weight=BOLD)
        VGroup(l1, l2, l3).arrange(DOWN, buff=0.4).move_to(DOWN * 0.1)
        self.play(FadeIn(l1, shift=UP * 0.15), run_time=0.6)
        self.word("s197", "own,")
        self.play(FadeIn(l2, shift=UP * 0.15), run_time=0.5)
        self.word("s197", "Added")
        self.play(FadeIn(l3, shift=UP * 0.15), run_time=0.6)
        self.finish()

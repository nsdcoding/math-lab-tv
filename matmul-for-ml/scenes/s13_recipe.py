import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *

STEPS = [("Check the shapes", "inside numbers must match", WARN),
         ("Read the answer's shape", "outside numbers = rows × columns", VIOLET),
         ("Row meets column", "row i of first, column j of second", BLUE_),
         ("Multiply pairs, add up", "one dot product per answer cell", VIOLET),
         ("Keep the order", "stuck? try a transpose", AQUA)]


class S13Recipe(Base):
    CHAPTER = "Recipe"

    def construct(self):
        segs = self.ch["segs"]   # s167 intro, s168–s172 steps, s173 closing line
        self.at(segs[0], 0.0)
        box = card(12.8, 5.3, INK2).move_to(UP * 0.15)
        ttl = TB("THE RECIPE", 34, INK).next_to(box.get_top(), DOWN, buff=0.35)
        self.play(FadeIn(box), FadeIn(ttl), run_time=0.6)
        rows = VGroup()
        for n, (head, line, col) in enumerate(STEPS):
            num = step_chip(n + 1, head, col, 28)
            expl = T(line, 24, INK2)
            rows.add(VGroup(num, expl))
        # two-column layout: heading column | explanation column
        for r in rows:
            r[1].move_to(r[0].get_right() + RIGHT * 0.5, aligned_edge=LEFT)
        rows.arrange(DOWN, buff=0.33, aligned_edge=LEFT)
        xcol = max(r[0].get_right()[0] for r in rows) + 0.5
        for r in rows:
            r[1].move_to([xcol, r[0].get_y(), 0], aligned_edge=LEFT)
        rows.move_to(box.get_center() + DOWN * 0.3)
        for k, sid in enumerate(segs[1:6]):
            self.at(sid, 0.0)
            self.play(FadeIn(rows[k][0], shift=RIGHT * 0.2), run_time=0.5)
            self.play(FadeIn(rows[k][1]), run_time=0.4)
        # ── closing line ──
        self.at(segs[6], 0.0)
        self.play(FadeOut(VGroup(box, ttl, rows)), run_time=0.6)
        row = Mat([A_VALS[0]], BLUE_, cell=0.9, fs=44, gap=0.12).move_to(LEFT * 4.0 + UP * 0.4)
        col = Mat([[r[0]] for r in B_VALS], ORANGE_, cell=0.9, fs=44, gap=0.12).move_to(UP * 0.4)
        res = Mat([[11]], VIOLET, cell=1.1, fs=52).move_to(RIGHT * 4.0 + UP * 0.4)
        self.play(FadeIn(row), FadeIn(col), run_time=0.6)
        key = Mat([[v] for v in A_VALS[0]], BLUE_, cell=0.9, fs=44, gap=0.12).next_to(col, LEFT, buff=0.35)
        self.qa_mute(row); self.qa_mute(key)   # in flight
        self.play(ReplacementTransform(row, key), run_time=1.0)
        self.qa_mute(key, False)
        row = key
        self.play(*tint([c[0] for c in row.cell], WARN), *tint([c[0] for c in col.cell], WARN), run_time=0.4)
        self.play(FadeIn(res, scale=0.6), Flash(res, color=VIOLET, flash_radius=0.9), run_time=0.8)
        line = T("one row meets one column", 34, VIOLET, weight=BOLD).move_to(DOWN * 1.9)
        self.play(FadeIn(line, shift=UP * 0.2), run_time=0.6)
        self.until(self.ch["t1"] - 0.6)
        self.play(FadeOut(VGroup(row, col, res, line)), run_time=0.5)
        self.finish()

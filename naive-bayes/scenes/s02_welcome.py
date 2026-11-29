import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *

TITLE = ("NAIVE BAYES", "how spam filters decide")
PREVIEWS = [  # (number colour, caption)  -- one per "Today you will learn" sentence
    (AQUA, "words as evidence"),
    (VIOLET, "the naive assumption"),
    (ORANGE_, "one email, start to finish"),
]


def preview_visual(k):
    if k == 0:
        em = email_card(["free", "winner", "meeting"], sender="someone", size=30)
        st = strength_line(5.0)
        st.next_to(em, RIGHT, buff=0.6)
        tri = Triangle(fill_opacity=1, stroke_width=0, color=VIOLET).scale(0.15).rotate(PI).move_to(st.p(3) + UP * 0.35)
        return VGroup(em, st, tri)
    if k == 1:
        a = word_tile("free", SPAM); b = word_tile("winner", SPAM)
        VGroup(a, b).arrange(RIGHT, buff=2.2)
        l1 = Line(a.get_right(), a.get_right() + RIGHT * 0.85).set_stroke(INK2, 4)
        l2 = Line(b.get_left() + LEFT * 0.85, b.get_left()).set_stroke(INK2, 4)
        lab = T("treated as unrelated", 26, INK2).next_to(VGroup(a, b), DOWN, buff=0.45)
        return VGroup(a, b, l1, l2, lab)
    m, v = spam_meter(7.0, value=56, step=20)
    return VGroup(m.m, m.ptr.copy().clear_updaters())


class S02Welcome(Base):
    CHAPTER = "Welcome"

    def construct(self):
        self.idle(auto_idle(self))
        seg_welcome, *seg_items = self.ch["segs"]          # welcome line, then the three "you will learn" lines
        title = the_title()
        self.add(title)
        # ── "Welcome to Math Lab TV. Where math is something you can see." (word for word) ──
        self.at(seg_welcome, 0.0)
        lg = logo(1.15, tagline=True).move_to(UP * 0.4)
        mark, name, tag = lg[0][0], lg[0][1], lg[1]
        self.play(FadeOut(title, scale=0.85), run_time=0.5)
        self.play(DrawBorderThenFill(mark[0]), run_time=0.6)
        self.play(Create(mark[1]), FadeIn(name, shift=LEFT * 0.3), run_time=0.8)
        self.until(word_time(seg_welcome, word_index(seg_welcome, "where")) - 0.1)
        self.play(AddTextLetterByLetter(tag), run_time=1.2)
        # ── numbered preview 1, 2, 3; small logo stays top-right ──
        small = logo(0.42).to_edge(UP, buff=0.32).to_edge(RIGHT, buff=0.45)
        learn = T("TODAY YOU WILL LEARN", 24, MUTED, weight=BOLD).next_to(small, LEFT, buff=0.5)
        prev = None
        for k, sid in enumerate(seg_items[:3]):
            self.at(sid, 0.0)
            col, cap = PREVIEWS[k]
            num = TB(str(k + 1), 72, col).move_to(UP * 2.45)
            vis = preview_visual(k).move_to(UP * 0.2)
            c_ = T(cap, 34, INK).move_to(DOWN * 2.0)
            if k == 0:
                self.play(ReplacementTransform(lg[0], small), FadeOut(tag), FadeIn(learn), run_time=0.8)
            else:
                self.play(FadeOut(prev, shift=LEFT * 1.0), run_time=0.5)
            self.play(FadeIn(num, scale=0.5), FadeIn(vis), FadeIn(c_), run_time=0.9)
            prev = VGroup(num, vis, c_)
        self.until(SEGS[seg_items[-1]]["end"] + 0.1)
        self.play(FadeOut(VGroup(small, learn, prev)), run_time=0.4)
        self.finish()

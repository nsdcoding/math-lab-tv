import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *


def boss_email(size=34):
    return email_card([["URGENT:", "free", "lunch"], ["at", "the", "team", "meeting,", "12:00"]], sender="Boss", size=size)


def folder(name, color, n=None, w=2.6):
    box = card(w, 1.05, color)
    tab = RoundedRectangle(corner_radius=0.08, width=0.9, height=0.28, stroke_color=color, stroke_width=2.5,
                           fill_color=CARD_FILL, fill_opacity=1).next_to(box, UP, buff=-0.06).align_to(box, LEFT).shift(RIGHT * 0.2)
    tab.qa_ignore = True
    t = T(name, 30, color, weight=BOLD).move_to(box).shift(LEFT * 0.35 if n is not None else 0)
    g = VGroup(tab, box, t)
    g.box, g.t = box, t
    if n is not None:
        c = T(str(n), 28, INK2).move_to(box).align_to(box, RIGHT).shift(LEFT * 0.3)
        g.add(c); g.n = c
    return g


class S01Hook(Base):
    CHAPTER = "The Email That Vanished"

    def construct(self):
        self.idle(auto_idle(self))
        # ── s001 Monday morning, boss emails the team ──
        self.at("s001", 0.0)
        img = sticker("assets/worker.png", 3.9).move_to(LEFT * 4.0 + DOWN * 0.15)
        il = T("illustration", 20, MUTED).next_to(img, DOWN, buff=0.15)
        day = pill("Monday, 9:02", INK2, 26).move_to(RIGHT * 3.4 + UP * 2.4)
        self.play(FadeIn(img, shift=UP * 0.2), FadeIn(il), run_time=0.9, rate_func=rate_functions.ease_out_cubic)
        self.play(FadeIn(day, shift=DOWN * 0.15), run_time=0.5)
        em = boss_email(32).move_to(RIGHT * 3.4 + UP * 0.9)
        self.word("s001", "email")
        self.play(FadeIn(em, shift=LEFT * 0.6), run_time=0.8, rate_func=rate_functions.ease_out_cubic)

        # ── s002 the subject line, key words underlined ──
        self.at("s002", 0.0)
        uls = {}
        for k, (w, wd) in enumerate([("urgent", "Urgent."), ("free", "Free"), ("meeting", "meeting.")]):
            self.word("s002", wd)
            uls[w] = underline(em.find(w), WARN)
            self.play(Create(uls[w]), run_time=0.4)

        # ── s003 everyone shows up, except you ──
        self.at("s003", 0.0)
        table = RoundedRectangle(corner_radius=0.3, width=5.6, height=0.9, stroke_color=INK2, stroke_width=3,
                                 fill_color=CARD_FILL, fill_opacity=1).move_to(RIGHT * 3.4 + DOWN * 1.35)
        table.qa_container = True
        seats = VGroup(*[person(INK2, 0.75) for _ in range(8)]).arrange(RIGHT, buff=0.12).next_to(table, UP, buff=0.08)
        self.play(FadeIn(table), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.2) for p in seats[:7]], lag_ratio=0.12), run_time=1.0)
        self.word("s003", "Except")
        empty = person(RED_, 0.75).move_to(seats[7])
        empty.set_stroke(opacity=0.9)
        self.play(Create(empty), run_time=0.5)
        self.play(highlight(empty, color=RED_), run_time=0.7)

        # ── s004 it went to the spam folder ──
        self.at("s004", 0.0)
        self.play(FadeOut(VGroup(table, seats, empty)), FadeOut(day), run_time=0.5)
        inbox = folder("Inbox", BLUE_, 12).move_to(RIGHT * 1.6 + DOWN * 1.45)
        spamf = folder("Spam", ORANGE_, 41).move_to(RIGHT * 4.4 + DOWN * 1.45)
        self.play(FadeIn(inbox, shift=UP * 0.2), FadeIn(spamf, shift=UP * 0.2), run_time=0.6)
        self.word("s004", "spam")
        grp = VGroup(em, *uls.values())
        self.qa_mute(grp)
        self.play(grp.animate.scale(0.45).move_to(spamf.box.get_center() + UP * 1.05), run_time=0.9,
                  rate_func=rate_functions.ease_in_out_cubic)
        n42 = T("42", 28, INK2).move_to(spamf.n)
        self.play(FadeOut(grp, shift=DOWN * 0.6), Transform(spamf.n, n42), run_time=0.6)
        self.qa_mute(grp, False)

        # ── s005 nobody wrote a rule ──
        self.at("s005", 0.0)
        rule = pill("rule: block emails from Boss", INK2, 28).move_to(RIGHT * 3.2 + UP * 1.6)
        self.play(FadeIn(rule, shift=DOWN * 0.2), run_time=0.5)
        self.word("s005", "boss")
        no = pill("no such rule", RED_, 26).next_to(rule, DOWN, buff=0.25)
        self.play(FadeIn(no, shift=LEFT * 0.2), run_time=0.5)

        # ── s006 the filter decided on its own: 56 % ──
        self.at("s006", 0.0)
        self.play(FadeOut(VGroup(rule, no, inbox, spamf)), img.animate.set_opacity(0.0), FadeOut(il), run_time=0.6)
        self.remove(img)
        em2 = boss_email(30).move_to(UP * 2.1)
        self.play(FadeIn(em2, shift=DOWN * 0.2), run_time=0.6)
        self.word("s006", "words")
        tiles = VGroup(*[word_tile(w, WCOL[w], 28) for w in ("urgent", "free", "meeting")]).arrange(RIGHT, buff=0.5).move_to(UP * 0.7)
        self.play(*[TransformFromCopy(em2.find(w), t) for w, t in zip(("urgent", "free", "meeting"), tiles)], run_time=0.8)
        m, v = spam_meter(9.0, value=30)
        m.move_to(DOWN * 1.2)
        zb = zone_bar(m).move_to(m.nl.get_center() + DOWN * 0.0)
        self.word("s006", "arithmetic")
        self.play(FadeIn(m.m), FadeIn(zb), run_time=0.6)
        self.add(m.ptr)
        self.play(v.animate.set_value(56), run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        self.word("s006", "fifty-six")
        self.play(v.animate.set_value(56.25), run_time=0.4)

        # ── s007 barely over half ──
        self.at("s007", 0.0)
        half = cutoff(m.m, 50, WARN, "50%")
        self.word("s007", "half.")
        self.play(Create(half), run_time=0.6)
        self.word("s007", "spam")
        sp = folder("Spam", ORANGE_, w=2.2).scale(0.8).move_to(RIGHT * 5.6 + UP * 0.6)
        arr = Arrow(m.nl.n2p(60) + UP * 1.0, sp.get_left() + LEFT * 0.1, buff=0.1, color=ORANGE_, stroke_width=4)
        self.play(FadeIn(sp), GrowArrow(arr), run_time=0.7)

        # ── s008 we'll do the arithmetic ourselves ──
        self.at("s008", 0.0)
        self.play(FadeOut(VGroup(arr, sp, em2, half, zb, m)), run_time=0.5)
        self.remove(m.ptr)
        ax = tally_axes(700, 100, x_len=4.0, y_len=2.8, title="emails").move_to(RIGHT * 3.0 + DOWN * 0.35)
        self.play(tiles.animate.arrange(DOWN, buff=0.3).move_to(LEFT * 3.0 + DOWN * 0.6), FadeIn(ax), run_time=0.8)
        b1 = tally_bar(ax.ax, 1, 300, SPAM); b2 = tally_bar(ax.ax, 2, 700, REAL)
        self.word("s008", "step")
        self.play(GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), run_time=0.9)
        self.word("s008", "counts.")
        self.play(highlight(*tiles), run_time=0.9)

        # ── s009 why it got it wrong, and how to fix it ──
        self.at("s009", 0.0)
        self.play(FadeOut(VGroup(ax, b1, b2)), tiles.animate.arrange(RIGHT, buff=0.5).move_to(UP * 1.4), run_time=0.6)
        m2, v2 = spam_meter(9.0, value=56)
        m2.move_to(DOWN * 0.9)
        h2 = cutoff(m2.m, 90, WARN, "90%")
        self.play(FadeIn(m2.m), Create(h2), run_time=0.5)
        self.add(m2.ptr)
        self.word("s009", "fix")
        fx = pill("inbox ✓", AQUA, 28).move_to(LEFT * 3.4 + UP * 0.35)
        self.play(FadeIn(fx, shift=UP * 0.15), run_time=0.5)

        # ── s010 early spam filters, still fast today ──
        self.at("s010", 0.0)
        self.play(FadeOut(VGroup(m2, h2, fx, tiles)), run_time=0.5)
        self.remove(m2.ptr)
        tl = NumberLine(x_range=[1995, 2030, 5], length=10, include_tip=False, color=INK2, stroke_width=3,
                        include_numbers=False).move_to(DOWN * 0.3)
        yl = VGroup(*[T(str(y), 22, INK2).next_to(tl.n2p(y), DOWN, buff=0.15) for y in range(1995, 2031, 5)])
        self.play(Create(tl), FadeIn(yl), run_time=0.8)
        mk1 = marker(tl, 2000, ORANGE_, "early spam filters", height=0.9, fs=26)
        self.word("s010", "early")
        self.play(FadeIn(mk1, shift=DOWN * 0.2), run_time=0.6)
        mk2 = marker(tl, 2026, AQUA, "today", height=0.9, fs=26)
        self.word("s010", "still")
        self.play(FadeIn(mk2, shift=DOWN * 0.2), run_time=0.6)
        ml = pill("one of the fastest tools in machine learning", VIOLET, 26).move_to(UP * 1.9)
        self.word("s010", "fastest")
        self.play(FadeIn(ml, shift=DOWN * 0.15), run_time=0.6)

        # ── s011 title card ──
        self.at("s011", 0.0)
        title = the_title()
        self.play(FadeOut(VGroup(tl, yl, mk1, mk2, ml)), run_time=0.4)
        self.play(FadeIn(title, shift=UP * 0.2), run_time=0.7, rate_func=rate_functions.ease_out_cubic)
        self.finish()

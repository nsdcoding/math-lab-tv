import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nb import *


class S04Inbox(Base):
    CHAPTER = "The Training Inbox"

    def construct(self):
        self.idle(auto_idle(self))
        # ── s029 a filter needs examples ──
        self.at("s029", 0.0)
        hd = T("learning from examples", 34, INK2, weight=BOLD).move_to(UP * 2.45)
        self.play(FadeIn(hd, shift=DOWN * 0.15), run_time=0.5)
        # ── s030 one thousand labelled emails ──
        self.at("s030", 0.0)
        cell = 0.15
        field = VGroup(*[Square(cell * 0.8, stroke_width=0, fill_color=INK2, fill_opacity=0.7)
                         .move_to(RIGHT * (k % 40) * cell + DOWN * (k // 40) * cell) for k in range(1000)])
        field.move_to(UP * 0.1)
        self.word("s030", "thousand")
        self.play(LaggedStart(*[FadeIn(r) for r in [field[i:i + 40] for i in range(0, 1000, 40)]], lag_ratio=0.08), run_time=1.4)
        cnt = T("1,000 old emails", 30, INK, weight=BOLD).next_to(field, DOWN, buff=0.3)
        self.play(FadeIn(cnt), run_time=0.4)
        self.word("s030", "labels")
        st1 = pill("spam", SPAM, 26).next_to(field, RIGHT, buff=0.4).shift(UP * 0.5)
        st2 = pill("real", REAL, 26).next_to(field, RIGHT, buff=0.4).shift(DOWN * 0.5)
        self.play(FadeIn(st1, shift=LEFT * 0.2), FadeIn(st2, shift=LEFT * 0.2), run_time=0.5)
        # ── s031 300 spam, 700 real ──
        self.at("s031", 0.0)
        self.play(field[:300].animate.set_fill(SPAM, 0.95), run_time=0.7)
        self.word("s031", "Seven")
        self.play(field[300:].animate.set_fill(REAL, 0.85), run_time=0.7)
        ax = tally_axes(800, 100, x_len=4.0, y_len=3.8, title="emails").move_to(RIGHT * 3.0 + UP * 0.15)
        b1 = tally_bar(ax.ax, 1, 300, SPAM); b2 = tally_bar(ax.ax, 2, 700, REAL)
        l1 = bar_label(b1, 300, SPAM); l2 = bar_label(b2, 700, REAL)
        self.play(FadeOut(VGroup(st1, st2, cnt, hd)), field.animate.scale(0.75).move_to(LEFT * 3.4 + UP * 0.2), FadeIn(ax), run_time=0.7)
        self.play(TransformFromCopy(field[:300], b1), TransformFromCopy(field[300:], b2), run_time=0.9)
        self.play(FadeIn(l1), FadeIn(l2), run_time=0.4)
        # ── s032 same mix as the confusion matrix spam filter ──
        self.at("s032", 0.0)
        cue = card_cue("The Confusion Matrix Explained", mini_cm())
        self.play(FadeIn(cue, shift=LEFT * 0.3), run_time=0.5)
        mix = pill("3 in 10 are spam", WARN, 30).next_to(field, DOWN, buff=0.35)
        self.word("s032", "Three")
        self.play(FadeIn(mix, shift=UP * 0.15), run_time=0.5)
        # ── s033 the prior: 30 % ──
        self.at("s033", 0.0)
        self.play(FadeOut(VGroup(cue, field, mix)), VGroup(ax, b1, b2, l1, l2).animate.scale(0.8).move_to(RIGHT * 4.3 + UP * 0.6), run_time=0.6)
        eq = T("300 / 1,000 = 30%", 40, WARN, weight=BOLD).move_to(LEFT * 2.6 + UP * 1.6)
        self.word("s033", "prior.")
        self.play(FadeIn(eq, shift=RIGHT * 0.2), run_time=0.5)
        m, v = spam_meter(8.0, value=0)
        m.move_to(LEFT * 1.6 + DOWN * 1.0)
        self.play(FadeIn(m.m), run_time=0.4)
        self.add(m.ptr)
        self.word("s033", "three")
        self.play(v.animate.set_value(30), run_time=1.0, rate_func=rate_functions.ease_out_cubic)
        pl = pill("the prior", WARN, 26).next_to(eq, DOWN, buff=0.3)
        self.play(FadeIn(pl), run_time=0.4)
        # ── s034 four words ──
        self.at("s034", 0.0)
        self.play(FadeOut(VGroup(ax, b1, b2, l1, l2, eq, pl, m)), run_time=0.5)
        self.remove(m.ptr)
        tiles = VGroup(*[word_tile(w, WCOL[w], 34) for w in WORDS]).arrange(RIGHT, buff=0.5).move_to(UP * 0.8)
        self.word("s034", "four")
        self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in tiles], lag_ratio=0.2), run_time=1.0)
        note = T("real filters watch thousands of words: the arithmetic is the same", 26, MUTED).next_to(tiles, DOWN, buff=0.6)
        self.word("s034", "thousands,")
        self.play(FadeIn(note), run_time=0.5)
        # ── s035 the table ──
        self.at("s035", 0.0)
        tb = word_table().move_to(DOWN * 0.15)
        tb.shift(UP * (2.15 - tb[0].get_y()))
        self.play(FadeOut(note), FadeOut(tiles), FadeIn(tb[0], shift=DOWN * 0.15), run_time=0.6)
        for w in WORDS:
            r = tb.rows[w]
            self.add(r[0])
            r[0].set_opacity(0)
        # row reveals: s036 free spam, s037 free real, s038 winner, s039 urgent, s040 meeting
        def show(w, part):
            r = tb.rows[w]
            if part == "tile":
                return r[0].animate.set_opacity(1)
            if part == "spam":
                return AnimationGroup(FadeIn(r[1]), Create(r[2]), FadeIn(r[3], shift=LEFT * 0.15))
            return AnimationGroup(FadeIn(r[4]), Create(r[5]), FadeIn(r[6], shift=LEFT * 0.15))
        self.at("s036", 0.0)
        self.play(show("free", "tile"), run_time=0.4)
        self.word("s036", "hundred")
        self.play(show("free", "spam"), run_time=0.8)
        self.word("s036", "half")
        self.play(highlight(tb.rows["free"][3], color=SPAM), run_time=0.8)
        self.at("s037", 0.0)
        self.word("s037", "thirty-five")
        self.play(show("free", "real"), run_time=0.8)
        self.word("s037", "twenty.")
        self.play(highlight(tb.rows["free"][6], color=REAL), run_time=0.8)
        for sid, w, wsp, wre in [("s038", "winner", "Sixty", "seven"), ("s039", "urgent", "Ninety", "seventy"),
                                 ("s040", "meeting", "six", "hundred")]:
            self.at(sid, 0.0)
            self.play(show(w, "tile"), run_time=0.4)
            self.word(sid, wsp)
            self.play(show(w, "spam"), run_time=0.7)
            self.word(sid, wre)
            self.play(show(w, "real"), run_time=0.7)
        self.play(highlight(tb.rows["meeting"][5], color=REAL), run_time=0.8)
        # ── s041 likelihoods ──
        self.at("s041", 0.0)
        keep = tb.rows["free"]
        self.play(FadeOut(VGroup(*[tb.rows[w] for w in WORDS if w != "free"])), run_time=0.5)
        self.play(VGroup(tb[0], keep).animate.scale(0.8).move_to(UP * 2.3 + RIGHT * 0.6), run_time=0.6)
        d = def_card("LIKELIHOOD", "how often the word shows up in that pile", AQUA, size=28).move_to(UP * 0.75)
        self.word("s041", "likelihoods.")
        self.play(FadeIn(d, shift=LEFT * 0.2), run_time=0.5)
        f = MathTex(r"P(\text{free}\mid\text{spam})", r"=", r"{1 \over 2}", font_size=72)
        f[0].set_color(INK); f[2].set_color(SPAM)
        f.move_to(DOWN * 1.05)
        self.word("s041", "spam?")
        self.play(Write(f), run_time=1.0)
        lab = T("the chance of seeing free, given spam", 26, INK2).next_to(f, DOWN, buff=0.3)
        self.play(FadeIn(lab), run_time=0.4)
        # ── s042 the bar reads 'given' ──
        self.at("s042", 0.0)
        bar_ = f[0][6]
        self.word("s042", "bar")
        u = underline(bar_, WARN, 5)
        gv = pill("| = given", WARN, 26).next_to(f, LEFT, buff=0.5)
        self.play(Create(u), FadeIn(gv, shift=UP * 0.1), run_time=0.6)
        self.word("s042", "chance")
        self.play(highlight(lab), run_time=0.9)
        # ── s043 two directions ──
        self.at("s043", 0.0)
        self.play(FadeOut(VGroup(tb, d, f, lab, u, gv)), run_time=0.5)
        c1 = pill("free, given spam = 1/2", SPAM, 30)
        c2 = pill("spam, given free = ?", VIOLET, 30)
        ne = pill("≠", RED_, 40)
        VGroup(c1, ne, c2).arrange(RIGHT, buff=0.5).move_to(UP * 0.5)
        self.word("s043", "half")
        self.play(FadeIn(c1, shift=RIGHT * 0.2), run_time=0.5)
        self.word("s043", "mean")
        self.play(FadeIn(c2, shift=LEFT * 0.2), run_time=0.5)
        self.word("s043", "different")
        self.play(FadeIn(ne), run_time=0.4)
        s1 = T("of 300 spam emails,\nhow many say free?", 24, INK2).next_to(c1, DOWN, buff=0.35)
        s2 = T("of emails that say free,\nhow many are spam?", 24, INK2).next_to(c2, DOWN, buff=0.35)
        self.play(FadeIn(s1), FadeIn(s2), run_time=0.5)
        # ── s044 the question we care about ──
        self.at("s044", 0.0)
        self.word("s044", "second")
        self.play(highlight(c2, color=VIOLET), run_time=0.9)
        by = pill("→ Bayes", VIOLET, 30).next_to(s2, DOWN, buff=0.4)
        self.word("s044", "Bayes.")
        self.play(FadeIn(by, shift=UP * 0.15), run_time=0.5)
        self.finish()

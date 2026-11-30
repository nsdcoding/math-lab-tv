import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *

BOARD = [[1, 3, 2], [2, 2, 1]]


def quiz(s1, s2, fs=60):
    g = shape_eq(s1, s2, fs=fs)
    box = card(g.width + 1.0, g.height + 0.8, MUTED)
    g.move_to(box)
    return VGroup(box, g)


class S08Transpose(Base):
    CHAPTER = "The Transpose"

    def construct(self):
        # ── s096 the stuck shapes return ──
        self.at("s096", 0.0)
        q2 = quiz((2, 3), (2, 3)).scale(0.5).move_to(RIGHT * 5.0 + UP * 2.4)
        g2 = q2[1]
        g2.k1.set_color(RED_); g2.k2.set_color(RED_); q2[0].set_stroke(RED_)
        self.play(FadeIn(q2), run_time=0.4)
        self.play(q2.animate.scale(2.0).move_to(UP * 0.4), run_time=0.8)

        # ── s097 price board: one row per shop ──
        self.at("s097", 0.0)
        self.play(q2.animate.scale(0.5).move_to(UP * 2.55 + RIGHT * 4.6), run_time=0.6)
        bd = Mat(BOARD, ORANGE_, cell=0.9, fs=44, gap=0.12).move_to(RIGHT * 0.6 + DOWN * 0.2)
        bdr = row_labels(bd, ["Corner Shop", "Big Market"], ORANGE_, 26)
        bdh = VGroup(*[T(s, 22, INK2).next_to(bd.cell[0][j], UP, buff=0.2) for j, s in enumerate(ITEMS)])
        frame_ = card(bd.width + bdr.width + 1.4, bd.height + bdh.height + 1.3, ORANGE_)
        frame_.move_to(VGroup(bd, bdr, bdh)).set_fill(opacity=0)
        frame_.qa_ignore = True   # outline of the price board; labels sit well inside it
        btl = TB("PRICE BOARD", 26, ORANGE_).next_to(frame_, UP, buff=0.15)
        self.play(Create(frame_), FadeIn(btl), run_time=0.6)
        self.play(FadeIn(bd), FadeIn(bdr), FadeIn(bdh), run_time=0.8)
        sh = shape_tag(2, 3, ORANGE_, 34).next_to(frame_, DOWN, buff=0.25)
        self.play(FadeIn(sh), run_time=0.4)

        # ── s098 baskets 2×3 · board 2×3: stuck ──
        self.at("s098", 0.0)
        self.play(FadeOut(VGroup(frame_, btl)), VGroup(bd, bdr, bdh, sh).animate.shift(RIGHT * 1.8), run_time=0.6)
        A = Mat(A_VALS, BLUE_, cell=0.9, fs=44, gap=0.12).move_to(LEFT * 3.9 + DOWN * 0.2)
        arl = row_labels(A, SHOPPERS, BLUE_, 26)
        ahd = VGroup(*[T(s, 22, INK2).next_to(A.cell[0][j], UP, buff=0.2) for j, s in enumerate(ITEMS)])
        sa = shape_tag(2, 3, BLUE_, 34).next_to(A, DOWN, buff=0.25).align_to(sh, DOWN)
        dt = TB("·", 64, INK).move_to([(A.get_right()[0] + bdr.get_left()[0]) / 2, A.get_y(), 0])
        self.play(FadeIn(A), FadeIn(arl), FadeIn(ahd), FadeIn(sa), FadeIn(dt), run_time=0.7)
        self.until(word_time("s098", word_index("s098", "inside")) - 0.1)
        self.play(sa[2].animate.set_color(RED_), sh[0].animate.set_color(RED_), run_time=0.4)
        self.play(Indicate(sa[2], color=RED_), Indicate(sh[0], color=RED_), run_time=0.7)

        # ── s099 the transpose: flip rows into columns ──
        self.at("s099", 0.0)
        dfn = defbox("transpose", "flip rows into columns", WARN, 30).move_to(UP * 2.5 + LEFT * 1.0)
        self.play(FadeIn(dfn, shift=UP * 0.2), run_time=0.6)
        BT = Mat(B_VALS, ORANGE_, cell=0.9, fs=44, gap=0.12)
        BT.move_to(bd.get_center() + UP * 0.25)
        bti = VGroup(*[T(s, 22, INK2).next_to(BT.cell[i][0], LEFT, buff=0.3) for i, s in enumerate(ITEMS)])
        bts = VGroup(*[T(s, 22, ORANGE_).next_to(BT.cell[0][j], UP, buff=0.2) for j, s in enumerate(["Corner", "Market"])])
        bts[0].shift(LEFT * 0.05); bts[1].shift(RIGHT * 0.05)
        self.play(FadeOut(bdr), FadeOut(bdh), FadeOut(sh), run_time=0.4)

        # ── s100 each row swings down into a column ──
        self.at("s100", 0.0)
        for r in range(2):
            self.qa_mute(bd.row(r))
            self.play(*[ReplacementTransform(bd.row(r)[j], VGroup(BT.cell[j][r], BT.num[j][r])) for j in range(3)],
                      FadeIn(bts[r]), run_time=1.0)
            self.wait(0.4)
        self.play(ReplacementTransform(bd.br, BT.br), FadeIn(bti), run_time=0.5)
        self.add(BT.grid)

        # ── s101 B transpose ──
        self.at("s101", 0.0)
        bt_sym = MathTex(r"B^{T}", font_size=80, color=ORANGE_).next_to(BT, RIGHT, buff=0.6)
        tl = T("T = transpose", 24, WARN).next_to(bt_sym, DOWN, buff=0.25).align_to(bt_sym, LEFT)
        self.play(FadeOut(dfn), Write(bt_sym), run_time=0.7)
        self.play(FadeIn(tl), run_time=0.4)
        shT = VGroup(shape_tag(2, 3, MUTED, 30), T("→", 30, MUTED), shape_tag(3, 2, ORANGE_, 34)).arrange(RIGHT, buff=0.25)
        shT.next_to(BT, DOWN, buff=0.35)
        self.play(FadeIn(shT, shift=UP * 0.2), run_time=0.5)

        # ── s102 now it fits: same answer ──
        self.at("s102", 0.0)
        se = shape_eq((2, 3), (3, 2), fs=40).move_to(UP * 2.5 + LEFT * 1.2)
        se.k1.set_color(AQUA); se.k2.set_color(AQUA)
        ck = check(AQUA, 0.3).next_to(se, RIGHT, buff=0.3)
        self.play(FadeOut(sa), FadeOut(q2), FadeIn(se), Create(ck), run_time=0.6)
        Rm = Mat(R_VALS, VIOLET, cell=0.7, fs=36, gap=0.1).move_to(DOWN * 1.9 + LEFT * 0.6)
        req = T("=", 44, MUTED).next_to(Rm, LEFT, buff=0.35)
        self.play(FadeOut(shT), run_time=0.3)
        self.until(word_time("s102", word_index("s102", "same")) - 0.3)
        self.play(FadeIn(req), FadeIn(Rm, shift=UP * 0.2), run_time=0.6)

        # ── s103 flip twice ──
        self.at("s103", 0.0)
        bd2 = Mat(BOARD, ORANGE_, cell=0.9, fs=44, gap=0.12).move_to(BT)
        BT2 = BT.copy()
        self.qa_mute(BT); self.qa_mute(bd2); self.qa_mute(VGroup(bti, bts))
        self.play(FadeOut(bti), FadeOut(bts), ReplacementTransform(BT, bd2), run_time=0.7)
        self.play(ReplacementTransform(bd2, BT2), run_time=0.7)
        self.qa_mute(BT2, False)
        tw = T("flip twice = back to the start", 26, WARN).move_to(RIGHT * 4.3 + UP * 2.55)
        self.play(FadeIn(tw), FadeIn(bti), FadeIn(bts), run_time=0.5)
        self.qa_mute(VGroup(bti, bts), False)

        # ── s104 libraries store weights one row per output ──
        self.at("s104", 0.0)
        self.play(FadeOut(VGroup(A, arl, ahd, dt, BT2, bti, bts, bt_sym, tl, tw, se, ck, Rm, req)), run_time=0.5)
        line = VGroup(Text("outputs = inputs @ W", font="DejaVu Sans Mono", font_size=44, color=INK),
                      Text(".T", font="DejaVu Sans Mono", font_size=44, color=INK)).arrange(RIGHT, buff=0.1)
        box = card(line.width + 1.2, line.height + 0.9, MUTED)
        line.move_to(box)
        cc = VGroup(box, line).move_to(UP * 0.4)
        cap = T("in code (generic): W stores one row per output", 26, INK2).next_to(cc, DOWN, buff=0.4)
        self.play(FadeIn(cc, shift=UP * 0.2), run_time=0.6)
        self.play(FadeIn(cap), run_time=0.4)

        # ── s105 highlight .T ──
        self.at("s105", 0.0)
        self.play(line[1].animate.set_color(WARN), run_time=0.4)
        uT = Underline(line[1], color=WARN, buff=0.12, stroke_width=4)
        self.play(Create(uT), Indicate(line[1], color=WARN, scale_factor=1.3), run_time=0.8)

        # ── s106 shapes stuck? try a transpose ──
        self.at("s106", 0.0)
        tip = pill("shapes stuck?  try a transpose", WARN, 34).move_to(DOWN * 1.9)
        self.play(FadeIn(tip, scale=0.9), run_time=0.6)
        self.until(self.ch["t1"] - 0.6)
        self.play(FadeOut(VGroup(cc, cap, uT, tip)), run_time=0.4)
        self.finish()

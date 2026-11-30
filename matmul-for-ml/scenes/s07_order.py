import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *


def sock(color=INK2, s=0.7):
    return VMobject().set_points_as_corners([[0, s, 0], [0, 0, 0], [s * 0.7, 0, 0], [s * 0.7, s * 0.3, 0], [s * 0.3, s * 0.3, 0],
                                              [s * 0.3, s, 0], [0, s, 0]]).set_stroke(color, 4)


def shoe(color=INK2, s=0.7):
    return VMobject().set_points_as_corners([[0, s * 0.6, 0], [0, 0, 0], [s * 1.2, 0, 0], [s * 1.2, s * 0.25, 0],
                                              [s * 0.55, s * 0.4, 0], [s * 0.35, s * 0.6, 0], [0, s * 0.6, 0]]).set_stroke(color, 4)


class S07Order(Base):
    CHAPTER = "Order Matters"

    def construct(self):
        # ── s087 3 × 5 = 5 × 3: a level beam ──
        self.at("s087", 0.0)
        beam, th, L, R = beam_scale(6.0)
        beam.move_to(DOWN * 0.6)
        ll = TB("3 × 5", 44, INK).add_updater(lambda m: m.next_to(L, UP, buff=0.15))
        rl = TB("5 × 3", 44, INK).add_updater(lambda m: m.next_to(R, UP, buff=0.15))
        eq15 = TB("= 15", 40, AQUA).move_to(UP * 2.3)
        self.play(FadeIn(beam), run_time=0.6)
        self.add(ll, rl)
        self.play(FadeIn(ll), FadeIn(rl), run_time=0.5)
        self.play(FadeIn(eq15), run_time=0.5)
        self.play(Wiggle(beam[1]), run_time=0.8)

        # ── s088 with matrices it usually does ──
        self.at("s088", 0.0)
        lA = TB("A B", 44, INK); rA = TB("B A", 44, INK)
        lA.add_updater(lambda m: m.next_to(L, UP, buff=0.15)); rA.add_updater(lambda m: m.next_to(R, UP, buff=0.15))
        self.play(FadeOut(eq15), FadeOut(ll), FadeOut(rl), run_time=0.3)
        ll.clear_updaters(); rl.clear_updaters(); self.remove(ll, rl)
        self.add(lA, rA)
        self.play(FadeIn(lA), FadeIn(rA), run_time=0.3)
        self.play(th.animate.set_value(0.22), run_time=0.8, rate_func=rate_functions.ease_out_back)
        neq = TB("A B ≠ B A", 56, RED_).move_to(UP * 2.4)
        self.play(FadeIn(neq, scale=1.2), run_time=0.5)

        # ── s089 try B A ──
        self.at("s089", 0.0)
        lA.clear_updaters(); rA.clear_updaters()
        self.play(FadeOut(VGroup(beam, lA, rA)), neq.animate.scale(0.6).move_to(UP * 2.6 + RIGHT * 4.6), run_time=0.6)
        Bm = Mat(B_VALS, ORANGE_, cell=0.75, fs=36).move_to(LEFT * 5.0 + UP * 0.25)
        Am = Mat(A_VALS, BLUE_, cell=0.75, fs=36).move_to(LEFT * 2.0 + UP * 0.25)
        lb = TB("B", 36, ORANGE_).next_to(Bm, UP, buff=0.25); la = TB("A", 36, BLUE_).next_to(Am, UP, buff=0.25)
        dt = TB("·", 64, INK).move_to((Bm.get_right() + Am.get_left()) / 2)
        self.play(FadeIn(Bm, shift=RIGHT * 0.3), FadeIn(lb), run_time=0.5)
        self.play(FadeIn(dt), FadeIn(Am, shift=LEFT * 0.3), FadeIn(la), run_time=0.5)

        # ── s090 shapes fit ──
        self.at("s090", 0.0)
        se = shape_eq((3, 2), (2, 3), fs=40, c1=ORANGE_, c2=BLUE_).move_to(LEFT * 1.0 + UP * 2.65)
        self.play(FadeIn(se), run_time=0.5)
        self.until(word_time("s090", word_index("s090", "inside")) - 0.1)
        self.play(se.k1.animate.set_color(WARN), se.k2.animate.set_color(WARN), run_time=0.4)
        ck = check(AQUA, 0.3).next_to(se, RIGHT, buff=0.35)
        self.play(Create(ck), run_time=0.4)

        # ── s091 a 3 × 3 answer ──
        self.at("s091", 0.0)
        eqs = T("=", 52, MUTED).next_to(Am, RIGHT, buff=0.4)
        BA = Mat(BA_VALS, MUTED, cell=0.75, fs=36).next_to(eqs, RIGHT, buff=0.4)
        for i in range(3):
            for j in range(3):
                BA.num[i][j].set_color(INK)
        bat = shape_tag(3, 3, INK, 32).next_to(BA, UP, buff=0.25)
        AB = Mat(R_VALS, VIOLET, cell=0.75, fs=36).move_to(RIGHT * 5.6 + UP * 0.25)
        abl = VGroup(TB("A B", 30, VIOLET), shape_tag(2, 2, VIOLET, 28)).arrange(RIGHT, buff=0.3).next_to(AB, UP, buff=0.25)
        self.play(FadeIn(eqs), FadeIn(BA, lag_ratio=0.05), run_time=0.9)
        self.play(FadeIn(bat), run_time=0.4)
        self.play(FadeIn(AB), FadeIn(abl), run_time=0.6)

        # ── s092 what does the top-left cell mean? ──
        self.at("s092", 0.0)
        self.play(*tint([BA.cell[0][0]], WARN, 5), run_time=0.4)
        self.until(word_time("s092", word_index("s092", "Corner")) - 0.2)
        self.play(*tint(Bm.boxes_row(0), ORANGE_), *tint(Am.boxes_col(0), BLUE_), run_time=0.6)
        why = VGroup(T("1 × 4  +  2 × 2  =  8", 34, INK),
                     T("Corner apple price × Maya's apples", 24, INK2),
                     T("+ Market apple price × Leo's apples", 24, INK2)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        why.move_to(LEFT * 3.4 + DOWN * 1.95)
        self.play(FadeIn(why[0]), run_time=0.5)
        self.play(FadeIn(why[1:]), run_time=0.6)
        nm = pill("? a bill nobody pays", RED_, 26).move_to(RIGHT * 2.6 + DOWN * 1.95)
        self.until(word_time("s092", word_index("s092", "bill")) - 0.3)
        self.play(FadeIn(nm, scale=1.2), run_time=0.5)

        # ── s093 grey it out ──
        self.at("s093", 0.0)
        self.play(BA.nums().animate.set_opacity(0.35), *untint([BA.cell[0][0]]), *untint(Bm.boxes_row(0)), *untint(Am.boxes_col(0)),
                  run_time=0.6)
        self.play(Indicate(AB.grid, color=VIOLET, scale_factor=1.06), run_time=0.8)

        # ── s094 socks and shoes ──
        self.at("s094", 0.0)
        self.play(FadeOut(VGroup(Bm, Am, lb, la, dt, se, ck, eqs, BA, bat, AB, abl, why, nm)), run_time=0.5)
        def strip(first, second, good):
            a, b = first(), second()
            arr = Arrow(LEFT * 0.5, RIGHT * 0.5, color=MUTED, stroke_width=4, buff=0)
            mark = check(AQUA, 0.35) if good else cross(RED_, 0.25)
            g = VGroup(a, arr, b, mark).arrange(RIGHT, buff=0.5)
            return g
        s1 = strip(sock, shoe, True); s2 = strip(shoe, sock, False)
        l1 = T("socks, then shoes", 30, INK); l2 = T("shoes, then socks", 30, INK)
        r1 = VGroup(l1, s1).arrange(RIGHT, buff=0.7); r2 = VGroup(l2, s2).arrange(RIGHT, buff=0.7)
        rows = VGroup(r1, r2).arrange(DOWN, buff=0.9, aligned_edge=LEFT).move_to(DOWN * 0.1)
        self.play(FadeIn(r1, shift=UP * 0.2), run_time=0.6)
        self.until(word_time("s094", word_index("s094", "shoes,")) + 0.3)
        self.play(FadeIn(r2, shift=UP * 0.2), run_time=0.6)

        # ── s095 order carries meaning ──
        self.at("s095", 0.0)
        self.play(FadeOut(rows), run_time=0.4)
        a = TB("A", 120, BLUE_); b = TB("B", 120, ORANGE_)
        ab = VGroup(a, b).arrange(RIGHT, buff=0.6).move_to(UP * 0.6)
        ta = T("rows: shoppers", 30, BLUE_).next_to(a, DOWN, buff=0.4).shift(LEFT * 1.3)
        tb = T("columns: shops", 30, ORANGE_).next_to(b, DOWN, buff=0.4).shift(RIGHT * 1.3)
        self.play(FadeIn(ab, scale=0.8), run_time=0.6)
        self.play(FadeIn(ta, shift=UP * 0.2), run_time=0.4)
        self.play(FadeIn(tb, shift=UP * 0.2), run_time=0.4)
        self.until(self.ch["t1"] - 0.6)
        self.play(FadeOut(VGroup(ab, ta, tb, neq)), run_time=0.4)
        self.finish()

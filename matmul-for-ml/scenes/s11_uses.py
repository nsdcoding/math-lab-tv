import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from mx import *

# illustration numbers (verified in verify_numbers.py)
USERS = [[5, 1, 3], [1, 4, 2]]            # action, comedy, drama
FILMS = [[4, 0], [0, 5], [1, 1]]          # columns: Film A (action), Film B (comedy)
SCORES = [[23, 8], [6, 22]]
HOLD = [[10, 0, 5], [2, 8, 4]]            # shares of stock 1, 2, 3
PRICES = [[3, 4], [5, 5], [2, 1]]         # columns: Monday, Tuesday
VALUES = [[40, 45], [54, 52]]


def tiles():
    names = [("Machine Learning", BLUE_), ("Data Science", AQUA), ("Finance", WARN), ("Computer Science", VIOLET)]
    return VGroup(*[domain_tile(n, c, w=3.2, h=1.2, size=22) for n, c in names]).arrange(RIGHT, buff=0.25)


class S11Uses(Base):
    CHAPTER = "Where You'll Use It"

    def header(self, k, ts):
        """Shrink the tile row to the top and highlight tile k."""
        anims = []
        for n, t in enumerate(ts):
            anims.append(t.animate.set_opacity(1.0 if n == k else 0.3))
        return anims

    def construct(self):
        # ── s143 four domains ──
        self.at("s143", 0.0)
        ts = tiles().move_to(UP * 0.3)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.3) for t in ts], lag_ratio=0.2), run_time=1.2)
        self.play(ts.animate.scale(0.85).move_to(UP * 2.4), run_time=0.7)

        # ── s144 ML ──
        self.at("s144", 0.0)
        self.play(*self.header(0, ts), run_time=0.4)
        def blk(w, h, c, s):
            r = RoundedRectangle(corner_radius=0.1, width=w, height=h).set_stroke(c, 3).set_fill(c, 0.18); r.qa_container = True
            return VGroup(r, TB(s, 26, c).move_to(r))
        ml = VGroup(blk(2.4, 1.6, BLUE_, "data rows"), TB("·", 56, INK), blk(1.8, 2.2, ORANGE_, "weights"),
                    T("=", 44, MUTED), blk(1.8, 1.6, VIOLET, "outputs")).arrange(RIGHT, buff=0.35).move_to(DOWN * 0.2)
        self.play(LaggedStart(*[FadeIn(m) for m in ml], lag_ratio=0.25), run_time=1.4)

        # ── s145 DS: users as rows of tastes ──
        self.at("s145", 0.0)
        self.play(FadeOut(ml), *self.header(1, ts), run_time=0.5)
        U = Mat(USERS, BLUE_, cell=0.7, fs=32, gap=0.32).move_to(LEFT * 3.5 + DOWN * 0.35)
        ul = row_labels(U, ["user 1", "user 2"], BLUE_, 22)
        uh = VGroup(*[T(s, 18, INK2).next_to(U.cell[0][j], UP, buff=0.18) for j, s in enumerate(["action", "comedy", "drama"])])
        il = T("illustration", 18, MUTED).next_to(ts, DOWN, buff=0.25).align_to(ts, RIGHT)
        self.play(FadeIn(U), FadeIn(ul), FadeIn(uh), FadeIn(il), run_time=0.7)
        # ── s146 films as columns ──
        self.at("s146", 0.0)
        F = Mat(FILMS, ORANGE_, cell=0.7, fs=32, gap=0.3).move_to(RIGHT * 0.1 + DOWN * 0.35)
        fh = col_labels(F, ["film A", "film B"], ORANGE_, 18)
        d1 = TB("·", 52, INK).move_to([(U.get_right()[0] + F.get_left()[0]) / 2, U.get_y(), 0])
        self.play(FadeIn(d1), FadeIn(F), FadeIn(fh), run_time=0.7)
        # ── s147 one multiplication scores everyone ──
        self.at("s147", 0.0)
        S = Mat(SCORES, VIOLET, cell=0.7, fs=32, gap=0.3).move_to(RIGHT * 3.2 + DOWN * 0.35)
        sh = col_labels(S, ["film A", "film B"], ORANGE_, 18)
        e1 = T("=", 44, MUTED).move_to([(F.get_right()[0] + S.get_left()[0]) / 2, U.get_y(), 0])
        self.play(FadeIn(e1), FadeIn(S, lag_ratio=0.1), FadeIn(sh), run_time=0.8)
        self.until(word_time("s147", word_index("s147", "highest")) - 0.2)
        self.play(*tint([S.cell[0][0]], WARN, 5), run_time=0.4)
        rec = pill("recommended for user 1", WARN, 22).next_to(S, DOWN, buff=0.25)
        self.play(FadeIn(rec, shift=LEFT * 0.2), run_time=0.5)
        # ── s148 it's Maya and the shops again ──
        self.at("s148", 0.0)
        mp = VGroup(T("user ↔ basket", 26, BLUE_), T("film ↔ shop", 26, ORANGE_), T("score ↔ total", 26, VIOLET)).arrange(RIGHT, buff=0.8)
        mp.move_to(DOWN * 2.15)
        self.play(FadeOut(rec), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in mp], lag_ratio=0.4), run_time=1.4)

        # ── s149 finance: shares owned ──
        self.at("s149", 0.0)
        self.play(FadeOut(VGroup(U, ul, uh, F, fh, d1, S, sh, e1, mp)), *self.header(2, ts), run_time=0.5)
        H = Mat(HOLD, BLUE_, cell=0.7, fs=30, gap=0.32).move_to(LEFT * 3.5 + DOWN * 0.35)
        hl = row_labels(H, ["person 1", "person 2"], BLUE_, 22)
        hh = VGroup(*[T(f"stock {j + 1}", 18, INK2).next_to(H.cell[0][j], UP, buff=0.18) for j in range(3)])
        self.play(FadeIn(H), FadeIn(hl), FadeIn(hh), run_time=0.7)
        sl = T("shares owned", 22, BLUE_).next_to(H, DOWN, buff=0.3)
        self.play(FadeIn(sl), run_time=0.4)
        # ── s150 prices per day -> values per day ──
        self.at("s150", 0.0)
        Pm = Mat(PRICES, ORANGE_, cell=0.7, fs=30, gap=0.3).move_to(RIGHT * 0.1 + DOWN * 0.35)
        ph = col_labels(Pm, ["Mon", "Tue"], ORANGE_, 20)
        pl = T("price ($)", 22, ORANGE_).next_to(Pm, DOWN, buff=0.3)
        d2 = TB("·", 52, INK).move_to([(H.get_right()[0] + Pm.get_left()[0]) / 2, H.get_y(), 0])
        self.play(FadeIn(d2), FadeIn(Pm), FadeIn(ph), FadeIn(pl), run_time=0.7)
        V = Mat(VALUES, VIOLET, cell=0.7, fs=30, gap=0.3).move_to(RIGHT * 3.2 + DOWN * 0.35)
        vh = col_labels(V, ["Mon", "Tue"], ORANGE_, 20)
        vl = T("portfolio value ($)", 22, VIOLET).next_to(V, DOWN, buff=0.3)
        e2 = T("=", 44, MUTED).move_to([(Pm.get_right()[0] + V.get_left()[0]) / 2, H.get_y(), 0])
        self.until(word_time("s150", word_index("s150", "Multiply,")) - 0.2)
        self.play(FadeIn(e2), FadeIn(V, lag_ratio=0.1), FadeIn(vh), FadeIn(vl), run_time=0.8)

        # ── s151 CS: a 3D model's corners as rows ──
        self.at("s151", 0.0)
        self.play(FadeOut(VGroup(H, hl, hh, sl, Pm, ph, pl, d2, V, vh, vl, e2, il)), *self.header(3, ts), run_time=0.5)
        ang = ValueTracker(0.35)
        C0 = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], dtype=float)
        EDGES = [(a, b) for a in range(8) for b in range(a + 1, 8) if np.sum(np.abs(C0[a] - C0[b])) == 2]
        centre = LEFT * 3.0 + DOWN * 0.3
        def proj(p, a):
            ca, sa = np.cos(a), np.sin(a)
            x, y, z = p
            x2, z2 = ca * x + sa * z, -sa * x + ca * z
            tilt = 0.45
            y2, z3 = np.cos(tilt) * y - np.sin(tilt) * z2, np.sin(tilt) * y + np.cos(tilt) * z2
            return centre + np.array([x2, y2, 0]) * 1.05
        cube = always_redraw(lambda: VGroup(*[Line(proj(C0[a], ang.get_value()), proj(C0[b], ang.get_value())).set_stroke(VIOLET, 4)
                                              for a, b in EDGES]))
        corners = always_redraw(lambda: VGroup(*[Dot(proj(p, ang.get_value()), radius=0.08, color=WARN) for p in C0]))
        self.play(FadeIn(cube), FadeIn(corners), run_time=0.7)
        rowc = VGroup(T("one corner =", 26, INK2), Mat([[1, 1, 1]], WARN, cell=0.6, fs=28, gap=0.1)).arrange(RIGHT, buff=0.3)
        xyz = VGroup(*[T(s, 18, INK2).next_to(rowc[1].cell[0][j], UP, buff=0.15) for j, s in enumerate(["x", "y", "z"])])
        rowg = VGroup(rowc, xyz).move_to(RIGHT * 3.4 + UP * 0.6)
        self.play(FadeIn(rowg), run_time=0.6)

        # ── s152 one 3 × 3 matrix turns the whole model ──
        self.at("s152", 0.0)
        rot = VGroup(T("all corners", 24, WARN), TB("·", 44, INK), Mat([["c", 0, "s"], [0, 1, 0], ["-s", 0, "c"]], ORANGE_, cell=0.55, fs=22, gap=0.08)
                     ).arrange(RIGHT, buff=0.25).move_to(RIGHT * 3.4 + DOWN * 1.05)
        rl = T("a turning matrix (3 × 3)", 20, ORANGE_).next_to(rot[2], DOWN, buff=0.2)
        self.play(FadeIn(rot), FadeIn(rl), run_time=0.6)
        self.play(ang.animate.set_value(0.35 + 2 * PI / 3), run_time=4.0, rate_func=linear)

        # ── s153 games, same chips, same operation ──
        self.at("s153", 0.0)
        grid = VGroup(*[Dot(radius=0.03, color=AQUA) for _ in range(20 * 14)]).arrange_in_grid(14, 20, buff=0.06)
        self.play(FadeOut(VGroup(rowg, rot, rl)), run_time=0.4)
        grid.move_to(RIGHT * 3.4 + DOWN * 0.3)
        gl = T("graphics chip (shape only)", 22, AQUA).next_to(grid, DOWN, buff=0.3)
        self.play(FadeIn(grid, lag_ratio=0.002), FadeIn(gl), ang.animate.set_value(0.35 + PI), run_time=2.0)
        self.play(ang.animate.set_value(0.35 + 4 * PI / 3), run_time=2.5, rate_func=linear)

        # ── s154 different worlds, same move ──
        self.at("s154", 0.0)
        cube.clear_updaters(); corners.clear_updaters()
        self.play(FadeOut(VGroup(cube, corners, grid, gl)), run_time=0.4)
        self.play(ts.animate.set_opacity(1).scale(1 / 0.85).move_to(UP * 0.8), run_time=0.7)
        icons = VGroup()
        for t in ts:
            ic = VGroup(Mat([[None, None, None]], BLUE_, cell=0.3, fs=12, gap=0.04), TB("·", 30, INK),
                        Mat([[None], [None], [None]], ORANGE_, cell=0.3, fs=12, gap=0.04)).arrange(RIGHT, buff=0.12)
            ic.next_to(t, DOWN, buff=0.35)
            icons.add(ic)
        self.play(LaggedStart(*[FadeIn(i, shift=UP * 0.2) for i in icons], lag_ratio=0.2), run_time=1.0)
        same = T("rows of things  ·  columns of weights", 32, INK, weight=BOLD).move_to(DOWN * 1.9)
        self.play(FadeIn(same), run_time=0.6)
        self.until(self.ch["t1"] - 0.6)
        self.play(FadeOut(VGroup(ts, icons, same)), run_time=0.4)
        self.finish()

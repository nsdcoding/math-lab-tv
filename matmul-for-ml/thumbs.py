#!/usr/bin/env python3
"""Two 1280x720 thumbnails (A/B) for YouTube Test & compare, rendered from HTML with Playwright.
Generated stickers (scripts/sticker.py) may be placed with <img src="file://..."> when they add a human element.

Both lead with the keyword headline "BAYES' THEOREM / EXPLAINED VISUALLY" and the colour-coded formula
(typeset with LaTeX -> SVG), plus a relatable picture from the running example:
  A: where you'll use it: Machine Learning, Data Science, Finance and CS tiles with hand-drawn SVG icons,
     plus the hook "a positive test: 90% → 8%".
  B: the 1,000-person grid from the video (9 real positives, 99 false alarms lit up) -> 9 vs 99 -> 8%.
"""
import json, pathlib, re, subprocess
import numpy as np

HERE = pathlib.Path(__file__).parent
OUT = HERE / "out" / "youtube"; OUT.mkdir(parents=True, exist_ok=True)
MINS = round(json.loads((HERE / "timings.json").read_text())["total"] / 60)
C = dict(bg="#1a1a19", blue="#3987e5", orange="#d95926", aqua="#199e70", violet="#9085e9", warn="#fab219",
         ink="#f0efec", ink2="#c3c2b7", muted="#898781", red="#d03b3b", card="#22221f")

# ── per video ────────────────────────────────────────────────────
HEADLINE = ("MATRIX<br>MULTIPLICATION", "EXPLAINED VISUALLY")
HEADLINE_ONE_LINE = "MATRIX MULTIPLICATION"
FORMULA_TEX = r"{\color{vio}(AB)_{ij}} = {\color{wa}\sum_{k}}\, {\color{bl}A_{ik}}\, {\color{or}B_{kj}}"
FORMULA_LABELS = [("answer cell", "violet", 22), ("add up", "warn", 196), ("row of A", "blue", 300), ("col of B", "orange", 420)]
TILES = [("MACHINE LEARNING", "1 layer = 1 multiply", "violet", "ICON_ML"),
         ("DATA SCIENCE", "score users × films", "aqua", "ICON_DS"),
         ("FINANCE", "every portfolio, every day", "warn", "ICON_FIN"),
         ("COMPUTER SCIENCE", "3D graphics &amp; GPUs", "blue", "ICON_CS")]
HOOK_HTML = ("<span style='color:#3987e5'>row</span> meets <span style='color:#d95926'>column</span> → "
             "<span style='color:#9085e9'>one answer cell</span>")
A_VALS = [[4, 1, 2], [2, 3, 1]]
B_VALS = [[1, 2], [3, 2], [2, 1]]
R_VALS = [[11, 12], [13, 11]]


def formula_svg(width):
    """Typeset the formula with LaTeX (colours: posterior violet, likelihood aqua, prior yellow)."""
    d = HERE / "build" / "tex"; d.mkdir(parents=True, exist_ok=True)
    (d / "f.tex").write_text(r"""\documentclass[preview,border=2pt]{standalone}
\usepackage{xcolor,amsmath}
\definecolor{vio}{HTML}{9085E9}\definecolor{aq}{HTML}{199E70}\definecolor{wa}{HTML}{FAB219}\definecolor{ink}{HTML}{F0EFEC}\definecolor{bl}{HTML}{3987E5}\definecolor{or}{HTML}{D95926}
\begin{document}
\color{ink}$\displaystyle """ + FORMULA_TEX + r"""$
\end{document}
""")
    subprocess.run(["latex", "-interaction=nonstopmode", "f.tex"], cwd=d, check=True, capture_output=True)
    subprocess.run(["dvisvgm", "--no-fonts", "--exact", "f.dvi", "-o", "formula.svg"], cwd=d, check=True, capture_output=True)
    svg = (d / "formula.svg").read_text()
    svg = svg[svg.index("<svg"):]
    vb = [float(x) for x in re.search(r"viewBox='([^']+)'", svg).group(1).split()]
    h = width * vb[3] / vb[2]
    svg = re.sub(r"width='[^']+' height='[^']+'", f"width='{width:.0f}' height='{h:.0f}'", svg, count=1)
    return svg, h


def mat_svg(vals, x0, y0, cell, col, hi_row=None, hi_col=None, hi_cell=None, fs=40):
    """A bracketed matrix of numbered cells; highlighted row/column/cell get a thick yellow border."""
    out = []
    R, Cn = len(vals), len(vals[0]); g = 8
    for i in range(R):
        for j in range(Cn):
            x, y = x0 + j * (cell + g), y0 + i * (cell + g)
            hi = (i == hi_row) or (j == hi_col) or ((i, j) == hi_cell)
            out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="8" fill="{C["card"]}" '
                       f'stroke="{C["warn"] if hi else "#4a4a46"}" stroke-width="{5 if hi else 2}"/>')
            out.append(f'<text x="{x + cell / 2}" y="{y + cell / 2 + fs * 0.36}" text-anchor="middle" font-size="{fs}" '
                       f'font-weight="800" fill="{col}">{vals[i][j]}</text>')
    w = Cn * cell + (Cn - 1) * g; h = R * cell + (R - 1) * g
    for xb, d in ((x0 - 10, 1), (x0 + w + 10, -1)):
        out.append(f'<polyline points="{xb + 14 * d},{y0 - 8} {xb},{y0 - 8} {xb},{y0 + h + 8} {xb + 14 * d},{y0 + h + 8}" '
                   f'fill="none" stroke="{col}" stroke-width="5"/>')
    return "\n".join(out), w, h


def diagram_svg():
    cell = 74
    yA = 20 + (3 * cell + 16 - (2 * cell + 8)) / 2
    a, aw, ah = mat_svg(A_VALS, 20, yA, cell, C["blue"], hi_row=0)
    b, bw, bh = mat_svg(B_VALS, aw + 110, 20, cell, C["orange"], hi_col=0)
    r, rw, rh = mat_svg(R_VALS, aw + 110 + bw + 110, yA, cell, C["violet"], hi_cell=(0, 0))
    dot = f'<text x="{aw + 65}" y="{yA + ah / 2 + 20}" text-anchor="middle" font-size="60" font-weight="900" fill="{C["ink"]}">·</text>'
    eq = f'<text x="{aw + 110 + bw + 55}" y="{yA + ah / 2 + 18}" text-anchor="middle" font-size="54" font-weight="700" fill="{C["muted"]}">=</text>'
    W = aw + 110 + bw + 110 + rw + 30
    return a + b + r + dot + eq, W, 20 + bh + 20


def tile(title, outcome, col, icon):
    return f"""<div style="width:250px;height:200px;background:{C['card']};border:3px solid {col};border-radius:20px;position:relative;box-sizing:border-box">
  <svg style="position:absolute;left:0;right:0;margin:auto;top:16px" width="110" height="80" viewBox="0 0 110 80">{icon(col)}</svg>
  <div style="position:absolute;left:0;right:0;top:110px;text-align:center;font-size:21px;font-weight:900;white-space:nowrap;letter-spacing:0;color:{col}">{title}</div>
  <div style="position:absolute;left:0;right:0;top:148px;text-align:center;font-size:18px;font-weight:600;white-space:nowrap;color:{C['ink2']}">{outcome}</div>
</div>"""


def ICON_ML(col):   # small neural network: 3 -> 4 -> 2 nodes
    L = [[(15, y) for y in (16, 40, 64)], [(55, y) for y in (10, 30, 50, 70)], [(95, y) for y in (28, 52)]]
    lines = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{C["muted"]}" stroke-width="1.5"/>'
                    for l1, l2 in zip(L, L[1:]) for a in l1 for b in l2)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{col}"/>' for l in L for x, y in l)
    return lines + dots


def ICON_DS(col):   # users x films score grid with one top cell
    out = []
    for i in range(3):
        for j in range(4):
            top = (i, j) == (1, 2)
            out.append(f'<rect x="{12 + j * 22}" y="{8 + i * 22}" width="18" height="18" rx="3" fill="{C["warn"] if top else "none"}" stroke="{col}" stroke-width="3"/>')
    return "".join(out)


def ICON_FIN(col):  # rising price line over bars
    bars = "".join(f'<rect x="{14 + k * 22}" y="{70 - h}" width="14" height="{h}" fill="{col}" opacity="0.6"/>' for k, h in enumerate([20, 32, 26, 46]))
    return bars + f'<polyline points="10,52 32,40 54,46 76,22 100,10" fill="none" stroke="{C["ink"]}" stroke-width="4"/>'



def ICON_CS(col):   # wireframe cube
    f = [(30, 26), (74, 26), (74, 70), (30, 70)]; b = [(x + 18, y - 18) for x, y in f]
    ln = lambda p, q: f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="{col}" stroke-width="4"/>'
    return "".join(ln(f[k], f[(k + 1) % 4]) + ln(b[k], b[(k + 1) % 4]) + ln(f[k], b[k]) for k in range(4))


BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;width:1280px;height:720px;background:%(bg)s;overflow:hidden;font-family:'Inter','Inter Display',sans-serif;color:%(ink)s}
.h{font-family:'Inter Display','Inter';font-weight:900;letter-spacing:-2px;line-height:.9}
.badge{display:inline-block;border:3px solid %(aqua)s;color:%(aqua)s;border-radius:14px;padding:8px 18px;font-weight:800;font-size:30px}
.card{background:%(card)s;border:3px solid #3a3a37;border-radius:22px}
.lab{font-size:22px;font-weight:700}
svg text{font-family:'Inter'}
</style></head><body>%(body)s</body></html>"""


def thumb_a():
    f, fh = formula_svg(470)
    body = f"""
<div class="h" style="position:absolute;left:50px;top:40px;font-size:70px;color:{C['violet']}">{HEADLINE[0]}</div>
<div class="h" style="position:absolute;left:54px;top:196px;font-size:52px;letter-spacing:-1px;color:{C['warn']}">{HEADLINE[1]}</div>
<div class="card" style="position:absolute;left:50px;top:300px;width:600px;height:{fh + 92:.0f}px">
  <div style="position:absolute;left:62px;top:22px">{f}</div>
  {"".join(f'<div class="lab" style="position:absolute;left:{x}px;bottom:16px;color:{C[col]}">{txt}</div>' for txt, col, x in FORMULA_LABELS)}
</div>
<div style="position:absolute;left:54px;top:{300 + fh + 92 + 26:.0f}px" class="badge">Explained in {MINS} minutes</div>
<div style="position:absolute;left:720px;top:40px;font-size:30px;font-weight:900;letter-spacing:1px;color:{C['ink2']}">WHERE YOU'LL USE IT</div>
<div style="position:absolute;left:720px;top:96px;display:grid;grid-template-columns:250px 250px;gap:18px">
  {"".join(tile(a, b, C[col], globals()[ic]) for a, b, col, ic in TILES)}
</div>
<div style="position:absolute;left:720px;top:536px;font-size:26px;font-weight:800;color:{C['ink']}">
  {HOOK_HTML}</div>"""
    return BASE % dict(C, body=body)


def thumb_b():
    f, fh = formula_svg(400)
    dg, dw, dh = diagram_svg()
    body = f"""
<div class="h" style="position:absolute;left:50px;top:30px;font-size:82px;color:{C['violet']}">{HEADLINE_ONE_LINE}</div>
<div class="h" style="position:absolute;left:54px;top:122px;font-size:50px;letter-spacing:-1px;color:{C['warn']}">{HEADLINE[1]}</div>
<div style="position:absolute;left:54px;top:200px;font-size:28px;font-weight:800;color:{C['ink2']}">
  <span style="color:{C['blue']}">baskets</span> · <span style="color:{C['orange']}">prices</span> = <span style="color:{C['violet']}">totals</span></div>
<svg style="position:absolute;left:40px;top:250px" width="{dw}" height="{dh}" viewBox="0 0 {dw} {dh}">{dg}</svg>
<div style="position:absolute;left:{60 + dw}px;top:270px;line-height:1.1">
  <div style="font-size:30px;font-weight:800;color:{C['ink2']}">Maya at the Corner Shop</div>
  <div class="h" style="font-size:52px;margin-top:14px;letter-spacing:-1px">
    <span style="color:{C['blue']}">4</span>×<span style="color:{C['orange']}">1</span> +
    <span style="color:{C['blue']}">1</span>×<span style="color:{C['orange']}">3</span> +
    <span style="color:{C['blue']}">2</span>×<span style="color:{C['orange']}">2</span></div>
  <div style="margin-top:10px;display:flex;align-items:baseline;gap:16px">
    <span class="h" style="font-size:110px;color:{C['violet']}">= 11</span></div>
</div>
<div style="position:absolute;left:54px;top:{250 + dh + 30:.0f}px" class="badge">Explained in {MINS} minutes</div>"""
    return BASE % dict(C, body=body)


if __name__ == "__main__":
    shots = []
    for name, html in (("thumbnail_A.png", thumb_a()), ("thumbnail_B.png", thumb_b())):
        h = HERE / "build" / name.replace(".png", ".html"); h.write_text(html); shots.append((str(h.resolve()), str(OUT / name)))
    js = HERE / "build" / "shot.js"
    js.write_text("""const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1280,height:720}, deviceScaleFactor:1});
for (const [src, dst] of JSON.parse(process.argv[2])) { await p.goto('file://' + src); await p.waitForTimeout(500); await p.screenshot({path: dst}); }
await b.close(); })();""")
    subprocess.run(["node", str(js), json.dumps(shots)], check=True)
    from PIL import Image
    for n in ("A", "B"):
        im = Image.open(OUT / f"thumbnail_{n}.png"); print(n, im.size)
        im.resize((320, 180), Image.LANCZOS).save(HERE / "build" / f"thumb_{n}_phone.png")

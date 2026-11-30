#!/usr/bin/env python3
"""YouTube package: title options, description (chapters from timings.json + related videos from the
channel tracker), tags, pinned comment, settings."""
import math, pathlib, sys
from common import CHAPTERS, TIM, SEGS

HERE = pathlib.Path(__file__).resolve().parent
SLUG = "matmul-for-ml"   # this video's id in channel/catalog.json
OUT = HERE / "out" / "youtube"; OUT.mkdir(parents=True, exist_ok=True)

TITLES = [
    "Matrix Multiplication for Machine Learning: A Visual Guide | Data Science, Finance & CS",
    "Matrix Multiplication Explained Visually: Row Meets Column | ML, Data Science, Finance, CS",
    "How Matrix Multiplication Powers AI: One Layer = One Multiplication (ML, Data Science, CS)",
]
TITLE = TITLES[0]   # recommended

CH_TITLES = {
    "Two Shopping Lists": "Two shopping lists, two shops: who should shop where?",
    "Welcome": "Welcome to Math Lab TV + what you'll learn",
    "Why It Matters": "Why it matters: data and models are tables of numbers",
    "Lists and Dot Products": "Vectors and the dot product: multiply pairs, add up",
    "Row Meets Column": "Row meets column: a 2×3 times a 3×2, cell by cell",
    "The Shape Rule": "The shape rule: inside numbers match, outside give the answer",
    "Order Matters": "Order matters: A·B is not B·A",
    "The Transpose": "The transpose: flip rows into columns",
    "One Layer, One Multiplication": "One neural-network layer = one matrix multiplication",
    "Built for Speed": "Why GPUs and AI chips are built for this",
    "Where You'll Use It": "Machine learning, data science, finance & computer science",
    "Common Mistakes": "3 common mistakes (+ a bonus)",
    "Recipe": "Recipe recap: matrix multiplication in five steps",
    "Subscribe": "Look around your world + subscribe",
    "Next Time": "Next: linear regression",
}


def ts(t):
    t = int(math.floor(t)); m, s = divmod(t, 60)
    return f"{m}:{s:02d}"


def chapters():
    rows = []
    for k, c in enumerate(CHAPTERS):
        start = 0.0 if k == 0 else c["t0"]
        end = CHAPTERS[k + 1]["t0"] if k + 1 < len(CHAPTERS) else TIM["total"]
        assert end - start >= 10, c["name"]
        rows.append((ts(start), CH_TITLES[c["name"]], round(end - start, 1)))
    return rows


def main():
    total = TIM["total"]
    mins = round(total / 60)
    sys.path.insert(0, str(HERE.parent / "channel"))
    import channel as _ch
    related = _ch.desc_block(_ch.load(), SLUG)
    related = related + "\n\n" if related else ""
    ch = chapters()
    at = lambda sid: ts(SEGS[sid]["start"])
    desc = f"""Matrix multiplication explained visually for Machine Learning (ML), Data Science (DS), Finance and Computer Science (CS).
Learn the row-by-column rule, dot products, the shape rule, the transpose, and why one neural-network layer is a single matrix multiplication.

Maya and Leo each have a shopping list, and there are two shops on their street. Which shop should each of them use? Four little sums give the answer: Maya should go to the Corner Shop, Leo to the Big Market. Those four sums ARE a matrix multiplication, and it's the same operation an AI runs billions of times. In this {mins}-minute explainer for people who don't think of themselves as "math people", we build it from a shopping list all the way up to a neural network and the chips built to run it.

⏱ CHAPTERS
""" + "\n".join(f"{t} {name}" for t, name, _ in ch) + f"""

🌍 WHERE YOU'LL USE IT
• Machine Learning / ML ({at('s144')}): every layer is data rows × a weight matrix, one batch at a time
• Data Science / DS ({at('s145')}): recommendations: users × films gives a score for every pair at once
• Finance ({at('s149')}): shares owned × prices per day = every portfolio's value on every day
• Computer Science / CS ({at('s151')}): 3D graphics: all of a model's corners × one 3×3 matrix turns the whole model

📐 KEY FORMULAS
• Dot product: [a₁, a₂, a₃] · [b₁, b₂, b₃] = a₁b₁ + a₂b₂ + a₃b₃ ("multiply matching pairs, then add them up")
• Matrix multiplication: (AB)ᵢⱼ = Σₖ Aᵢₖ Bₖⱼ
  i = which row of A (which shopper) · j = which column of B (which shop) · k = walks along the shared items · Σ = add them all up
• Shape rule: (n × k) · (k × m) → (n × m). The inside numbers must match; the outside numbers give the answer's shape
• Work: n × k × m multiplications
• Transpose: Bᵀ flips rows into columns; (Bᵀ)ᵀ = B

✅ WORKED EXAMPLE
• Baskets A (2×3): Maya 4 apples, 1 bread, 2 milk · Leo 2 apples, 3 bread, 1 milk
• Prices B (3×2): Corner Shop $1, $3, $2 · Big Market $2, $2, $1
• A·B = [[11, 12], [13, 11]] → Maya: $11 at the Corner Shop vs $12 · Leo: $13 vs $11 at the Big Market
• Each cell is a dot product, e.g. Maya at the Corner Shop: 4×1 + 1×3 + 2×2 = 11
• B·A also fits but is 3×3 ([[8, 7, 4], [16, 9, 8], [10, 5, 5]]) and means nothing for the shoppers
• A layer at real size (illustration): 64 photos × 784 pixels times 784 × 128 weights → 64 × 128, over 6.4 million multiplications

🧭 THE RECIPE
1. Check the shapes: the inside numbers must match
2. Read the answer's shape: the outside numbers, rows × columns
3. Row meets column: row i of the first, column j of the second
4. Multiply pairs, add up: one dot product per answer cell
5. Keep the order. Shapes stuck? Try a transpose
"Every cell is one row meeting one column."

{related}▶ NEXT VIDEO: Linear regression. Today we knew the prices and worked out the totals. A model only sees the receipts and has to work backwards to the weights that best explain them. That starts with the best straight line through your data.

#machinelearning #datascience #linearalgebra
"""
    first2 = desc.split("\n")[:2]
    tags = ["matrix multiplication", "matrix multiplication explained", "matrix multiplication for machine learning",
            "dot product", "linear algebra", "linear algebra for machine learning", "transpose", "neural network layer",
            "machine learning", "data science", "linear algebra for data science", "finance", "computer science",
            "ML", "DS", "CS", "statistics for machine learning", "GPU", "math for beginners", "Math Lab TV"]
    tag_str = ", ".join(tags)
    assert all(len(t) < 100 for t in TITLES) and len(tag_str) < 500

    s = {c["name"]: ts(0 if k == 0 else c["t0"]) for k, c in enumerate(CHAPTERS)}
    pinned = f"""📌 Quick summary: each cell of a matrix product is one row of the first matrix dotted with one column of the second ({s['Row Meets Column']}). Check the shapes first: (n × k) · (k × m) gives n × m ({s['The Shape Rule']}). One neural-network layer is one matrix multiplication ({s['One Layer, One Multiplication']}).

Worth adding:
1️⃣ "Most of an AI's computing is matrix multiplication" ({at('s024')}) is a rule of thumb for modern neural networks, not an exact figure; the bar on screen is an illustration.
2️⃣ Real layers also add a bias and apply an activation (the "bend", {at('s118')}). Those are cheap steps; the multiplication is the heavy part.
3️⃣ Code conventions vary: many libraries store a layer's weights one row per output, which is why you often see inputs @ W.T ({at('s104')}). In NumPy, * is cell-by-cell and @ is matrix multiplication.
4️⃣ With ordinary numbers order never matters; with matrices A·B and B·A are usually different, even when both shapes fit.

Where else have you seen "amounts × prices" hiding in plain sight? 👇"""

    settings = f"""Category: Education
Language: English · Captions: upload out/captions.srt (English)
Audience: Not made for kids
License: Standard YouTube License · Allow embedding: on
Chapters: automatic from the description timestamps (first at 0:00, all ≥ 10 s)
Thumbnails: upload thumbnail_A.png and thumbnail_B.png to "Test & compare"
Playlist suggestion: "The Maths Under Machine Learning" · End screen: link the next video (linear regression) in the last 20 s
Comments: on · pin the comment in pinned_comment.txt
Video length: {ts(total)} ({total:.1f} s)"""

    (OUT / "title.txt").write_text("\n".join(f"{'★ ' if t == TITLE else '  '}{t}  ({len(t)} chars)" for t in TITLES) + "\n")
    (OUT / "description.txt").write_text(desc)
    (OUT / "tags.txt").write_text(tag_str + "\n")
    (OUT / "pinned_comment.txt").write_text(pinned + "\n")
    (OUT / "settings.txt").write_text(settings + "\n")
    for t in TITLES:
        print(f"{len(t):3d}  {t}")
    print(f"tags: {len(tag_str)} chars | description: {len(desc)} chars")
    print("first two lines:\n  " + "\n  ".join(first2))
    for t, n, d in ch:
        print(f"  {t} {n}  ({d}s)")


if __name__ == "__main__":
    main()

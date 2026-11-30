#!/usr/bin/env python3
"""Source of truth for the narration. Run to emit script.json + script.md.

Running example (used everywhere; every number checked in verify_numbers.py):
  Two shoppers, three items (apples, bread, milk), two shops (Corner Shop, Big Market).
  Baskets A (2x3):  Maya [4, 1, 2]   Leo [2, 3, 1]
  Prices  B (3x2):  apples [1, 2]  bread [3, 2]  milk [2, 1]   (columns: Corner, Market; dollars each)
  A @ B = [[11, 12], [13, 11]]  -> Maya is cheaper at Corner (11 vs 12), Leo at Market (11 vs 13).
  B @ A = 3x3 [[8,7,4],[16,9,8],[10,5,5]] (fits, but means nothing here).
  Shop boards (rows = shops) are 2x3: A @ board fails; A @ board^T = A @ B.
  Layer: price table = weight table, columns = neurons; third shopper Sam [1, 2, 3] -> [13, 9].
  Real size (illustration): 64 images x 784 pixels  @  784 x 128 weights -> 64 x 128; 6,422,528 multiplications.

Colour roles (one per concept, kept for the whole video):
  rows / data / baskets      = blue        columns / weights / prices = orange
  the result cell / answer   = violet      the inner (matching) dimension / highlight = warn yellow
  shape that fits            = aqua        mistakes / does not fit = red

Connections (from `python3 channel/channel.py refs matmul-for-ml`):
  Owner instruction for this video: no references to other videos in the narration (no callbacks, no chips).
  Overlap: `matrix-multiplication` (composition, planned) -> this one stays on data x weights, not motions.
  Prerequisite not made: vectors-norms -> one-sentence intuition "a vector is an ordered list of numbers".
  Teaser: linear-regression (go backwards from receipts to unknown prices = learning weights from data).
"""
import json, pathlib, sys

SLUG = "matmul-for-ml"
TARGET_MIN = (18, 20)
D = 0.35
S = []
N = [0]


def seg(chapter, text, visual, pause=D, sid=None):
    if sid is None:
        N[0] += 1; sid = f"s{N[0]:03d}"
    S.append(dict(id=sid, chapter=chapter, text=text, visual=visual, pause_after=pause))


# ───────────── 1. HOOK ─────────────
c = "Two Shopping Lists"
seg(c, "Maya and Leo share a flat, and every Saturday they each go food shopping.",
    "Two simple Manim character tokens (circle head + body, blue tint) labelled 'Maya' and 'Leo', side by side, each with a basket icon.")
seg(c, "Maya needs four apples, one loaf of bread, and two cartons of milk.",
    "Maya's list card: apples 4, bread 1, milk 2 (blue numbers) with small item icons.")
seg(c, "Leo needs two apples, three loaves of bread, and one carton of milk.",
    "Leo's list card under Maya's: apples 2, bread 3, milk 1.")
seg(c, "There are two shops on their street. The Corner Shop, and the Big Market.",
    "Two shop-front outlines (Manim: rectangle, awning stripes, sign 'Corner Shop' / 'Big Market').")
seg(c, "At the Corner Shop, apples are one dollar each, bread is three dollars, and milk is two.",
    "Price tags hang under Corner Shop: apples 1, bread 3, milk 2 (orange).")
seg(c, "At the Big Market, apples are two dollars, bread is two dollars, and milk is just one.",
    "Price tags under Big Market: apples 2, bread 2, milk 1 (orange).")
seg(c, "So, which shop should each of them go to?",
    "A question mark between the lists and the shops; dotted arrows from each person to each shop (four arrows).", 1.0)
seg(c, "Maya at the Corner Shop pays eleven dollars. At the Big Market, twelve.",
    "Bar chart on axes (y 'total cost ($)' 0–14, ticks every 2; x 'shop'): Maya's two bars rise to 11 and 12.")
seg(c, "Leo at the Corner Shop pays thirteen. At the Big Market, eleven.",
    "Leo's two bars rise beside them: 13 and 11.")
seg(c, "So they should split up. Maya saves a dollar at the Corner Shop, and Leo saves two at the Big Market.",
    "The cheaper bar of each person glows violet with a tick; '−$1' and '−$2' chips.", 1.0)
seg(c, "That took four little sums. Not hard.",
    "The four totals collapse into a neat 2 by 2 grid of numbers: 11, 12 / 13, 11 (violet).")
seg(c, "But now imagine a million shoppers, a thousand items, and a thousand shops.",
    "The grid explodes outward into a huge faint grid that fills the frame (labelled 'shape only').")
seg(c, "That is the exact kind of sum an AI does, billions of times, every time it answers you.",
    "The huge grid dims; a chat bubble icon pulses in the centre over it.", 1.0)
seg(c, "The tool that does all of those sums in one go is called matrix multiplication.",
    "Title card: 'MATRIX MULTIPLICATION' (violet) with subtitle 'for machine learning, a visual guide'.", 1.0)

# ───────────── 2. WELCOME ─────────────
c = "Welcome"
seg(c, "Welcome to Math Lab TV. Where math is something you can see.",
    "Logo (violet rounded square with a green bell curve) + MATH LAB TV + tagline 'where math is something you can see'.", 0.7)
seg(c, "Today you will learn how to multiply two matrices, by matching every row with every column.",
    "Small logo top-right. Big ① (blue); mini row sliding across a mini column; caption 'row meets column'.")
seg(c, "You will see the shape rule that tells you, in one glance, whether a multiplication works.",
    "Big ② (warn); '2×3 · 3×2' with the inner 3s highlighted; caption 'the shape rule'.")
seg(c, "And you will see why one layer of a neural network is a single matrix multiplication, and why chips are built for it.",
    "Big ③ (violet); mini network layer (3 dots → 2 dots); caption 'one layer, one multiplication'.", 0.6)

# ───────────── 3. WHY IT MATTERS ─────────────
c = "Why It Matters"
seg(c, "Why should you care about this one operation?",
    "The three preview icons shrink into a row at the top.")
seg(c, "Because almost everything in machine learning is a table of numbers.",
    "A spreadsheet-like grid draws on: rows 'examples', columns 'features'.")
seg(c, "A photo is a table of pixel brightness values. A spreadsheet of customers is a table. Even a sentence, inside an AI, becomes a table of numbers.",
    "Three cards fill in turn: a tiny 6×6 grey pixel grid with values, a customer table, a sentence whose words turn into rows of numbers (each card labelled 'illustration').")
seg(c, "And a model, at its heart, is also just tables of numbers, called weights.",
    "An orange table labelled 'weights' slides in beside the blue data tables.")
seg(c, "Matrix multiplication is how the data table meets the weight table.",
    "Blue data table and orange weight table move together; a violet result table appears between them.", 0.8)
seg(c, "When you chat with an AI, or your phone recognises a face, most of the computing it does is exactly this operation.",
    "A horizontal stacked bar on an axis 0–100 labelled 'share of the work (illustration)': a long violet section 'matrix multiplication' and a short grey section 'everything else'.", 1.0)
seg(c, "So if you understand this one idea, you understand the engine room of modern AI.",
    "A simple engine-gear outline with the violet result grid at its centre.")
seg(c, "And here's the good news. You already did it, a minute ago, with Maya's shopping.",
    "The shopping grid 11, 12 / 13, 11 flies back in from the corner.", 1.0)

# ───────────── 4. LISTS AND DOT PRODUCTS ─────────────
c = "Lists and Dot Products"
seg(c, "Let's start with the smallest piece.",
    "Everything clears; Maya's list returns alone in the centre.")
seg(c, "Look at Maya's list. It's just three numbers, in a fixed order. Four, one, two.",
    "The list becomes a horizontal row of three cells [4 | 1 | 2] in blue, with headers apples / bread / milk above.")
seg(c, "In maths, an ordered list of numbers like this is called a vector.",
    "Defcard: 'vector = an ordered list of numbers' next to the row.")
seg(c, "The order matters. The first number is always apples, the second is always bread, the third is always milk.",
    "Each header links to its cell with a thin line; the cells pulse left to right.")
seg(c, "The Corner Shop's prices are a vector too. One, three, two.",
    "An orange vertical column of three cells [1 / 3 / 2] appears to the right, same item order, labelled 'Corner Shop prices'.")
seg(c, "Now, how do you get Maya's total? You match up the pairs.",
    "The blue row rotates into a column and sits next to the orange column; matching pairs connected by warn lines.")
seg(c, "Four apples at one dollar each. That's four dollars.",
    "Pair 1 lights: 4 × 1 = 4.")
seg(c, "One loaf at three dollars. That's three.",
    "Pair 2 lights: 1 × 3 = 3.")
seg(c, "Two cartons of milk at two dollars. That's four more.",
    "Pair 3 lights: 2 × 2 = 4.")
seg(c, "Then add them all up. Four, plus three, plus four. Eleven dollars.",
    "The three products stack as blocks on a small axis (y 'dollars' 0–12, ticks every 2): 4, then 3, then 4, reaching 11 (violet).", 1.2)
seg(c, "Multiply the matching pairs, then add them up. That's called a dot product.",
    "Defcard: 'dot product = multiply matching pairs, then add them up'.", 1.0)
seg(c, "People often write it with a small dot between the two lists.",
    "Formula: [4, 1, 2] · [1, 3, 2] = 11; the dot is circled and labelled 'dot product'.")
seg(c, "And there's a bigger idea hiding in here. A dot product measures how much one list lines up with another.",
    "Two horizontal bar profiles (axis 'amount', items on x): basket bars vs price bars, side by side.")
seg(c, "Maya buys lots of apples, and apples are cheap at the Corner Shop. So the big numbers meet small numbers, and her total stays low.",
    "Apple bar (tall blue) meets apple price (short orange); the product block is small.")
seg(c, "Leo buys lots of bread, and bread is expensive there. Big meets big, and his total climbs to thirteen.",
    "Leo's row [2, 3, 1] replaces Maya's; bread pair 3 × 3 = 9 glows warn; stacked blocks 2 + 9 + 2 reach 13.", 1.0)
seg(c, "Keep that in mind. Later, a neural network will use exactly this to ask: how well does this input match the pattern I'm looking for?",
    "A small 'match meter' gauge appears and points high for the bread-heavy match; then fades.", 1.0)

# ───────────── 5. ROW MEETS COLUMN ─────────────
c = "Row Meets Column"
seg(c, "One dot product gives one total. But we wanted all four totals. Two shoppers, at two shops.",
    "Four empty violet cells in a 2 by 2 grid with row labels Maya / Leo and column labels Corner / Market.")
seg(c, "So let's stack the shopping lists on top of each other, one row per shopper.",
    "Maya's row [4 1 2] and Leo's row [2 3 1] stack into a blue 2 by 3 matrix with brackets.")
seg(c, "A rectangle of numbers like this is called a matrix. This one has two rows and three columns.",
    "Defcard: 'matrix = a rectangle of numbers'; brace under it '3 columns', brace at side '2 rows'.")
seg(c, "We call it a two by three matrix. Rows first, then columns. Always.",
    "Label '2 × 3' under it, with 'rows' and 'columns' tags under the 2 and the 3.", 0.8)
seg(c, "Let's call it A, for the baskets.",
    "A bold blue 'A' label sits to the left: 'A = baskets'.")
seg(c, "Now stand the prices up, one column per shop.",
    "The orange price vectors become columns side by side: Corner [1 3 2], Market [2 2 1]; brackets form a 3 by 2 matrix.")
seg(c, "Each row is one item, each column is one shop. That makes it three by two. Let's call it B, for the prices.",
    "Labels: rows apples / bread / milk, columns Corner / Market; '3 × 2' underneath; bold orange 'B = prices'.")
seg(c, "Here is the whole rule of matrix multiplication, in one sentence.",
    "Layout: A on the left, B top-right, the empty result grid bottom-right, aligned so A's rows face the result rows and B's columns sit above the result columns.", 0.6)
seg(c, "Each answer cell is a row from the first matrix, dotted with a column from the second.",
    "Banner: 'answer cell = row of A · column of B'.", 1.2)
seg(c, "Top left cell. Maya's row, meets the Corner Shop column.",
    "Maya's row lights blue, Corner column lights orange; a warn outline traces from both into the top-left cell.")
seg(c, "Four times one, plus one times three, plus two times two. Eleven.",
    "The three pair products appear in a line under the grid: 4 + 3 + 4 = 11; '11' drops into the cell (violet).", 0.8)
seg(c, "Top right cell. Maya's row again, but now it meets the Big Market column.",
    "Maya's row stays lit; the highlight moves to the Market column.")
seg(c, "Four times two, plus one times two, plus two times one. Eight, plus two, plus two. Twelve.",
    "8 + 2 + 2 = 12 drops into the top-right cell.", 0.8)
seg(c, "Bottom left. Leo's row, meets the Corner Shop column.",
    "Highlight moves to Leo's row and the Corner column.")
seg(c, "Two times one, plus three times three, plus one times two. Two, plus nine, plus two. Thirteen.",
    "2 + 9 + 2 = 13 drops into the bottom-left cell.", 0.8)
seg(c, "And bottom right. Leo's row, meets the Big Market column.",
    "Highlight moves to the Market column.")
seg(c, "Two times two, plus three times two, plus one times one. Four, plus six, plus one. Eleven.",
    "4 + 6 + 1 = 11 drops into the bottom-right cell.", 1.2)
seg(c, "And there it is. The same four totals we worked out for Maya and Leo, now in one neat table.",
    "The result grid 11, 12 / 13, 11 glows violet; the cost bar chart from the hook flashes beside it for one beat, then fades.", 1.5)
seg(c, "Notice what each cell remembers. The row it sits in tells you which shopper. The column tells you which shop.",
    "Hover the top-right cell: thin guide lines run left to 'Maya' and up to 'Market'.")
seg(c, "So, row two, column one, is always Leo's total at the Corner Shop.",
    "Label 'row 2, column 1' on the 13 cell; guide lines to 'Leo' and 'Corner'.", 1.0)
seg(c, "Here's a trick to picture it. Imagine Maya's row tipping over, and sliding down the shop column, like a key fitting a lock.",
    "Animation: Maya's row rotates ninety degrees and slides next to the Corner column; pairs click together, the cell fills.")
seg(c, "Every cell is just one key, in one lock.",
    "All four row-column pairs repeat quickly, each lighting its cell.", 1.0)
seg(c, "We write the whole thing as A times B. Or just A B, with nothing between them.",
    "Formula: A B = [[11, 12], [13, 11]], colours: A blue, B orange, result violet.")
seg(c, "And here's the formula version, if you want it. The cell in row i, column j, is the sum over k, of A i k times B k j.",
    "LaTeX: (AB)_{ij} = Σ_k A_{ik} B_{kj}, each part labelled in plain words beneath it.")
seg(c, "In plain words: i picks the row, j picks the column, and k walks along the items, apples, bread and milk. The big Greek letter sigma means add them all up.",
    "Labels under the formula: i = 'which shopper (row)', j = 'which shop (column)', k = 'which item (walks along)', Σ = 'add them all up'.", 1.0)
seg(c, "It looks scary, but it is exactly what we just did by hand.",
    "The formula shrinks beside the filled grid; a check mark appears.")

# ───────────── 6. THE SHAPE RULE ─────────────
c = "The Shape Rule"
seg("Row Meets Column", "Try one yourself. Pause the video, and work out what Maya would pay at the Big Market if its bread dropped to one dollar.",
    "Quiz card: Maya's row [4 1 2] beside the Market column with bread changed 2 → 1 (warn); a pause icon.", 2.0, sid="s068a")
seg("Row Meets Column", "Four times two, plus one times one, plus two times one. Eight, plus one, plus two. Eleven. Now it's a tie. Eleven at both shops.",
    "8 + 1 + 2 = 11 fills in; the two Maya cells show 11 and 11 with an '=' badge; then the bread price returns to 2.", 1.0, sid="s068b")
seg(c, "Now, you can't multiply just any two matrices. The shapes have to fit.",
    "Two size labels: '2 × 3' (blue) and '3 × 2' (orange) side by side.")
seg(c, "Write the shapes next to each other. Two by three, times three by two.",
    "'(2 × 3) · (3 × 2)' in large type.")
seg(c, "The two inside numbers must be the same. Here, both are three.",
    "The inner 3 and 3 glow warn and join with a bracket labelled 'must match'.", 0.8)
seg(c, "Why? Because Maya's row has three items, and each shop column has three prices. Every item needs exactly one price.",
    "A row of three item cells meets a column of three price cells; three warn links connect them one to one.")
seg(c, "Watch what happens if a shop only lists two prices.",
    "The price column shrinks to two cells (apples, bread); the milk cell disappears.")
seg(c, "Maya's milk has nothing to pair with. The dot product can't be finished.",
    "Maya's milk cell is left hanging; a red outline and a red 'no price!' tag next to it.", 1.0)
seg(c, "That's why the inside numbers must match. It isn't a rule someone invented. It's just that every item needs a price.",
    "The red cell fades; the full three-price column returns; the 'must match' bracket glows aqua.")
seg(c, "And the two outside numbers give you the shape of the answer. Two by two.",
    "The outer 2 and 2 glow violet and drop down to form '→ 2 × 2'.", 1.0)
seg(c, "Two shoppers, by two shops. Exactly the shape of our table.",
    "The result grid appears under '2 × 2' with row labels and column labels.")
seg(c, "Here's the general rule. An n by k matrix, times a k by m matrix, gives an n by m matrix.",
    "LaTeX: (n × k) · (k × m) → (n × m); k's in warn, n and m in violet.")
seg(c, "n is how many rows of data you have. m is how many outputs you want. And k is the thing they share, which gets used up in the adding.",
    "Plain labels: n = 'rows of data', m = 'outputs', k = 'shared, used up by the adding'.", 1.0)
seg(c, "You can even count how much work it takes. Each answer cell needs three multiplications, and there are four cells. Twelve multiplications in all.",
    "A tally: 4 cells × 3 multiplications = 12, with 12 small dots filling on a grid axis (x 1–4 cells, y 1–3 multiplications).")
seg(c, "In general, it's rows, times shared, times columns. Remember that number, because it gets very big, very fast.",
    "Formula 'work = n × k × m' in warn.", 1.0)
seg(c, "Let's practise the rule with some shapes. Three by four, times four by five?",
    "Shape quiz card: '(3 × 4) · (4 × 5)'.")
seg(c, "The inside numbers match, so it works. The answer is three by five.",
    "Aqua tick; '→ 3 × 5'.")
seg(c, "Two by three, times two by three?",
    "Quiz card: '(2 × 3) · (2 × 3)'.")
seg(c, "Inside, we have a three and a two. They don't match, so it doesn't work.",
    "The inner 3 and 2 flash red; red cross.", 1.0)
seg(c, "Hold on to that one. It's coming back in a moment.",
    "The failed card slides to a 'parking' spot top-right, small.")

# ───────────── 7. ORDER MATTERS ─────────────
c = "Order Matters"
seg(c, "With ordinary numbers, three times five is the same as five times three. Order doesn't matter.",
    "'3 × 5 = 5 × 3 = 15' with a balance-beam that stays level.")
seg(c, "With matrices, it usually does.",
    "The beam tips; 'A B ≠ B A' appears in red.", 1.0)
seg(c, "Let's try B times A. Prices first, then baskets.",
    "B (orange, 3 × 2) now on the left, A (blue, 2 × 3) on the right.")
seg(c, "Check the shapes. Three by two, times two by three. The inside numbers are both two, so it does fit.",
    "'(3 × 2) · (2 × 3)'; inner 2s glow warn, aqua tick.")
seg(c, "But the outside numbers say the answer is three by three. A totally different size.",
    "A 3 × 3 grid assembles: 8, 7, 4 / 16, 9, 8 / 10, 5, 5, beside the 2 × 2 result for comparison.", 1.0)
seg(c, "And what does the top left cell mean? The Corner Shop's apple price times Maya's apples, plus the Big Market's apple price times Leo's apples. Eight. A bill that nobody ever pays.",
    "The top-left 8 cell is highlighted; its row (apple prices 1, 2) and column (apples: Maya 4, Leo 2) light up; 1×4 + 2×2 = 8; a red '?' tag: 'no meaning here'.")
seg(c, "The arithmetic works, but the answer means nothing for our shoppers.",
    "The 3 × 3 grid greys out; the 2 × 2 grid stays violet.", 1.0)
seg(c, "Think of it like getting dressed. Socks, then shoes, is fine. Shoes, then socks, is a very different result.",
    "Two little sequence strips: sock icon → shoe icon (tick), shoe icon → sock icon (red cross).")
seg(c, "So in A B, the order carries meaning. Rows of the first meet columns of the second. Swap them, and you're asking a different question.",
    "'A B' with A labelled 'rows: shoppers', B labelled 'columns: shops'.", 1.0)

# ───────────── 8. THE TRANSPOSE ─────────────
c = "The Transpose"
seg(c, "Remember the shape that didn't fit? It happens all the time in real life.",
    "The parked '(2 × 3) · (2 × 3)' card returns to centre.")
seg(c, "Shops don't write their prices as columns. On a price board, each shop is a row.",
    "A price board: rows 'Corner Shop: 1, 3, 2' and 'Big Market: 2, 2, 1', with item headers along the top. Label '2 × 3'.")
seg(c, "So now we have baskets, two by three, and price boards, two by three. The inside numbers are three and two. Stuck.",
    "Baskets 2 × 3 (blue) beside board 2 × 3 (orange); inner 3 and 2 flash red.", 0.8)
seg(c, "The fix is called the transpose. You flip the table, so its rows become columns.",
    "Defcard: 'transpose = flip rows into columns'. The board rotates and reflects along its diagonal: first row becomes first column.")
seg(c, "The Corner Shop row becomes the Corner Shop column. Same numbers, just standing up.",
    "Animation: the Corner row [1 3 2] swings down into a column; then Market does the same.")
seg(c, "We write it with a small T, up high. B transpose.",
    "Notation: board^T, with 'T = transpose' label; shape '2 × 3' becomes '3 × 2'.")
seg(c, "Now the shapes are two by three, times three by two. The inside numbers match. And we get exactly the same answer as before.",
    "'(2 × 3) · (3 × 2)' aqua tick; result 11, 12 / 13, 11 appears.", 1.0)
seg(c, "Flip it twice, and you're back where you started.",
    "Board flips to column form and back to row form; 'T then T = original'.")
seg(c, "This is not just a tidy trick. Many machine learning libraries store weights the price board way, one row per output.",
    "A code-style card: 'outputs = inputs @ W.T' (generic, no library name).")
seg(c, "So inside the code, you will see the data multiplied by the transpose of the weights, all the time.",
    "Highlight '.T' in the code card in warn.", 1.0)
seg(c, "Whenever the shapes don't fit, don't panic. Check whether one of them just needs a flip.",
    "Checklist chip: 'shapes stuck? try a transpose'.")

# ───────────── 9. ONE LAYER, ONE MULTIPLICATION ─────────────
c = "One Layer, One Multiplication"
seg(c, "Now for the big one. What does this have to do with neural networks?",
    "Clean frame; a simple network diagram: 3 input dots on the left, 2 output dots on the right, lines between all of them (6 lines).")
seg(c, "Here's a tiny network layer. Three numbers go in, on the left. Two numbers come out, on the right.",
    "Input dots labelled 'input 1, 2, 3'; output dots labelled 'output 1, 2'.")
seg(c, "Each line carries a weight. A number that says how much that input counts for that output.",
    "Each of the six lines gets a small orange weight label.")
seg(c, "Let's put in Maya's basket. Four, one, two.",
    "The input dots fill with 4, 1, 2 (blue).")
seg(c, "And let's use the shop prices as the weights. The Corner Shop's prices go to output one. The Big Market's go to output two.",
    "Lines to output 1 labelled 1, 3, 2; lines to output 2 labelled 2, 2, 1.")
seg(c, "Each output takes every input, times its weight, and adds them up.",
    "Output 1's three lines pulse in turn: 4 × 1, 1 × 3, 2 × 2.")
seg(c, "That's a dot product. Output one is eleven. Output two is twelve.",
    "Output dots fill with 11 and 12 (violet).", 1.0)
seg(c, "Each output is a little unit called a neuron. And at its core, a neuron is just a dot product.",
    "Defcard: 'neuron (at its core) = a dot product of inputs and its weights'.", 1.0)
seg(c, "Remember the match idea. A neuron gives a big output when the input lines up with its weights. So each neuron is a little pattern detector.",
    "The match meter returns beside output 1 (weights 1, 3, 2: bread counts most); it points higher for the bread-heavy row [2 3 1] (13) than for [4 1 2] (11).", 0.8, sid="s114a")
seg(c, "Now look at the weights. Line them up, one column per neuron. That's our price matrix B.",
    "The six weight labels fly out of the diagram and assemble into the orange 3 × 2 matrix, columns 'neuron 1', 'neuron 2'.", 1.0)
seg(c, "So the whole layer is just one thing. The input row, times the weight matrix.",
    "'[4 1 2] · B = [11 12]' with colours.")
seg(c, "In a real network, the weights aren't shop prices. They are numbers the network learned from data. But the multiplication is identical.",
    "B's label changes from 'prices' to 'learned weights'.")
seg(c, "Real layers also add one extra number to each output, and then bend the result a little, so the network can learn curves, not just straight lines. Those are quick steps after the multiplication. The heavy lifting is the multiplication.",
    "Pipeline strip: 'multiply' (big, violet) → '+ a number' (small) → 'bend' (small, curve icon).", 1.0)
seg(c, "And now the best part. What if we have lots of inputs at once?",
    "A queue of rows appears on the left: Maya [4 1 2], Leo [2 3 1], and a new shopper Sam [1 2 3].")
seg(c, "Say a third shopper, Sam, buys one apple, two loaves, and three cartons of milk.",
    "Sam's row is labelled; item headers above.")
seg(c, "Stack all three rows into one data matrix. Three by three.",
    "The rows stack into a blue 3 × 3 matrix labelled 'batch'.")
seg(c, "Then slide the whole batch across the weight matrix in one go.",
    "The batch slides across B; as each row passes, each row-column pair lights and its result cell fills.")
seg(c, "Every row meets every column. Out comes a three by two answer. Every shopper, at every shop, all at once.",
    "Result 11, 12 / 13, 11 / 13, 9 assembles in violet; '(3 × 3) · (3 × 2) → 3 × 2'.", 1.0)
seg(c, "Sam pays thirteen at the Corner Shop, and only nine at the Big Market.",
    "Sam's row in the result highlights: 13 and 9; the 9 gets a tick.")
seg(c, "In machine learning, that stack of rows is called a batch. And pushing a whole batch through a layer is one matrix multiplication.",
    "Label 'batch → layer = one matrix multiplication'.", 1.0)
seg(c, "Now let's scale it up. Picture small black and white photos of handwritten digits, twenty eight by twenty eight pixels.",
    "A 28 × 28 pixel grid on axes (x 'pixel column' 0–28, y 'pixel row' 0–28, ticks every 7) showing a hand-drawn digit shape (illustration).")
seg(c, "That's seven hundred and eighty four brightness values per photo. Each photo becomes one long row.",
    "The pixel grid unrolls into a single long row; counter '784 numbers'.")
seg(c, "Take a batch of sixty four photos. That's a sixty four by seven hundred eighty four matrix.",
    "Rows stack into a tall blue block labelled '64 × 784'.")
seg(c, "Send it through a layer with one hundred and twenty eight neurons. The weight matrix is seven hundred eighty four by one hundred twenty eight.",
    "Orange block labelled '784 × 128' beside it; inner 784s glow warn.")
seg(c, "The inside numbers match, and the answer is sixty four by one hundred twenty eight. One hundred twenty eight outputs, for every photo.",
    "Violet result block '64 × 128' appears; aqua tick.", 1.0)
seg(c, "And the work? Rows, times shared, times columns. That's over six million multiplications, for one layer, on one small batch.",
    "Counter climbs fast to 6,422,528 (64 × 784 × 128).", 1.5)
seg(c, "Big AI models have many layers, far wider than this, and see huge batches. The numbers become astronomical.",
    "A stack of many layer blocks recedes into the distance (shape only).")

# ───────────── 10. BUILT FOR SPEED ─────────────
c = "Built for Speed"
seg("One Layer, One Multiplication", "And layers chain together. The answer from one layer becomes the input rows of the next, and the same shape rule checks every link.",
    "Chain of blocks: '64 × 784' → '784 × 128' → '64 × 128' → next block; inner numbers at each link glow warn.", sid="s132a")
seg("One Layer, One Multiplication", "Our sixty four by one hundred twenty eight answer, times a next weight matrix of one hundred twenty eight by ten, gives sixty four by ten. Ten scores for every photo, one for each digit from zero to nine.",
    "'(64 × 128) · (128 × 10) → 64 × 10'; one row of the result shown as 10 bars on axes (x 'digit' 0–9, y 'score'), illustration.", 1.0, sid="s132b")
seg(c, "So how can a computer possibly keep up?",
    "The giant counter from the last chapter shrinks to a corner.")
seg(c, "Look back at our four answer cells. Did Maya's total need Leo's total first?",
    "The 2 × 2 result grid; arrows between cells, each crossed out.")
seg(c, "No. Every cell only needs its own row and its own column. No cell waits for any other.",
    "Each cell links only to its own row and column; the four cells are separated by gaps.", 1.0)
seg(c, "That means all the cells can be worked out at the same time.",
    "Four small worker icons, one per cell, all working at once; a timer shows '1 step' instead of '4 steps'.")
seg(c, "A normal processor has a handful of powerful cores, a bit like a few brilliant chefs.",
    "Left side: a kitchen with 8 large chef tokens (circles with hats).")
seg(c, "A graphics chip has thousands of simpler cores. More like a stadium full of people who can each do one quick multiplication.",
    "Right side: a dense grid of thousands of tiny dots (shape only), labelled 'graphics chip'.")
seg(c, "For matrix multiplication, the stadium wins. Hand every person one cell, and the whole table fills in together.",
    "Bar chart on axes (y 'cells done per tick', x 'chip'): short bar 'few cores' vs tall bar 'thousands of cores' (labelled 'illustration').", 1.0)
seg(c, "Modern AI chips go one step further. They have special circuits that multiply a whole small block of a matrix in a single step.",
    "A small block of a matrix (4 × 4 tile) lights up all at once, then the next tile, marching across a big matrix.")
seg(c, "A big matrix gets cut into tiles, and the tiles stream through those circuits, like cars through a row of toll booths.",
    "The big matrix splits into tiles that flow through a row of booth rectangles and assemble into the result.")
seg(c, "So the hardware isn't built for AI in some mysterious way. It's built to do this one operation, row meets column, as fast as physics allows.",
    "Caption under the chip outline: 'built for row · column'.", 1.0)

# ───────────── 11. WHERE YOU'LL USE IT ─────────────
c = "Where You'll Use It"
seg(c, "Once you see a row meeting a column, you start seeing it everywhere.",
    "Four tiles: Machine Learning, Data Science, Finance, Computer Science.")
seg(c, "In machine learning, it's every layer, just like we saw. Data rows, times weights, one batch at a time.",
    "ML tile expands: batch block × weight block → output block.")
seg(c, "In data science, think of a movie streaming app. Each user is a row of tastes, say how much they like action, comedy and drama.",
    "DS tile: a user row [action, comedy, drama] with three blue numbers (illustration).")
seg(c, "Each film is a column describing how much action, comedy and drama it has.",
    "Film columns in orange beside it.")
seg(c, "One multiplication scores every user against every film. The highest score in your row is what gets recommended to you.",
    "Result grid users × films; the top cell in one row glows violet with 'recommended'.", 1.0)
seg(c, "It's Maya and the shops again. A user is a shopping list, a film is a shop, and the score is the total.",
    "Small side-by-side mapping: user ↔ basket, film ↔ shop, score ↔ total.")
seg(c, "In finance, swap apples and bread for shares in companies. Each person's row says how many shares they own.",
    "Finance tile: holdings rows for two people across three stocks (generic 'stock 1, 2, 3').")
seg(c, "Each column is the share prices on a different day. Multiply, and you get every person's portfolio value, on every day, in one go.",
    "Price columns 'Monday', 'Tuesday'; result grid persons × days (illustration).", 1.0)
seg(c, "In computer science, think of a video game. Every corner of a three D model is a row of three numbers, its position.",
    "CS tile: a simple wireframe cube on x, y, z axes with corner points; one corner's row [x y z].")
seg(c, "Multiply all those rows by one small three by three matrix, and the whole model turns at once.",
    "All corner rows × a 3 × 3 rotation matrix → the cube rotates smoothly.", 1.0)
seg(c, "This is why video games could draw rich three D worlds long before AI was popular. The same chips, doing the same operation.",
    "The graphics-chip dot grid returns briefly beside the rotating cube.")
seg(c, "Different worlds. Same move. Rows of things, meeting columns of weights.",
    "All four tiles light at once, each showing a small row × column icon.", 1.0)

# ───────────── 12. COMMON MISTAKES ─────────────
c = "Common Mistakes"
seg(c, "Let's look at the mistakes almost every beginner makes.",
    "Title: 'Common mistakes' with three empty red-numbered slots.")
seg(c, "Mistake one. Multiplying cell by cell.",
    "Slot 1 fills: 'cell by cell ≠ matrix multiplication'.")
seg(c, "It's tempting to just multiply the numbers that sit in the same position. Maya's four apples, times the Corner Shop's one dollar, and so on.",
    "Maya's row [4 1 2] above the Corner board row [1 3 2]; straight-down arrows give [4 3 4].")
seg(c, "You get four, three, four. Three separate costs, never added up. That isn't Maya's total.",
    "[4 3 4] in red; the correct '11' in violet beside it with 'add them up'.", 1.0)
seg(c, "Cell by cell multiplication is a real operation with its own uses, but it is a different one. In a lot of code, a star symbol means cell by cell, while matrix multiplication gets its own symbol, often an at sign.",
    "Code card: 'a * b → cell by cell'  vs  'a @ b → matrix multiplication' (generic).", 1.0)
seg(c, "Mistake two. Ignoring the shapes.",
    "Slot 2 fills: 'check the shapes first'.")
seg(c, "Before you calculate anything, write the shapes side by side. Inside numbers must match. Outside numbers give the answer.",
    "'(2 × 3) · (3 × 2) → 2 × 2' with inner in warn, outer in violet.")
seg(c, "A huge share of bugs in machine learning code turn out to be shape errors. That's a rule of thumb, not a statistic, but checking the shapes first will save you hours.",
    "A red error banner 'shapes do not match' fades in and is replaced by an aqua tick after the check (generic, no library names).", 1.0)
seg(c, "Mistake three. Assuming the order doesn't matter.",
    "Slot 3 fills: 'A B is not B A'.")
seg(c, "A times B gave us a two by two table of totals. B times A gave a three by three table of nonsense.",
    "The 2 × 2 (violet) and 3 × 3 (grey) results side by side.")
seg(c, "When you write the multiplication, say out loud what the rows are and what the columns are. If the sentence doesn't make sense, the order is wrong.",
    "Speech-bubble: 'rows = shoppers, columns = shops' with a tick.", 1.0)
seg(c, "And a bonus one. Thinking matrix multiplication is something mysterious. It's not. Every single cell is one dot product. Nothing more.",
    "One cell of the result zooms large and shows 4×1 + 1×3 + 2×2 = 11 inside it.", 1.0)

# ───────────── 13. RECIPE ─────────────
c = "Recipe"
seg(c, "So here's the recipe for multiplying any two matrices.",
    "Recipe card appears with five numbered slots.")
seg(c, "One. Check the shapes. Write them side by side. The inside numbers must match.",
    "Step 1 (warn): 'Check the shapes' / 'inside numbers must match'.")
seg(c, "Two. Read the answer's shape from the outside numbers.",
    "Step 2 (violet): 'Read the answer's shape' / 'outside numbers: rows × columns'.")
seg(c, "Three. For each answer cell, take its row from the first matrix and its column from the second.",
    "Step 3 (blue/orange): 'Row meets column' / 'row i of the first, column j of the second'.")
seg(c, "Four. Multiply the matching pairs, and add them all up. That number goes in the cell.",
    "Step 4 (violet): 'Multiply pairs, add up' / 'one dot product per cell'.")
seg(c, "Five. Keep the order. And if the shapes don't fit, check whether one table just needs a transpose.",
    "Step 5 (aqua): 'Keep the order' / 'stuck? try a transpose'.", 1.0)
seg(c, "Every cell is one row meeting one column. That's all it is, even inside the biggest AI on the planet.",
    "The recipe card dims; one glowing row slides across one glowing column, and a single violet cell lights.", 2.0)

# ───────────── 14. SUBSCRIBE ─────────────
c = "Subscribe"
seg(c, "Look around your world, and notice how many things are really a list of amounts, meeting a list of prices or weights. A receipt. A recipe. A playlist that knows your taste.",
    "Four everyday cards: a receipt, a recipe card, a playlist, a game character, each stamped with a tiny row × column icon.", 0.6)
seg(c, "If this lesson made things clear for you, please subscribe to Math Lab TV, so we can keep building together.",
    "Logo + red SUBSCRIBE button; a cursor clicks it; it turns grey 'SUBSCRIBED ✓'; 'so we can keep building together' appears.", 0.8)

# ───────────── 15. NEXT TIME ─────────────
c = "Next Time"
seg(c, "But here's a puzzle for next time.",
    "Small logo top-centre; puzzle icon.")
seg(c, "Today, we knew the prices, and worked out the totals.",
    "Arrow: 'prices' → 'totals' (left to right).")
seg(c, "But in machine learning, nobody hands you the weights. All you get is a pile of receipts.",
    "The prices column turns into question marks; a pile of receipts with totals appears.")
seg(c, "So how do you work backwards, from lots of receipts, to the prices that best explain them? That's how a model learns. And it starts with drawing the best straight line through your data. Linear regression.",
    "The arrow reverses: 'totals' → '? prices'; a scatter of dots on axes with a line fitting through them; 'next: Linear Regression' chip under the logo.", 1.0)
seg(c, "I will see you in the next video.", "Logo + next chip hold.", 2.0)

if __name__ == "__main__":
    import re
    out = pathlib.Path(__file__).parent
    bad = [s["id"] for s in S if re.search(r"[0-9%$]", s["text"])]
    if bad:
        print("WARNING digits/symbols in narration (write numbers as words):", bad)
    (out / "script.json").write_text(json.dumps(S, indent=2, ensure_ascii=False))
    words = sum(len(s["text"].split()) for s in S)
    pauses = sum(s["pause_after"] for s in S)
    est = words / 165 + pauses / 60
    md = [f"# Matrix Multiplication for Machine Learning: A Visual Guide\n",
          f"{len(S)} segments · {words} words · est. {est:.1f} min (voice ≈165 wpm + {pauses:.0f} s pauses) · target {TARGET_MIN[0]}–{TARGET_MIN[1]} min\n"]
    cur, cw = None, {}
    for s in S:
        cw[s["chapter"]] = cw.get(s["chapter"], 0) + len(s["text"].split())
    for s in S:
        if s["chapter"] != cur:
            cur = s["chapter"]; md.append(f"\n## {cur}  ·  {cw[cur]} words, ~{cw[cur] / 165 * 60:.0f} s\n")
        p = f" ⏸{s['pause_after']}s" if s["pause_after"] > D else ""
        md.append(f"- **{s['id']}** {s['text']}{p}\n  - *Visual:* {s['visual']}")
    (out / "script.md").write_text("\n".join(md) + "\n")
    print(md[1])

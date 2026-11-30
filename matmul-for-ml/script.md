# Matrix Multiplication for Machine Learning: A Visual Guide

185 segments · 3123 words · est. 20.8 min (voice ≈165 wpm + 110 s pauses) · target 18–20 min


## Two Shopping Lists  ·  196 words, ~71 s

- **s001** Maya and Leo share a flat, and every Saturday they each go food shopping.
  - *Visual:* Two simple Manim character tokens (circle head + body, blue tint) labelled 'Maya' and 'Leo', side by side, each with a basket icon.
- **s002** Maya needs four apples, one loaf of bread, and two cartons of milk.
  - *Visual:* Maya's list card: apples 4, bread 1, milk 2 (blue numbers) with small item icons.
- **s003** Leo needs two apples, three loaves of bread, and one carton of milk.
  - *Visual:* Leo's list card under Maya's: apples 2, bread 3, milk 1.
- **s004** There are two shops on their street. The Corner Shop, and the Big Market.
  - *Visual:* Two shop-front outlines (Manim: rectangle, awning stripes, sign 'Corner Shop' / 'Big Market').
- **s005** At the Corner Shop, apples are one dollar each, bread is three dollars, and milk is two.
  - *Visual:* Price tags hang under Corner Shop: apples 1, bread 3, milk 2 (orange).
- **s006** At the Big Market, apples are two dollars, bread is two dollars, and milk is just one.
  - *Visual:* Price tags under Big Market: apples 2, bread 2, milk 1 (orange).
- **s007** So, which shop should each of them go to? ⏸1.0s
  - *Visual:* A question mark between the lists and the shops; dotted arrows from each person to each shop (four arrows).
- **s008** Maya at the Corner Shop pays eleven dollars. At the Big Market, twelve.
  - *Visual:* Bar chart on axes (y 'total cost ($)' 0–14, ticks every 2; x 'shop'): Maya's two bars rise to 11 and 12.
- **s009** Leo at the Corner Shop pays thirteen. At the Big Market, eleven.
  - *Visual:* Leo's two bars rise beside them: 13 and 11.
- **s010** So they should split up. Maya saves a dollar at the Corner Shop, and Leo saves two at the Big Market. ⏸1.0s
  - *Visual:* The cheaper bar of each person glows violet with a tick; '−$1' and '−$2' chips.
- **s011** That took four little sums. Not hard.
  - *Visual:* The four totals collapse into a neat 2 by 2 grid of numbers: 11, 12 / 13, 11 (violet).
- **s012** But now imagine a million shoppers, a thousand items, and a thousand shops.
  - *Visual:* The grid explodes outward into a huge faint grid that fills the frame (labelled 'shape only').
- **s013** That is the exact kind of sum an AI does, billions of times, every time it answers you. ⏸1.0s
  - *Visual:* The huge grid dims; a chat bubble icon pulses in the centre over it.
- **s014** The tool that does all of those sums in one go is called matrix multiplication. ⏸1.0s
  - *Visual:* Title card: 'MATRIX MULTIPLICATION' (violet) with subtitle 'for machine learning, a visual guide'.

## Welcome  ·  67 words, ~24 s

- **s015** Welcome to Math Lab TV. Where math is something you can see. ⏸0.7s
  - *Visual:* Logo (violet rounded square with a green bell curve) + MATH LAB TV + tagline 'where math is something you can see'.
- **s016** Today you will learn how to multiply two matrices, by matching every row with every column.
  - *Visual:* Small logo top-right. Big ① (blue); mini row sliding across a mini column; caption 'row meets column'.
- **s017** You will see the shape rule that tells you, in one glance, whether a multiplication works.
  - *Visual:* Big ② (warn); '2×3 · 3×2' with the inner 3s highlighted; caption 'the shape rule'.
- **s018** And you will see why one layer of a neural network is a single matrix multiplication, and why chips are built for it. ⏸0.6s
  - *Visual:* Big ③ (violet); mini network layer (3 dots → 2 dots); caption 'one layer, one multiplication'.

## Why It Matters  ·  123 words, ~45 s

- **s019** Why should you care about this one operation?
  - *Visual:* The three preview icons shrink into a row at the top.
- **s020** Because almost everything in machine learning is a table of numbers.
  - *Visual:* A spreadsheet-like grid draws on: rows 'examples', columns 'features'.
- **s021** A photo is a table of pixel brightness values. A spreadsheet of customers is a table. Even a sentence, inside an AI, becomes a table of numbers.
  - *Visual:* Three cards fill in turn: a tiny 6×6 grey pixel grid with values, a customer table, a sentence whose words turn into rows of numbers (each card labelled 'illustration').
- **s022** And a model, at its heart, is also just tables of numbers, called weights.
  - *Visual:* An orange table labelled 'weights' slides in beside the blue data tables.
- **s023** Matrix multiplication is how the data table meets the weight table. ⏸0.8s
  - *Visual:* Blue data table and orange weight table move together; a violet result table appears between them.
- **s024** When you chat with an AI, or your phone recognises a face, most of the computing it does is exactly this operation. ⏸1.0s
  - *Visual:* A horizontal stacked bar on an axis 0–100 labelled 'share of the work (illustration)': a long violet section 'matrix multiplication' and a short grey section 'everything else'.
- **s025** So if you understand this one idea, you understand the engine room of modern AI.
  - *Visual:* A simple engine-gear outline with the violet result grid at its centre.
- **s026** And here's the good news. You already did it, a minute ago, with Maya's shopping. ⏸1.0s
  - *Visual:* The shopping grid 11, 12 / 13, 11 flies back in from the corner.

## Lists and Dot Products  ·  228 words, ~83 s

- **s027** Let's start with the smallest piece.
  - *Visual:* Everything clears; Maya's list returns alone in the centre.
- **s028** Look at Maya's list. It's just three numbers, in a fixed order. Four, one, two.
  - *Visual:* The list becomes a horizontal row of three cells [4 | 1 | 2] in blue, with headers apples / bread / milk above.
- **s029** In maths, an ordered list of numbers like this is called a vector.
  - *Visual:* Defcard: 'vector = an ordered list of numbers' next to the row.
- **s030** The order matters. The first number is always apples, the second is always bread, the third is always milk.
  - *Visual:* Each header links to its cell with a thin line; the cells pulse left to right.
- **s031** The Corner Shop's prices are a vector too. One, three, two.
  - *Visual:* An orange vertical column of three cells [1 / 3 / 2] appears to the right, same item order, labelled 'Corner Shop prices'.
- **s032** Now, how do you get Maya's total? You match up the pairs.
  - *Visual:* The blue row rotates into a column and sits next to the orange column; matching pairs connected by warn lines.
- **s033** Four apples at one dollar each. That's four dollars.
  - *Visual:* Pair 1 lights: 4 × 1 = 4.
- **s034** One loaf at three dollars. That's three.
  - *Visual:* Pair 2 lights: 1 × 3 = 3.
- **s035** Two cartons of milk at two dollars. That's four more.
  - *Visual:* Pair 3 lights: 2 × 2 = 4.
- **s036** Then add them all up. Four, plus three, plus four. Eleven dollars. ⏸1.2s
  - *Visual:* The three products stack as blocks on a small axis (y 'dollars' 0–12, ticks every 2): 4, then 3, then 4, reaching 11 (violet).
- **s037** Multiply the matching pairs, then add them up. That's called a dot product. ⏸1.0s
  - *Visual:* Defcard: 'dot product = multiply matching pairs, then add them up'.
- **s038** People often write it with a small dot between the two lists.
  - *Visual:* Formula: [4, 1, 2] · [1, 3, 2] = 11; the dot is circled and labelled 'dot product'.
- **s039** And there's a bigger idea hiding in here. A dot product measures how much one list lines up with another.
  - *Visual:* Two horizontal bar profiles (axis 'amount', items on x): basket bars vs price bars, side by side.
- **s040** Maya buys lots of apples, and apples are cheap at the Corner Shop. So the big numbers meet small numbers, and her total stays low.
  - *Visual:* Apple bar (tall blue) meets apple price (short orange); the product block is small.
- **s041** Leo buys lots of bread, and bread is expensive there. Big meets big, and his total climbs to thirteen. ⏸1.0s
  - *Visual:* Leo's row [2, 3, 1] replaces Maya's; bread pair 3 × 3 = 9 glows warn; stacked blocks 2 + 9 + 2 reach 13.
- **s042** Keep that in mind. Later, a neural network will use exactly this to ask: how well does this input match the pattern I'm looking for? ⏸1.0s
  - *Visual:* A small 'match meter' gauge appears and points high for the bread-heavy match; then fades.

## Row Meets Column  ·  460 words, ~167 s

- **s043** One dot product gives one total. But we wanted all four totals. Two shoppers, at two shops.
  - *Visual:* Four empty violet cells in a 2 by 2 grid with row labels Maya / Leo and column labels Corner / Market.
- **s044** So let's stack the shopping lists on top of each other, one row per shopper.
  - *Visual:* Maya's row [4 1 2] and Leo's row [2 3 1] stack into a blue 2 by 3 matrix with brackets.
- **s045** A rectangle of numbers like this is called a matrix. This one has two rows and three columns.
  - *Visual:* Defcard: 'matrix = a rectangle of numbers'; brace under it '3 columns', brace at side '2 rows'.
- **s046** We call it a two by three matrix. Rows first, then columns. Always. ⏸0.8s
  - *Visual:* Label '2 × 3' under it, with 'rows' and 'columns' tags under the 2 and the 3.
- **s047** Let's call it A, for the baskets.
  - *Visual:* A bold blue 'A' label sits to the left: 'A = baskets'.
- **s048** Now stand the prices up, one column per shop.
  - *Visual:* The orange price vectors become columns side by side: Corner [1 3 2], Market [2 2 1]; brackets form a 3 by 2 matrix.
- **s049** Each row is one item, each column is one shop. That makes it three by two. Let's call it B, for the prices.
  - *Visual:* Labels: rows apples / bread / milk, columns Corner / Market; '3 × 2' underneath; bold orange 'B = prices'.
- **s050** Here is the whole rule of matrix multiplication, in one sentence. ⏸0.6s
  - *Visual:* Layout: A on the left, B top-right, the empty result grid bottom-right, aligned so A's rows face the result rows and B's columns sit above the result columns.
- **s051** Each answer cell is a row from the first matrix, dotted with a column from the second. ⏸1.2s
  - *Visual:* Banner: 'answer cell = row of A · column of B'.
- **s052** Top left cell. Maya's row, meets the Corner Shop column.
  - *Visual:* Maya's row lights blue, Corner column lights orange; a warn outline traces from both into the top-left cell.
- **s053** Four times one, plus one times three, plus two times two. Eleven. ⏸0.8s
  - *Visual:* The three pair products appear in a line under the grid: 4 + 3 + 4 = 11; '11' drops into the cell (violet).
- **s054** Top right cell. Maya's row again, but now it meets the Big Market column.
  - *Visual:* Maya's row stays lit; the highlight moves to the Market column.
- **s055** Four times two, plus one times two, plus two times one. Eight, plus two, plus two. Twelve. ⏸0.8s
  - *Visual:* 8 + 2 + 2 = 12 drops into the top-right cell.
- **s056** Bottom left. Leo's row, meets the Corner Shop column.
  - *Visual:* Highlight moves to Leo's row and the Corner column.
- **s057** Two times one, plus three times three, plus one times two. Two, plus nine, plus two. Thirteen. ⏸0.8s
  - *Visual:* 2 + 9 + 2 = 13 drops into the bottom-left cell.
- **s058** And bottom right. Leo's row, meets the Big Market column.
  - *Visual:* Highlight moves to the Market column.
- **s059** Two times two, plus three times two, plus one times one. Four, plus six, plus one. Eleven. ⏸1.2s
  - *Visual:* 4 + 6 + 1 = 11 drops into the bottom-right cell.
- **s060** And there it is. The same four totals we worked out for Maya and Leo, now in one neat table. ⏸1.5s
  - *Visual:* The result grid 11, 12 / 13, 11 glows violet; the cost bar chart from the hook flashes beside it for one beat, then fades.
- **s061** Notice what each cell remembers. The row it sits in tells you which shopper. The column tells you which shop.
  - *Visual:* Hover the top-right cell: thin guide lines run left to 'Maya' and up to 'Market'.
- **s062** So, row two, column one, is always Leo's total at the Corner Shop. ⏸1.0s
  - *Visual:* Label 'row 2, column 1' on the 13 cell; guide lines to 'Leo' and 'Corner'.
- **s063** Here's a trick to picture it. Imagine Maya's row tipping over, and sliding down the shop column, like a key fitting a lock.
  - *Visual:* Animation: Maya's row rotates ninety degrees and slides next to the Corner column; pairs click together, the cell fills.
- **s064** Every cell is just one key, in one lock. ⏸1.0s
  - *Visual:* All four row-column pairs repeat quickly, each lighting its cell.
- **s065** We write the whole thing as A times B. Or just A B, with nothing between them.
  - *Visual:* Formula: A B = [[11, 12], [13, 11]], colours: A blue, B orange, result violet.
- **s066** And here's the formula version, if you want it. The cell in row i, column j, is the sum over k, of A i k times B k j.
  - *Visual:* LaTeX: (AB)_{ij} = Σ_k A_{ik} B_{kj}, each part labelled in plain words beneath it.
- **s067** In plain words: i picks the row, j picks the column, and k walks along the items, apples, bread and milk. The big Greek letter sigma means add them all up. ⏸1.0s
  - *Visual:* Labels under the formula: i = 'which shopper (row)', j = 'which shop (column)', k = 'which item (walks along)', Σ = 'add them all up'.
- **s068** It looks scary, but it is exactly what we just did by hand.
  - *Visual:* The formula shrinks beside the filled grid; a check mark appears.
- **s068a** Try one yourself. Pause the video, and work out what Maya would pay at the Big Market if its bread dropped to one dollar. ⏸2.0s
  - *Visual:* Quiz card: Maya's row [4 1 2] beside the Market column with bread changed 2 → 1 (warn); a pause icon.
- **s068b** Four times two, plus one times one, plus two times one. Eight, plus one, plus two. Eleven. Now it's a tie. Eleven at both shops. ⏸1.0s
  - *Visual:* 8 + 1 + 2 = 11 fills in; the two Maya cells show 11 and 11 with an '=' badge; then the bread price returns to 2.

## The Shape Rule  ·  282 words, ~103 s

- **s069** Now, you can't multiply just any two matrices. The shapes have to fit.
  - *Visual:* Two size labels: '2 × 3' (blue) and '3 × 2' (orange) side by side.
- **s070** Write the shapes next to each other. Two by three, times three by two.
  - *Visual:* '(2 × 3) · (3 × 2)' in large type.
- **s071** The two inside numbers must be the same. Here, both are three. ⏸0.8s
  - *Visual:* The inner 3 and 3 glow warn and join with a bracket labelled 'must match'.
- **s072** Why? Because Maya's row has three items, and each shop column has three prices. Every item needs exactly one price.
  - *Visual:* A row of three item cells meets a column of three price cells; three warn links connect them one to one.
- **s073** Watch what happens if a shop only lists two prices.
  - *Visual:* The price column shrinks to two cells (apples, bread); the milk cell disappears.
- **s074** Maya's milk has nothing to pair with. The dot product can't be finished. ⏸1.0s
  - *Visual:* Maya's milk cell is left hanging; a red outline and a red 'no price!' tag next to it.
- **s075** That's why the inside numbers must match. It isn't a rule someone invented. It's just that every item needs a price.
  - *Visual:* The red cell fades; the full three-price column returns; the 'must match' bracket glows aqua.
- **s076** And the two outside numbers give you the shape of the answer. Two by two. ⏸1.0s
  - *Visual:* The outer 2 and 2 glow violet and drop down to form '→ 2 × 2'.
- **s077** Two shoppers, by two shops. Exactly the shape of our table.
  - *Visual:* The result grid appears under '2 × 2' with row labels and column labels.
- **s078** Here's the general rule. An n by k matrix, times a k by m matrix, gives an n by m matrix.
  - *Visual:* LaTeX: (n × k) · (k × m) → (n × m); k's in warn, n and m in violet.
- **s079** n is how many rows of data you have. m is how many outputs you want. And k is the thing they share, which gets used up in the adding. ⏸1.0s
  - *Visual:* Plain labels: n = 'rows of data', m = 'outputs', k = 'shared, used up by the adding'.
- **s080** You can even count how much work it takes. Each answer cell needs three multiplications, and there are four cells. Twelve multiplications in all.
  - *Visual:* A tally: 4 cells × 3 multiplications = 12, with 12 small dots filling on a grid axis (x 1–4 cells, y 1–3 multiplications).
- **s081** In general, it's rows, times shared, times columns. Remember that number, because it gets very big, very fast. ⏸1.0s
  - *Visual:* Formula 'work = n × k × m' in warn.
- **s082** Let's practise the rule with some shapes. Three by four, times four by five?
  - *Visual:* Shape quiz card: '(3 × 4) · (4 × 5)'.
- **s083** The inside numbers match, so it works. The answer is three by five.
  - *Visual:* Aqua tick; '→ 3 × 5'.
- **s084** Two by three, times two by three?
  - *Visual:* Quiz card: '(2 × 3) · (2 × 3)'.
- **s085** Inside, we have a three and a two. They don't match, so it doesn't work. ⏸1.0s
  - *Visual:* The inner 3 and 2 flash red; red cross.
- **s086** Hold on to that one. It's coming back in a moment.
  - *Visual:* The failed card slides to a 'parking' spot top-right, small.

## Order Matters  ·  152 words, ~55 s

- **s087** With ordinary numbers, three times five is the same as five times three. Order doesn't matter.
  - *Visual:* '3 × 5 = 5 × 3 = 15' with a balance-beam that stays level.
- **s088** With matrices, it usually does. ⏸1.0s
  - *Visual:* The beam tips; 'A B ≠ B A' appears in red.
- **s089** Let's try B times A. Prices first, then baskets.
  - *Visual:* B (orange, 3 × 2) now on the left, A (blue, 2 × 3) on the right.
- **s090** Check the shapes. Three by two, times two by three. The inside numbers are both two, so it does fit.
  - *Visual:* '(3 × 2) · (2 × 3)'; inner 2s glow warn, aqua tick.
- **s091** But the outside numbers say the answer is three by three. A totally different size. ⏸1.0s
  - *Visual:* A 3 × 3 grid assembles: 8, 7, 4 / 16, 9, 8 / 10, 5, 5, beside the 2 × 2 result for comparison.
- **s092** And what does the top left cell mean? The Corner Shop's apple price times Maya's apples, plus the Big Market's apple price times Leo's apples. Eight. A bill that nobody ever pays.
  - *Visual:* The top-left 8 cell is highlighted; its row (apple prices 1, 2) and column (apples: Maya 4, Leo 2) light up; 1×4 + 2×2 = 8; a red '?' tag: 'no meaning here'.
- **s093** The arithmetic works, but the answer means nothing for our shoppers. ⏸1.0s
  - *Visual:* The 3 × 3 grid greys out; the 2 × 2 grid stays violet.
- **s094** Think of it like getting dressed. Socks, then shoes, is fine. Shoes, then socks, is a very different result.
  - *Visual:* Two little sequence strips: sock icon → shoe icon (tick), shoe icon → sock icon (red cross).
- **s095** So in A B, the order carries meaning. Rows of the first meet columns of the second. Swap them, and you're asking a different question. ⏸1.0s
  - *Visual:* 'A B' with A labelled 'rows: shoppers', B labelled 'columns: shops'.

## The Transpose  ·  181 words, ~66 s

- **s096** Remember the shape that didn't fit? It happens all the time in real life.
  - *Visual:* The parked '(2 × 3) · (2 × 3)' card returns to centre.
- **s097** Shops don't write their prices as columns. On a price board, each shop is a row.
  - *Visual:* A price board: rows 'Corner Shop: 1, 3, 2' and 'Big Market: 2, 2, 1', with item headers along the top. Label '2 × 3'.
- **s098** So now we have baskets, two by three, and price boards, two by three. The inside numbers are three and two. Stuck. ⏸0.8s
  - *Visual:* Baskets 2 × 3 (blue) beside board 2 × 3 (orange); inner 3 and 2 flash red.
- **s099** The fix is called the transpose. You flip the table, so its rows become columns.
  - *Visual:* Defcard: 'transpose = flip rows into columns'. The board rotates and reflects along its diagonal: first row becomes first column.
- **s100** The Corner Shop row becomes the Corner Shop column. Same numbers, just standing up.
  - *Visual:* Animation: the Corner row [1 3 2] swings down into a column; then Market does the same.
- **s101** We write it with a small T, up high. B transpose.
  - *Visual:* Notation: board^T, with 'T = transpose' label; shape '2 × 3' becomes '3 × 2'.
- **s102** Now the shapes are two by three, times three by two. The inside numbers match. And we get exactly the same answer as before. ⏸1.0s
  - *Visual:* '(2 × 3) · (3 × 2)' aqua tick; result 11, 12 / 13, 11 appears.
- **s103** Flip it twice, and you're back where you started.
  - *Visual:* Board flips to column form and back to row form; 'T then T = original'.
- **s104** This is not just a tidy trick. Many machine learning libraries store weights the price board way, one row per output.
  - *Visual:* A code-style card: 'outputs = inputs @ W.T' (generic, no library name).
- **s105** So inside the code, you will see the data multiplied by the transpose of the weights, all the time. ⏸1.0s
  - *Visual:* Highlight '.T' in the code card in warn.
- **s106** Whenever the shapes don't fit, don't panic. Check whether one of them just needs a flip.
  - *Visual:* Checklist chip: 'shapes stuck? try a transpose'.

## One Layer, One Multiplication  ·  557 words, ~203 s

- **s107** Now for the big one. What does this have to do with neural networks?
  - *Visual:* Clean frame; a simple network diagram: 3 input dots on the left, 2 output dots on the right, lines between all of them (6 lines).
- **s108** Here's a tiny network layer. Three numbers go in, on the left. Two numbers come out, on the right.
  - *Visual:* Input dots labelled 'input 1, 2, 3'; output dots labelled 'output 1, 2'.
- **s109** Each line carries a weight. A number that says how much that input counts for that output.
  - *Visual:* Each of the six lines gets a small orange weight label.
- **s110** Let's put in Maya's basket. Four, one, two.
  - *Visual:* The input dots fill with 4, 1, 2 (blue).
- **s111** And let's use the shop prices as the weights. The Corner Shop's prices go to output one. The Big Market's go to output two.
  - *Visual:* Lines to output 1 labelled 1, 3, 2; lines to output 2 labelled 2, 2, 1.
- **s112** Each output takes every input, times its weight, and adds them up.
  - *Visual:* Output 1's three lines pulse in turn: 4 × 1, 1 × 3, 2 × 2.
- **s113** That's a dot product. Output one is eleven. Output two is twelve. ⏸1.0s
  - *Visual:* Output dots fill with 11 and 12 (violet).
- **s114** Each output is a little unit called a neuron. And at its core, a neuron is just a dot product. ⏸1.0s
  - *Visual:* Defcard: 'neuron (at its core) = a dot product of inputs and its weights'.
- **s114a** Remember the match idea. A neuron gives a big output when the input lines up with its weights. So each neuron is a little pattern detector. ⏸0.8s
  - *Visual:* The match meter returns beside output 1 (weights 1, 3, 2: bread counts most); it points higher for the bread-heavy row [2 3 1] (13) than for [4 1 2] (11).
- **s115** Now look at the weights. Line them up, one column per neuron. That's our price matrix B. ⏸1.0s
  - *Visual:* The six weight labels fly out of the diagram and assemble into the orange 3 × 2 matrix, columns 'neuron 1', 'neuron 2'.
- **s116** So the whole layer is just one thing. The input row, times the weight matrix.
  - *Visual:* '[4 1 2] · B = [11 12]' with colours.
- **s117** In a real network, the weights aren't shop prices. They are numbers the network learned from data. But the multiplication is identical.
  - *Visual:* B's label changes from 'prices' to 'learned weights'.
- **s118** Real layers also add one extra number to each output, and then bend the result a little, so the network can learn curves, not just straight lines. Those are quick steps after the multiplication. The heavy lifting is the multiplication. ⏸1.0s
  - *Visual:* Pipeline strip: 'multiply' (big, violet) → '+ a number' (small) → 'bend' (small, curve icon).
- **s119** And now the best part. What if we have lots of inputs at once?
  - *Visual:* A queue of rows appears on the left: Maya [4 1 2], Leo [2 3 1], and a new shopper Sam [1 2 3].
- **s120** Say a third shopper, Sam, buys one apple, two loaves, and three cartons of milk.
  - *Visual:* Sam's row is labelled; item headers above.
- **s121** Stack all three rows into one data matrix. Three by three.
  - *Visual:* The rows stack into a blue 3 × 3 matrix labelled 'batch'.
- **s122** Then slide the whole batch across the weight matrix in one go.
  - *Visual:* The batch slides across B; as each row passes, each row-column pair lights and its result cell fills.
- **s123** Every row meets every column. Out comes a three by two answer. Every shopper, at every shop, all at once. ⏸1.0s
  - *Visual:* Result 11, 12 / 13, 11 / 13, 9 assembles in violet; '(3 × 3) · (3 × 2) → 3 × 2'.
- **s124** Sam pays thirteen at the Corner Shop, and only nine at the Big Market.
  - *Visual:* Sam's row in the result highlights: 13 and 9; the 9 gets a tick.
- **s125** In machine learning, that stack of rows is called a batch. And pushing a whole batch through a layer is one matrix multiplication. ⏸1.0s
  - *Visual:* Label 'batch → layer = one matrix multiplication'.
- **s126** Now let's scale it up. Picture small black and white photos of handwritten digits, twenty eight by twenty eight pixels.
  - *Visual:* A 28 × 28 pixel grid on axes (x 'pixel column' 0–28, y 'pixel row' 0–28, ticks every 7) showing a hand-drawn digit shape (illustration).
- **s127** That's seven hundred and eighty four brightness values per photo. Each photo becomes one long row.
  - *Visual:* The pixel grid unrolls into a single long row; counter '784 numbers'.
- **s128** Take a batch of sixty four photos. That's a sixty four by seven hundred eighty four matrix.
  - *Visual:* Rows stack into a tall blue block labelled '64 × 784'.
- **s129** Send it through a layer with one hundred and twenty eight neurons. The weight matrix is seven hundred eighty four by one hundred twenty eight.
  - *Visual:* Orange block labelled '784 × 128' beside it; inner 784s glow warn.
- **s130** The inside numbers match, and the answer is sixty four by one hundred twenty eight. One hundred twenty eight outputs, for every photo. ⏸1.0s
  - *Visual:* Violet result block '64 × 128' appears; aqua tick.
- **s131** And the work? Rows, times shared, times columns. That's over six million multiplications, for one layer, on one small batch. ⏸1.5s
  - *Visual:* Counter climbs fast to 6,422,528 (64 × 784 × 128).
- **s132** Big AI models have many layers, far wider than this, and see huge batches. The numbers become astronomical.
  - *Visual:* A stack of many layer blocks recedes into the distance (shape only).
- **s132a** And layers chain together. The answer from one layer becomes the input rows of the next, and the same shape rule checks every link.
  - *Visual:* Chain of blocks: '64 × 784' → '784 × 128' → '64 × 128' → next block; inner numbers at each link glow warn.
- **s132b** Our sixty four by one hundred twenty eight answer, times a next weight matrix of one hundred twenty eight by ten, gives sixty four by ten. Ten scores for every photo, one for each digit from zero to nine. ⏸1.0s
  - *Visual:* '(64 × 128) · (128 × 10) → 64 × 10'; one row of the result shown as 10 bars on axes (x 'digit' 0–9, y 'score'), illustration.

## Built for Speed  ·  181 words, ~66 s

- **s133** So how can a computer possibly keep up?
  - *Visual:* The giant counter from the last chapter shrinks to a corner.
- **s134** Look back at our four answer cells. Did Maya's total need Leo's total first?
  - *Visual:* The 2 × 2 result grid; arrows between cells, each crossed out.
- **s135** No. Every cell only needs its own row and its own column. No cell waits for any other. ⏸1.0s
  - *Visual:* Each cell links only to its own row and column; the four cells are separated by gaps.
- **s136** That means all the cells can be worked out at the same time.
  - *Visual:* Four small worker icons, one per cell, all working at once; a timer shows '1 step' instead of '4 steps'.
- **s137** A normal processor has a handful of powerful cores, a bit like a few brilliant chefs.
  - *Visual:* Left side: a kitchen with 8 large chef tokens (circles with hats).
- **s138** A graphics chip has thousands of simpler cores. More like a stadium full of people who can each do one quick multiplication.
  - *Visual:* Right side: a dense grid of thousands of tiny dots (shape only), labelled 'graphics chip'.
- **s139** For matrix multiplication, the stadium wins. Hand every person one cell, and the whole table fills in together. ⏸1.0s
  - *Visual:* Bar chart on axes (y 'cells done per tick', x 'chip'): short bar 'few cores' vs tall bar 'thousands of cores' (labelled 'illustration').
- **s140** Modern AI chips go one step further. They have special circuits that multiply a whole small block of a matrix in a single step.
  - *Visual:* A small block of a matrix (4 × 4 tile) lights up all at once, then the next tile, marching across a big matrix.
- **s141** A big matrix gets cut into tiles, and the tiles stream through those circuits, like cars through a row of toll booths.
  - *Visual:* The big matrix splits into tiles that flow through a row of booth rectangles and assemble into the result.
- **s142** So the hardware isn't built for AI in some mysterious way. It's built to do this one operation, row meets column, as fast as physics allows. ⏸1.0s
  - *Visual:* Caption under the chip outline: 'built for row · column'.

## Where You'll Use It  ·  232 words, ~84 s

- **s143** Once you see a row meeting a column, you start seeing it everywhere.
  - *Visual:* Four tiles: Machine Learning, Data Science, Finance, Computer Science.
- **s144** In machine learning, it's every layer, just like we saw. Data rows, times weights, one batch at a time.
  - *Visual:* ML tile expands: batch block × weight block → output block.
- **s145** In data science, think of a movie streaming app. Each user is a row of tastes, say how much they like action, comedy and drama.
  - *Visual:* DS tile: a user row [action, comedy, drama] with three blue numbers (illustration).
- **s146** Each film is a column describing how much action, comedy and drama it has.
  - *Visual:* Film columns in orange beside it.
- **s147** One multiplication scores every user against every film. The highest score in your row is what gets recommended to you. ⏸1.0s
  - *Visual:* Result grid users × films; the top cell in one row glows violet with 'recommended'.
- **s148** It's Maya and the shops again. A user is a shopping list, a film is a shop, and the score is the total.
  - *Visual:* Small side-by-side mapping: user ↔ basket, film ↔ shop, score ↔ total.
- **s149** In finance, swap apples and bread for shares in companies. Each person's row says how many shares they own.
  - *Visual:* Finance tile: holdings rows for two people across three stocks (generic 'stock 1, 2, 3').
- **s150** Each column is the share prices on a different day. Multiply, and you get every person's portfolio value, on every day, in one go. ⏸1.0s
  - *Visual:* Price columns 'Monday', 'Tuesday'; result grid persons × days (illustration).
- **s151** In computer science, think of a video game. Every corner of a three D model is a row of three numbers, its position.
  - *Visual:* CS tile: a simple wireframe cube on x, y, z axes with corner points; one corner's row [x y z].
- **s152** Multiply all those rows by one small three by three matrix, and the whole model turns at once. ⏸1.0s
  - *Visual:* All corner rows × a 3 × 3 rotation matrix → the cube rotates smoothly.
- **s153** This is why video games could draw rich three D worlds long before AI was popular. The same chips, doing the same operation.
  - *Visual:* The graphics-chip dot grid returns briefly beside the rotating cube.
- **s154** Different worlds. Same move. Rows of things, meeting columns of weights. ⏸1.0s
  - *Visual:* All four tiles light at once, each showing a small row × column icon.

## Common Mistakes  ·  230 words, ~84 s

- **s155** Let's look at the mistakes almost every beginner makes.
  - *Visual:* Title: 'Common mistakes' with three empty red-numbered slots.
- **s156** Mistake one. Multiplying cell by cell.
  - *Visual:* Slot 1 fills: 'cell by cell ≠ matrix multiplication'.
- **s157** It's tempting to just multiply the numbers that sit in the same position. Maya's four apples, times the Corner Shop's one dollar, and so on.
  - *Visual:* Maya's row [4 1 2] above the Corner board row [1 3 2]; straight-down arrows give [4 3 4].
- **s158** You get four, three, four. Three separate costs, never added up. That isn't Maya's total. ⏸1.0s
  - *Visual:* [4 3 4] in red; the correct '11' in violet beside it with 'add them up'.
- **s159** Cell by cell multiplication is a real operation with its own uses, but it is a different one. In a lot of code, a star symbol means cell by cell, while matrix multiplication gets its own symbol, often an at sign. ⏸1.0s
  - *Visual:* Code card: 'a * b → cell by cell'  vs  'a @ b → matrix multiplication' (generic).
- **s160** Mistake two. Ignoring the shapes.
  - *Visual:* Slot 2 fills: 'check the shapes first'.
- **s161** Before you calculate anything, write the shapes side by side. Inside numbers must match. Outside numbers give the answer.
  - *Visual:* '(2 × 3) · (3 × 2) → 2 × 2' with inner in warn, outer in violet.
- **s162** A huge share of bugs in machine learning code turn out to be shape errors. That's a rule of thumb, not a statistic, but checking the shapes first will save you hours. ⏸1.0s
  - *Visual:* A red error banner 'shapes do not match' fades in and is replaced by an aqua tick after the check (generic, no library names).
- **s163** Mistake three. Assuming the order doesn't matter.
  - *Visual:* Slot 3 fills: 'A B is not B A'.
- **s164** A times B gave us a two by two table of totals. B times A gave a three by three table of nonsense.
  - *Visual:* The 2 × 2 (violet) and 3 × 3 (grey) results side by side.
- **s165** When you write the multiplication, say out loud what the rows are and what the columns are. If the sentence doesn't make sense, the order is wrong. ⏸1.0s
  - *Visual:* Speech-bubble: 'rows = shoppers, columns = shops' with a tick.
- **s166** And a bonus one. Thinking matrix multiplication is something mysterious. It's not. Every single cell is one dot product. Nothing more. ⏸1.0s
  - *Visual:* One cell of the result zooms large and shows 4×1 + 1×3 + 2×2 = 11 inside it.

## Recipe  ·  104 words, ~38 s

- **s167** So here's the recipe for multiplying any two matrices.
  - *Visual:* Recipe card appears with five numbered slots.
- **s168** One. Check the shapes. Write them side by side. The inside numbers must match.
  - *Visual:* Step 1 (warn): 'Check the shapes' / 'inside numbers must match'.
- **s169** Two. Read the answer's shape from the outside numbers.
  - *Visual:* Step 2 (violet): 'Read the answer's shape' / 'outside numbers: rows × columns'.
- **s170** Three. For each answer cell, take its row from the first matrix and its column from the second.
  - *Visual:* Step 3 (blue/orange): 'Row meets column' / 'row i of the first, column j of the second'.
- **s171** Four. Multiply the matching pairs, and add them all up. That number goes in the cell.
  - *Visual:* Step 4 (violet): 'Multiply pairs, add up' / 'one dot product per cell'.
- **s172** Five. Keep the order. And if the shapes don't fit, check whether one table just needs a transpose. ⏸1.0s
  - *Visual:* Step 5 (aqua): 'Keep the order' / 'stuck? try a transpose'.
- **s173** Every cell is one row meeting one column. That's all it is, even inside the biggest AI on the planet. ⏸2.0s
  - *Visual:* The recipe card dims; one glowing row slides across one glowing column, and a single violet cell lights.

## Subscribe  ·  52 words, ~19 s

- **s174** Look around your world, and notice how many things are really a list of amounts, meeting a list of prices or weights. A receipt. A recipe. A playlist that knows your taste. ⏸0.6s
  - *Visual:* Four everyday cards: a receipt, a recipe card, a playlist, a game character, each stamped with a tiny row × column icon.
- **s175** If this lesson made things clear for you, please subscribe to Math Lab TV, so we can keep building together. ⏸0.8s
  - *Visual:* Logo + red SUBSCRIBE button; a cursor clicks it; it turns grey 'SUBSCRIBED ✓'; 'so we can keep building together' appears.

## Next Time  ·  78 words, ~28 s

- **s176** But here's a puzzle for next time.
  - *Visual:* Small logo top-centre; puzzle icon.
- **s177** Today, we knew the prices, and worked out the totals.
  - *Visual:* Arrow: 'prices' → 'totals' (left to right).
- **s178** But in machine learning, nobody hands you the weights. All you get is a pile of receipts.
  - *Visual:* The prices column turns into question marks; a pile of receipts with totals appears.
- **s179** So how do you work backwards, from lots of receipts, to the prices that best explain them? That's how a model learns. And it starts with drawing the best straight line through your data. Linear regression. ⏸1.0s
  - *Visual:* The arrow reverses: 'totals' → '? prices'; a scatter of dots on axes with a line fitting through them; 'next: Linear Regression' chip under the logo.
- **s180** I will see you in the next video. ⏸2.0s
  - *Visual:* Logo + next chip hold.

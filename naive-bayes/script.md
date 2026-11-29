# How Spam Filters Work: Naive Bayes Explained

203 segments · 3252 words · est. 21.5 min (voice ≈165 wpm + 107 s pauses) · target 20–30 min


## The Email That Vanished  ·  145 words, ~53 s

- **s001** Monday morning. Your boss sends the whole team a short email.
  - *Visual:* Illustration sticker: an office worker at a laptop, coffee in hand; chip 'illustration'. An email card slides in.
- **s002** Urgent. Free lunch at the team meeting. Twelve o'clock. ⏸0.6s
  - *Visual:* Email card text: 'URGENT: free lunch at the team meeting, 12:00'. The words URGENT, free, meeting get thin underlines.
- **s003** Everyone shows up. Except you.
  - *Visual:* Row of 8 chair icons at a table fill with people; one chair stays empty, tinted red.
- **s004** Because that email never reached your inbox. It went straight to your spam folder. ⏸0.8s
  - *Visual:* The email card slides from 'Inbox' into a folder labelled 'Spam'; folder count ticks 41 → 42.
- **s005** Nobody wrote a rule that said: block emails from your boss.
  - *Visual:* A rule card 'block: boss' appears, then a red chip 'no such rule' beside it.
- **s006** The filter decided on its own. It looked at the words, did a little arithmetic, and came out at about fifty-six percent spam. ⏸1.0s
  - *Visual:* A spam-meter speedometer (0% to 100%) swings and settles at 56%, just past the 50% line.
- **s007** Fifty-six percent. Barely over half. But over half is enough to send it to the spam folder.
  - *Visual:* The 50% mark on the meter glows warn; arrow from the needle to the Spam folder.
- **s008** Today, we're going to do that arithmetic ourselves, step by step, with real counts.
  - *Visual:* Three word tiles URGENT · FREE · MEETING drop onto a table with two columns 'spam' and 'real'.
- **s009** We'll see exactly why the filter got it wrong, and how to fix it.
  - *Visual:* Meter needle swings back below the bar; chip 'fixed'.
- **s010** It's one of the methods that made early spam filters really work, and it's still one of the fastest tools in machine learning.
  - *Visual:* Timeline axis with a marker 'early spam filters' and a marker 'today'; a ML chip.
- **s011** It's called Naive Bayes. ⏸1.0s
  - *Visual:* Title card: 'NAIVE BAYES' / 'how spam filters decide'.

## Welcome  ·  57 words, ~21 s

- **s012** Welcome to Math Lab TV. Where math is something you can see. ⏸0.7s
  - *Visual:* Logo (violet rounded square with a green bell curve) + MATH LAB TV + tagline 'where math is something you can see'.
- **s013** Today you will learn how every word in an email becomes a piece of evidence.
  - *Visual:* Big ① + mini email whose words each nudge a small needle + caption 'words as evidence'; small logo top-right.
- **s014** You will see the one naive assumption that makes it all work, and why it's wrong.
  - *Visual:* Big ② + two word tiles joined by a chain that snaps + caption 'the naive assumption'.
- **s015** And you will classify a real email yourself, all the way to the answer. ⏸0.6s
  - *Visual:* Big ③ + mini meter settling + caption 'one email, start to finish'.

## Words Are Evidence  ·  231 words, ~84 s

- **s016** At the end of our confusion matrix video, I left you with a puzzle.
  - *Visual:* Card cue (top-right): 'The Confusion Matrix Explained'. Chip 'from: The Confusion Matrix'.
- **s017** We had a spam filter that was right about ninety-six times out of a hundred. That video is in the card at the top.
  - *Visual:* Mini 2×2 spam grid 270 · 30 · 10 · 690 with precision ≈ 96% in violet.
- **s018** But how does a filter decide, in the first place, that an email is spam? ⏸0.6s
  - *Visual:* Question chip 'how does it decide?' under the grid.
- **s019** Think about how you decide. You glance at the email, and certain words jump out at you.
  - *Visual:* Email card fades in; eye icon; three words light up one after another.
- **s020** Free. Winner. Claim your prize. Click here.
  - *Visual:* Word tiles FREE · WINNER · CLAIM YOUR PRIZE · CLICK HERE pop onto the email (fade, no bounce).
- **s021** None of those words proves anything. Your friend can write free. Your bank can write urgent.
  - *Visual:* Two real-looking emails: a friend's note with 'free' and a bank notice with 'urgent'; both tagged 'real'.
- **s022** But each word shifts your suspicion a little. Some push toward spam. Some push away from it.
  - *Visual:* A needle on a horizontal axis 'not spam ← → spam'; word tiles push it left or right.
- **s023** That is the whole idea. Every word is a clue. A piece of evidence. ⏸0.8s
  - *Visual:* Heading 'every word is evidence' in warn.
- **s024** And there is one more thing you know before you read a single word: how much spam you usually get.
  - *Visual:* Inbox bar: 3 of 10 envelopes tinted orange. Label 'before reading: how common is spam?'
- **s025** If almost nothing in your inbox is spam, even a suspicious word shouldn't convince you too quickly.
  - *Visual:* Inbox bar with 1 of 100 orange; needle barely moves on a suspicious word.
- **s026** In our Bayes video, a positive test for a rare condition meant only about a one in twelve chance, because the condition was so rare. The same idea applies here.
  - *Visual:* Card cue: 'Bayes' Theorem Explained Simply'. Mini 1,000-dot grid: 9 orange vs 99 blue, '1 in 12'.
- **s027** That starting belief has a name. The prior. What you believe before you look at the evidence. ⏸1.0s
  - *Visual:* Definition card: 'PRIOR = what you believe before the evidence'.
- **s028** So a spam filter has two jobs. Start from the prior. Then let every word push the needle, one word at a time. ⏸0.6s
  - *Visual:* Two-step strip: '① start at the prior' → '② each word pushes the needle'.

## The Training Inbox  ·  290 words, ~105 s

- **s029** To learn which words are clues, a filter needs examples.
  - *Visual:* An empty bar chart frame with y-axis 'number of emails' 0–700.
- **s030** So imagine we collect one thousand old emails, and a person labels each one: spam, or real.
  - *Visual:* 1,000 small envelope dots fill a 40 × 25 grid; a stamp labels them.
- **s031** Three hundred of them are spam. Seven hundred are real.
  - *Visual:* Dots sort into two bars: spam 300 (orange), real 700 (blue), with ticks every 100.
- **s032** That's the same mix as the spam filter in our confusion matrix video. Three spam emails in every ten.
  - *Visual:* Chip '3 in 10 are spam' in warn.
- **s033** That gives us our prior. Before reading a single word, the chance that an email is spam is three in ten. Thirty percent. ⏸0.8s
  - *Visual:* Prior meter at 30%. Formula in Inter: '300 / 1,000 = 30%'.
- **s034** Now, to keep this clear, our filter will watch just four words. Real filters watch thousands, but the arithmetic is exactly the same.
  - *Visual:* Four word chips: free · winner · urgent · meeting. Small note 'real filters: thousands of words'.
- **s035** For each word, we count how many emails in each pile contain it.
  - *Visual:* Table header: word | in spam (of 300) | in real (of 700).
- **s036** Free shows up in one hundred and fifty of the three hundred spam emails. That's half of them.
  - *Visual:* Row 'free': 150 of 300 → 1/2. A half-filled orange bar.
- **s037** And in only thirty-five of the seven hundred real ones. That's one in twenty.
  - *Visual:* Same row: 35 of 700 → 1/20. A thin blue bar.
- **s038** Winner. Sixty of the spam emails, that's one in five. And just seven real emails, one in a hundred.
  - *Visual:* Row 'winner': 60/300 = 1/5 · 7/700 = 1/100.
- **s039** Urgent. Ninety spam emails, three in ten. And seventy real ones, one in ten.
  - *Visual:* Row 'urgent': 90/300 = 3/10 · 70/700 = 1/10.
- **s040** And meeting. Only six spam emails, one in fifty. But one hundred and forty real ones. One in five. ⏸0.8s
  - *Visual:* Row 'meeting': 6/300 = 1/50 · 140/700 = 1/5. Bars flip: blue longer than orange.
- **s041** These fractions have a name too. They're called likelihoods. How likely is this word, if the email is spam? And how likely, if it's real? ⏸1.0s
  - *Visual:* Definition card: 'LIKELIHOOD = how often the word shows up in that pile'. Notation P(free | spam) = 1/2 with plain-word label 'chance of free, given spam'.
- **s042** That little vertical bar is read as given. So this reads: the chance of seeing free, given that the email is spam.
  - *Visual:* The '|' glyph gets an underline and a tag 'given'.
- **s043** Watch out for one thing here. Free is in half the spam. That does not mean half the emails with free are spam. Those are different questions. ⏸1.2s
  - *Visual:* Two chips side by side: 'free, given spam = 1/2' vs 'spam, given free = ?' with a red '≠' chip between them.
- **s044** The second one is the question we actually care about. And to answer it, we need Bayes.
  - *Visual:* The '?' chip highlights in violet.

## One Word: Free  ·  145 words, ~53 s

- **s045** Let's start small. An email arrives, and the only word our filter recognises is: free.
  - *Visual:* Email card with only FREE highlighted; other words greyed.
- **s046** We could reach for the Bayes formula, but there's an easier way. We just count.
  - *Visual:* Formula card ghosted in the corner; a counting chip takes the stage.
- **s047** Go back to our thousand emails. Which of them contain the word free?
  - *Visual:* The 1,000 envelope grid returns; everything dims.
- **s048** From the spam pile, one hundred and fifty.
  - *Visual:* 150 orange dots light up.
- **s049** From the real pile, thirty-five.
  - *Visual:* 35 blue dots light up.
- **s050** So, one hundred and eighty-five emails contain free. One hundred and fifty of them are spam.
  - *Visual:* The 185 lit dots slide together into one block; '150 + 35 = 185'.
- **s051** One hundred and fifty out of one hundred and eighty-five. That's about eighty-one percent. ⏸1.2s
  - *Visual:* Fraction 150 / 185 ≈ 81% in violet; meter swings from 30% to 81%.
- **s052** One word moved us from thirty percent all the way to eighty-one.
  - *Visual:* Arrow on the meter: 30% → 81%.
- **s053** This is exactly what we did in our Bayes video. Nine people who were really sick, against ninety-nine false alarms. Here, one hundred and fifty spam emails against thirty-five real ones. ⏸0.8s
  - *Visual:* Side by side: '9 vs 99 → 1 in 12' and '150 vs 35 → 81%'. Chip 'same idea'.
- **s054** Now let's look at that same step in a way that will scale to many words.
  - *Visual:* Transition: the two blocks shrink into two tallies labelled 'spam' and 'real'.

## Each Word Moves the Needle  ·  200 words, ~73 s

- **s055** Instead of a percentage, let's keep score as odds. Spam against real.
  - *Visual:* Two tally columns: 'spam' (orange) and 'real' (blue), on a shared y-axis 'weight'.
- **s056** Before any words, the odds are three hundred to seven hundred. Or simply: three to seven.
  - *Visual:* Tallies: 300 vs 700 → '3 : 7'. A balance beam tilts toward real.
- **s057** Now, how much more common is free in spam than in real email?
  - *Visual:* Two fractions: 1/2 (spam) and 1/20 (real).
- **s058** Half, versus one in twenty. That's ten times more common in spam. ⏸0.8s
  - *Visual:* 1/2 ÷ 1/20 = 10. Label 'likelihood ratio = 10'.
- **s059** This number is the strength of the clue. It's called the likelihood ratio.
  - *Visual:* Definition card: 'LIKELIHOOD RATIO = how many times more common in spam than in real'.
- **s060** And here is the rule. To update the odds, multiply them by the strength of the clue. ⏸0.8s
  - *Visual:* Rule card in warn: 'new odds = old odds × clue strength'.
- **s061** Three to seven, times ten, is thirty to seven.
  - *Visual:* 3 : 7 × 10 = 30 : 7. The beam tips toward spam.
- **s062** And thirty out of thirty-seven is, again, about eighty-one percent. The same answer we got by counting. ⏸1.0s
  - *Visual:* 30 / (30 + 7) ≈ 81%. Check mark beside the earlier 150/185.
- **s063** A clue strength above one pushes toward spam. Below one pushes toward real. Exactly one changes nothing.
  - *Visual:* Number line of clue strengths: 1/10, 1, 3, 10, 20; left side blue 'pushes to real', right side orange 'pushes to spam'.
- **s064** So let's give each of our four words its strength.
  - *Visual:* Table of the four words returns, with a new column 'strength'.
- **s065** The word free gets ten. Winner, one fifth against one hundredth. That's twenty.
  - *Visual:* free ×10, winner ×20 fill in.
- **s066** Urgent, three in ten against one in ten. That's three.
  - *Visual:* urgent ×3.
- **s067** And meeting, one in fifty against one in five. That's one tenth. Meeting pushes away from spam, ten times over. ⏸1.0s
  - *Visual:* meeting ×1/10, in blue.
- **s068** So now every word is a little lever. Winner pushes hard toward spam. Meeting pushes just as hard back toward real.
  - *Visual:* Four levers on a needle gauge, each labelled with its strength.

## Two Words and a Wall  ·  158 words, ~57 s

- **s069** But real emails have more than one word. So what do we do with two?
  - *Visual:* Email card with FREE and WINNER both highlighted.
- **s070** The honest answer would be: count again. Find the emails that contain both free and winner.
  - *Visual:* Venn-style tallies: 'free' circle and 'winner' circle, overlap highlighted.
- **s071** In our training inbox, fifty-four spam emails contain both. And just two real ones.
  - *Visual:* Overlap count: spam 54 · real 2.
- **s072** Fifty-four out of fifty-six. About ninety-six percent spam. ⏸0.6s
  - *Visual:* 54 / 56 ≈ 96% in violet.
- **s073** That worked. But look how small the numbers got. Two real emails. That's barely anything to go on.
  - *Visual:* The '2' gets a red chip 'tiny sample'.
- **s074** Now try three words. Our boss's email: urgent, free, and meeting, all together.
  - *Visual:* Three overlapping circles: urgent, free, meeting.
- **s075** Out of our thousand emails, exactly one spam email contains all three. And exactly one real email.
  - *Visual:* Centre overlap: spam 1 · real 1.
- **s076** One against one. Fifty-fifty. But you would never trust a decision built on two emails. ⏸0.8s
  - *Visual:* Meter at 50% with a red chip 'built on 2 emails'.
- **s077** And a real email doesn't have three words. It has fifty, or two hundred.
  - *Visual:* Email card grows into a long paragraph, dozens of words highlighted.
- **s078** Almost no email in your training pile will match that exact combination. The count is zero, nearly every time. ⏸1.2s
  - *Visual:* Counter drops to 0 for both piles; a wall graphic slides in labelled 'no data'.
- **s079** To get past this wall, we need a shortcut.
  - *Visual:* A dashed arrow curves over the wall, labelled 'shortcut?'.

## The Naive Assumption  ·  214 words, ~78 s

- **s080** Here's the shortcut. We pretend that, inside each pile, the words have nothing to do with each other.
  - *Visual:* Spam pile and real pile, each with word tiles drifting separately.
- **s081** In other words, knowing that a spam email says free tells you nothing about whether it also says winner.
  - *Visual:* Two separate dice-like tiles labelled 'free?' and 'winner?' rolled independently.
- **s082** This is called independence. Like two coin flips. The first flip tells you nothing about the second.
  - *Visual:* Two coins flip side by side; caption 'independent: one tells you nothing about the other'.
- **s083** And when things are independent, you can multiply their chances. ⏸0.8s
  - *Visual:* Rule chip: 'independent → multiply'. 1/2 × 1/2 = 1/4 for two heads.
- **s084** So instead of counting emails with every word combination, we only need each word's count on its own, and we multiply.
  - *Visual:* Three single-word bars × × → a product box.
- **s085** That's the whole trick. And it's also why the method is called naive. ⏸1.0s
  - *Visual:* Title chip: 'NAIVE = assumes the words are independent'.
- **s086** Because it's not true. ⏸0.8s
  - *Visual:* Red chip beside it: 'not true'.
- **s087** Spam emails that say free very often say winner too. Real emails that say meeting very often say tomorrow, or agenda.
  - *Visual:* Word pairs linked with lines: free–winner, meeting–agenda.
- **s088** Words travel in groups. Everyone knows it. Naive Bayes ignores it on purpose. ⏸1.0s
  - *Visual:* The link lines fade; the tiles stand alone again. Chip 'ignored on purpose'.
- **s089** Hold on to that, because later we'll see what this costs us, and why the method works anyway.
  - *Visual:* Small bookmark chip 'come back to this'.
- **s090** Put the two ideas together, and you get the full rule.
  - *Visual:* Formula card assembles.
- **s091** Spam score: the prior for spam, times each word's likelihood in spam.
  - *Visual:* LaTeX: score(spam) = P(spam) × P(w₁|spam) × P(w₂|spam) × …; labels under each part: 'prior', 'word 1, given spam', 'word 2, given spam'.
- **s092** Real score: the prior for real, times each word's likelihood in real email.
  - *Visual:* LaTeX: score(real) = P(real) × P(w₁|real) × P(w₂|real) × …
- **s093** Then compare the two. Whichever score is bigger wins. And the chance of spam is the spam score, divided by both scores added together. ⏸1.2s
  - *Visual:* P(spam | words) = score(spam) / (score(spam) + score(real)), answer in violet.

## Classifying the Boss's Email  ·  329 words, ~120 s

- **s094** Now let's run the boss's email through this, all the way.
  - *Visual:* Email card returns: 'URGENT: free lunch at the team meeting, 12:00'.
- **s095** The filter only knows our four words. Lunch, team, and twelve o'clock are just ignored. So the evidence is: urgent, free, and meeting.
  - *Visual:* Unknown words grey out; three tiles lift off the email: URGENT, FREE, MEETING.
- **s096** To make the numbers easy to see, let's imagine ten thousand emails arriving with the same three in ten spam mix.
  - *Visual:* Two tallies on a y-axis 0–7,000: spam 3,000 (orange), real 7,000 (blue). Chip 'imagine 10,000 emails'.
- **s097** That's three thousand spam, and seven thousand real. ⏸0.6s
  - *Visual:* Tallies labelled 3,000 and 7,000.
- **s098** First word. Urgent.
  - *Visual:* URGENT tile drops toward the tallies.
- **s099** Three in ten spam emails say urgent. Three in ten of three thousand is nine hundred.
  - *Visual:* Spam tally shrinks 3,000 → 900; '× 3/10'.
- **s100** One in ten real emails say urgent. One in ten of seven thousand is seven hundred.
  - *Visual:* Real tally shrinks 7,000 → 700; '× 1/10'. Needle swings toward spam.
- **s101** Nine hundred against seven hundred. The needle has crossed the middle, just, toward spam. ⏸0.8s
  - *Visual:* Meter at 56%; beam tilts slightly to spam.
- **s102** Second word. Free.
  - *Visual:* FREE tile drops.
- **s103** Half of all spam emails say free. Half of nine hundred is four hundred and fifty.
  - *Visual:* Spam tally 900 → 450; '× 1/2'.
- **s104** One in twenty real emails says free. One twentieth of seven hundred is thirty-five.
  - *Visual:* Real tally 700 → 35; '× 1/20'. A y-axis rescale (zoom) so both bars stay visible.
- **s105** Four hundred and fifty against thirty-five. Now it looks very much like spam. About ninety-three percent. ⏸1.0s
  - *Visual:* Needle swings to 93%.
- **s106** Third word. Meeting.
  - *Visual:* MEETING tile drops; the needle trembles.
- **s107** Only one in fifty spam emails mentions a meeting. One fiftieth of four hundred and fifty is nine.
  - *Visual:* Spam tally 450 → 9; '× 1/50'.
- **s108** But one in five real emails does. One fifth of thirty-five is seven.
  - *Visual:* Real tally 35 → 7; '× 1/5'. Needle swings back hard.
- **s109** Nine against seven. ⏸1.0s
  - *Visual:* Final tallies: 9 vs 7, big numbers.
- **s110** So out of every ten thousand emails, the filter expects about nine spam emails and seven real emails that look like this one.
  - *Visual:* Caption: 'per 10,000 emails: 9 spam · 7 real with these three words'.
- **s111** Nine out of sixteen. That's fifty-six and a quarter percent spam. ⏸1.5s
  - *Visual:* 9 / (9 + 7) = 9/16 = 56.25% in violet; meter settles at 56%.
- **s112** There's the number from the start of the video. Fifty-six percent. Now you've seen exactly where it comes from.
  - *Visual:* Hook's meter image flashes back beside it; check mark.
- **s113** We can trace the same walk with odds. Start at three to seven. Urgent multiplies by three: nine to seven.
  - *Visual:* Odds track on a horizontal axis: 3:7 → ×3 → 9:7.
- **s114** The word free multiplies by ten: ninety to seven. The word meeting divides by ten: back to nine to seven.
  - *Visual:* 90:7 → ×1/10 → 9:7. The needle path is drawn as a zig-zag line on the meter.
- **s115** Same answer, two ways. The order of the words doesn't matter. Multiplication doesn't care about order. ⏸1.0s
  - *Visual:* Tiles shuffle order: MEETING · URGENT · FREE → same 9:7.
- **s116** Look at what happened. Free and meeting cancelled each other out completely. The email was left with just urgent, and the prior. ⏸1.2s
  - *Visual:* FREE ×10 and MEETING ×1/10 slide together and vanish: '10 × 1/10 = 1'. Remaining: '3:7 × 3'.

## Where to Draw the Line  ·  188 words, ~68 s

- **s117** Fifty-six percent. So, spam or not spam?
  - *Visual:* Meter at 56% with a vertical line at 50% labelled 'cut-off'.
- **s118** Our filter used the simplest rule. Over fifty percent goes to the spam folder.
  - *Visual:* Rule chip 'over 50% → spam'. The email slides into Spam.
- **s119** That's how you missed lunch. ⏸0.8s
  - *Visual:* Empty chair icon returns, tinted red.
- **s120** But fifty percent isn't a law of nature. It's a choice. And in our confusion matrix video, we saw which mistake hurts more for a spam filter.
  - *Visual:* Card cue: 'The Confusion Matrix Explained'. Mini grid with the false-positive box highlighted in orange.
- **s121** A spam email in your inbox is a small annoyance. You delete it.
  - *Visual:* Missed spam envelope with a small bin icon: 'annoying'.
- **s122** A real email in your spam folder might be a job offer, a bill, or your boss telling you about lunch.
  - *Visual:* Three real envelopes tumbling into Spam: 'costly'.
- **s123** So most filters raise the bar. Say, only send it to spam if the filter is at least ninety percent sure. ⏸0.8s
  - *Visual:* Cut-off line slides from 50% to 90% on the meter.
- **s124** In odds, ninety percent means nine to one.
  - *Visual:* Chip: '90% = 9 : 1'.
- **s125** Our boss's email is at nine to seven. Nowhere near nine to one. It stays in the inbox. ⏸1.0s
  - *Visual:* 9:7 marker sits well left of the 9:1 line; email slides back to Inbox with a check.
- **s126** Now compare an email that says: free, winner, urgent.
  - *Visual:* New email card: 'FREE gift! You're a WINNER. URGENT: reply today.'
- **s127** Three to seven, times ten, times twenty, times three. That's eighteen hundred to seven.
  - *Visual:* 3:7 × 10 × 20 × 3 = 1,800 : 7 builds step by step.
- **s128** About ninety-nine point six percent. Way over the bar. Spam folder. ⏸1.0s
  - *Visual:* Meter slams to 99.6%; email drops into Spam.
- **s129** Same arithmetic, same filter. One email stays, one goes. The only thing we changed was where we drew the line. ⏸1.0s
  - *Visual:* Two emails side by side with their meters: 56% (inbox) and 99.6% (spam), cut-off at 90%.

## Why Computers Add Instead  ·  308 words, ~112 s

- **s130** There's a practical problem we've been hiding.
  - *Visual:* A longer email scrolls in.
- **s131** Our email had three words. A real one might have two hundred.
  - *Visual:* Word counter ticks to 200.
- **s132** Most words are rare, so each likelihood is small. Say one in a hundred.
  - *Visual:* A row of 200 small fractions '1/100' stretches across.
- **s133** Multiply two hundred of those together, and you get a number with about four hundred zeros after the decimal point.
  - *Visual:* 0.000…0001 with a counter of zeros racing to 400.
- **s134** A typical computer can't store a number that small. Below about three hundred zeros, it simply rounds to zero. ⏸0.8s
  - *Visual:* Number line (log scale, labelled 'zeros after the point'): 0 to 400; a red zone past 308 labelled 'computer rounds to 0'.
- **s135** So both scores become zero, and zero against zero tells you nothing. ⏸1.0s
  - *Visual:* Spam score 0 · real score 0 → '0 / 0 = ?' red chip.
- **s136** The fix is an old trick. Logarithms.
  - *Visual:* Heading 'LOGARITHMS' in warn.
- **s137** A logarithm turns multiplying into adding. Instead of multiplying clue strengths, we add up points.
  - *Visual:* Rule chip: '× becomes +'. Arrows from factors to points.
- **s138** Here's a simple way to think about it. Count how many times you multiply by ten, and call each ten, ten points.
  - *Visual:* Ladder on a y-axis: ×10 = 10 points, ×100 = 20 points, ×1/10 = −10 points.
- **s139** So the word free, which multiplies the odds by ten, is worth plus ten points.
  - *Visual:* free: ×10 → +10 points (orange bar up).
- **s140** Meeting, which divides by ten, is worth minus ten points.
  - *Visual:* meeting: ×1/10 → −10 points (blue bar down).
- **s141** Winner, times twenty, is about plus thirteen. Urgent, times three, is about plus five.
  - *Visual:* winner +13, urgent +5 (rounded); chip 'rounded'.
- **s142** And the prior, three to seven, starts us at about minus four. ⏸0.8s
  - *Visual:* prior −4 bar in blue.
- **s143** Now the boss's email is just addition. Minus four, plus five, plus ten, minus ten. Plus one point. ⏸1.0s
  - *Visual:* Points bar chart on an axis −20 to +30: −4, +5, +10, −10 stack into a running total ending at +1.
- **s144** Positive means it leans spam. Negative means it leans real. Our email is at plus one. Leaning spam, but only just. Same story as before.
  - *Visual:* Total +1 sits just above a zero line labelled 'even odds'.
- **s145** And the ninety percent bar? Nine to one is a little under ten times, so about plus ten points.
  - *Visual:* Dashed line at about +10 labelled '90% bar'.
- **s146** The boss's email has one point. The free winner urgent email has twenty-four. Easy to compare, and no tiny numbers anywhere. ⏸1.0s
  - *Visual:* Two total bars: +1 (under the line) and +24 (far over).
- **s147** That's what real spam filters do. They add up points for every word. And the computer is never asked to store a number with four hundred zeros.
  - *Visual:* Two-hundred-word email turns into a long column of small point bars adding up.
- **s148** Computers usually use a slightly different kind of logarithm, but the idea is exactly the same. Multiplying becomes adding. ⏸0.6s
  - *Visual:* Small footnote chip: 'computers often use natural logs: same idea'.

## The Zero Problem  ·  171 words, ~62 s

- **s149** One more trap, and it's a big one.
  - *Visual:* Warning chip in red.
- **s150** Say the word lottery shows up in twelve spam emails in our training pile. And in zero real ones.
  - *Visual:* Row 'lottery': 12 of 300 spam · 0 of 700 real.
- **s151** Then your aunt writes to you: I didn't win the lottery, but I'm coming to visit.
  - *Visual:* A warm real email from 'Aunt' with 'lottery' highlighted.
- **s152** The real score gets multiplied by zero out of seven hundred. Zero.
  - *Visual:* Real tally × 0/700 → 0.
- **s153** And once a score is zero, nothing can save it. No matter how many friendly words follow, zero times anything is still zero.
  - *Visual:* Friendly words (family, visit, love) multiply into a 0 that never changes.
- **s154** One unseen word, and your aunt's email is one hundred percent spam. ⏸1.0s
  - *Visual:* Meter slams to 100%; red chip 'one word decided everything'.
- **s155** The fix is simple. Pretend you saw every word one extra time in each pile.
  - *Visual:* Each count gets '+1'. Chip 'add one'.
- **s156** Add one to every count, and two to every total, so the fractions stay fair.
  - *Visual:* lottery: (12 + 1)/(300 + 2) vs (0 + 1)/(700 + 2).
- **s157** Now lottery is about thirty times more common in spam. A strong clue, about plus fifteen points. But not an automatic verdict. ⏸1.0s
  - *Visual:* Clue strength ≈ 30, ≈ +15 points; the meter settles somewhere sensible once the friendly words add their points.
- **s158** This trick is called add one smoothing, or Laplace smoothing. It's a rule of thumb, not a law, but almost every Naive Bayes filter uses some version of it. ⏸0.6s
  - *Visual:* Definition card: 'ADD-ONE (LAPLACE) SMOOTHING: never let a count be zero'. Tag 'rule of thumb'.

## Why It Works Anyway  ·  281 words, ~102 s

- **s159** Now, back to the assumption we know is wrong.
  - *Visual:* Bookmark chip 'come back to this' returns.
- **s160** Remember free and winner? Let's compare what naive Bayes expects with what really happened.
  - *Visual:* Two columns: 'naive expects' and 'really happened', spam and real rows.
- **s161** If the words were independent, the number of spam emails with both would be three hundred, times a half, times a fifth. Thirty.
  - *Visual:* 300 × 1/2 × 1/5 = 30 in the 'naive expects' column.
- **s162** But we counted fifty-four. Almost twice as many. In spam, free and winner travel together.
  - *Visual:* 'really happened': 54. Bar 54 next to bar 30 on a y-axis 0–60.
- **s163** So naive Bayes counts the same clue twice. It treats free and winner like two separate witnesses, when really they're one witness repeating themselves. ⏸1.0s
  - *Visual:* Two witness icons merge into one with an echo: 'same clue, counted twice'.
- **s164** The result is overconfidence. For an email with both words, naive Bayes says almost ninety-nine percent spam. The real counts say about ninety-six.
  - *Visual:* Two meters: naive 98.8% vs real 96.4%.
- **s165** But here's the key. Both say spam. The decision is the same. ⏸1.2s
  - *Visual:* Both meters well above the 50% line; check marks on both.
- **s166** A filter doesn't need the exact probability. It only needs to know which side wins.
  - *Visual:* Beam scale: spam side down in both cases.
- **s167** And when the clues are strong, double-counting usually pushes the needle further in the direction it was already going. The answer gets more extreme, but it often stays on the same side. ⏸0.8s
  - *Visual:* Needle overshoots further right but stays in the same zone.
- **s168** That's not a guarantee. When an email is close to the line, the overconfidence can tip it the wrong way.
  - *Visual:* A borderline email near the cut-off; needle tips over; red chip 'close calls can flip'.
- **s169** But in practice, for sorting text, it works surprisingly well. And it has three big strengths.
  - *Visual:* Three strength cards slide in.
- **s170** It's fast. Training is just counting. One pass through the emails, and you're done.
  - *Visual:* Card 1: 'FAST: training = counting'.
- **s171** It needs little data, because it only learns one count per word, per pile.
  - *Visual:* Card 2: 'LITTLE DATA: one count per word per pile'.
- **s172** And it's easy to explain. You can point at every single word and say exactly how many points it added. ⏸0.6s
  - *Visual:* Card 3: 'EXPLAINABLE: every word's points'.
- **s173** So treat its output as a good guess at which side wins, not as an exact probability. A ninety-nine percent from naive Bayes is usually less sure than it sounds. ⏸1.0s
  - *Visual:* Takeaway chip in violet: 'trust the decision more than the exact %'.

## Where You'll Use It  ·  151 words, ~55 s

- **s174** So where does this show up beyond your inbox?
  - *Visual:* Four domain tiles ML · DS · Finance · CS appear around the email card.
- **s175** In machine learning, naive Bayes is the classic first model for text. Before you try anything fancy, you train this in seconds, and see how far simple counting gets you.
  - *Visual:* ML tile: a stopwatch '≈ seconds' beside a 'baseline' bar; caption 'the first model to beat'.
- **s176** If a big, slow model can't beat it, that tells you something important.
  - *Visual:* Two bars: 'naive Bayes' vs 'big model', nearly equal; chip 'worth checking'.
- **s177** In data science, it sorts piles of text that nobody has time to read. Customer reviews into happy or unhappy. Support tickets into billing, delivery, or bugs.
  - *Visual:* DS tile: review cards sliding into 'happy' and 'unhappy' bins; tickets into three bins.
- **s178** In finance, the same counting can tag news headlines as good or bad for a company, or sort bank transactions into categories from their descriptions.
  - *Visual:* Finance tile: headline strips with words like 'beats', 'loss', 'recall' nudging a needle; transaction lines sorted into categories.
- **s179** In computer science, beyond spam filters, it's used to guess what language a piece of text is written in, and to route messages to the right place.
  - *Visual:* CS tile: text snippets sorted into 'English', 'Spanish', 'French' boxes by letter-pair clues.
- **s180** Every one of these is the same recipe. Count words in labelled examples, then let each word push the needle. ⏸1.0s
  - *Visual:* All four tiles connect back to the needle gauge.

## Common Mistakes  ·  154 words, ~56 s

- **s181** Let's go through the most common mistakes people make with naive Bayes.
  - *Visual:* Heading 'COMMON MISTAKES' with red accent.
- **s182** Mistake one. Forgetting the prior.
  - *Visual:* Card ①: 'forgetting the prior'.
- **s183** If you only look at the words, you're assuming spam and real email are equally common. They're not. Change the prior, and the answer changes. ⏸0.8s
  - *Visual:* Boss email: with the 3:7 prior → 56%; with an even 1:1 prior → 75%. Two meters.
- **s184** Same email, same words. Seventy-five percent instead of fifty-six. The prior matters, just like it did in our Bayes video.
  - *Visual:* Chip 'prior matters'.
- **s185** Mistake two. Mixing up the two directions.
  - *Visual:* Card ②: 'mixing up the directions'.
- **s186** Free is in half of all spam. That is not the same as: half the emails with free are spam. In our inbox it was eighty-one percent. ⏸0.8s
  - *Visual:* 'free, given spam = 50%' vs 'spam, given free = 81%' with a red '≠' chip.
- **s187** Mistake three. Trusting the percentage too much.
  - *Visual:* Card ③: 'trusting the % too much'.
- **s188** Because of the naive assumption, the numbers come out overconfident. Use them to rank and to decide, not as exact odds.
  - *Visual:* Meter showing 99.99% with a blur halo; chip 'overconfident'.
- **s189** And a bonus mistake. Forgetting smoothing.
  - *Visual:* Bonus card: 'no smoothing'.
- **s190** One word that never appeared in training can force a score to zero, and decide the whole email on its own. Always add one. ⏸1.0s
  - *Visual:* Aunt's email at 100% with a zero; '+1' fixes it.

## The Recipe  ·  118 words, ~43 s

- **s191** Here's the whole method on one card.
  - *Visual:* Recipe card, two columns: bold step | one-line explanation.
- **s192** Step one. Count your piles. How many examples are spam, and how many are real. That's your prior.
  - *Visual:* ① COUNT THE PILES · prior = 300 : 700.
- **s193** Step two. Count each word in each pile, and add one so nothing is ever zero.
  - *Visual:* ② COUNT EACH WORD · +1 smoothing.
- **s194** Step three. Turn each word into a clue strength. How many times more common is it in spam than in real email?
  - *Visual:* ③ CLUE STRENGTH · free ×10, meeting ×1/10.
- **s195** Step four. Turn strengths into points, and add up the prior and every word in the email.
  - *Visual:* ④ ADD UP POINTS · −4 + 5 + 10 − 10 = +1.
- **s196** Step five. Compare the total to your line, and choose that line by which mistake costs more. ⏸1.0s
  - *Visual:* ⑤ DRAW THE LINE · 90% bar ≈ +10 points.
- **s197** Every word is a small piece of evidence. On its own, it proves nothing. Added up, it tells you almost everything. ⏸1.5s
  - *Visual:* Closing line on the card in violet.

## Subscribe  ·  42 words, ~15 s

- **s198** Look around your world, and notice how often you judge something by a few words. A headline, a text message, a review. ⏸0.6s
  - *Visual:* Four everyday cards: headline, text bubble, review stars, email; each with one word highlighted.
- **s199** If this lesson made things clear for you, please subscribe to Math Lab TV, so we can keep building together. ⏸0.8s
  - *Visual:* Logo + red SUBSCRIBE button; a cursor clicks it; it turns grey 'SUBSCRIBED ✓'; 'so we can keep building together' appears.

## Next Time  ·  70 words, ~25 s

- **s200** But here's a puzzle for next time.
  - *Visual:* Small logo top-centre; puzzle icon.
- **s201** Naive Bayes counted free and winner as two separate clues, even though they travel together. What if, instead of counting each word alone, a model learned all the points together, so nothing gets counted twice?
  - *Visual:* Points bars for free and winner shrinking slightly as a 'learned together' arrow passes over them.
- **s202** That model turns points into a probability with one beautiful S shaped curve. It's called logistic regression, and it's next.
  - *Visual:* An S-curve draws on xy axes (x: points, y: probability 0–1); 'next: Logistic Regression' chip under the logo.
- **s203** I will see you in the next video. ⏸2.0s
  - *Visual:* Logo + next chip hold.

#!/usr/bin/env python3
"""Source of truth for the narration. Run to emit script.json + script.md.

Running example (used everywhere; every number checked in verify_numbers.py):
  Training inbox: 1,000 labelled emails, 300 spam / 700 real (prior 3:7, same mix as the confusion-matrix spam grid).
  Words (emails containing it, spam | real): free 150|35 (1/2 vs 1/20, x10) · winner 60|7 (1/5 vs 1/100, x20) ·
  urgent 90|70 (3/10 vs 1/10, x3) · meeting 6|140 (1/50 vs 1/5, x1/10).
  Boss's email "URGENT: free lunch at the team meeting" -> per 10,000: spam 3000->900->450->9, real 7000->700->35->7 -> 9/16 = 56.25%.
  "free winner urgent" -> 1800:7 = 99.6%. Points = 10*log10: prior -4, urgent +5, free +10, meeting -10, winner +13.
  Both free & winner: 54 spam, 2 real (true 96.4%) vs naive 30 : 0.35 (98.8%). Lottery 12|0 -> add-one: 13/302 vs 1/702 = x30.
Colour roles (one per concept, kept for the whole video):
  spam = orange · real = blue · answer (P(spam | words)) = violet · prior / cut-off / key rule = warn · traps = red · counts/areas = aqua.
Connections (from `python3 channel/channel.py refs <slug>`):
  pays off confusion-matrix teaser ("how does it decide that free, winner, urgent is spam?");
  callbacks: confusion-matrix (spam grid, false positives cost more -> threshold), bayes-examples (9 vs 99, the prior);
  teaser -> logistic-regression (points learned together, the S-curve).
"""
import json, pathlib, sys

SLUG = "naive-bayes"            # id in channel/catalog.json
TARGET_MIN = (20, 30)         # from the skill arguments; words ≈ minutes × 150 (voice ~165 wpm + pauses)
D = 0.35                      # default pause between segments
S = []
N = [0]   # auto-id counter; once voiced, insert new lines with explicit ids (e.g. s017a) so old clips stay cached


def seg(chapter, text, visual, pause=D, sid=None):
    if sid is None:
        N[0] += 1; sid = f"s{N[0]:03d}"
    S.append(dict(id=sid, chapter=chapter, text=text, visual=visual, pause_after=pause))


# ───────────── 1. HOOK ─────────────
c = "The Email That Vanished"
seg(c, "Monday morning. Your boss sends the whole team a short email.",
    "Illustration sticker: an office worker at a laptop, coffee in hand; chip 'illustration'. An email card slides in.")
seg(c, "Urgent. Free lunch at the team meeting. Twelve o'clock.",
    "Email card text: 'URGENT: free lunch at the team meeting, 12:00'. The words URGENT, free, meeting get thin underlines.", 0.6)
seg(c, "Everyone shows up. Except you.",
    "Row of 8 chair icons at a table fill with people; one chair stays empty, tinted red.")
seg(c, "Because that email never reached your inbox. It went straight to your spam folder.",
    "The email card slides from 'Inbox' into a folder labelled 'Spam'; folder count ticks 41 → 42.", 0.8)
seg(c, "Nobody wrote a rule that said: block emails from your boss.",
    "A rule card 'block: boss' appears, then a red chip 'no such rule' beside it.")
seg(c, "The filter decided on its own. It looked at the words, did a little arithmetic, and came out at about fifty-six percent spam.",
    "A spam-meter speedometer (0% to 100%) swings and settles at 56%, just past the 50% line.", 1.0)
seg(c, "Fifty-six percent. Barely over half. But over half is enough to send it to the spam folder.",
    "The 50% mark on the meter glows warn; arrow from the needle to the Spam folder.")
seg(c, "Today, we're going to do that arithmetic ourselves, step by step, with real counts.",
    "Three word tiles URGENT · FREE · MEETING drop onto a table with two columns 'spam' and 'real'.")
seg(c, "We'll see exactly why the filter got it wrong, and how to fix it.",
    "Meter needle swings back below the bar; chip 'fixed'.")
seg(c, "It's one of the methods that made early spam filters really work, and it's still one of the fastest tools in machine learning.",
    "Timeline axis with a marker 'early spam filters' and a marker 'today'; a ML chip.")
seg(c, "It's called Naive Bayes.",
    "Title card: 'NAIVE BAYES' / 'how spam filters decide'.", 1.0)

# ───────────── 2. WELCOME ─────────────
c = "Welcome"
seg(c, "Welcome to Math Lab TV. Where math is something you can see.",
    "Logo (violet rounded square with a green bell curve) + MATH LAB TV + tagline 'where math is something you can see'.", 0.7)
seg(c, "Today you will learn how every word in an email becomes a piece of evidence.",
    "Big ① + mini email whose words each nudge a small needle + caption 'words as evidence'; small logo top-right.")
seg(c, "You will see the one naive assumption that makes it all work, and why it's wrong.",
    "Big ② + two word tiles joined by a chain that snaps + caption 'the naive assumption'.")
seg(c, "And you will classify a real email yourself, all the way to the answer.",
    "Big ③ + mini meter settling + caption 'one email, start to finish'.", 0.6)

# ───────────── 3. WORDS ARE EVIDENCE ─────────────
c = "Words Are Evidence"
seg(c, "At the end of our confusion matrix video, I left you with a puzzle.",
    "Card cue (top-right): 'The Confusion Matrix Explained'. Chip 'from: The Confusion Matrix'.")
seg(c, "We had a spam filter that was right about ninety-six times out of a hundred. That video is in the card at the top.",
    "Mini 2×2 spam grid 270 · 30 · 10 · 690 with precision ≈ 96% in violet.")
seg(c, "But how does a filter decide, in the first place, that an email is spam?",
    "Question chip 'how does it decide?' under the grid.", 0.6)
seg(c, "Think about how you decide. You glance at the email, and certain words jump out at you.",
    "Email card fades in; eye icon; three words light up one after another.")
seg(c, "Free. Winner. Claim your prize. Click here.",
    "Word tiles FREE · WINNER · CLAIM YOUR PRIZE · CLICK HERE pop onto the email (fade, no bounce).")
seg(c, "None of those words proves anything. Your friend can write free. Your bank can write urgent.",
    "Two real-looking emails: a friend's note with 'free' and a bank notice with 'urgent'; both tagged 'real'.")
seg(c, "But each word shifts your suspicion a little. Some push toward spam. Some push away from it.",
    "A needle on a horizontal axis 'not spam ← → spam'; word tiles push it left or right.")
seg(c, "That is the whole idea. Every word is a clue. A piece of evidence.",
    "Heading 'every word is evidence' in warn.", 0.8)
seg(c, "And there is one more thing you know before you read a single word: how much spam you usually get.",
    "Inbox bar: 3 of 10 envelopes tinted orange. Label 'before reading: how common is spam?'")
seg(c, "If almost nothing in your inbox is spam, even a suspicious word shouldn't convince you too quickly.",
    "Inbox bar with 1 of 100 orange; needle barely moves on a suspicious word.")
seg(c, "In our Bayes video, a positive test for a rare condition meant only about a one in twelve chance, because the condition was so rare. The same idea applies here.",
    "Card cue: 'Bayes' Theorem Explained Simply'. Mini 1,000-dot grid: 9 orange vs 99 blue, '1 in 12'.")
seg(c, "That starting belief has a name. The prior. What you believe before you look at the evidence.",
    "Definition card: 'PRIOR = what you believe before the evidence'.", 1.0)
seg(c, "So a spam filter has two jobs. Start from the prior. Then let every word push the needle, one word at a time.",
    "Two-step strip: '① start at the prior' → '② each word pushes the needle'.", 0.6)

# ───────────── 4. THE TRAINING INBOX ─────────────
c = "The Training Inbox"
seg(c, "To learn which words are clues, a filter needs examples.",
    "An empty bar chart frame with y-axis 'number of emails' 0–700.")
seg(c, "So imagine we collect one thousand old emails, and a person labels each one: spam, or real.",
    "1,000 small envelope dots fill a 40 × 25 grid; a stamp labels them.")
seg(c, "Three hundred of them are spam. Seven hundred are real.",
    "Dots sort into two bars: spam 300 (orange), real 700 (blue), with ticks every 100.")
seg(c, "That's the same mix as the spam filter in our confusion matrix video. Three spam emails in every ten.",
    "Chip '3 in 10 are spam' in warn.")
seg(c, "That gives us our prior. Before reading a single word, the chance that an email is spam is three in ten. Thirty percent.",
    "Prior meter at 30%. Formula in Inter: '300 / 1,000 = 30%'.", 0.8)
seg(c, "Now, to keep this clear, our filter will watch just four words. Real filters watch thousands, but the arithmetic is exactly the same.",
    "Four word chips: free · winner · urgent · meeting. Small note 'real filters: thousands of words'.")
seg(c, "For each word, we count how many emails in each pile contain it.",
    "Table header: word | in spam (of 300) | in real (of 700).")
seg(c, "Free shows up in one hundred and fifty of the three hundred spam emails. That's half of them.",
    "Row 'free': 150 of 300 → 1/2. A half-filled orange bar.")
seg(c, "And in only thirty-five of the seven hundred real ones. That's one in twenty.",
    "Same row: 35 of 700 → 1/20. A thin blue bar.")
seg(c, "Winner. Sixty of the spam emails, that's one in five. And just seven real emails, one in a hundred.",
    "Row 'winner': 60/300 = 1/5 · 7/700 = 1/100.")
seg(c, "Urgent. Ninety spam emails, three in ten. And seventy real ones, one in ten.",
    "Row 'urgent': 90/300 = 3/10 · 70/700 = 1/10.")
seg(c, "And meeting. Only six spam emails, one in fifty. But one hundred and forty real ones. One in five.",
    "Row 'meeting': 6/300 = 1/50 · 140/700 = 1/5. Bars flip: blue longer than orange.", 0.8)
seg(c, "These fractions have a name too. They're called likelihoods. How likely is this word, if the email is spam? And how likely, if it's real?",
    "Definition card: 'LIKELIHOOD = how often the word shows up in that pile'. Notation P(free | spam) = 1/2 with plain-word label 'chance of free, given spam'.", 1.0)
seg(c, "That little vertical bar is read as given. So this reads: the chance of seeing free, given that the email is spam.",
    "The '|' glyph gets an underline and a tag 'given'.")
seg(c, "Watch out for one thing here. Free is in half the spam. That does not mean half the emails with free are spam. Those are different questions.",
    "Two chips side by side: 'free, given spam = 1/2' vs 'spam, given free = ?' with a red '≠' chip between them.", 1.2)
seg(c, "The second one is the question we actually care about. And to answer it, we need Bayes.",
    "The '?' chip highlights in violet.")

# ───────────── 5. ONE WORD: FREE ─────────────
c = "One Word: Free"
seg(c, "Let's start small. An email arrives, and the only word our filter recognises is: free.",
    "Email card with only FREE highlighted; other words greyed.")
seg(c, "We could reach for the Bayes formula, but there's an easier way. We just count.",
    "Formula card ghosted in the corner; a counting chip takes the stage.")
seg(c, "Go back to our thousand emails. Which of them contain the word free?",
    "The 1,000 envelope grid returns; everything dims.")
seg(c, "From the spam pile, one hundred and fifty.",
    "150 orange dots light up.")
seg(c, "From the real pile, thirty-five.",
    "35 blue dots light up.")
seg(c, "So, one hundred and eighty-five emails contain free. One hundred and fifty of them are spam.",
    "The 185 lit dots slide together into one block; '150 + 35 = 185'.")
seg(c, "One hundred and fifty out of one hundred and eighty-five. That's about eighty-one percent.",
    "Fraction 150 / 185 ≈ 81% in violet; meter swings from 30% to 81%.", 1.2)
seg(c, "One word moved us from thirty percent all the way to eighty-one.",
    "Arrow on the meter: 30% → 81%.")
seg(c, "This is exactly what we did in our Bayes video. Nine people who were really sick, against ninety-nine false alarms. Here, one hundred and fifty spam emails against thirty-five real ones.",
    "Side by side: '9 vs 99 → 1 in 12' and '150 vs 35 → 81%'. Chip 'same idea'.", 0.8)
seg(c, "Now let's look at that same step in a way that will scale to many words.",
    "Transition: the two blocks shrink into two tallies labelled 'spam' and 'real'.")

# ───────────── 6. THE NEEDLE: ODDS ─────────────
c = "Each Word Moves the Needle"
seg(c, "Instead of a percentage, let's keep score as odds. Spam against real.",
    "Two tally columns: 'spam' (orange) and 'real' (blue), on a shared y-axis 'weight'.")
seg(c, "Before any words, the odds are three hundred to seven hundred. Or simply: three to seven.",
    "Tallies: 300 vs 700 → '3 : 7'. A balance beam tilts toward real.")
seg(c, "Now, how much more common is free in spam than in real email?",
    "Two fractions: 1/2 (spam) and 1/20 (real).")
seg(c, "Half, versus one in twenty. That's ten times more common in spam.",
    "1/2 ÷ 1/20 = 10. Label 'likelihood ratio = 10'.", 0.8)
seg(c, "This number is the strength of the clue. It's called the likelihood ratio.",
    "Definition card: 'LIKELIHOOD RATIO = how many times more common in spam than in real'.")
seg(c, "And here is the rule. To update the odds, multiply them by the strength of the clue.",
    "Rule card in warn: 'new odds = old odds × clue strength'.", 0.8)
seg(c, "Three to seven, times ten, is thirty to seven.",
    "3 : 7 × 10 = 30 : 7. The beam tips toward spam.")
seg(c, "And thirty out of thirty-seven is, again, about eighty-one percent. The same answer we got by counting.",
    "30 / (30 + 7) ≈ 81%. Check mark beside the earlier 150/185.", 1.0)
seg(c, "A clue strength above one pushes toward spam. Below one pushes toward real. Exactly one changes nothing.",
    "Number line of clue strengths: 1/10, 1, 3, 10, 20; left side blue 'pushes to real', right side orange 'pushes to spam'.")
seg(c, "So let's give each of our four words its strength.",
    "Table of the four words returns, with a new column 'strength'.")
seg(c, "The word free gets ten. Winner, one fifth against one hundredth. That's twenty.",
    "free ×10, winner ×20 fill in.")
seg(c, "Urgent, three in ten against one in ten. That's three.",
    "urgent ×3.")
seg(c, "And meeting, one in fifty against one in five. That's one tenth. Meeting pushes away from spam, ten times over.",
    "meeting ×1/10, in blue.", 1.0)
seg(c, "So now every word is a little lever. Winner pushes hard toward spam. Meeting pushes just as hard back toward real.",
    "Four levers on a needle gauge, each labelled with its strength.")

# ───────────── 7. TWO WORDS AND A WALL ─────────────
c = "Two Words and a Wall"
seg(c, "But real emails have more than one word. So what do we do with two?",
    "Email card with FREE and WINNER both highlighted.")
seg(c, "The honest answer would be: count again. Find the emails that contain both free and winner.",
    "Venn-style tallies: 'free' circle and 'winner' circle, overlap highlighted.")
seg(c, "In our training inbox, fifty-four spam emails contain both. And just two real ones.",
    "Overlap count: spam 54 · real 2.")
seg(c, "Fifty-four out of fifty-six. About ninety-six percent spam.",
    "54 / 56 ≈ 96% in violet.", 0.6)
seg(c, "That worked. But look how small the numbers got. Two real emails. That's barely anything to go on.",
    "The '2' gets a red chip 'tiny sample'.")
seg(c, "Now try three words. Our boss's email: urgent, free, and meeting, all together.",
    "Three overlapping circles: urgent, free, meeting.")
seg(c, "Out of our thousand emails, exactly one spam email contains all three. And exactly one real email.",
    "Centre overlap: spam 1 · real 1.")
seg(c, "One against one. Fifty-fifty. But you would never trust a decision built on two emails.",
    "Meter at 50% with a red chip 'built on 2 emails'.", 0.8)
seg(c, "And a real email doesn't have three words. It has fifty, or two hundred.",
    "Email card grows into a long paragraph, dozens of words highlighted.")
seg(c, "Almost no email in your training pile will match that exact combination. The count is zero, nearly every time.",
    "Counter drops to 0 for both piles; a wall graphic slides in labelled 'no data'.", 1.2)
seg(c, "To get past this wall, we need a shortcut.",
    "A dashed arrow curves over the wall, labelled 'shortcut?'.")

# ───────────── 8. THE NAIVE ASSUMPTION ─────────────
c = "The Naive Assumption"
seg(c, "Here's the shortcut. We pretend that, inside each pile, the words have nothing to do with each other.",
    "Spam pile and real pile, each with word tiles drifting separately.")
seg(c, "In other words, knowing that a spam email says free tells you nothing about whether it also says winner.",
    "Two separate dice-like tiles labelled 'free?' and 'winner?' rolled independently.")
seg(c, "This is called independence. Like two coin flips. The first flip tells you nothing about the second.",
    "Two coins flip side by side; caption 'independent: one tells you nothing about the other'.")
seg(c, "And when things are independent, you can multiply their chances.",
    "Rule chip: 'independent → multiply'. 1/2 × 1/2 = 1/4 for two heads.", 0.8)
seg(c, "So instead of counting emails with every word combination, we only need each word's count on its own, and we multiply.",
    "Three single-word bars × × → a product box.")
seg(c, "That's the whole trick. And it's also why the method is called naive.",
    "Title chip: 'NAIVE = assumes the words are independent'.", 1.0)
seg(c, "Because it's not true.",
    "Red chip beside it: 'not true'.", 0.8)
seg(c, "Spam emails that say free very often say winner too. Real emails that say meeting very often say tomorrow, or agenda.",
    "Word pairs linked with lines: free–winner, meeting–agenda.")
seg(c, "Words travel in groups. Everyone knows it. Naive Bayes ignores it on purpose.",
    "The link lines fade; the tiles stand alone again. Chip 'ignored on purpose'.", 1.0)
seg(c, "Hold on to that, because later we'll see what this costs us, and why the method works anyway.",
    "Small bookmark chip 'come back to this'.")
seg(c, "Put the two ideas together, and you get the full rule.",
    "Formula card assembles.")
seg(c, "Spam score: the prior for spam, times each word's likelihood in spam.",
    "LaTeX: score(spam) = P(spam) × P(w₁|spam) × P(w₂|spam) × …; labels under each part: 'prior', 'word 1, given spam', 'word 2, given spam'.")
seg(c, "Real score: the prior for real, times each word's likelihood in real email.",
    "LaTeX: score(real) = P(real) × P(w₁|real) × P(w₂|real) × …")
seg(c, "Then compare the two. Whichever score is bigger wins. And the chance of spam is the spam score, divided by both scores added together.",
    "P(spam | words) = score(spam) / (score(spam) + score(real)), answer in violet.", 1.2)

# ───────────── 9. CLASSIFYING THE BOSS'S EMAIL ─────────────
c = "Classifying the Boss's Email"
seg(c, "Now let's run the boss's email through this, all the way.",
    "Email card returns: 'URGENT: free lunch at the team meeting, 12:00'.")
seg(c, "The filter only knows our four words. Lunch, team, and twelve o'clock are just ignored. So the evidence is: urgent, free, and meeting.",
    "Unknown words grey out; three tiles lift off the email: URGENT, FREE, MEETING.")
seg(c, "To make the numbers easy to see, let's imagine ten thousand emails arriving with the same three in ten spam mix.",
    "Two tallies on a y-axis 0–7,000: spam 3,000 (orange), real 7,000 (blue). Chip 'imagine 10,000 emails'.")
seg(c, "That's three thousand spam, and seven thousand real.",
    "Tallies labelled 3,000 and 7,000.", 0.6)
seg(c, "First word. Urgent.",
    "URGENT tile drops toward the tallies.")
seg(c, "Three in ten spam emails say urgent. Three in ten of three thousand is nine hundred.",
    "Spam tally shrinks 3,000 → 900; '× 3/10'.")
seg(c, "One in ten real emails say urgent. One in ten of seven thousand is seven hundred.",
    "Real tally shrinks 7,000 → 700; '× 1/10'. Needle swings toward spam.")
seg(c, "Nine hundred against seven hundred. The needle has crossed the middle, just, toward spam.",
    "Meter at 56%; beam tilts slightly to spam.", 0.8)
seg(c, "Second word. Free.",
    "FREE tile drops.")
seg(c, "Half of all spam emails say free. Half of nine hundred is four hundred and fifty.",
    "Spam tally 900 → 450; '× 1/2'.")
seg(c, "One in twenty real emails says free. One twentieth of seven hundred is thirty-five.",
    "Real tally 700 → 35; '× 1/20'. A y-axis rescale (zoom) so both bars stay visible.")
seg(c, "Four hundred and fifty against thirty-five. Now it looks very much like spam. About ninety-three percent.",
    "Needle swings to 93%.", 1.0)
seg(c, "Third word. Meeting.",
    "MEETING tile drops; the needle trembles.")
seg(c, "Only one in fifty spam emails mentions a meeting. One fiftieth of four hundred and fifty is nine.",
    "Spam tally 450 → 9; '× 1/50'.")
seg(c, "But one in five real emails does. One fifth of thirty-five is seven.",
    "Real tally 35 → 7; '× 1/5'. Needle swings back hard.")
seg(c, "Nine against seven.",
    "Final tallies: 9 vs 7, big numbers.", 1.0)
seg(c, "So out of every ten thousand emails, the filter expects about nine spam emails and seven real emails that look like this one.",
    "Caption: 'per 10,000 emails: 9 spam · 7 real with these three words'.")
seg(c, "Nine out of sixteen. That's fifty-six and a quarter percent spam.",
    "9 / (9 + 7) = 9/16 = 56.25% in violet; meter settles at 56%.", 1.5)
seg(c, "There's the number from the start of the video. Fifty-six percent. Now you've seen exactly where it comes from.",
    "Hook's meter image flashes back beside it; check mark.")
seg(c, "We can trace the same walk with odds. Start at three to seven. Urgent multiplies by three: nine to seven.",
    "Odds track on a horizontal axis: 3:7 → ×3 → 9:7.")
seg(c, "The word free multiplies by ten: ninety to seven. The word meeting divides by ten: back to nine to seven.",
    "90:7 → ×1/10 → 9:7. The needle path is drawn as a zig-zag line on the meter.")
seg(c, "Same answer, two ways. The order of the words doesn't matter. Multiplication doesn't care about order.",
    "Tiles shuffle order: MEETING · URGENT · FREE → same 9:7.", 1.0)
seg(c, "Look at what happened. Free and meeting cancelled each other out completely. The email was left with just urgent, and the prior.",
    "FREE ×10 and MEETING ×1/10 slide together and vanish: '10 × 1/10 = 1'. Remaining: '3:7 × 3'.", 1.2)

# ───────────── 10. THE DECISION THRESHOLD ─────────────
c = "Where to Draw the Line"
seg(c, "Fifty-six percent. So, spam or not spam?",
    "Meter at 56% with a vertical line at 50% labelled 'cut-off'.")
seg(c, "Our filter used the simplest rule. Over fifty percent goes to the spam folder.",
    "Rule chip 'over 50% → spam'. The email slides into Spam.")
seg(c, "That's how you missed lunch.",
    "Empty chair icon returns, tinted red.", 0.8)
seg(c, "But fifty percent isn't a law of nature. It's a choice. And in our confusion matrix video, we saw which mistake hurts more for a spam filter.",
    "Card cue: 'The Confusion Matrix Explained'. Mini grid with the false-positive box highlighted in orange.")
seg(c, "A spam email in your inbox is a small annoyance. You delete it.",
    "Missed spam envelope with a small bin icon: 'annoying'.")
seg(c, "A real email in your spam folder might be a job offer, a bill, or your boss telling you about lunch.",
    "Three real envelopes tumbling into Spam: 'costly'.")
seg(c, "So most filters raise the bar. Say, only send it to spam if the filter is at least ninety percent sure.",
    "Cut-off line slides from 50% to 90% on the meter.", 0.8)
seg(c, "In odds, ninety percent means nine to one.",
    "Chip: '90% = 9 : 1'.")
seg(c, "Our boss's email is at nine to seven. Nowhere near nine to one. It stays in the inbox.",
    "9:7 marker sits well left of the 9:1 line; email slides back to Inbox with a check.", 1.0)
seg(c, "Now compare an email that says: free, winner, urgent.",
    "New email card: 'FREE gift! You're a WINNER. URGENT: reply today.'")
seg(c, "Three to seven, times ten, times twenty, times three. That's eighteen hundred to seven.",
    "3:7 × 10 × 20 × 3 = 1,800 : 7 builds step by step.")
seg(c, "About ninety-nine point six percent. Way over the bar. Spam folder.",
    "Meter slams to 99.6%; email drops into Spam.", 1.0)
seg(c, "Same arithmetic, same filter. One email stays, one goes. The only thing we changed was where we drew the line.",
    "Two emails side by side with their meters: 56% (inbox) and 99.6% (spam), cut-off at 90%.", 1.0)

# ───────────── 11. WHY LOGS ─────────────
c = "Why Computers Add Instead"
seg(c, "There's a practical problem we've been hiding.",
    "A longer email scrolls in.")
seg(c, "Our email had three words. A real one might have two hundred.",
    "Word counter ticks to 200.")
seg(c, "Most words are rare, so each likelihood is small. Say one in a hundred.",
    "A row of 200 small fractions '1/100' stretches across.")
seg(c, "Multiply two hundred of those together, and you get a number with about four hundred zeros after the decimal point.",
    "0.000…0001 with a counter of zeros racing to 400.")
seg(c, "A typical computer can't store a number that small. Below about three hundred zeros, it simply rounds to zero.",
    "Number line (log scale, labelled 'zeros after the point'): 0 to 400; a red zone past 308 labelled 'computer rounds to 0'.", 0.8)
seg(c, "So both scores become zero, and zero against zero tells you nothing.",
    "Spam score 0 · real score 0 → '0 / 0 = ?' red chip.", 1.0)
seg(c, "The fix is an old trick. Logarithms.",
    "Heading 'LOGARITHMS' in warn.")
seg(c, "A logarithm turns multiplying into adding. Instead of multiplying clue strengths, we add up points.",
    "Rule chip: '× becomes +'. Arrows from factors to points.")
seg(c, "Here's a simple way to think about it. Count how many times you multiply by ten, and call each ten, ten points.",
    "Ladder on a y-axis: ×10 = 10 points, ×100 = 20 points, ×1/10 = −10 points.")
seg(c, "So the word free, which multiplies the odds by ten, is worth plus ten points.",
    "free: ×10 → +10 points (orange bar up).")
seg(c, "Meeting, which divides by ten, is worth minus ten points.",
    "meeting: ×1/10 → −10 points (blue bar down).")
seg(c, "Winner, times twenty, is about plus thirteen. Urgent, times three, is about plus five.",
    "winner +13, urgent +5 (rounded); chip 'rounded'.")
seg(c, "And the prior, three to seven, starts us at about minus four.",
    "prior −4 bar in blue.", 0.8)
seg(c, "Now the boss's email is just addition. Minus four, plus five, plus ten, minus ten. Plus one point.",
    "Points bar chart on an axis −20 to +30: −4, +5, +10, −10 stack into a running total ending at +1.", 1.0)
seg(c, "Positive means it leans spam. Negative means it leans real. Our email is at plus one. Leaning spam, but only just. Same story as before.",
    "Total +1 sits just above a zero line labelled 'even odds'.")
seg(c, "And the ninety percent bar? Nine to one is a little under ten times, so about plus ten points.",
    "Dashed line at about +10 labelled '90% bar'.")
seg(c, "The boss's email has one point. The free winner urgent email has twenty-four. Easy to compare, and no tiny numbers anywhere.",
    "Two total bars: +1 (under the line) and +24 (far over).", 1.0)
seg(c, "That's what real spam filters do. They add up points for every word. And the computer is never asked to store a number with four hundred zeros.",
    "Two-hundred-word email turns into a long column of small point bars adding up.")
seg(c, "Computers usually use a slightly different kind of logarithm, but the idea is exactly the same. Multiplying becomes adding.",
    "Small footnote chip: 'computers often use natural logs: same idea'.", 0.6)

# ───────────── 12. THE ZERO PROBLEM ─────────────
c = "The Zero Problem"
seg(c, "One more trap, and it's a big one.",
    "Warning chip in red.")
seg(c, "Say the word lottery shows up in twelve spam emails in our training pile. And in zero real ones.",
    "Row 'lottery': 12 of 300 spam · 0 of 700 real.")
seg(c, "Then your aunt writes to you: I didn't win the lottery, but I'm coming to visit.",
    "A warm real email from 'Aunt' with 'lottery' highlighted.")
seg(c, "The real score gets multiplied by zero out of seven hundred. Zero.",
    "Real tally × 0/700 → 0.")
seg(c, "And once a score is zero, nothing can save it. No matter how many friendly words follow, zero times anything is still zero.",
    "Friendly words (family, visit, love) multiply into a 0 that never changes.")
seg(c, "One unseen word, and your aunt's email is one hundred percent spam.",
    "Meter slams to 100%; red chip 'one word decided everything'.", 1.0)
seg(c, "The fix is simple. Pretend you saw every word one extra time in each pile.",
    "Each count gets '+1'. Chip 'add one'.")
seg(c, "Add one to every count, and two to every total, so the fractions stay fair.",
    "lottery: (12 + 1)/(300 + 2) vs (0 + 1)/(700 + 2).")
seg(c, "Now lottery is about thirty times more common in spam. A strong clue, about plus fifteen points. But not an automatic verdict.",
    "Clue strength ≈ 30, ≈ +15 points; the meter settles somewhere sensible once the friendly words add their points.", 1.0)
seg(c, "This trick is called add one smoothing, or Laplace smoothing. It's a rule of thumb, not a law, but almost every Naive Bayes filter uses some version of it.",
    "Definition card: 'ADD-ONE (LAPLACE) SMOOTHING: never let a count be zero'. Tag 'rule of thumb'.", 0.6)

# ───────────── 13. WHY IT WORKS ANYWAY ─────────────
c = "Why It Works Anyway"
seg(c, "Now, back to the assumption we know is wrong.",
    "Bookmark chip 'come back to this' returns.")
seg(c, "Remember free and winner? Let's compare what naive Bayes expects with what really happened.",
    "Two columns: 'naive expects' and 'really happened', spam and real rows.")
seg(c, "If the words were independent, the number of spam emails with both would be three hundred, times a half, times a fifth. Thirty.",
    "300 × 1/2 × 1/5 = 30 in the 'naive expects' column.")
seg(c, "But we counted fifty-four. Almost twice as many. In spam, free and winner travel together.",
    "'really happened': 54. Bar 54 next to bar 30 on a y-axis 0–60.")
seg(c, "So naive Bayes counts the same clue twice. It treats free and winner like two separate witnesses, when really they're one witness repeating themselves.",
    "Two witness icons merge into one with an echo: 'same clue, counted twice'.", 1.0)
seg(c, "The result is overconfidence. For an email with both words, naive Bayes says almost ninety-nine percent spam. The real counts say about ninety-six.",
    "Two meters: naive 98.8% vs real 96.4%.")
seg(c, "But here's the key. Both say spam. The decision is the same.",
    "Both meters well above the 50% line; check marks on both.", 1.2)
seg(c, "A filter doesn't need the exact probability. It only needs to know which side wins.",
    "Beam scale: spam side down in both cases.")
seg(c, "And when the clues are strong, double-counting usually pushes the needle further in the direction it was already going. The answer gets more extreme, but it often stays on the same side.",
    "Needle overshoots further right but stays in the same zone.", 0.8)
seg(c, "That's not a guarantee. When an email is close to the line, the overconfidence can tip it the wrong way.",
    "A borderline email near the cut-off; needle tips over; red chip 'close calls can flip'.")
seg(c, "But in practice, for sorting text, it works surprisingly well. And it has three big strengths.",
    "Three strength cards slide in.")
seg(c, "It's fast. Training is just counting. One pass through the emails, and you're done.",
    "Card 1: 'FAST: training = counting'.")
seg(c, "It needs little data, because it only learns one count per word, per pile.",
    "Card 2: 'LITTLE DATA: one count per word per pile'.")
seg(c, "And it's easy to explain. You can point at every single word and say exactly how many points it added.",
    "Card 3: 'EXPLAINABLE: every word's points'.", 0.6)
seg(c, "So treat its output as a good guess at which side wins, not as an exact probability. A ninety-nine percent from naive Bayes is usually less sure than it sounds.",
    "Takeaway chip in violet: 'trust the decision more than the exact %'.", 1.0)

# ───────────── 14. WHERE YOU'LL USE IT ─────────────
c = "Where You'll Use It"
seg(c, "So where does this show up beyond your inbox?",
    "Four domain tiles ML · DS · Finance · CS appear around the email card.")
seg(c, "In machine learning, naive Bayes is the classic first model for text. Before you try anything fancy, you train this in seconds, and see how far simple counting gets you.",
    "ML tile: a stopwatch '≈ seconds' beside a 'baseline' bar; caption 'the first model to beat'.")
seg(c, "If a big, slow model can't beat it, that tells you something important.",
    "Two bars: 'naive Bayes' vs 'big model', nearly equal; chip 'worth checking'.")
seg(c, "In data science, it sorts piles of text that nobody has time to read. Customer reviews into happy or unhappy. Support tickets into billing, delivery, or bugs.",
    "DS tile: review cards sliding into 'happy' and 'unhappy' bins; tickets into three bins.")
seg(c, "In finance, the same counting can tag news headlines as good or bad for a company, or sort bank transactions into categories from their descriptions.",
    "Finance tile: headline strips with words like 'beats', 'loss', 'recall' nudging a needle; transaction lines sorted into categories.")
seg(c, "In computer science, beyond spam filters, it's used to guess what language a piece of text is written in, and to route messages to the right place.",
    "CS tile: text snippets sorted into 'English', 'Spanish', 'French' boxes by letter-pair clues.")
seg(c, "Every one of these is the same recipe. Count words in labelled examples, then let each word push the needle.",
    "All four tiles connect back to the needle gauge.", 1.0)

# ───────────── 15. COMMON MISTAKES ─────────────
c = "Common Mistakes"
seg(c, "Let's go through the most common mistakes people make with naive Bayes.",
    "Heading 'COMMON MISTAKES' with red accent.")
seg(c, "Mistake one. Forgetting the prior.",
    "Card ①: 'forgetting the prior'.")
seg(c, "If you only look at the words, you're assuming spam and real email are equally common. They're not. Change the prior, and the answer changes.",
    "Boss email: with the 3:7 prior → 56%; with an even 1:1 prior → 75%. Two meters.", 0.8)
seg(c, "Same email, same words. Seventy-five percent instead of fifty-six. The prior matters, just like it did in our Bayes video.",
    "Chip 'prior matters'.")
seg(c, "Mistake two. Mixing up the two directions.",
    "Card ②: 'mixing up the directions'.")
seg(c, "Free is in half of all spam. That is not the same as: half the emails with free are spam. In our inbox it was eighty-one percent.",
    "'free, given spam = 50%' vs 'spam, given free = 81%' with a red '≠' chip.", 0.8)
seg(c, "Mistake three. Trusting the percentage too much.",
    "Card ③: 'trusting the % too much'.")
seg(c, "Because of the naive assumption, the numbers come out overconfident. Use them to rank and to decide, not as exact odds.",
    "Meter showing 99.99% with a blur halo; chip 'overconfident'.")
seg(c, "And a bonus mistake. Forgetting smoothing.",
    "Bonus card: 'no smoothing'.")
seg(c, "One word that never appeared in training can force a score to zero, and decide the whole email on its own. Always add one.",
    "Aunt's email at 100% with a zero; '+1' fixes it.", 1.0)

# ───────────── 16. THE RECIPE ─────────────
c = "The Recipe"
seg(c, "Here's the whole method on one card.",
    "Recipe card, two columns: bold step | one-line explanation.")
seg(c, "Step one. Count your piles. How many examples are spam, and how many are real. That's your prior.",
    "① COUNT THE PILES · prior = 300 : 700.")
seg(c, "Step two. Count each word in each pile, and add one so nothing is ever zero.",
    "② COUNT EACH WORD · +1 smoothing.")
seg(c, "Step three. Turn each word into a clue strength. How many times more common is it in spam than in real email?",
    "③ CLUE STRENGTH · free ×10, meeting ×1/10.")
seg(c, "Step four. Turn strengths into points, and add up the prior and every word in the email.",
    "④ ADD UP POINTS · −4 + 5 + 10 − 10 = +1.")
seg(c, "Step five. Compare the total to your line, and choose that line by which mistake costs more.",
    "⑤ DRAW THE LINE · 90% bar ≈ +10 points.", 1.0)
seg(c, "Every word is a small piece of evidence. On its own, it proves nothing. Added up, it tells you almost everything.",
    "Closing line on the card in violet.", 1.5)

# ───────────── 17. SUBSCRIBE ─────────────
c = "Subscribe"
seg(c, "Look around your world, and notice how often you judge something by a few words. A headline, a text message, a review.",
    "Four everyday cards: headline, text bubble, review stars, email; each with one word highlighted.", 0.6)
seg(c, "If this lesson made things clear for you, please subscribe to Math Lab TV, so we can keep building together.",
    "Logo + red SUBSCRIBE button; a cursor clicks it; it turns grey 'SUBSCRIBED ✓'; 'so we can keep building together' appears.", 0.8)

# ───────────── 18. NEXT TIME ─────────────
c = "Next Time"
seg(c, "But here's a puzzle for next time.", "Small logo top-centre; puzzle icon.")
seg(c, "Naive Bayes counted free and winner as two separate clues, even though they travel together. What if, instead of counting each word alone, a model learned all the points together, so nothing gets counted twice?",
    "Points bars for free and winner shrinking slightly as a 'learned together' arrow passes over them.")
seg(c, "That model turns points into a probability with one beautiful S shaped curve. It's called logistic regression, and it's next.",
    "An S-curve draws on xy axes (x: points, y: probability 0–1); 'next: Logistic Regression' chip under the logo.")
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
    md = [f"# How Spam Filters Work: Naive Bayes Explained\n",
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

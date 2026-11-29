#!/usr/bin/env python3
"""YouTube package: title options, description (chapters from timings.json + related videos from the
channel tracker), tags, pinned comment, settings."""
import math, pathlib, sys
from common import CHAPTERS, TIM, SEGS

HERE = pathlib.Path(__file__).resolve().parent
SLUG = "naive-bayes"   # id in channel/catalog.json
OUT = HERE / "out" / "youtube"; OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(HERE.parent / "channel"))
import channel as ch  # noqa: E402

TITLES = ["Naive Bayes Explained: How Spam Filters Work | Machine Learning, Data Science, Finance, CS",
          "How Spam Filters Work: Naive Bayes Explained Visually | ML & Data Science",
          "Naive Bayes Classifier Explained Step by Step (Spam Filter Example) | Machine Learning"]
TITLE = TITLES[0]
CH_TITLES = {
    "The Email That Vanished": "The email that vanished (56% spam)",
    "Welcome": "Welcome",
    "Words Are Evidence": "Words are evidence, and the prior",
    "The Training Inbox": "The training inbox: counts and likelihoods",
    "One Word: Free": "One word: counting gives 81%",
    "Each Word Moves the Needle": "Odds and the likelihood ratio (clue strength)",
    "Two Words and a Wall": "Two words and a wall: the data runs out",
    "The Naive Assumption": "The naive assumption (independence) and the full rule",
    "Classifying the Boss's Email": "Worked example: the boss's email, start to finish",
    "Where to Draw the Line": "Where to draw the line: the decision threshold",
    "Why Computers Add Instead": "Why logs: adding points instead of multiplying",
    "The Zero Problem": "The zero problem and Laplace (add-one) smoothing",
    "Why It Works Anyway": "Why it works even though the assumption is wrong",
    "Where You'll Use It": "Where you'll use it: ML, DS, Finance, CS",
    "Common Mistakes": "Common mistakes",
    "The Recipe": "The recipe",
    "Subscribe": "Subscribe",
    "Next Time": "Next time",
}
DOMAIN_SEGS = dict(ml="s175", ds="s177", fin="s178", cs="s179")
CARDS = [("The Confusion Matrix Explained", "s016"), ("Bayes' Theorem Explained Simply", "s026"),
         ("The Confusion Matrix Explained", "s120"), ("Bayes' Theorem Explained Simply", "s184")]
LINES = dict(
    first2="Naive Bayes explained visually: how a spam filter turns words into a probability, for Machine Learning (ML), "
           "Data Science (DS), Finance and Computer Science (CS).\n"
           "Learn likelihoods, the prior, the naive independence assumption, log points, Laplace smoothing and the decision threshold.",
    hook="Your boss emails \"URGENT: free lunch at the team meeting\" and it lands in your spam folder at 56% spam. "
         "We do the filter's arithmetic ourselves, word by word, to see exactly why, and how to fix it.",
    domains=dict(ml="the classic first model for text: trains in seconds, and a strong baseline to beat",
                 ds="sorting reviews, support tickets and survey answers that nobody has time to read",
                 fin="tagging news headlines as good or bad for a company, and categorising bank transactions",
                 cs="spam filters, language detection and routing messages to the right place"),
    formulas="• score(spam) = P(spam) × P(word₁ | spam) × P(word₂ | spam) × …\n"
             "• score(real) = P(real) × P(word₁ | real) × P(word₂ | real) × …\n"
             "• P(spam | words) = score(spam) / (score(spam) + score(real))\n"
             "  P(spam) = the prior (how common spam is), P(word | spam) = the likelihood (how often the word appears in spam),\n"
             "  \"|\" is read \"given\"\n"
             "• Odds form: new odds = old odds × clue strength, where clue strength = P(word | spam) / P(word | real)\n"
             "• Points = 10 × log₁₀(clue strength): multiplying becomes adding\n"
             "• Add-one (Laplace) smoothing: (count + 1) / (total + 2), so no word count is ever zero",
    worked="Training inbox: 1,000 emails, 300 spam and 700 real (prior 3 : 7).\n"
           "• free: 150 of 300 spam (1/2), 35 of 700 real (1/20) → ×10\n"
           "• winner: 60 spam (1/5), 7 real (1/100) → ×20 · urgent: 90 (3/10), 70 (1/10) → ×3 · meeting: 6 (1/50), 140 (1/5) → ×1/10\n"
           "• One word \"free\": 150 vs 35 → 150/185 ≈ 81% spam\n"
           "• Boss's email (urgent, free, meeting), per 10,000 emails: spam 3,000 → 900 → 450 → 9, real 7,000 → 700 → 35 → 7 → 9/16 = 56.25%\n"
           "• In points: −4 + 5 + 10 − 10 = +1 (leans spam, just). With a 90% bar (odds 9 : 1 ≈ +10 points) it stays in the inbox.\n"
           "• \"free, winner, urgent\": 3 : 7 × 10 × 20 × 3 = 1,800 : 7 ≈ 99.6% spam (+24 points)\n"
           "• Lottery (12 spam, 0 real): without smoothing one word forces 100%; with add-one, 13/302 vs 1/702 ≈ ×30 (about +15 points)\n"
           "• Free AND winner: naive Bayes expects 30 spam emails with both, the inbox has 54 → it says 98.8%, the real counts 96.4%: overconfident, same decision",
    recipe="1. Count the piles: that's your prior.\n"
           "2. Count each word in each pile, adding one so nothing is ever zero.\n"
           "3. Turn each word into a clue strength: how many times more common in spam than in real email.\n"
           "4. Turn strengths into points and add up the prior and every word.\n"
           "5. Compare the total to your line, and choose the line by which mistake costs more.",
    next="Logistic Regression Explained: points learned together, turned into a probability by one S-shaped curve",
    pinned_extra="• The four-word inbox is made up to keep the arithmetic clean; real filters use thousands of words and many more emails.\n"
                 "• Naive Bayes for spam became popular around 1998–2002 (e.g. Sahami et al. 1998, and Paul Graham's essay \"A Plan for Spam\", 2002).\n"
                 "• Computers usually use natural logs; the video's \"points\" are 10 × log base 10, the same idea on a friendlier scale.\n"
                 "• Real filters often count how many times a word appears (multinomial naive Bayes); this video uses \"does the email contain it?\" (Bernoulli style).",
)
TAGS = ["naive bayes", "naive bayes classifier", "naive bayes explained", "spam filter", "how spam filters work",
        "bayes theorem", "laplace smoothing", "text classification", "likelihood", "prior probability",
        "machine learning", "statistics for machine learning", "data science", "statistics for data science", "finance",
        "computer science", "ML", "DS", "CS", "probability explained", "Math Lab TV"]


def ts(t):
    t = int(math.floor(t)); m, s = divmod(t, 60)
    return f"{m}:{s:02d}"


def main():
    total = TIM["total"]; mins = round(total / 60)
    rows = []
    for k, c in enumerate(CHAPTERS):
        start = 0.0 if k == 0 else c["t0"]
        end = CHAPTERS[k + 1]["t0"] if k + 1 < len(CHAPTERS) else total
        assert end - start >= 10, c["name"]
        rows.append(f"{ts(start)} {CH_TITLES[c['name']]}")
    at = lambda sid: ts(SEGS[sid]["start"])
    related = ch.desc_block(ch.load(), SLUG)
    d = LINES["domains"]
    desc = f"""{LINES['first2']}

{LINES['hook']} A {mins}-minute explainer for people who don't think of themselves as "math people".

⏱ CHAPTERS
""" + "\n".join(rows) + f"""

🌍 WHERE YOU'LL USE IT
• Machine Learning / ML ({at(DOMAIN_SEGS['ml'])}): {d['ml']}
• Data Science / DS ({at(DOMAIN_SEGS['ds'])}): {d['ds']}
• Finance ({at(DOMAIN_SEGS['fin'])}): {d['fin']}
• Computer Science / CS ({at(DOMAIN_SEGS['cs'])}): {d['cs']}

📐 KEY FORMULAS
{LINES['formulas']}

✅ WORKED EXAMPLE
{LINES['worked']}

🧭 THE RECIPE
{LINES['recipe']}

{related + chr(10) + chr(10) if related else ''}▶ NEXT VIDEO: {LINES['next']}

#machinelearning #datascience #statistics
"""
    tag_str = ", ".join(TAGS)
    assert all(len(t) < 100 for t in TITLES), [len(t) for t in TITLES]
    assert len(tag_str) < 500, len(tag_str)
    pinned = f"📌 Quick summary: start from how common spam is (the prior), let every word multiply the odds by its clue strength (or add its points), and compare the total with a line you choose by which mistake costs more.\n\nWorth adding:\n{LINES['pinned_extra']}\n\nWhich word would you add to the filter? 👇"
    cards = "\n".join(f"{at(sid)}  card → {t}" for t, sid in CARDS)
    settings = f"""Category: Education
Language: English · Captions: upload out/captions.srt (English)
Audience: Not made for kids
License: Standard YouTube License · Allow embedding: on
Chapters: automatic from the description timestamps (first at 0:00, all ≥ 10 s)
Thumbnails: thumbnail_A.png and thumbnail_B.png for "Test & compare"
Cards (the narration points to them): see cards below
End screen: link the next video in the last 20 s · Comments: on · pin pinned_comment.txt
Video length: {ts(total)} ({total:.1f} s)

Cards:
{cards}"""
    (OUT / "title.txt").write_text("\n".join(f"{'★ ' if t == TITLE else '  '}{t}  ({len(t)} chars)" for t in TITLES) + "\n")
    (OUT / "description.txt").write_text(desc)
    (OUT / "tags.txt").write_text(tag_str + "\n")
    (OUT / "pinned_comment.txt").write_text(pinned + "\n")
    (OUT / "settings.txt").write_text(settings + "\n")
    for t in TITLES: print(f"{len(t):3d}  {t}")
    print(f"tags: {len(tag_str)} chars | description: {len(desc)} chars")
    print("\n".join(rows))


if __name__ == "__main__":
    main()

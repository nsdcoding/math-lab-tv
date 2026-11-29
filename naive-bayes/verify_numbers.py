#!/usr/bin/env python3
"""Check every number used in the narration and on screen with exact arithmetic (fractions).
Run it before checkpoint 1: `python3 verify_numbers.py`."""
import math
from fractions import Fraction as F

# ── The training inbox: 1,000 labelled emails, 300 spam and 700 real (same mix as the confusion-matrix spam grid) ──
SPAM, REAL = 300, 700
N = SPAM + REAL
assert N == 1000 and F(SPAM, N) == F(3, 10)
prior_odds = F(SPAM, REAL)
assert prior_odds == F(3, 7)

# Number of emails in each pile that contain the word
counts = {             # spam, real
    "free":    (150, 35),
    "winner":  (60, 7),
    "urgent":  (90, 70),
    "meeting": (6, 140),
}
L = {w: (F(s, SPAM), F(r, REAL)) for w, (s, r) in counts.items()}
assert L["free"] == (F(1, 2), F(1, 20))        # half of spam, 1 in 20 real
assert L["winner"] == (F(1, 5), F(1, 100))     # 1 in 5 spam, 1 in 100 real
assert L["urgent"] == (F(3, 10), F(1, 10))     # 3 in 10 spam, 1 in 10 real
assert L["meeting"] == (F(1, 50), F(1, 5))     # 1 in 50 spam, 1 in 5 real
ratio = {w: L[w][0] / L[w][1] for w in L}
assert ratio == {"free": 10, "winner": 20, "urgent": 3, "meeting": F(1, 10)}

# ── One word, exact counting (natural frequencies, like the Bayes video's 9 vs 99) ──
assert 150 + 35 == 185
p_free = F(150, 185)
assert p_free == F(30, 37) and round(float(p_free) * 100) == 81          # "about eighty-one percent"
# the same through odds: 3:7 × 10 = 30:7 → 30/37
assert prior_odds * ratio["free"] == F(30, 7) and F(30, 37) == p_free

# ── Exact counting runs out of emails ──
both_fw = (54, 2)            # emails containing BOTH free and winner (spam, real)
assert both_fw[0] <= min(150, 60) and both_fw[1] <= min(35, 7)
assert F(54, 56) == F(27, 28) and round(float(F(54, 56)) * 1000) == 964   # 96.4 %
all_three = (1, 1)           # urgent AND free AND meeting: one spam, one real email
assert all_three[0] <= 6 and all_three[1] <= 35

# ── Naive multiplication for the boss's email: "urgent", "free", "meeting" ──
boss = ["urgent", "free", "meeting"]
spam_score = F(SPAM, N)
real_score = F(REAL, N)
for w in boss:
    spam_score *= L[w][0]; real_score *= L[w][1]
# per 10,000 emails: 3,000 spam × 3/10 × 1/2 × 1/50 = 9 ; 7,000 real × 1/10 × 1/20 × 1/5 = 7
assert 3000 * F(3, 10) == 900 and 900 * F(1, 2) == 450 and 450 * F(1, 50) == 9
assert 7000 * F(1, 10) == 700 and 700 * F(1, 20) == 35 and 35 * F(1, 5) == 7
assert spam_score * 10_000 == 9 and real_score * 10_000 == 7
p_boss = spam_score / (spam_score + real_score)
assert p_boss == F(9, 16) and float(p_boss) == 0.5625                     # "about fifty-six percent"
# needle walk in odds: 3:7 → ×3 → 9:7 → ×10 → 90:7 → ×1/10 → 9:7
o = prior_odds
o *= ratio["urgent"]; assert o == F(9, 7)
o *= ratio["free"]; assert o == F(90, 7) and round(float(F(90, 97)) * 100) == 93
o *= ratio["meeting"]; assert o == F(9, 7)
assert round(float(F(9, 7) / (1 + F(9, 7))) * 100) == 56

# ── Threshold ──
# 50 % → odds 1:1 → boss email (9:7) goes to spam. A 90 % bar needs odds 9:1.
assert F(9, 7) > 1 and F(9, 7) < 9
# the obvious spam: "free", "winner", "urgent" → 3:7 × 10 × 20 × 3 = 1800:7
o2 = prior_odds * ratio["free"] * ratio["winner"] * ratio["urgent"]
assert o2 == F(1800, 7)
p2 = o2 / (1 + o2)
assert p2 == F(1800, 1807) and round(float(p2) * 1000) == 996              # 99.6 %
assert o2 > 9

# ── Points (10 × log10 of each factor), shown rounded ──
pts = lambda x: 10 * math.log10(x)
assert round(pts(prior_odds)) == -4          # -3.68
assert round(pts(3)) == 5                    # urgent  +4.77
assert round(pts(10)) == 10                  # free    +10
assert round(pts(F(1, 10))) == -10           # meeting -10
assert round(pts(20)) == 13                  # winner  +13.0
assert abs(pts(F(9, 7)) - 1.09) < 0.01       # boss total ≈ +1 (rounded points: -4+5+10-10 = +1)
assert -4 + 5 + 10 - 10 == 1
assert round(pts(9), 1) == 9.5               # 90 % bar ≈ +10 points ("about ten")
assert round(pts(o2)) == 24 and -4 + 10 + 13 + 5 == 24
# points back to a probability: +1 point → odds 10^0.1 ≈ 1.26; exact odds 9/7 ≈ 1.29
assert abs(10 ** 0.109 - float(F(9, 7))) < 0.01

# ── Why logs: a 200-word email, each word ~1/100 likely → 10^-400, below what a double can hold ──
tiny = 0.01
p = 1.0
for _ in range(200):
    p *= tiny
assert p == 0.0                              # underflow: the computer rounds it to zero
assert 2.2250738585072014e-308 == __import__("sys").float_info.min   # ~ "three hundred and eight zeros"
assert 200 * math.log10(0.01) == -400        # with logs: just -400, no problem

# ── The zero problem: "lottery" in 12 spam emails, 0 real ones ──
lot = (12, 0)
assert F(lot[1], REAL) == 0                  # ratio would be 12/300 ÷ 0 → infinite: one word decides everything
# add-one smoothing: add one to every count, two to every total (word present / absent)
ls, lr = F(12 + 1, SPAM + 2), F(0 + 1, REAL + 2)
assert ls == F(13, 302) and lr == F(1, 702)
r_lot = ls / lr
assert round(float(r_lot)) == 30             # "about thirty times": strong, but no longer infinite
# smoothed boss-email words barely move (shown as a check, not narrated in detail)
assert abs(float(F(150 + 1, 302) / F(35 + 1, 702)) - 9.75) < 0.01

# ── Why it works anyway: free + winner together ──
naive_spam = SPAM * F(1, 2) * F(1, 5)        # 30 expected spam emails with both words
naive_real = REAL * F(1, 20) * F(1, 100)     # 0.35 expected real emails with both
assert naive_spam == 30 and naive_real == F(7, 20)
p_naive = naive_spam / (naive_spam + naive_real)
assert round(float(p_naive) * 1000) == 988   # 98.8 % (naive) vs 96.4 % (true count): overconfident, same side
assert p_naive > F(54, 56) > F(1, 2)
# real counts: 54 spam with both (naive guessed 30), 2 real with both (naive guessed 0.35): words travel together
assert 54 > 30 and 2 > F(7, 20)

# ── Callbacks ──
assert F(9, 9 + 99) == F(1, 12)              # Bayes video: 9 real positives vs 99 false alarms
assert F(270, 280) > F(96, 100)              # confusion-matrix spam grid: precision ≈ 96 %
assert F(300, 1000) == F(3, 10)              # same 3-in-10 spam mix as that grid

# Mistake one: an even 1:1 prior for the boss email → 1 × 3 × 10 × 1/10 = 3 → 75 %
assert F(1) * 3 * 10 * F(1, 10) == 3 and F(3, 4) == F(75, 100)
# lottery after smoothing ≈ +15 points
assert round(10 * math.log10(float(r_lot))) == 15
# after "urgent" alone the boss email is 900:700 → 56 % (free and meeting then cancel: 10 × 1/10 = 1)
assert F(900, 1600) == F(9, 16) and 10 * F(1, 10) == 1
# after "free": 450 vs 35 → 92.8 % ≈ 93 %
assert round(float(F(450, 485)) * 100) == 93
# 10^-400 has 399 zeros after the point ("about four hundred")
# confusion-matrix spam filter: accuracy (270 + 690)/1000 = 96 %
assert F(270 + 690, 1000) == F(96, 100)

print("all numbers verified")

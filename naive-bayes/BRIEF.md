# Brief: How Spam Filters Work: Naive Bayes Explained

- slug: `naive-bayes` · series: The Maths Under Machine Learning (phase 3)
- target: 20–30 min → about 3000–4500 narration words (voice ≈165 wpm plus pauses)

## What the owner planned

**Must cover:** words as evidence, the naive independence assumption stated and admitted to be false, multiplying likelihoods, the prior as how much spam you actually get, a three word email classified all the way through, why logs are used instead of products, why it works so well despite the wrong assumption

**Planned visual:** an email's words dropping into two tallies, each word swinging a needle toward spam or not spam, the final probability settling

## Connections (from the channel tracker)

### Pay off this promise
_a previous video's teaser promised this one: open the lesson by paying it off_

- `confusion-matrix`: **The Confusion Matrix Explained: Accuracy, Precision and Recall** (produced)
  - running example: Fraud detectors on 10,000 card payments, 100 fraud: A = TP 90, FN 10, FP 30, TN 9,870 (acc 99.6%, precision 75%, recall 90%, F1 9/11); B = 45/55/5/9,895 (precision 90%, recall 45%); C = 99/1/301/9,599; lazy detector 99% accurate. Practice: Bayes medical test 9/1/99/891 (1 in 12), spam 270/30/10/690, loans 150/50/100/1,700
  - hook: Two fraud detectors: 'we catch 90% of fraud' vs '90% of our alarms are real', both 99%+ accurate; one misses 55 of 100 frauds and a do-nothing detector is 99% accurate too

### Callbacks
_finished videos to reference naturally (1–3 times), on screen and in the narration_

- `bayes-examples`: **Bayes Theorem Explained Simply, With Real Examples** (published)
  - running example: Screening test, 1,000 people, condition 1 in 100, catches 9 of 10, false alarm 1 in 10: 9 real vs 99 false -> 1 in 12
  - hook: A positive result from a '90% accurate' test means only about an 8% chance
  - https://www.youtube.com/watch?v=QpYlwLb8UmE
- `confusion-matrix`: **The Confusion Matrix Explained: Accuracy, Precision and Recall** (produced)
  - running example: Fraud detectors on 10,000 card payments, 100 fraud: A = TP 90, FN 10, FP 30, TN 9,870 (acc 99.6%, precision 75%, recall 90%, F1 9/11); B = 45/55/5/9,895 (precision 90%, recall 45%); C = 99/1/301/9,599; lazy detector 99% accurate. Practice: Bayes medical test 9/1/99/891 (1 in 12), spam 270/30/10/690, loans 150/50/100/1,700
  - hook: Two fraud detectors: 'we catch 90% of fraud' vs '90% of our alarms are real', both 99%+ accurate; one misses 55 of 100 frauds and a do-nothing detector is 99% accurate too

### Overlaps
_same idea from another angle: use a DIFFERENT running example and refer to it_

- none

### Prerequisites not made yet
_give a 1–2 sentence intuition instead of assuming them_

- none

### Default teaser
_the NEXT TIME topic unless the owner picks another (confirm at checkpoint 1)_

- `probability-for-ml`: **Probability for Machine Learning: The Basics You Actually Need** (planned)

### Leads to
_later videos this one sets up: plant a seed for them where natural_

- none


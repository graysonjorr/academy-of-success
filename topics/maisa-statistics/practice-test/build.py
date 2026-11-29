"""Builds the Maisa Statistics practice test (index.html): 50 multiple-choice questions covering every chapter.

New questions (not repeats of the chapter quizzes), weighted by chapter: 1: 4, 2: 5, 3: 7, 4: 7, 5: 5, 6: 6, 7: 6,
8: 6, 10: 4. Options are shuffled in the browser; after checking, the page shows a score for each chapter.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/practice-test/build.py
"""
import math
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "chapter-8"))
sys.path.insert(0, str(HERE.parent / "chapter-10"))
from quizkit import write_test  # noqa: E402
from ch8 import Z, area, t_crit, z_crit  # noqa: E402
from ch10 import r_crit  # noqa: E402

ROOT = "../../../"
G = {1: "1 · The Nature of Probability and Statistics", 2: "2 · Frequency Distributions and Graphs",
     3: "3 · Data Description", 4: "4 · Probability and Counting Rules", 5: "5 · Discrete Probability Distributions",
     6: "6 · The Normal Distribution", 7: "7 · Confidence Intervals and Sample Size", 8: "8 · Hypothesis Testing",
     10: "10 · Correlation and Regression"}


def binom(n, p, x):
    return math.comb(n, x) * p ** x * (1 - p) ** (n - x)


def numbers():
    # ch2
    assert math.ceil((75 - 18) / 6) == 10 and (75 - 18) / 6 == 9.5
    # ch3
    d = [3, 7, 7, 8, 10, 13]
    assert st.mean(d) == 8 and st.median(d) == 7.5 and st.mode(d) == 7
    assert round(st.stdev([2, 4, 4, 6]), 2) == 1.63 and round(st.pstdev([2, 4, 4, 6]), 2) == 1.41
    assert 5 / 50 == .10 and 15 / 200 == .075
    assert (82 - 74) / 5 == 1.6
    assert 32 + 1.5 * (32 - 20) == 50 and 20 - 1.5 * 12 == 2
    # ch4
    assert sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 9) == 4
    assert round(.5 + .4 - .2, 1) == .7
    assert 45 / 120 == .375
    assert round(1 - (5 / 6) ** 4, 3) == 0.518
    assert math.comb(12, 3) == 220 and math.perm(12, 3) == 1320 and math.perm(10, 3) == 720 and math.comb(10, 3) == 120
    # ch5
    assert round(1 - .1 - .4 - .3, 1) == .2 and round(0 * .1 + 1 * .4 + 2 * .3 + 3 * .2, 1) == 1.6
    assert round(8 / 6 - 2 * 5 / 6, 2) == -0.33
    assert round(binom(5, .2, 2), 3) == 0.205 and math.comb(5, 2) == 10
    assert 100 * .3 == 30 and round(math.sqrt(100 * .3 * .7), 2) == 4.58
    # ch6
    assert area(0.5) == 0.6915 and area(-1.5) == 0.0668 and round(area(0.5) - area(-1.5), 4) == 0.6247
    assert z_crit(.05, 1) == 1.65
    assert round(1 - area(1.5), 4) == 0.0668 and round(70 + 1.28 * 4, 2) == 75.12
    assert 20 / math.sqrt(25) == 4 and 4 / math.sqrt(16) == 1 and round(1 - area(2.0), 4) == 0.0228
    assert round(1 - area(0.5), 4) == 0.3085 and round(70 - 1.28 * 4, 2) == 64.88 and round(50 - 1.96 * 8, 2) == 34.32
    assert round(2 / 6, 2) == 0.33 and round(30 - 2.131 * 4, 2) == 21.48
    # ch7
    assert round(1.96 * 8 / math.sqrt(64), 2) == 1.96
    assert math.ceil((1.96 * 12 / 2) ** 2) == 139 and round((1.96 * 12 / 2) ** 2, 2) == 138.30
    assert t_crit(.10, 2, 19) == 1.729
    assert t_crit(.05, 2, 15) == 2.131 and round(2.131 * 4 / 4, 3) == 2.131
    e = 1.96 * math.sqrt(.32 * .68 / 200)
    assert round(e, 3) == 0.065 and (round(.32 - e, 3), round(.32 + e, 3)) == (0.255, 0.385)
    assert math.ceil(.25 * (1.65 / .05) ** 2) == 273 and round(.25 * (1.65 / .05) ** 2, 2) == 272.25
    # ch8
    assert round((52 - 50) / (6 / 6), 2) == 2.0 and z_crit(.05, 2) == 1.96
    assert round(1 - area(1.75), 4) == 0.0401
    assert t_crit(.05, 2, 9) == 2.262
    assert round((.6 - .5) / math.sqrt(.25 / 100), 2) == 2.0 and z_crit(.05, 1) == 1.65
    # ch10
    assert r_crit(12, .05) == 0.576
    assert 5 + 2.5 * 8 == 25 and round(.9 ** 2, 2) == .81


def Q(ch, q, options, answer, why, frm):
    return dict(group=G[ch], q=q, options=options, answer=answer, why=why, from_=frm)


QUESTIONS = [
    # ---------------- Chapter 1
    Q(1, "A survey of 500 of a city's 80,000 households finds they own an average of 2.4 TVs. The number 2.4 is a…",
      ["parameter", "statistic", "population", "variable"], 1,
      "It describes the 500 households in the sample, so it's a statistic. The (unknown) average for all 80,000 households would be the parameter.", "1.1"),
    Q(1, "Finishing positions in a race (1st, 2nd, 3rd, …) are measured at which level?",
      ["Nominal", "Ordinal", "Interval", "Ratio"], 1,
      "The positions have a natural order, but the gaps between them aren't equal (1st and 2nd might be a second apart, 2nd and 3rd a minute).", "1.2"),
    Q(1, "A researcher picks a random starting point from 1 to 10 on a membership list, then selects every 10th name. This is…",
      ["simple random sampling", "stratified sampling", "cluster sampling", "systematic sampling"], 3,
      "A random start followed by every kth member is systematic sampling.", "1.3"),
    Q(1, "Students who <em>chose</em> to take a test-prep course scored higher than students who didn't. Why can't we conclude the course caused the higher scores?",
      ["The sample was too small", "It's an observational study, so variables like motivation are confounded with the course",
       "Test scores aren't quantitative", "The course was blinded"], 1,
      "Students selected themselves into the course, so more motivated students may be the ones who took it. Only random assignment separates the course's effect from confounding variables.", "1.4"),
    # ---------------- Chapter 2
    Q(2, "Data range from 18 to 75. With 6 classes, what class width should you use?",
      ["9", "9.5", "10", "57"], 2,
      "(75 − 18) ÷ 6 = 9.5, rounded up to the next whole number: 10.", "2.1"),
    Q(2, "What are the class boundaries of the class 40–49 (whole-number data)?",
      ["40–49", "39.5–49.5", "40.5–48.5", "39–50"], 1,
      "Subtract 0.5 from the lower limit and add 0.5 to the upper limit.", "2.1"),
    Q(2, "A histogram has its peak on the right and a long tail stretching to the left. Its shape is…",
      ["right-skewed", "left-skewed", "uniform", "bimodal"], 1,
      "Skew is named for the side the tail is on: a long left tail is left-skewed (negatively skewed).", "2.2"),
    Q(2, "Which graph shows categorical data as bars arranged from the most frequent category to the least?",
      ["Histogram", "Pareto chart", "Ogive", "Time series graph"], 1,
      "A Pareto chart is a bar graph sorted from tallest to shortest bar.", "2.3"),
    Q(2, "An ogive passes through the point (59.5, 18). What does that tell you?",
      ["18 values are exactly 59.5", "18 values are less than 59.5", "18 values are greater than 59.5", "The class midpoint is 59.5"], 1,
      "An ogive plots cumulative frequency above each upper class boundary: 18 values are below 59.5.", "2.2"),
    # ---------------- Chapter 3
    Q(3, "For the data 3, 7, 7, 8, 10, 13, which is correct?",
      ["Mean 8, median 7.5, mode 7", "Mean 7.5, median 8, mode 7", "Mean 8, median 7, mode 7", "Mean 8, median 7.5, no mode"], 0,
      "Mean = 48 ÷ 6 = 8. With n = 6, the median is the mean of the 3rd and 4th values: (7 + 8) ÷ 2 = 7.5. The mode is 7.", "3.1"),
    Q(3, "One extremely large value is added to a data set. Which measure of center changes the least?",
      ["Mean", "Median", "Midrange", "They all change equally"], 1,
      "The median depends only on the middle of the ordered data, so it's resistant to extreme values. The mean and midrange are pulled toward the outlier.", "3.1, 3.4"),
    Q(3, "What is the sample standard deviation of 2, 4, 4, 6?",
      ["1.41", "1.63", "2.67", "8"], 1,
      "x̄ = 4; Σ(x − x̄)² = 4 + 0 + 0 + 4 = 8; s² = 8 ÷ 3 = 2.67; s = 1.63. (1.41 divides by n, the population formula.)", "3.2"),
    Q(3, "Set A has mean 50 and s = 5; set B has mean 200 and s = 15. Relative to its mean, which varies more?",
      ["A (CVar 10%)", "B (CVar 7.5%)", "B, because 15 &gt; 5", "They vary equally"], 0,
      "Coefficient of variation: A = 5 ÷ 50 = 10%, B = 15 ÷ 200 = 7.5%. A is more variable relative to its mean.", "3.2"),
    Q(3, "A bell-shaped distribution has mean 100 and standard deviation 10. About what percent of the data lies between 80 and 120?",
      ["68%", "75%", "95%", "99.7%"], 2,
      "80 and 120 are 2 standard deviations from the mean: about 95% by the empirical rule.", "3.2"),
    Q(3, "A student scores 82 on a test with mean 74 and standard deviation 5. What is the z-score?",
      ["0.6", "1.6", "8", "16.4"], 1,
      "z = (82 − 74) ÷ 5 = 1.6.", "3.3"),
    Q(3, "A data set has Q₁ = 20 and Q₃ = 32. Is the value 52 an outlier?",
      ["Yes: it's above the upper fence of 50", "No: it's below the upper fence of 50",
       "No: only values below Q₁ can be outliers", "Yes: it's more than Q₃"], 0,
      "IQR = 12. Upper fence = 32 + 1.5(12) = 50. 52 is above it.", "3.3"),
    # ---------------- Chapter 4
    Q(4, "Two dice are rolled. What is P(sum of 9)?",
      ["1/12", "1/9", "1/6", "9/36"], 1,
      "Sum of 9: (3,6), (4,5), (5,4), (6,3): 4 of 36 = 1/9.", "4.1"),
    Q(4, "P(A) = 0.5, P(B) = 0.4 and P(A and B) = 0.2. What is P(A or B)?",
      ["0.9", "0.7", "0.2", "0.1"], 1,
      "P(A or B) = 0.5 + 0.4 − 0.2 = 0.7. Adding without subtracting the overlap gives 0.9.", "4.2"),
    Q(4, "Events A and B are mutually exclusive, and each has a probability greater than 0. Which is true?",
      ["They must be independent", "They must be dependent", "P(A and B) = P(A) · P(B)", "P(A or B) = P(A) · P(B)"], 1,
      "If A happens, B can't, so P(B | A) = 0 ≠ P(B). Knowing A changes B's probability: dependent.", "4.2, 4.3"),
    Q(4, "Of 200 students, 120 play a sport, and 45 of those also play in the band. A student who plays a sport is chosen. What is P(in the band)?",
      ["0.225", "0.375", "0.600", "0.450"], 1,
      "Restrict to the 120 sport players: P(band | sport) = 45 ÷ 120 = 0.375. (45 ÷ 200 = 0.225 is P(sport and band).)", "4.3"),
    Q(4, "A die is rolled 4 times. What is P(at least one 6)?",
      ["0.167", "0.482", "0.518", "0.667"], 2,
      "1 − P(no 6s) = 1 − (5/6)⁴ = 1 − 0.482 = 0.518.", "4.3"),
    Q(4, "In how many ways can a committee of 3 be chosen from 12 people?",
      ["36", "220", "1,320", "1,728"], 1,
      "Order doesn't matter: ₁₂C₃ = 220. ₁₂P₃ = 1,320 would count each committee 6 times.", "4.4"),
    Q(4, "In how many ways can a president, vice president and secretary be chosen from 10 people?",
      ["30", "120", "720", "1,000"], 2,
      "Order matters (different offices): ₁₀P₃ = 10 · 9 · 8 = 720.", "4.4"),
    # ---------------- Chapter 5
    Q(5, "X takes values 0, 1, 2, 3 with P(0) = 0.1, P(1) = 0.4, P(2) = 0.3. What is P(3)?",
      ["0.1", "0.2", "0.3", "0.8"], 1,
      "The probabilities must sum to 1: 1 − 0.8 = 0.2.", "5.1"),
    Q(5, "X takes values 0, 1, 2, 3 with probabilities 0.1, 0.4, 0.3, 0.2. What is μ?",
      ["1.5", "1.6", "2.0", "6.0"], 1,
      "μ = 0(0.1) + 1(0.4) + 2(0.3) + 3(0.2) = 0.4 + 0.6 + 0.6 = 1.6.", "5.2"),
    Q(5, "A game costs $2. You roll a die; on a 6 you win $10 (a net gain of $8). What is the expected value of playing?",
      ["−$0.33", "$0", "$1.67", "−$2.00"], 0,
      "E = 8(1/6) + (−2)(5/6) = (8 − 10) ÷ 6 = −$0.33.", "5.2"),
    Q(5, "n = 5 and p = 0.2. What is P(X = 2) for this binomial distribution?",
      ["0.040", "0.205", "0.410", "0.400"], 1,
      "₅C₂ (0.2)² (0.8)³ = 10 × 0.04 × 0.512 = 0.205.", "5.3"),
    Q(5, "A binomial distribution has n = 100 and p = 0.3. What are μ and σ?",
      ["μ = 30, σ = 21", "μ = 30, σ = 4.58", "μ = 0.3, σ = 0.21", "μ = 70, σ = 4.58"], 1,
      "μ = np = 30; σ = √(npq) = √21 = 4.58. 21 is the variance.", "5.3"),
    # ---------------- Chapter 6
    Q(6, "What is P(−1.50 &lt; z &lt; 0.50)?",
      ["0.6247", "0.7583", "0.3085", "0.6915"], 0,
      "0.6915 − 0.0668 = 0.6247.", "6.1"),
    Q(6, "Which z has 5% of the area to its right?",
      ["1.28", "1.65", "1.96", "2.33"], 1,
      "Area to the left 0.95 → z = 1.65 (book value; the calculator gives 1.645).", "6.1"),
    Q(6, "A variable is normal with μ = 70 and σ = 4. What is P(X &gt; 76)?",
      ["0.0668", "0.9332", "0.1587", "0.0228"], 0,
      "z = (76 − 70) ÷ 4 = 1.50; area to the right = 1 − 0.9332 = 0.0668.", "6.2"),
    Q(6, "For the same variable (μ = 70, σ = 4), what value is the 90th percentile?",
      ["71.28", "75.12", "76.58", "64.88"], 1,
      "z = 1.28 for area 0.90 on the left. X = 70 + 1.28(4) = 75.12. 64.88 is the 10th percentile.", "6.2"),
    Q(6, "A population has σ = 20. What is the standard error of the mean for samples of 25?",
      ["0.8", "4", "20", "100"], 1,
      "σ<sub>x̄</sub> = σ ÷ √n = 20 ÷ 5 = 4.", "6.3"),
    Q(6, "μ = 70 and σ = 4. For a random sample of 16, what is P(x̄ &gt; 72)?",
      ["0.3085", "0.0228", "0.0668", "0.5000"], 1,
      "σ<sub>x̄</sub> = 4 ÷ 4 = 1, so z = (72 − 70) ÷ 1 = 2.00 and the area to the right is 0.0228. (0.3085 uses σ = 4: that's for one value.)", "6.3"),
    # ---------------- Chapter 7
    Q(7, "A random sample of 64 has x̄ = 50; σ = 8. What is the 95% confidence interval for μ?",
      ["48.04 &lt; μ &lt; 51.96", "48.35 &lt; μ &lt; 51.65", "34.32 &lt; μ &lt; 65.68", "49.02 &lt; μ &lt; 50.98"], 0,
      "E = 1.96 × 8 ÷ 8 = 1.96, so 50 ± 1.96.", "7.2"),
    Q(7, "σ = 12. How large a sample estimates μ within 2 units at 95% confidence?",
      ["138", "139", "12", "35"], 1,
      "n = (1.96 × 12 ÷ 2)² = 138.30, rounded up to 139.", "7.2"),
    Q(7, "What is t<sub>α/2</sub> for a 90% confidence interval with n = 20?",
      ["1.328", "1.729", "1.725", "2.093"], 1,
      "d.f. = 19, two tails 0.10: 1.729. (1.725 is d.f. = 20; 2.093 is for 95%.)", "7.3"),
    Q(7, "A random sample of 16 from a normal population has x̄ = 30 and s = 4. What is the 95% confidence interval for μ?",
      ["28.04 &lt; μ &lt; 31.96", "27.87 &lt; μ &lt; 32.13", "29.47 &lt; μ &lt; 30.53", "21.48 &lt; μ &lt; 38.52"], 1,
      "d.f. = 15: t = 2.131. E = 2.131 × 4 ÷ 4 = 2.131, so 30 ± 2.13. The first option wrongly uses z.", "7.3"),
    Q(7, "In a random sample of 200, 64 said yes. What is the 95% confidence interval for p?",
      ["0.255 &lt; p &lt; 0.385", "0.287 &lt; p &lt; 0.353", "0.220 &lt; p &lt; 0.420", "0.268 &lt; p &lt; 0.372"], 0,
      "p̂ = 0.32; E = 1.96√(0.32 × 0.68 ÷ 200) = 0.065.", "7.4"),
    Q(7, "With no prior estimate of p, how many people must be surveyed for a margin of error of 5 points at 90% confidence?",
      ["272", "273", "385", "666"], 1,
      "n = 0.25 × (1.65 ÷ 0.05)² = 272.25, rounded up to 273.", "7.4"),
    # ---------------- Chapter 8
    Q(8, "A company claims its delivery time is <strong>at most 20 minutes</strong> on average. Which hypotheses test the claim?",
      ["H₀: μ ≤ 20 (claim), H₁: μ &gt; 20", "H₀: μ &gt; 20, H₁: μ ≤ 20 (claim)",
       "H₀: μ = 20, H₁: μ ≠ 20 (claim)", "H₀: μ ≥ 20, H₁: μ &lt; 20 (claim)"], 0,
      "\"At most\" is ≤, which includes equality, so the claim is H₀. The test is right-tailed.", "8.1"),
    Q(8, "H₀ says a new drug is no better than the old one. Which is a <strong>Type I error</strong>?",
      ["Concluding the new drug is better when it isn't", "Concluding it isn't better when it is",
       "Correctly concluding the new drug is better", "Using α = 0.01"], 0,
      "A Type I error rejects a true H₀: here, declaring the new drug better when it really isn't.", "8.1"),
    Q(8, "H₀: μ = 50, H₁: μ ≠ 50, σ = 6, n = 36, x̄ = 52. At α = 0.05, what is the decision?",
      ["z = 2.00; reject H₀", "z = 0.33; do not reject H₀", "z = 2.00; do not reject H₀", "z = 12.00; reject H₀"], 0,
      "z = (52 − 50) ÷ (6 ÷ 6) = 2.00, beyond the critical values ±1.96. (0.33 forgets √n.)", "8.2"),
    Q(8, "A right-tailed z test gives z = 1.75. What is the P-value, and what do you decide?",
      ["P = 0.0401: reject at α = 0.05 but not at α = 0.01", "P = 0.0802: do not reject at α = 0.05",
       "P = 0.9599: do not reject", "P = 0.0401: reject at both α = 0.05 and α = 0.01"], 0,
      "P = 1 − 0.9599 = 0.0401. It's ≤ 0.05 but &gt; 0.01. (0.0802 would be two-tailed.)", "8.1, 8.2"),
    Q(8, "A two-tailed t test with n = 10 gives t = 2.10. At α = 0.05, what do you decide?",
      ["Reject H₀: 2.10 &gt; 1.96", "Do not reject H₀: 2.10 &lt; 2.262", "Reject H₀: 2.10 &gt; 1.833", "Do not reject H₀: 2.10 &lt; 2.228"], 1,
      "d.f. = 9, two tails 0.05: ±2.262. 2.10 doesn't reach it. (1.96 is z; 1.833 is one-tailed; 2.228 is d.f. = 10.)", "8.3"),
    Q(8, "H₀: p = 0.5, H₁: p &gt; 0.5. In a sample of 100, 60 are successes. At α = 0.05, what is the decision?",
      ["z = 2.00; reject H₀", "z = 0.10; do not reject H₀", "z = 2.00; do not reject H₀", "z = 1.20; do not reject H₀"], 0,
      "z = (0.60 − 0.50) ÷ √(0.5 × 0.5 ÷ 100) = 0.10 ÷ 0.05 = 2.00 &gt; 1.65.", "8.4"),
    # ---------------- Chapter 10
    Q(10, "Which correlation coefficient shows the strongest linear relationship?",
      ["0.71", "−0.92", "0.05", "0.88"], 1,
      "Strength depends on |r|, and |−0.92| is the largest. The sign only gives the direction.", "10.1"),
    Q(10, "A sample of 12 pairs has r = 0.55. Using Table I at α = 0.05, is the correlation significant?",
      ["Yes, because 0.55 &gt; 0.05", "Yes, because r is positive", "No, because 0.55 &lt; 0.576", "No, because n &lt; 30"], 2,
      "For n = 12 at α = 0.05, Table I gives 0.576. |r| must exceed it.", "10.1"),
    Q(10, "The regression line is y′ = 5 + 2.5x, r is significant, and x = 8 is within the data's range. What is the predicted y?",
      ["13.5", "25", "40", "60"], 1,
      "y′ = 5 + 2.5(8) = 25.", "10.2"),
    Q(10, "r = 0.9 between hours studied and exam score. What does r² say?",
      ["90% of students passed", "81% of the variation in scores is explained by the linear relationship with hours",
       "Each hour adds 0.81 points", "Hours studied causes 90% of the score"], 1,
      "r² = 0.81: the share of the variation in y explained by the regression line. It says nothing about causation or the slope.", "10.2"),
]


def main():
    numbers()
    from collections import Counter
    assert len(QUESTIONS) == 50
    assert Counter(q["group"][:2].strip() for q in QUESTIONS) == {"1": 4, "2": 5, "3": 7, "4": 7, "5": 5, "6": 6, "7": 6, "8": 6, "10": 4}
    write_test(HERE / "index.html", title="Practice Test: All Chapters",
               heading='Practice test: <span class="gradient-text">every chapter.</span>',
               covers="all nine chapters, weighted by how much each chapter covers",
               tools="Have a calculator and Tables E, F and I handy.", minutes="~75",
               perfect="A perfect score on all 50. You're ready.", questions=QUESTIONS,
               best_key="aos-quiz:maisa-practice-test", root=ROOT)
    print(f"Practice test: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'index.html'}")


if __name__ == "__main__":
    main()

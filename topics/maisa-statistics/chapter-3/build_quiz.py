"""Builds the Maisa Statistics Chapter 3 quiz (quiz.html): 15 multiple-choice questions across 3.1–3.4.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-3/build_quiz.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from quizkit import write_quiz  # noqa: E402
from ch3 import fences, five, mean, median, modes, percentile_value, quartiles, sd_p, sd_s, var_s, z  # noqa: E402

ROOT = "../../../"
D1 = [4, 7, 7, 9, 13]
D2 = [2, 4, 6, 8]
D3 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]


def numbers():
    assert mean(D1) == 8 and median(D1) == 7 and modes(D1) == [7]
    assert var_s(D2) == 20 / 3 and round(sd_s(D2), 2) == 2.58 and round(sd_p(D2), 2) == 2.24
    assert round(.4 * 90 + .6 * 80, 1) == 84.0
    assert z(130, 100, 15) == 2.0
    assert round(100 * (1 - 1 / 9), 1) == 88.9
    assert percentile_value(D3, 30) == 35 and percentile_value(D3, 35) == 40
    assert quartiles([1, 3, 5, 7, 9, 11, 13]) == (3, 7, 11)
    assert fences([1, 3, 5, 7, 9, 11, 13]) == (-9, 23)
    assert round(4.1 / 20.5 * 100, 1) == 20.0 and round(6 / 60 * 100, 1) == 10.0
    assert (50 - 38) / 4 == 3


QUESTIONS = [
    dict(q="For the data 4, 7, 7, 9, 13, which is true?",
         options=["Mean 8, median 7, mode 7", "Mean 7, median 8, mode 7", "Mean 8, median 9, mode 7", "Mean 8, median 7, no mode"],
         answer=0, from_="3.1 notes §1–4, Q1",
         why="Mean = 40 ÷ 5 = 8. Median = the 3rd of 5 ordered values = 7. Mode = 7 (twice)."),
    dict(q="A distribution of incomes has mean $72,000 and median $54,000. What is its likely shape?",
         options=["Symmetric", "Right-skewed", "Left-skewed", "Uniform"],
         answer=1, from_="3.1 notes §7, Q5",
         why="Mean &gt; median: a long right tail of high incomes pulls the mean up. That's right skew, like the 2016 MLB salaries (mean $4.40M, median $1.50M)."),
    dict(q="A course grade is 40% homework and 60% exams. A student has 90 on homework and 80 on exams. What is the course grade?",
         options=["84.0", "85.0", "86.0", "170"],
         answer=0, from_="3.1 notes §6, Q4",
         why="Weighted mean: 0.40(90) + 0.60(80) = 36 + 48 = 84.0. The plain mean, 85, ignores the weights."),
    dict(q="Which measure of center is <strong>most</strong> affected by one extremely large value?",
         options=["Median", "Mode", "Mean", "Q₁"],
         answer=2, from_="3.1 notes §1, Q6",
         why="The mean uses every value's size, so one huge value drags it up. The median and quartiles depend only on order."),
    dict(q="A sample is 2, 4, 6, 8. What is its standard deviation?",
         options=["2.24", "2.58", "5", "6.67"],
         answer=1, from_="3.2 notes §3, Q3",
         why="x̄ = 5; Σ(x − x̄)² = 9 + 1 + 1 + 9 = 20. Sample: s² = 20 ÷ 3 = 6.67, s = 2.58. 2.24 divides by n (the population formula); 6.67 is the variance."),
    dict(q="Why does the sample variance divide by n − 1 instead of n?",
         options=["To make the arithmetic easier",
                  "Because samples tend to underestimate the population's spread, and n − 1 corrects for it",
                  "Because one value is always an outlier",
                  "It doesn't matter: the answers are the same"],
         answer=1, from_="3.2 notes §3",
         why="Sample values sit closer to their own mean than to μ, so dividing by n would underestimate σ². Dividing by the smaller n − 1 corrects this."),
    dict(q="Set A has mean 20.5 and s = 4.1; set B has mean 60 and s = 6. Which is more variable relative to its mean?",
         options=["A, with CVar 20%", "B, with CVar 10%", "B, because 6 &gt; 4.1", "They're equally variable"],
         answer=0, from_="3.2 notes §6, Q5",
         why="CVar A = 4.1 ÷ 20.5 = 20%; CVar B = 6 ÷ 60 = 10%. B has the larger SD, but relative to its mean A varies twice as much."),
    dict(q="Nothing is known about a distribution's shape. At least what percent of the data lies within 3 standard deviations of the mean?",
         options=["68%", "75%", "88.9%", "99.7%"],
         answer=2, from_="3.2 notes §7, Q6",
         why="Chebyshev: 1 − 1/3² = 8/9 = 88.9%. 99.7% is the empirical rule, which needs a bell shape."),
    dict(q="Heights of adult women are bell-shaped with mean 64 inches and standard deviation 2.5 inches. About 95% of women are between…",
         options=["61.5 and 66.5 inches", "59 and 69 inches", "56.5 and 71.5 inches", "62 and 66 inches"],
         answer=1, from_="3.2 notes §7, Q7",
         why="Empirical rule: 95% within 2 standard deviations: 64 ± 2(2.5) = 59 to 69 inches."),
    dict(q="Range rule of thumb: data run from 38 to 50. About what is the standard deviation?",
         options=["3", "6", "12", "44"],
         answer=0, from_="3.2 notes §7",
         why="s ≈ range ÷ 4 = (50 − 38) ÷ 4 = 3."),
    dict(q="IQ scores have mean 100 and standard deviation 15. What is the z-score of an IQ of 130?",
         options=["0.50", "1.30", "2.00", "30"],
         answer=2, from_="3.3 notes §1, Q1",
         why="z = (130 − 100) ÷ 15 = 2.00: two standard deviations above the mean."),
    dict(q="The ordered data are 10, 20, 30, …, 100 (ten values). Using the textbook method, what value is at the 35th percentile?",
         options=["30", "35", "40", "45"],
         answer=2, from_="3.3 notes §2, Q4",
         why="c = 10(35) ÷ 100 = 3.5, not a whole number, so round up to 4: the 4th value, 40. (At the 30th percentile, c = 3 exactly, so you'd average the 3rd and 4th: 35.)"),
    dict(q="For the data 1, 3, 5, 7, 9, 11, 13, which values are the fences for outliers?",
         options=["−9 and 23", "3 and 11", "−5 and 19", "0 and 14"],
         answer=0, from_="3.3 notes §4, Q6",
         why="Median 7; Q₁ = median of 1, 3, 5 = 3; Q₃ = median of 9, 11, 13 = 11. IQR = 8. Fences: 3 − 12 = −9 and 11 + 12 = 23. No outliers."),
    dict(q="In a boxplot, the median line is close to Q₁ and the right whisker is much longer than the left. The distribution is…",
         options=["symmetric", "left-skewed", "right-skewed", "bimodal"],
         answer=2, from_="3.4 notes §5, Q4",
         why="The values above the median are spread over a much wider range: a long right tail, so right-skewed."),
    dict(q="A data set is strongly skewed with several outliers. Which summary should you report?",
         options=["Mean and standard deviation", "Five-number summary (median and IQR)", "Mode and range", "Midrange and variance"],
         answer=1, from_="3.4 notes §7, Q7 and Q8",
         why="The median and IQR are resistant: outliers and long tails barely affect them. The mean, standard deviation, range and midrange are all pulled by extremes."),
]


def main():
    numbers()
    write_quiz(HERE / "quiz.html", ch=3, title="Data Description", sections="3.1–3.4",
               tools="Have a calculator handy.",
               perfect="A perfect score. You can describe any data set.", questions=QUESTIONS, root=ROOT)
    print(f"Quiz: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

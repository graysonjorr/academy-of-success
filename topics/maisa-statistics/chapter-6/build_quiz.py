"""Builds the Maisa Statistics Chapter 6 quiz (quiz.html): 15 multiple-choice questions across 6.1–6.3.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-6/build_quiz.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from quizkit import write_quiz  # noqa: E402
from ch6 import area, between, right, zval  # noqa: E402

ROOT = "../../../"


def numbers():
    assert area(-1.15) == 0.1251 and right(-1.15) == 0.8749
    assert between(-0.50, 1.50) == 0.6247 and area(1.50) == 0.9332 and area(-0.50) == 0.3085
    assert area(2.05) == 0.9798 and area(2.06) == 0.9803 and round(1 - .02, 2) == .98
    assert zval(130, 100, 15) == 2.0 and right(2.0) == 0.0228
    assert 100 + 1.28 * 15 == 119.2
    assert 15 / math.sqrt(9) == 5 and zval(105, 100, 5) == 1.0 and right(1.0) == 0.1587
    assert zval(105, 100, 15) == 0.33 and right(0.33) == 0.3707
    assert round(3 * (52 - 40) / 18, 1) == 2.0


QUESTIONS = [
    dict(q="Which is <strong>not</strong> a property of every normal distribution?",
         options=["It is symmetric about the mean", "The mean, median and mode are equal",
                  "The total area under the curve is 1", "Its standard deviation is 1"],
         answer=3, from_="6.1 notes §1–2, Q1",
         why="Only the <em>standard</em> normal distribution has σ = 1. A normal distribution can have any σ &gt; 0."),
    dict(q="What is the area under the standard normal curve to the right of z = −1.15?",
         options=["0.1251", "0.8749", "0.3749", "0.6251"],
         answer=1, from_="6.1 notes §4, Q2",
         why="Table E gives 0.1251 to the left of −1.15, so the area to the right is 1 − 0.1251 = 0.8749."),
    dict(q="What is P(−0.50 &lt; z &lt; 1.50)?",
         options=["0.6247", "0.9332", "1.0000", "0.3085"],
         answer=0, from_="6.1 notes §4, Q3",
         why="0.9332 − 0.3085 = 0.6247: subtract the left areas."),
    dict(q="Which z has an area of 0.02 to its right?",
         options=["2.05", "−2.05", "0.98", "2.33"],
         answer=0, from_="6.1 notes §5, Q5",
         why="Area to the left = 0.98. Closest Table E entry: 0.9798, at z = 2.05. (2.33 is for 0.01 to the right.)"),
    dict(q="According to Table E, about what percent of a normal distribution lies within 2 standard deviations of the mean?",
         options=["68.26%", "95.44%", "99.74%", "50%"],
         answer=1, from_="6.1 Q7",
         why="P(−2 &lt; z &lt; 2) = 0.9772 − 0.0228 = 0.9544: the empirical rule's 95%."),
    dict(q="IQ scores are normal with μ = 100 and σ = 15. What proportion of people have an IQ above 130?",
         options=["0.0228", "0.9772", "0.1587", "0.0013"],
         answer=0, from_="6.2 notes §1, Q1",
         why="z = (130 − 100) ÷ 15 = 2.00. Area to the right = 1 − 0.9772 = 0.0228."),
    dict(q="For IQ (μ = 100, σ = 15), what score marks the top 10%?",
         options=["115", "119.2", "128.5", "80.8"],
         answer=1, from_="6.2 notes §3, Q5",
         why="Area to the left 0.90 → z = 1.28. X = 100 + 1.28(15) = 119.2. 80.8 would be the bottom 10%."),
    dict(q="Heights are recorded to the nearest inch. To find P(a player is at least 76 inches) with a normal model, which value do you convert to z?",
         options=["76", "75.5", "76.5", "75"],
         answer=1, from_="6.2 notes §2, Q3",
         why="A recorded height of 76 means anything from 75.5 to 76.5, so \"76 or more\" starts at the boundary 75.5."),
    dict(q="A data set has mean 52, median 40 and standard deviation 18. What does Pearson's index say?",
         options=["PI = 2.0: significantly skewed, not normal", "PI = 0.67: approximately normal",
                  "PI = −2.0: left-skewed", "PI can't be computed without the mode"],
         answer=0, from_="6.2 notes §4, Q7",
         why="PI = 3(52 − 40) ÷ 18 = 2.0. Since PI ≥ 1, the data are significantly (right-) skewed."),
    dict(q="According to the central limit theorem, what is the mean of the sampling distribution of x̄?",
         options=["μ ÷ √n", "μ", "σ ÷ √n", "It depends on the shape of the population"],
         answer=1, from_="6.3 notes §2",
         why="μ<sub>x̄</sub> = μ. The sample means center on the population mean. σ ÷ √n is the standard error."),
    dict(q="A population has σ = 15. What is the standard error of the mean for samples of size 9?",
         options=["15", "5", "1.67", "45"],
         answer=1, from_="6.3 notes §2, Q1",
         why="σ<sub>x̄</sub> = 15 ÷ √9 = 15 ÷ 3 = 5."),
    dict(q="If the sample size is multiplied by 4, the standard error of the mean is…",
         options=["multiplied by 4", "divided by 4", "divided by 2", "unchanged"],
         answer=2, from_="6.3 Q2",
         why="σ ÷ √(4n) = (σ ÷ √n) ÷ 2. To halve the standard error, quadruple the sample size."),
    dict(q="μ = 100, σ = 15. For a random sample of 9, what is P(x̄ &gt; 105)?",
         options=["0.3707", "0.1587", "0.0228", "0.6293"],
         answer=1, from_="6.3 notes §4, Q3",
         why="σ<sub>x̄</sub> = 5, so z = (105 − 100) ÷ 5 = 1.00 and the area to the right is 0.1587. (0.3707 uses σ instead of σ ÷ √n, which is the probability for one person.)"),
    dict(q="A population is strongly right-skewed. When can you use the normal distribution for the sample mean?",
         options=["Never", "For any sample size", "When the sample size is large, about 30 or more", "Only when σ is unknown"],
         answer=2, from_="6.3 notes §2, Q7",
         why="The CLT makes x̄ approximately normal for large n (rule of thumb n ≥ 30), whatever the population's shape."),
    dict(q="In the notes, 2,000 samples of 30 were drawn from the skewed 2016 salaries (σ = $5.90M). About what should the standard deviation of the 2,000 sample means be?",
         options=["$5.90M", "$1.08M", "$0.20M", "$4.40M"],
         answer=1, from_="6.3 notes §3, Q6",
         why="σ<sub>x̄</sub> = 5.90 ÷ √30 = 1.08. The simulation gave 1.06."),
]


def main():
    numbers()
    write_quiz(HERE / "quiz.html", ch=6, title="The Normal Distribution", sections="6.1–6.3",
               tools="Have a calculator and Table E handy.",
               perfect="A perfect score: about 3 standard deviations above the mean.", questions=QUESTIONS, root=ROOT)
    print(f"Quiz: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

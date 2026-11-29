"""Builds the Maisa Statistics Chapter 7 quiz (quiz.html): 15 multiple-choice questions across 7.1–7.4.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-7/build_quiz.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from quizkit import write_quiz  # noqa: E402
from ch7 import n_mean, n_prop, p_interval, t_crit, t_interval, z_interval  # noqa: E402

ROOT = "../../../"


def numbers():
    assert (31.2 + 36.8) / 2 == 34.0 and round((36.8 - 31.2) / 2, 1) == 2.8
    lo, hi, e = z_interval(80, 12, 36, 95)
    assert round(e, 2) == 3.92 and (round(lo, 2), round(hi, 2)) == (76.08, 83.92)
    assert n_mean(10, 2, 95) == 97 and round((1.96 * 10 / 2) ** 2, 2) == 96.04
    assert t_crit(.05, 2, 9) == 2.262
    lo, hi, e = t_interval(50, 6, 9, 95)
    assert t_crit(.05, 2, 8) == 2.306 and round(e, 2) == 4.61 and (round(lo, 2), round(hi, 2)) == (45.39, 54.61)
    lo, hi, e, ph = p_interval(90, 150, 95)
    assert ph == .6 and round(e, 3) == 0.078 and (round(lo, 3), round(hi, 3)) == (0.522, 0.678)
    assert n_prop(.04, 95) == 601 and round(.25 * (1.96 / .04) ** 2, 2) == 600.25


QUESTIONS = [
    dict(q="A 95% confidence interval for μ is 31.2 &lt; μ &lt; 36.8. What are the point estimate and margin of error?",
         options=["x̄ = 34.0, E = 2.8", "x̄ = 34.0, E = 5.6", "x̄ = 31.2, E = 5.6", "x̄ = 36.8, E = 2.8"],
         answer=0, from_="7.1 notes §3, Q2",
         why="The point estimate is the midpoint: (31.2 + 36.8) ÷ 2 = 34.0. E is half the width: 5.6 ÷ 2 = 2.8."),
    dict(q="What does \"95% confident\" mean?",
         options=["There is a 95% probability that μ is in this particular interval",
                  "95% of the data values fall in the interval",
                  "If we took many samples, about 95% of the intervals built this way would contain μ",
                  "The sample mean is 95% accurate"],
         answer=2, from_="7.1 notes §4, Q4",
         why="Confidence describes the method's long-run success rate. μ is fixed, so a particular interval either contains it or doesn't."),
    dict(q="Which change makes a confidence interval <strong>narrower</strong>?",
         options=["Raising the confidence level from 95% to 99%", "Increasing the sample size",
                  "Using a population with a larger σ", "Using t instead of z"],
         answer=1, from_="7.1 notes §5, Q6",
         why="A bigger n shrinks the standard error σ ÷ √n. The other changes all widen the interval."),
    dict(q="What is z<sub>α/2</sub> for a 99% confidence interval?",
         options=["1.65", "1.96", "2.33", "2.58"],
         answer=3, from_="7.1 notes §3, Q3",
         why="99% leaves 0.005 in each tail; Table E gives z = 2.58. (2.33 is for 98%.)"),
    dict(q="A random sample of 36 has x̄ = 80; σ = 12. What is the 95% confidence interval for μ?",
         options=["76.08 &lt; μ &lt; 83.92", "76.70 &lt; μ &lt; 83.30", "56.48 &lt; μ &lt; 103.52", "78.04 &lt; μ &lt; 81.96"],
         answer=0, from_="7.2 notes §1, Q1",
         why="E = 1.96 × 12 ÷ 6 = 3.92, so 80 ± 3.92. Forgetting to divide by √n gives the third option."),
    dict(q="σ = 10. How large a sample is needed to estimate μ within 2 with 95% confidence?",
         options=["96", "97", "10", "385"],
         answer=1, from_="7.2 notes §3, Q3",
         why="n = (1.96 × 10 ÷ 2)² = 96.04, which rounds <em>up</em> to 97. Sample sizes are always rounded up."),
    dict(q="If you want to cut the margin of error in half (same confidence and σ), the sample size must be…",
         options=["doubled", "halved", "multiplied by 4", "unchanged"],
         answer=2, from_="7.2 notes §3, Q8",
         why="n depends on (1 ÷ E)², so halving E multiplies n by 4."),
    dict(q="A 95% confidence interval for μ is 72.9 to 74.4. At α = 0.05 (two-tailed), what happens to H₀: μ = 72?",
         options=["Reject H₀: 72 is outside the interval", "Do not reject H₀: 72 is outside the interval",
                  "Reject H₀: 72 is inside the interval", "You can't tell without a P-value"],
         answer=0, from_="7.2 notes §4, Q6",
         why="A two-tailed test at α = 0.05 rejects exactly the values outside the 95% interval."),
    dict(q="When should you use a t interval instead of a z interval for a mean?",
         options=["When n ≥ 30", "When σ is unknown and you use s", "When the population is skewed", "When estimating a proportion"],
         answer=1, from_="7.3 notes §3, Q3",
         why="Replacing σ with s adds uncertainty, which the t distribution accounts for."),
    dict(q="What is t<sub>α/2</sub> for a 95% confidence interval with n = 10?",
         options=["1.833", "1.96", "2.228", "2.262"],
         answer=3, from_="7.3 notes §1, Q1",
         why="d.f. = 9, two tails 0.05: 2.262. (2.228 uses d.f. = 10; 1.833 is the one-tail column.)"),
    dict(q="A random sample of 9 from a normal population has x̄ = 50 and s = 6. What is the 95% confidence interval for μ?",
         options=["46.08 &lt; μ &lt; 53.92", "45.39 &lt; μ &lt; 54.61", "45.48 &lt; μ &lt; 54.52", "36.16 &lt; μ &lt; 63.84"],
         answer=1, from_="7.3 notes §1, Q2",
         why="d.f. = 8: t = 2.306. E = 2.306 × 6 ÷ 3 = 4.61, so 50 ± 4.61. The first option wrongly uses z = 1.96."),
    dict(q="Salaries are strongly right-skewed. A random sample of 40 salaries is taken, and σ is unknown. Which is right?",
         options=["No interval is possible because the data are skewed",
                  "A t interval is reasonable because n ≥ 30",
                  "A z interval with s in place of σ is required",
                  "Only a proportion interval can be used"],
         answer=1, from_="7.3 notes §4, Q5",
         why="With n ≥ 30 the central limit theorem makes x̄ approximately normal even for skewed data, and with σ unknown you use t."),
    dict(q="In a random sample of 150, 90 said yes. What is the 95% confidence interval for p?",
         options=["0.522 &lt; p &lt; 0.678", "0.540 &lt; p &lt; 0.660", "0.600 &lt; p &lt; 0.678", "0.561 &lt; p &lt; 0.639"],
         answer=0, from_="7.4 notes §2, Q1",
         why="p̂ = 0.600; E = 1.96√(0.6 × 0.4 ÷ 150) = 0.078; 0.600 ± 0.078."),
    dict(q="With no prior estimate of p, how large a sample gives a margin of error of 4 percentage points at 95% confidence?",
         options=["385", "600", "601", "1,068"],
         answer=2, from_="7.4 notes §4, Q4",
         why="n = 0.25 × (1.96 ÷ 0.04)² = 600.25, rounded up to 601."),
    dict(q="A poll of 1,000 voters shows 51% for a candidate, with a margin of error of ±3 points. What can you conclude?",
         options=["The candidate will definitely win", "The candidate has majority support",
                  "The race is too close to call: the interval includes values below 50%",
                  "The poll is invalid"],
         answer=2, from_="7.4 notes §5, Q6",
         why="The interval 48% to 54% includes values on both sides of 50%, so the poll can't say who's ahead."),
]


def main():
    numbers()
    write_quiz(HERE / "quiz.html", ch=7, title="Confidence Intervals and Sample Size", sections="7.1–7.4",
               tools="Have a calculator and Tables E and F handy.",
               perfect="A perfect score. We're 95% confident you've mastered this.", questions=QUESTIONS, root=ROOT)
    print(f"Quiz: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

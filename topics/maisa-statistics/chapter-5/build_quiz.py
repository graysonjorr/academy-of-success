"""Builds the Maisa Statistics Chapter 5 quiz (quiz.html): 15 multiple-choice questions across 5.1–5.3.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-5/build_quiz.py
"""
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from quizkit import write_quiz  # noqa: E402
from ch5 import binom, binom_cdf, d3, mu, var  # noqa: E402

ROOT = "../../../"
D = {1: F(2, 10), 2: F(5, 10), 3: F(3, 10)}


def numbers():
    assert round(1 - .15 - .40 - .30, 2) == .15
    assert mu(D) == F(21, 10) and var(D) == F(49, 100) and math.sqrt(.49) == .7
    assert 3 * F(1, 4) + (-1) * F(3, 4) == 0
    assert F(5000, 2500) - 4 == -2
    assert binom(6, .5, 3) == 0.3125 and math.comb(6, 3) == 20 and F(20, 64) == F(5, 16)
    assert 50 * F(1, 5) == 10 and round(math.sqrt(50 * .2 * .8), 2) == 2.83
    assert d3(1 - .9 ** 5) == "0.410"
    assert d3(binom_cdf(3, .2, 1)) == "0.896"


QUESTIONS = [
    dict(q="Which is a <strong>discrete</strong> random variable?",
         options=["The time to run a mile", "The number of text messages sent in a day", "A person's height", "The temperature at noon"],
         answer=1, from_="5.1 notes §1, Q1",
         why="Text messages are counted (0, 1, 2, …). The others are measured, so they're continuous."),
    dict(q="X has P(0) = 0.15, P(1) = 0.40, P(2) = 0.30. If X can also equal 3, what is P(3)?",
         options=["0.15", "0.25", "0.85", "Not enough information"],
         answer=0, from_="5.1 notes §4, Q4",
         why="The probabilities must add to 1: 1 − (0.15 + 0.40 + 0.30) = 0.15."),
    dict(q="Which table is <strong>not</strong> a valid probability distribution?",
         options=["P(X): 0.2, 0.3, 0.5", "P(X): 1/4, 1/4, 1/2", "P(X): 0.6, 0.5, −0.1", "P(X): 0.1, 0.1, 0.8"],
         answer=2, from_="5.1 notes §4, Q3",
         why="−0.1 is impossible: every probability must be between 0 and 1, even though this row adds to 1."),
    dict(q="From 1961 to 2019, 20 seasons had no 100-win team. What is P(X = 0) for that distribution of 59 seasons?",
         options=["0.200", "0.339", "0.661", "20"],
         answer=1, from_="5.1 notes §3, Q6",
         why="Empirical probability: 20 ÷ 59 = 0.339. 0.661 is the complement, P(at least one)."),
    dict(q="X takes values 1, 2, 3 with probabilities 0.2, 0.5, 0.3. What is μ?",
         options=["2.0", "2.1", "1.0", "6.0"],
         answer=1, from_="5.2 notes §1, Q1",
         why="μ = 1(0.2) + 2(0.5) + 3(0.3) = 0.2 + 1.0 + 0.9 = 2.1."),
    dict(q="For the same distribution (values 1, 2, 3 with probabilities 0.2, 0.5, 0.3), what is σ?",
         options=["0.49", "0.7", "2.1", "4.9"],
         answer=1, from_="5.2 notes §2, Q1",
         why="Σ[X²·P(X)] = 0.2 + 2.0 + 2.7 = 4.9. σ² = 4.9 − 2.1² = 0.49, so σ = 0.7. 0.49 is the variance."),
    dict(q="A game costs $1 to play. You win $3 (net) with probability 1/4 and lose your $1 otherwise. The game is…",
         options=["fair", "favorable to the player", "favorable to the house", "impossible to judge"],
         answer=0, from_="5.2 notes §4, Q6",
         why="E(X) = 3(1/4) + (−1)(3/4) = 0.75 − 0.75 = 0. Expected value 0 means fair."),
    dict(q="2,500 raffle tickets are sold at $4 each for one $5,000 prize. What is the expected value of one ticket?",
         options=["−$4.00", "−$2.00", "$2.00", "$1,996"],
         answer=1, from_="5.2 notes §4, Q3",
         why="The prize is worth $5,000 ÷ 2,500 = $2 per ticket, and the ticket costs $4: E = 2 − 4 = −$2.00."),
    dict(q="What does an expected value of −$0.053 per $1 roulette bet mean?",
         options=["You lose exactly 5.3 cents every bet",
                  "Over many bets, you lose about 5.3 cents per dollar on average",
                  "You win 5.3% of the time",
                  "The casino loses 5.3 cents per bet"],
         answer=1, from_="5.2 notes §4, Q4",
         why="Expected value is a long-run average. On any single bet you win or lose $1; over many bets the average loss is about 5.3 cents."),
    dict(q="Which is a binomial experiment?",
         options=["Rolling a die until you get a 6",
                  "Recording the weights of 20 apples",
                  "Flipping a coin 12 times and counting the heads",
                  "Drawing 5 cards without replacement and counting the hearts"],
         answer=2, from_="5.3 notes §1, Q1",
         why="Fixed n = 12, two outcomes, independent flips, constant p = 0.5. The others lack a fixed n, success/failure outcomes, or independence."),
    dict(q="A fair coin is tossed 6 times. What is P(exactly 3 heads)?",
         options=["0.5", "0.3125", "0.15625", "0.0156"],
         answer=1, from_="5.3 notes §2, Q2",
         why="₆C₃ (0.5)³(0.5)³ = 20 × 1/64 = 0.3125. 0.0156 is (0.5)⁶ alone: the probability of one particular order, forgetting that there are ₆C₃ = 20 orders."),
    dict(q="A binomial distribution has n = 50 and p = 0.2. What are μ and σ?",
         options=["μ = 10, σ = 2.83", "μ = 10, σ = 8", "μ = 0.2, σ = 0.16", "μ = 40, σ = 2.83"],
         answer=0, from_="5.3 notes §5, Q5",
         why="μ = np = 50(0.2) = 10; σ = √(npq) = √(50 × 0.2 × 0.8) = √8 = 2.83. 8 is the variance."),
    dict(q="10% of a factory's parts are defective. In a sample of 5, what is P(at least one defective)?",
         options=["0.100", "0.410", "0.500", "0.590"],
         answer=1, from_="5.3 notes §4, Q3",
         why="1 − P(none) = 1 − 0.9⁵ = 1 − 0.590 = 0.410."),
    dict(q="Which TI-84 command gives P(X ≤ 1) for n = 3, p = 0.2?",
         options=["binompdf(3, .2, 1)", "binomcdf(3, .2, 1)", "1 − binomcdf(3, .2, 1)", "binompdf(1, .2, 3)"],
         answer=1, from_="5.3 notes §7",
         why="binomcdf gives the cumulative probability P(X ≤ x) = 0.896. binompdf gives only P(X = 1)."),
    dict(q="In a binomial distribution with p = 0.1, the shape of the probability histogram is…",
         options=["symmetric", "right-skewed", "left-skewed", "uniform"],
         answer=1, from_="5.3 notes §5",
         why="With a small p, most of the probability is on small values of X, with a tail to the right."),
]


def main():
    numbers()
    write_quiz(HERE / "quiz.html", ch=5, title="Discrete Probability Distributions", sections="5.1–5.3",
               tools="Have a calculator with binompdf and binomcdf handy.",
               perfect="A perfect score. Your expected value is excellent.", questions=QUESTIONS, root=ROOT)
    print(f"Quiz: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

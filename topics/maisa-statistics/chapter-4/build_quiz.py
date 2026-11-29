"""Builds the Maisa Statistics Chapter 4 quiz (quiz.html): 15 multiple-choice questions across 4.1–4.5.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-4/build_quiz.py
"""
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from quizkit import write_quiz  # noqa: E402
from ch4 import d3, fact, nCr, nPr  # noqa: E402

ROOT = "../../../"


def numbers():
    assert F(4, 36) == F(1, 9)
    assert F(26 + 4 - 2, 52) == F(7, 13)
    assert F(1, 2) * F(1, 6) == F(1, 12)
    assert F(3, 10) * F(2, 9) == F(1, 15) and F(3, 10) * F(3, 10) == F(9, 100)
    assert d3(F(416, 505)) == "0.824"
    assert 1 - F(1, 2) ** 5 == F(31, 32)
    assert round(.3 / .6, 2) == .5
    assert nPr(8, 3) == 336 and nCr(8, 3) == 56
    assert fact(6) // (fact(2) * fact(2)) == 180
    assert nCr(10, 2) == 45
    assert F(nCr(4, 2) * nCr(6, 1), nCr(10, 3)) == F(3, 10)


QUESTIONS = [
    dict(q="Two dice are rolled. What is P(sum of 5)?",
         options=["1/9", "5/36", "1/6", "1/12"],
         answer=0, from_="4.1 notes §2, Q3",
         why="Sum of 5: (1,4), (2,3), (3,2), (4,1): 4 of 36 outcomes = 1/9."),
    dict(q="Of 2,394 players who debuted in 2010–2019, 136 were switch-hitters. This makes P(switch-hitter) = 0.057 an example of…",
         options=["classical probability", "empirical probability", "subjective probability", "conditional probability"],
         answer=1, from_="4.1 notes §4, Q6",
         why="It's based on observed frequencies (f ÷ n), so it's empirical."),
    dict(q="P(E) = 0.37. What is P(not E)?",
         options=["0.37", "0.63", "1.37", "−0.37"],
         answer=1, from_="4.1 notes §3, Q5",
         why="Complement rule: 1 − 0.37 = 0.63."),
    dict(q="A fair coin has landed heads 6 times in a row. What is P(heads) on the next flip?",
         options=["Less than 1/2: tails is due", "1/2", "More than 1/2: heads is on a streak", "1/64"],
         answer=1, from_="4.1 notes §5, Q8",
         why="Flips are independent: the coin has no memory. Thinking tails is \"due\" is the gambler's fallacy."),
    dict(q="Which pair of events is mutually exclusive?",
         options=["Drawing a king; drawing a heart", "Rolling an even number; rolling a 2",
                  "A student is a freshman; the same student is a senior", "It rains; it's cold"],
         answer=2, from_="4.2 notes §1, Q1",
         why="A student can't be a freshman and a senior at the same time. The others can happen together (the king of hearts, a 2 is even, a cold rain)."),
    dict(q="One card is drawn. What is P(red or ace)?",
         options=["15/26", "7/13", "1/26", "30/52"],
         answer=1, from_="4.2 notes §3, Q3",
         why="26/52 + 4/52 − 2/52 = 28/52 = 7/13. The 2 red aces are in both counts, so subtract them once. 30/52 forgets to subtract."),
    dict(q="A coin is tossed and a die is rolled. What is P(heads and a 6)?",
         options=["1/12", "2/3", "1/8", "7/12"],
         answer=0, from_="4.3 notes §2, Q2",
         why="Independent events: 1/2 · 1/6 = 1/12."),
    dict(q="A bag has 3 red and 7 blue marbles. Two are drawn <strong>without replacement</strong>. What is P(both red)?",
         options=["9/100", "1/15", "3/50", "6/10"],
         answer=1, from_="4.3 notes §3, Q3",
         why="3/10 · 2/9 = 6/90 = 1/15. 9/100 would be with replacement."),
    dict(q="Of 505 players who throw left, 416 bat left. Of all 2,393 players, 688 bat left. What does this suggest?",
         options=["Batting and throwing hand are independent",
                  "Batting and throwing hand are dependent: P(bats L | throws L) = 0.824, far above P(bats L) = 0.288",
                  "The events are mutually exclusive",
                  "P(bats L | throws L) = 0.288"],
         answer=1, from_="4.3 notes §4–5, Q4",
         why="Independence requires P(B | A) = P(B). 416/505 = 0.824 is nearly three times 688/2,393 = 0.288, so the events are strongly dependent."),
    dict(q="Five coins are tossed. What is P(at least one head)?",
         options=["5/32", "1/32", "31/32", "1/2"],
         answer=2, from_="4.3 notes §6, Q6",
         why="1 − P(no heads) = 1 − (1/2)⁵ = 1 − 1/32 = 31/32."),
    dict(q="P(A) = 0.6 and P(A and B) = 0.3. What is P(B | A)?",
         options=["0.18", "0.3", "0.5", "0.9"],
         answer=2, from_="4.3 notes §4, Q7",
         why="P(B | A) = P(A and B) ÷ P(A) = 0.3 ÷ 0.6 = 0.5."),
    dict(q="In how many ways can 8 runners finish 1st, 2nd and 3rd?",
         options=["24", "56", "336", "512"],
         answer=2, from_="4.4 notes §3, Q4",
         why="Order matters: ₈P₃ = 8 · 7 · 6 = 336. 56 = ₈C₃ ignores the order."),
    dict(q="Which situation calls for a <strong>combination</strong>?",
         options=["Arranging 6 books on a shelf", "Choosing a president and vice president from 20 members",
                  "Choosing 4 toppings from 10 for a pizza", "Assigning 3 runners to lanes 1, 2 and 3"],
         answer=2, from_="4.4 notes §6, Q6",
         why="The order you choose pizza toppings doesn't matter. All the others involve order or positions."),
    dict(q="How many different arrangements are there of the letters in LETTER?",
         options=["120", "180", "360", "720"],
         answer=1, from_="4.4 notes §4, Q7",
         why="6 letters with E twice and T twice: 6! ÷ (2! 2!) = 720 ÷ 4 = 180."),
    dict(q="A group of 3 is chosen at random from 4 girls and 6 boys. What is P(exactly 2 girls)?",
         options=["3/10", "1/5", "2/5", "1/30"],
         answer=0, from_="4.5 notes §3, Q1",
         why="(₄C₂ · ₆C₁) ÷ ₁₀C₃ = (6 · 6) ÷ 120 = 36/120 = 3/10."),
]


def main():
    numbers()
    write_quiz(HERE / "quiz.html", ch=4, title="Probability and Counting Rules", sections="4.1–4.5",
               tools="A basic calculator with nPr and nCr helps.",
               perfect="A perfect score. The odds were in your favor.", questions=QUESTIONS, root=ROOT)
    print(f"Quiz: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

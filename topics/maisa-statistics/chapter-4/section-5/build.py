"""Builds Maisa Statistics 4.5, Probability and Counting Rules: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: birthdays of the 261 players who debuted in 2019
(shuffled with a fixed seed into groups of 23) and the 2019 AL playoff teams. Every number is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-4/section-5/build.py
"""
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch4 import DATA, TEAMS19, ans, d3, fact, nCr, nPr, render_section  # noqa: E402

import pandas as pd  # noqa: E402

_p = pd.read_csv(DATA / "lahman" / "People.csv")
_p["debut_year"] = pd.to_datetime(_p["debut"], errors="coerce").dt.year
DEBUT19 = _p[_p.debut_year == 2019].dropna(subset=["birthMonth", "birthDay"])
_shuffled = DEBUT19.sample(frac=1, random_state=0)
GROUPS = [_shuffled.iloc[i * 23:(i + 1) * 23] for i in range(len(_shuffled) // 23)]
HITS = sum(g.duplicated(["birthMonth", "birthDay"]).any() for g in GROUPS)


def bday(n):
    p = F(1)
    for k in range(n):
        p *= F(365 - k, 365)
    return 1 - p


def numbers():
    assert nCr(52, 5) == 2_598_960 and nCr(13, 5) == 1287 and f"{1287 / 2_598_960:.6f}" == "0.000495"
    assert f"{48 / 2_598_960:.7f}" == "0.0000185"
    assert nCr(7, 2) * nCr(5, 2) == 210 and nCr(12, 4) == 495 and d3(F(210, 495)) == "0.424"
    assert nCr(17, 4) == 2380 and nCr(20, 4) == 4845 and d3(F(2380, 4845)) == "0.491" and d3(1 - F(2380, 4845)) == "0.509"
    assert nCr(69, 5) * 26 == 292_201_338 and nCr(69, 5) == 11_238_513
    assert d3(bday(23)) == "0.507" and d3(bday(22)) == "0.476" and d3(bday(30)) == "0.706" and d3(bday(10)) == "0.117"
    assert len(DEBUT19) == 261 and len(GROUPS) == 11 and HITS == 7 and round(11 * float(bday(23)), 1) == 5.6
    # Q1
    assert F(nCr(6, 3), nCr(10, 3)) == F(1, 6) and F(nCr(6, 2) * 4, nCr(10, 3)) == F(1, 2)
    # Q2
    assert d3(F(nCr(10, 3), nCr(12, 3))) == "0.545" and d3(F(2 * nCr(10, 2), nCr(12, 3))) == "0.409"
    assert d3(F(nCr(10, 1), nCr(12, 3))) == "0.045"
    # Q3
    assert nCr(26, 5) == 65_780 and d3(F(65_780, 2_598_960)) == "0.025"
    # Q4
    assert nCr(49, 6) == 13_983_816 and round(292_201_338 / 13_983_816, 1) == 20.9
    # Q5
    assert F(1, fact(4)) == F(1, 24) and fact(7) // (2 * 2) == 1260 and F(1260, 5040) == F(1, 4)
    # Q7
    al = TEAMS19[(TEAMS19.lgID == "AL") & ((TEAMS19.DivWin == "Y") | (TEAMS19.WCWin == "Y"))]
    assert sorted(al.name) == ["Houston Astros", "Minnesota Twins", "New York Yankees", "Oakland Athletics", "Tampa Bay Rays"]
    assert F(nCr(14, 4), nCr(15, 5)) == F(1, 3) and nCr(15, 5) == 3003


NOTES = """
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#idea">The idea</a><a href="#cards">Card hands</a><a href="#groups">Committees and samples</a><a href="#lottery">Lotteries</a><a href="#birthday">The birthday problem</a>
    </nav>
    <section class="prose">
      <h2 id="idea">1. Counting both the top and the bottom</h2>
      <p>Classical probability is P(E) = n(E) ÷ n(S). In this section, both counts come from the counting rules of 4.4, almost always combinations.</p>

      <h2 id="cards">2. Card hands</h2>
      <p>A 5-card hand is a combination: the order you're dealt the cards doesn't matter. There are ₅₂C₅ = <strong>2,598,960</strong> possible hands.</p>
      <ul>
        <li>P(all hearts) = ₁₃C₅ ÷ ₅₂C₅ = 1,287 ÷ 2,598,960 = <strong>0.000495</strong>.</li>
        <li>P(four aces): the four aces plus any one of the other 48 cards: 48 ÷ 2,598,960 = <strong>0.0000185</strong>.</li>
      </ul>

      <h2 id="groups">3. Committees and samples</h2>
      <p>When a group has two kinds of members, count the ways to choose each kind and multiply.</p>
      <p><strong>Example.</strong> A committee of 4 is chosen at random from 7 women and 5 men. P(2 women and 2 men) = (₇C₂ · ₅C₂) ÷ ₁₂C₄ = (21 · 10) ÷ 495 = 210 ÷ 495 = <strong>0.424</strong>.</p>
      <p><strong>Example.</strong> A box of 20 parts has 3 defective. An inspector tests 4 at random. P(no defective) = ₁₇C₄ ÷ ₂₀C₄ = 2,380 ÷ 4,845 = <strong>0.491</strong>, so P(at least one defective) = 1 − 0.491 = <strong>0.509</strong>.</p>

      <h2 id="lottery">4. Lotteries</h2>
      <p>Powerball's format: choose 5 different white balls from 1–69 (order doesn't matter) and 1 red Powerball from 1–26. Number of tickets: ₆₉C₅ × 26 = 11,238,513 × 26 = <strong>292,201,338</strong>. The chance of the jackpot with one ticket is 1 in 292,201,338.</p>

      <h2 id="birthday">5. The birthday problem</h2>
      <p>How many people do you need before there's a better-than-even chance that two share a birthday? Ignoring leap days and assuming all 365 days are equally likely, use the complement: P(all different) = (365 · 364 · 363 ⋯) ÷ 365<sup>n</sup>, the number of ways to give everyone a different birthday divided by the number of ways to give out birthdays at all.</p>
      <ul>
        <li>22 people: P(at least two share) = 0.476.</li>
        <li><strong>23 people: 0.507</strong>, already more likely than not.</li>
        <li>30 people: 0.706.</li>
      </ul>
      <p>It's surprising because we think about matching <em>our own</em> birthday, but with 23 people there are ₂₃C₂ = 253 pairs, each a chance for a match.</p>
      <p><strong>Real data check.</strong> The 261 players who debuted in 2019 were shuffled into 11 random groups of 23. In <strong>7 of the 11</strong> groups, at least two players shared a birthday. The theory predicts about 11 × 0.507 ≈ 5.6.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "A random committee",
        "concept": "P = (ways to choose the group you want) ÷ (ways to choose any group).",
        "task": "<p>A committee of 3 is chosen at random from 6 juniors and 4 seniors. Find P(all juniors) and P(2 juniors and 1 senior).</p>",
        "check": "One answer is exactly 1/2.",
        "hint": "Total: ₁₀C₃ = 120.",
        "solution": ans(
            "P(all juniors) = ₆C₃ ÷ ₁₀C₃ = 20 ÷ 120 = <strong>1/6</strong>.",
            "P(2 juniors, 1 senior) = (₆C₂ · ₄C₁) ÷ 120 = (15 · 4) ÷ 120 = <strong>1/2</strong>."),
    },
    {
        "title": "Defective bulbs",
        "concept": "Choose from the good and the bad separately, then multiply.",
        "task": "<p>A box of 12 bulbs contains 2 that are burned out. Three are chosen at random. Find P(none burned out), P(exactly one burned out) and P(both burned-out bulbs are chosen).</p>",
        "check": "The three answers add to 1.",
        "hint": "Total: ₁₂C₃ = 220.",
        "solution": ans(
            "P(none) = ₁₀C₃ ÷ 220 = 120 ÷ 220 = <strong>0.545</strong>.",
            "P(exactly one) = (₂C₁ · ₁₀C₂) ÷ 220 = 90 ÷ 220 = <strong>0.409</strong>.",
            "P(both) = (₂C₂ · ₁₀C₁) ÷ 220 = 10 ÷ 220 = <strong>0.045</strong>. Total: 0.545 + 0.409 + 0.045 ≈ 1."),
    },
    {
        "title": "Card hands",
        "concept": "There are ₅₂C₅ = 2,598,960 five-card hands.",
        "task": "<p>A 5-card hand is dealt. Find P(all hearts) and P(all red cards).</p>",
        "check": "P(all red) is about 50 times P(all hearts).",
        "hint": "There are 26 red cards.",
        "solution": ans(
            "P(all hearts) = ₁₃C₅ ÷ ₅₂C₅ = 1,287 ÷ 2,598,960 = <strong>0.000495</strong>.",
            "P(all red) = ₂₆C₅ ÷ ₅₂C₅ = 65,780 ÷ 2,598,960 = <strong>0.025</strong>."),
    },
    {
        "title": "Lotteries",
        "concept": "Count the tickets; each is one equally likely outcome.",
        "task": "<p>(a) A state lottery draws 6 different numbers from 1 to 49. What's the probability that one ticket matches all 6? (b) How many times worse are the odds of winning the Powerball jackpot (1 in 292,201,338)?</p>",
        "check": "(a) is about 1 in 14 million.",
        "hint": "₄₉C₆.",
        "solution": ans(
            "(a) ₄₉C₆ = 13,983,816, so P = <strong>1/13,983,816</strong>.",
            "(b) 292,201,338 ÷ 13,983,816 ≈ <strong>20.9</strong> times worse."),
    },
    {
        "title": "Random arrangements",
        "concept": "P = favorable arrangements ÷ all arrangements.",
        "task": "<p>(a) The letters M, A, T, H are arranged in a random order. What's P(they spell MATH)? (b) The letters of BASEBALL are arranged at random. What's P(the arrangement starts with B)?</p>",
        "check": "(b) is 1/4.",
        "hint": "(b): fix a B first; arrange the other 7 letters (with A and L still repeated twice).",
        "solution": ans(
            "(a) 4! = 24 arrangements, one correct: <strong>1/24</strong>.",
            "(b) Arrangements starting with B: 7! ÷ (2! 2!) = 1,260. Total: 5,040. P = 1,260 ÷ 5,040 = <strong>1/4</strong>. (Or directly: 2 of the 8 letters are B.)"),
    },
    {
        "title": "The birthday problem",
        "concept": "P(a shared birthday) = 1 − P(all different).",
        "task": "<p>Find the probability that at least two people share a birthday in a group of (a) 10 people, (b) 30 people. (c) Why is (b) so much higher than most people guess?</p>",
        "check": "(b) is over 0.7.",
        "hint": "P(all different among 10) = (365 · 364 ⋯ 356) ÷ 365¹⁰. On the TI-84: 365 nPr 10 ÷ 365^10.",
        "solution": ans(
            "(a) 1 − ₃₆₅P₁₀ ÷ 365¹⁰ = <strong>0.117</strong>. (b) 1 − ₃₆₅P₃₀ ÷ 365³⁰ = <strong>0.706</strong>.",
            "(c) People think of matching their own birthday. But any pair can match, and 30 people make ₃₀C₂ = 435 pairs."),
    },
    {
        "title": "Real data: guessing the playoff teams",
        "concept": "When every group is equally likely, P = 1 ÷ (number of groups).",
        "task": "<p>In 2019 the AL playoff teams were the Astros, Twins, Yankees, Athletics and Rays. Suppose someone picked 5 of the 15 AL teams completely at random before the season. (a) Find P(they picked exactly those 5). (b) Find P(their 5 included the Astros).</p>",
        "check": "(b) is a simple fraction.",
        "hint": "(b): include the Astros, then choose the other 4 from the remaining 14.",
        "solution": ans(
            "(a) ₁₅C₅ = 3,003 possible groups: P = <strong>1/3,003</strong>.",
            "(b) ₁₄C₄ ÷ ₁₅C₅ = 1,001 ÷ 3,003 = <strong>1/3</strong>. (Makes sense: 5 of 15 slots.)"),
    },
    {
        "title": "Real data: testing the birthday problem",
        "concept": "Theory predicts long-run frequencies; real data should come close.",
        "task": "<p>The 261 players who debuted in 2019 were shuffled into 11 random groups of 23. (a) If the theory is right, about how many groups should have a shared birthday? (b) In fact, 7 did. Does that contradict the theory? (c) Name one reason real birthdays might not exactly match the model.</p>",
        "check": "The prediction is between 5 and 6.",
        "hint": "Each group has probability 0.507.",
        "solution": ans(
            "(a) 11 × 0.507 ≈ <strong>5.6</strong> groups.",
            "(b) No. With only 11 groups, getting 7 instead of 5.6 is ordinary chance variation (sampling error). The law of large numbers says the proportion settles down only over many more groups.",
            "(c) Birthdays aren't perfectly uniform: some months and days are more common than others, and February 29 exists. Non-uniform birthdays make matches slightly <em>more</em> likely."),
    },
]

LEDE = ("Combine counting rules with probability: card hands, random committees, defective samples, lottery odds, and "
        "the birthday problem, checked against the real birthdays of the players who debuted in 2019.")


def main():
    numbers()
    render_section(HERE, 5, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

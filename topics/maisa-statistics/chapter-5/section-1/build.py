"""Builds Maisa Statistics 5.1, Probability Distributions: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: the number of 100-win teams in each season from
1961 to 2019, and complete games per team in 2019. Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-5/section-1/build.py
"""
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import pandas as pd  # noqa: E402
from ch5 import (DATA, BLUE, CG19, GRAY, ORANGE, WINS100, ans, d3, dist_from_counts, dist_html, figure, plt,  # noqa: E402
                 prob_hist, render_section, save)

IMG = HERE / "img"
HEADS3 = {0: F(1, 8), 1: F(3, 8), 2: F(3, 8), 3: F(1, 8)}
HEADS4 = {0: F(1, 16), 1: F(4, 16), 2: F(6, 16), 3: F(4, 16), 4: F(1, 16)}
W100 = dist_from_counts(WINS100)
CG = dist_from_counts(CG19)
PETS = {0: 12, 1: 20, 2: 10, 3: 6, 4: 2}


def numbers():
    assert sum(HEADS3.values()) == 1 and HEADS3[2] + HEADS3[3] == F(1, 2)
    assert sum(HEADS4.values()) == 1
    assert WINS100 == {0: 20, 1: 20, 2: 12, 3: 6, 4: 1} and sum(WINS100.values()) == 59
    assert [d3(p) for p in W100.values()] == ["0.339", "0.339", "0.203", "0.102", "0.017"]
    t = pd.read_csv(DATA / "lahman" / "Teams.csv").query("1961 <= yearID <= 2019")
    per = t.assign(w=t.W >= 100).groupby("yearID").w.sum()
    assert list(per[per == 4].index) == [2019]
    assert d3(1 - W100[0]) == "0.661" and d3(W100[3] + W100[4]) == "0.119"
    assert CG19 == {0: 8, 1: 13, 2: 2, 3: 4, 4: 1, 6: 2} and sum(CG19.values()) == 30
    assert [d3(p) for p in CG.values()] == ["0.267", "0.433", "0.067", "0.133", "0.033", "0.067"]
    assert d3(F(7, 30)) == "0.233" and d3(F(21, 30)) == "0.700"
    assert F(1) - F(2, 10) - F(35, 100) - F(1, 10) == F(35, 100)
    assert [d3(F(v, 50)) for v in PETS.values()] == ["0.240", "0.400", "0.200", "0.120", "0.040"]


def fig_heads():
    fig, ax = plt.subplots(figsize=(5.6, 2.6))
    prob_hist(ax, HEADS3, "Number of heads in 3 tosses")
    save(fig, IMG / "heads.png")


def fig_w100():
    fig, ax = plt.subplots(figsize=(5.6, 2.6))
    prob_hist(ax, W100, "100-win teams in a season", color=ORANGE)
    save(fig, IMG / "w100.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#rv">Random variables</a><a href="#dist">Probability distributions</a><a href="#real">From real data</a><a href="#rules">The two requirements</a>
    </nav>
    <section class="prose">
      <h2 id="rv">1. Random variables</h2>
      <p>A <strong>random variable</strong> is a variable whose value is determined by chance: the number of heads in 3 tosses, the number of 100-win teams next season, the time until the next bus.</p>
      <ul>
        <li>A <strong>discrete</strong> random variable has countable values (0, 1, 2, …). This chapter.</li>
        <li>A <strong>continuous</strong> random variable can take any value in an interval (time, weight). Chapter 6.</li>
      </ul>

      <h2 id="dist">2. Probability distributions</h2>
      <p>A <strong>discrete probability distribution</strong> lists every value the random variable can take, with its probability. It can be a table, a formula or a graph.</p>
      <p><strong>Example.</strong> Toss a coin 3 times; X = number of heads. Of the 8 equally likely outcomes (HHH, HHT, …), 1 has 0 heads, 3 have 1, 3 have 2 and 1 has 3:</p>
      {dist_html(HEADS3, fmt=lambda p: f"{p.numerator}/{p.denominator}")}
      {figure("heads.png", "Probability histogram for the number of heads in 3 tosses: bars of height 1/8, 3/8, 3/8 and 1/8 at 0, 1, 2 and 3.", "A probability histogram: each bar's height is P(X).")}
      <p>Reading it: P(at least 2 heads) = P(2) + P(3) = 3/8 + 1/8 = 1/2.</p>

      <h2 id="real">3. A distribution from real data</h2>
      <p>Probabilities can also come from observed frequencies (empirical probability, 4.1). From 1961 through 2019, the number of 100-win teams in a season was (Lahman Baseball Database):</p>
      {dist_html(W100, xname="X = 100-win teams", extra=("Seasons", [WINS100[x] for x in W100]))}
      {figure("w100.png", "Probability histogram of the number of 100-win teams per season: 0.339 at 0 and 1, 0.203 at 2, 0.102 at 3 and 0.017 at 4.", "59 seasons, 1961–2019. Each P(X) = seasons ÷ 59.")}
      <p>So P(at least one 100-win team in a season) = 1 − P(0) = 1 − 0.339 = <strong>0.661</strong>. Only one season, 2019, had four.</p>

      <h2 id="rules">4. The two requirements</h2>
      <p>A table is a valid probability distribution only if:</p>
      <ol>
        <li>Every probability is between 0 and 1: 0 ≤ P(X) ≤ 1.</li>
        <li>The probabilities add to 1: ΣP(X) = 1.</li>
      </ol>
      <p>For the 100-win table: 0.339 + 0.339 + 0.203 + 0.102 + 0.017 = 1.000. (With rounded decimals, a total of 0.999 or 1.001 is fine.)</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Discrete or continuous?",
        "concept": "Discrete: countable values. Continuous: any value in an interval.",
        "task": """<ol type="a">
            <li>The number of strikeouts a pitcher records in a game</li>
            <li>The time a pitch takes to reach the plate</li>
            <li>The number of cars in a drive-through line</li>
            <li>The weight of a newborn</li>
            <li>The number of correct answers on a 20-question quiz</li>
          </ol>""",
        "check": "Three are discrete.",
        "hint": "Counting or measuring?",
        "solution": ans("Discrete: (a), (c), (e). Continuous: (b), (d)."),
    },
    {
        "title": "Build a distribution",
        "concept": "List the equally likely outcomes, then count how many give each value of X.",
        "task": "<p>A coin is tossed 4 times. Let X = the number of heads. Construct the probability distribution and find P(X ≥ 3).</p>",
        "check": "There are 16 outcomes, and P(2) = 6/16.",
        "hint": "Count the outcomes with 0, 1, 2, 3 and 4 heads: 1, 4, 6, 4, 1.",
        "solution": ans(
            dist_html(HEADS4, fmt=lambda p: f"{p.numerator}/{p.denominator}"),
            "P(X ≥ 3) = 4/16 + 1/16 = <strong>5/16</strong> ≈ 0.313."),
    },
    {
        "title": "Is it a probability distribution?",
        "concept": "Every P(X) between 0 and 1, and ΣP(X) = 1.",
        "task": """<p>Which of these are valid probability distributions? Explain.</p>
          <ol type="a">
            <li>X: 1, 2, 3; P(X): 0.3, 0.5, 0.2</li>
            <li>X: 0, 1, 2, 3; P(X): 0.25, 0.25, 0.25, 0.30</li>
            <li>X: 5, 10, 15; P(X): 0.6, 0.5, −0.1</li>
            <li>X: 0, 1; P(X): 1/3, 2/3</li>
          </ol>""",
        "check": "Two are valid.",
        "hint": "Add each row, and look for impossible probabilities.",
        "solution": ans(
            "(a) Valid: sum 1, all between 0 and 1.",
            "(b) Not valid: sum 1.05.",
            "(c) Not valid: −0.1 is impossible (even though the sum is 1).",
            "(d) Valid."),
    },
    {
        "title": "The missing probability",
        "concept": "The probabilities must add to 1.",
        "task": "<p>X takes the values 0, 1, 2, 3 with P(0) = 0.2, P(1) = 0.35, P(3) = 0.1. Find P(2), then P(X ≤ 1) and P(X &gt; 1).</p>",
        "check": "P(2) equals P(1).",
        "hint": "P(2) = 1 − (0.2 + 0.35 + 0.1).",
        "solution": ans("P(2) = <strong>0.35</strong>. P(X ≤ 1) = 0.2 + 0.35 = <strong>0.55</strong>. P(X &gt; 1) = 1 − 0.55 = <strong>0.45</strong>."),
    },
    {
        "title": "Real data: complete games",
        "concept": "Turn a frequency table into a probability distribution by dividing by n.",
        "data": "<p class=\"muted\">Complete games pitched by each of the 30 MLB teams in 2019 (Lahman Baseball Database):</p>\n          "
                + dist_html(CG, xname="X = complete games", fmt=lambda p: "?", extra=("Teams", [CG19[x] for x in CG])),
        "task": "<p>Fill in P(X) for each value. A 2019 team is chosen at random. Find P(X = 0), P(X ≥ 3) and P(X ≤ 1).</p>",
        "check": "P(X ≤ 1) is exactly 0.7.",
        "hint": "Divide each count by 30.",
        "solution": ans(
            dist_html(CG, xname="X"),
            "P(X = 0) = 8/30 = <strong>0.267</strong>. P(X ≥ 3) = (4 + 1 + 2)/30 = 7/30 = <strong>0.233</strong>. P(X ≤ 1) = 21/30 = <strong>0.700</strong>.",
            "Complete games have become rare: 70% of teams had at most one all season."),
    },
    {
        "title": "Real data: 100-win seasons",
        "concept": "Read probabilities straight from the distribution, adding where needed.",
        "task": "<p>Use the 100-win-team distribution in the notes. Find (a) P(exactly 2), (b) P(3 or more), (c) P(at most 1). (d) What's the most likely number of 100-win teams in a season?</p>",
        "check": "(b) is about 0.12.",
        "hint": "(b) = P(3) + P(4).",
        "solution": ans(
            "(a) <strong>0.203</strong>. (b) 0.102 + 0.017 = <strong>0.119</strong>. (c) 0.339 + 0.339 = <strong>0.678</strong>.",
            "(d) A tie: 0 and 1 are equally likely (20 seasons each)."),
    },
    {
        "title": "Read a probability histogram",
        "concept": "Each bar's height is P(X); add bars for \"or\" events.",
        "task": "<p>Use the 3-toss histogram in the notes. Find (a) P(exactly 1 head), (b) P(at least 1 head), (c) P(at most 2 heads). (d) Why is the histogram symmetric?</p>",
        "check": "(b) and (c) are equal.",
        "hint": "At least 1 = everything but 0 heads.",
        "solution": ans(
            "(a) <strong>3/8</strong>. (b) 1 − 1/8 = <strong>7/8</strong>. (c) 1 − 1/8 = <strong>7/8</strong>.",
            "(d) Heads and tails are equally likely, so k heads is exactly as likely as k tails (3 − k heads)."),
    },
    {
        "title": "From a survey to a distribution",
        "concept": "Empirical distributions use P(X) = f ÷ n.",
        "task": "<p>50 households were asked how many pets they have: 0 pets: 12 households, 1: 20, 2: 10, 3: 6, 4: 2. Construct the probability distribution. Is it valid?</p>",
        "check": "P(1) = 0.40.",
        "hint": "Divide by 50.",
        "solution": ans(
            "P(0) = 0.24, P(1) = 0.40, P(2) = 0.20, P(3) = 0.12, P(4) = 0.04.",
            "Valid: all between 0 and 1, and they add to 1.00."),
    },
]

LEDE = ("Random variables and discrete probability distributions: building them from outcomes or from data, probability "
        "histograms, and the two requirements. With real data on 100-win seasons and the vanishing complete game.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_heads()
    fig_w100()
    render_section(HERE, 1, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="30–40")


if __name__ == "__main__":
    main()

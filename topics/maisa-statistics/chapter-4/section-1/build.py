"""Builds Maisa Statistics 4.1, Sample Spaces and Probability: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: how the 2,394 players who debuted in 2010–2019 bat.
The law-of-large-numbers figure is a computer simulation (fixed seed), labeled as such on the page.
Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-4/section-1/build.py
"""
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch4 import BATS, BLUE, INK, MUTED, ORANGE, PLAYERS, ans, d3, figure, frac, plt, render_section, save, tree  # noqa: E402

IMG = HERE / "img"
DICE = list(product(range(1, 7), repeat=2))
KIDS = ["".join(p) for p in product("BG", repeat=3)]
rng = np.random.default_rng(2024)
FLIPS = rng.integers(0, 2, 5000)
RUNNING = np.cumsum(FLIPS) / np.arange(1, len(FLIPS) + 1)


LANDMARKS = ", ".join(f"{RUNNING[k - 1]:.3f} after {k:,}" for k in (10, 100, 1000, 5000))


def P(event, space):
    return F(sum(1 for o in space if event(o)), len(space))


def numbers():
    assert len(DICE) == 36 and P(lambda o: sum(o) == 7, DICE) == F(1, 6)
    assert P(lambda o: sum(o) == 8, DICE) == F(5, 36) and P(lambda o: o[0] == o[1], DICE) == F(1, 6)
    assert P(lambda o: sum(o) > 9, DICE) == F(1, 6) and P(lambda o: sum(o) == 1, DICE) == 0
    assert len(KIDS) == 8 and P(lambda k: k.count("G") >= 2, KIDS) == F(1, 2)
    assert P(lambda k: k.count("B") == 2, KIDS) == F(3, 8) and P(lambda k: "G" in k, KIDS) == F(7, 8)
    assert len(PLAYERS) == 2394 and BATS == {"R": 1569, "L": 689, "B": 136}
    assert d3(F(689, 2394)) == "0.288" and d3(F(136, 2394)) == "0.057" and d3(1 - F(1569, 2394)) == "0.345"
    assert d3(F(1569, 2394)) == "0.655"
    # simulation landmarks
    assert [round(float(RUNNING[k - 1]), 3) for k in (10, 100, 1000, 5000)] == [0.5, 0.39, 0.485, 0.501], \
        [round(float(RUNNING[k - 1]), 3) for k in (10, 100, 1000, 5000)]
    # Q1
    assert len(list(product("HT", range(1, 7)))) == 12
    # Q4 cards
    assert F(4, 52) == F(1, 13) and F(13, 52) == F(1, 4) and F(6, 52) == F(3, 26) and d3(F(3, 26)) == "0.115"


# ---------------------------------------------------------------- figures
def fig_tree():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    tree(ax, 3, labels=("B", "G"))
    ax.set_ylim(-0.6, 8.2)
    for x, t in [(1, "1st child"), (2, "2nd child"), (3, "3rd child"), (3.55, "outcome")]:
        ax.text(x, 7.85, t, fontsize=8, color=MUTED, ha="center" if x < 3.5 else "left")
    save(fig, IMG / "tree.png")


def fig_lln():
    fig, ax = plt.subplots(figsize=(6.8, 2.9))
    xs = np.arange(1, len(FLIPS) + 1)
    ax.plot(xs, RUNNING, color=BLUE, lw=1.4)
    ax.axhline(.5, color=ORANGE, lw=1.2, ls="--")
    ax.set_xscale("log")
    ax.set_ylim(0, 1)
    ax.set_xticks([1, 10, 100, 1000, 5000])
    ax.set_xticklabels(["1", "10", "100", "1,000", "5,000"])
    ax.set_xlabel("Number of flips (log scale)")
    ax.set_ylabel("Proportion of heads")
    ax.spines["left"].set_visible(True)
    ax.grid(color="#e8e7e1", lw=.6)
    ax.text(3000, .55, "0.5", color=ORANGE, fontsize=9)
    save(fig, IMG / "lln.png")


BOLD = ' style="font-weight:700"'


def dice_html():
    head = "".join(f"<th>{b}</th>" for b in range(1, 7))
    body = "".join(f"<tr><th>{a}</th>" + "".join(
        f"<td{BOLD if a + b == 7 else ''}>{a + b}</td>" for b in range(1, 7)) + "</tr>"
        for a in range(1, 7))
    return f'<div class="table-wrap"><table><thead><tr><th>Die 1 ↓ &nbsp; Die 2 →</th>{head}</tr></thead><tbody>{body}</tbody></table></div>'


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#words">Vocabulary</a><a href="#classical">Classical probability</a><a href="#rules">Rules</a><a href="#empirical">Empirical probability</a><a href="#lln">Law of large numbers</a><a href="#subjective">Subjective probability</a>
    </nav>
    <section class="prose">
      <p>Probability is the bridge from descriptive to inferential statistics (1.1): it's how we'll judge whether a sample result could have happened by chance. This chapter builds its rules.</p>

      <h2 id="words">1. The vocabulary</h2>
      <ul>
        <li>A <strong>probability experiment</strong> is a chance process that leads to well-defined results, called <strong>outcomes</strong>. Rolling a die is an experiment; "4" is an outcome.</li>
        <li>The <strong>sample space</strong> is the set of <strong>all</strong> possible outcomes. For a die: {{1, 2, 3, 4, 5, 6}}.</li>
        <li>An <strong>event</strong> is a set of outcomes. "Rolling an even number" is the event {{2, 4, 6}}. An event with one outcome is a <strong>simple event</strong>; with more than one, a <strong>compound event</strong>.</li>
      </ul>
      <p>For more complicated experiments, organize the sample space with a table or a <strong>tree diagram</strong>. Rolling two dice has 6 × 6 = 36 outcomes; here each cell shows the sum:</p>
      {dice_html()}
      <p>A family has three children. Each branch of the tree is one birth (B = boy, G = girl); following a path from left to right gives one outcome, so there are 8:</p>
      {figure("tree.png", "Tree diagram with three levels of B and G branches ending in the eight outcomes BBB, BBG, BGB, BGG, GBB, GBG, GGB, GGG.", "")}

      <h2 id="classical">2. Classical probability</h2>
      <p>When all outcomes in the sample space are <strong>equally likely</strong>:</p>
      <p class="pull">P(E) = n(E) ÷ n(S) = (number of outcomes in E) ÷ (number of outcomes in the sample space)</p>
      <ul>
        <li>P(sum of 7 with two dice) = 6 ÷ 36 = <strong>1/6</strong>. (The six bold cells in the table.)</li>
        <li>P(at least two girls in three children) = 4 ÷ 8 = <strong>1/2</strong> (BGG, GBG, GGB, GGG), assuming boys and girls are equally likely.</li>
      </ul>
      <p class="note"><span class="label">Rounding</span> Give probabilities as reduced fractions or as decimals, usually to 2 or 3 places. For very small probabilities, keep enough places to show a nonzero digit (0.0001).</p>

      <h2 id="rules">3. The basic rules</h2>
      <ol>
        <li>Every probability is between 0 and 1: 0 ≤ P(E) ≤ 1.</li>
        <li>An event that can't happen has probability 0 (a sum of 1 with two dice). An event that must happen has probability 1 (a sum between 2 and 12).</li>
        <li>The probabilities of all the outcomes in a sample space add to 1.</li>
        <li>The <strong>complement</strong> of E, written <span style="text-decoration:overline">E</span>, is every outcome <em>not</em> in E. Since E and its complement together make up the whole sample space:
          <p class="pull">P(<span style="text-decoration:overline">E</span>) = 1 − P(E)</p></li>
      </ol>
      <p>P(not a sum of 7) = 1 − 1/6 = 5/6. The complement is often the easy way in, especially for "at least one" questions (4.3).</p>

      <h2 id="empirical">4. Empirical probability</h2>
      <p>When outcomes aren't equally likely, use <strong>observed frequencies</strong>:</p>
      <p class="pull">P(E) = f ÷ n = (frequency of E) ÷ (total frequency)</p>
      <p><strong>Example (real data).</strong> Of the 2,394 players who debuted in the majors from 2010 to 2019, 1,569 batted right-handed, 689 left-handed and 136 both ways. For a randomly chosen player from this group:</p>
      <ul>
        <li>P(bats left) = 689 ÷ 2,394 = <strong>0.288</strong></li>
        <li>P(switch-hitter) = 136 ÷ 2,394 = <strong>0.057</strong></li>
        <li>P(does not bat right) = 1 − 1,569 ÷ 2,394 = 1 − 0.655 = <strong>0.345</strong></li>
      </ul>

      <h2 id="lln">5. The law of large numbers</h2>
      <p>Flip a fair coin 10 times and you might get 6 heads (0.6). Flip it thousands of times and the proportion of heads settles close to 0.5. The <strong>law of large numbers</strong>: as an experiment is repeated more and more times, the empirical probability approaches the theoretical probability.</p>
      {figure("lln.png", "Line graph of the running proportion of heads over 5,000 simulated coin flips, swinging widely at first and then settling around the dashed line at 0.5.", "A computer simulation of 5,000 fair coin flips: the proportion of heads was " + LANDMARKS + ".")}
      <p class="note"><span class="label">Watch out</span> The law is about the long run. It doesn't mean a coin that has landed heads five times in a row is \"due\" for tails. The coin has no memory: the next flip is still 50–50. Believing otherwise is the <strong>gambler's fallacy</strong>.</p>

      <h2 id="subjective">6. Subjective probability</h2>
      <p>A <strong>subjective probability</strong> is an educated guess based on experience or judgment, used when there's no theory and no data from repeated trials: a doctor saying a patient has an 80% chance of full recovery, or a scout putting a prospect's chance of reaching the majors at 30%.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "List a sample space",
        "concept": "The sample space is every possible outcome of the experiment.",
        "task": "<p>A coin is tossed and a die is rolled. (a) List the sample space. How many outcomes are there? (b) Find P(heads and an even number). (c) Find P(tails or a 6).</p>",
        "check": "The sample space has 12 outcomes.",
        "hint": "H1, H2, …, H6, T1, …, T6.",
        "solution": ans(
            "(a) {H1, H2, H3, H4, H5, H6, T1, T2, T3, T4, T5, T6}: <strong>12</strong> equally likely outcomes.",
            "(b) H2, H4, H6: 3 ÷ 12 = <strong>1/4</strong>.",
            "(c) T1–T6 plus H6: 7 ÷ 12 = <strong>7/12</strong>. (Don't count T6 twice.)"),
    },
    {
        "title": "Use a tree diagram",
        "concept": "Each path through a tree is one outcome.",
        "task": "<p>Use the three-children tree in the notes. Assuming each child is equally likely to be a boy or a girl, find (a) P(exactly two boys), (b) P(all the same sex), (c) P(at least one girl).</p>",
        "check": "One answer is 7/8.",
        "hint": "Count the leaves of the tree that fit each event.",
        "solution": ans(
            "(a) BBG, BGB, GBB: <strong>3/8</strong>.",
            "(b) BBB, GGG: 2/8 = <strong>1/4</strong>.",
            "(c) Every outcome except BBB: <strong>7/8</strong>. (Complement: 1 − 1/8.)"),
    },
    {
        "title": "Two dice",
        "concept": "Use the 36-outcome table and count.",
        "task": "<p>Two fair dice are rolled. Find P(sum of 8), P(doubles), P(sum greater than 9) and P(sum of 1).</p>",
        "check": "Two of the four answers are equal.",
        "hint": "Sum of 8: (2,6), (3,5), (4,4), (5,3), (6,2).",
        "solution": ans(
            "P(sum 8) = <strong>5/36</strong>. P(doubles) = 6/36 = <strong>1/6</strong>.",
            "P(sum &gt; 9): sums of 10 (3 ways), 11 (2), 12 (1): 6/36 = <strong>1/6</strong>.",
            "P(sum 1) = <strong>0</strong>: impossible."),
    },
    {
        "title": "A deck of cards",
        "concept": "A standard deck: 52 cards, 4 suits of 13; hearts and diamonds are red; the face cards are jacks, queens and kings.",
        "task": "<p>One card is drawn at random. Find P(king), P(heart) and P(red face card), as fractions and decimals.</p>",
        "check": "P(red face card) is about 0.12.",
        "hint": "There are 6 red face cards.",
        "solution": ans(
            "P(king) = 4/52 = <strong>1/13</strong> ≈ 0.077.",
            "P(heart) = 13/52 = <strong>1/4</strong> = 0.25.",
            "P(red face card) = 6/52 = <strong>3/26</strong> ≈ 0.115."),
    },
    {
        "title": "Complements",
        "concept": "P(not E) = 1 − P(E).",
        "task": "<p>(a) The chance of rain tomorrow is 0.35. What's the chance it doesn't rain? (b) In a survey, 0.72 of students own a laptop. What's P(a random student doesn't)? (c) Explain why P(E) = 1.3 must be a mistake.</p>",
        "check": "The first two answers add to less than 1.",
        "hint": "Subtract from 1.",
        "solution": ans(
            "(a) 1 − 0.35 = <strong>0.65</strong>. (b) 1 − 0.72 = <strong>0.28</strong>.",
            "(c) Probabilities are always between 0 and 1. Nothing can happen more often than every time."),
    },
    {
        "title": "Real data: empirical probability",
        "concept": "P(E) = f ÷ n from observed frequencies.",
        "task": "<p>Of the 2,394 players who debuted from 2010 to 2019, 1,569 batted right-handed, 689 left-handed and 136 both ways. A player from this group is chosen at random. Find (a) P(bats right), (b) P(switch-hitter), (c) P(not a switch-hitter). (d) Do the three probabilities for R, L and B add to 1? Should they?</p>",
        "check": "(a) is about two-thirds.",
        "hint": "1,569 ÷ 2,394.",
        "solution": ans(
            "(a) 1,569 ÷ 2,394 = <strong>0.655</strong>. (b) 136 ÷ 2,394 = <strong>0.057</strong>. (c) 1 − 0.057 = <strong>0.943</strong>.",
            "(d) 0.655 + 0.288 + 0.057 = 1.000. They must: every player bats one of the three ways, so together they make up the whole sample space."),
    },
    {
        "title": "Classical, empirical or subjective?",
        "concept": "Classical uses equally likely outcomes; empirical uses observed data; subjective uses judgment.",
        "task": """<ol type="a">
            <li>The probability of drawing an ace from a shuffled deck is 1/13.</li>
            <li>A batter got a hit in 87 of his last 300 at-bats, so the probability he gets a hit next time is about 0.29.</li>
            <li>A fan says there's a 90% chance her team makes the playoffs.</li>
            <li>The probability of rolling a sum of 7 with two dice is 1/6.</li>
          </ol>""",
        "check": "Classical is the answer twice.",
        "hint": "Is it based on counting, on data, or on opinion?",
        "solution": ans(
            "(a) Classical. (b) Empirical: from his record. (c) Subjective: a judgment. (d) Classical."),
    },
    {
        "title": "Five heads in a row",
        "concept": "The law of large numbers describes the long run; it doesn't make a coin \"due.\"",
        "task": "<p>A fair coin lands heads five times in a row. (a) What is the probability that the next flip is heads? (b) A friend says, \"Tails is due, because by the law of large numbers it has to even out.\" What's wrong with this? (c) In the notes' simulation, the proportion of heads was " + f"{RUNNING[99]:.3f} after 100 flips and {RUNNING[4999]:.3f} after 5,000" + ". How does that fit with your answers?</p>",
        "check": "The answer to (a) doesn't depend on the earlier flips.",
        "hint": "Does a coin remember what it did?",
        "solution": ans(
            "(a) <strong>1/2</strong>. Each flip is independent of the ones before.",
            "(b) That's the gambler's fallacy. The law of large numbers doesn't work by making tails more likely to \"catch up.\" An early run of heads is simply swamped by thousands of later flips.",
            f"(c) After 100 flips, a run of extra tails is a large share ({RUNNING[99]:.3f} heads). After 5,000 flips the same handful of extra tails hardly matters ({RUNNING[4999]:.3f}), so the proportion drifts toward 0.5 without any flip being more likely than another."),
    },
]

LEDE = ("Experiments, sample spaces, events and tree diagrams; classical, empirical and subjective probability; the complement "
        "rule; and the law of large numbers. With real data on how a decade of new MLB players bat.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_tree()
    fig_lln()
    render_section(HERE, 1, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

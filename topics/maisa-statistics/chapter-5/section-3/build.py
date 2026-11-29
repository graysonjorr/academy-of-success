"""Builds Maisa Statistics 5.3, The Binomial Distribution: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: the 2019 league batting average, and batting hands of
the players who debuted in 2010–2019, shuffled (fixed seed) into 239 groups of 10. Every number is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-5/section-3/build.py
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch5 import (BLUE, GRAY, INK, LEAGUE_AB, LEAGUE_H, LEFTY_GROUPS, ORANGE, P_LEFT, ans, binom, binom_cdf,  # noqa: E402
                 d3, figure, plt, render_section, save)

IMG = HERE / "img"
P_HIT = 0.252
P_L = 0.288
EXPECTED = [239 * binom(10, float(P_LEFT), k) for k in range(11)]      # exact p = 689/2,394


def numbers():
    assert (LEAGUE_H, LEAGUE_AB) == (42039, 166651) and round(LEAGUE_H / LEAGUE_AB, 3) == P_HIT
    assert round(float(P_LEFT), 3) == P_L and P_LEFT == __import__("fractions").Fraction(689, 2394)
    assert binom(5, .5, 2) == 0.3125 and math.comb(5, 2) == 10
    assert [d3(binom(4, P_HIT, k)) for k in range(5)] == ["0.313", "0.422", "0.213", "0.048", "0.004"]
    assert d3(1 - binom(4, P_HIT, 0)) == "0.687" and round(.748 ** 4, 3) == 0.313
    assert round(4 * P_HIT, 3) == 1.008
    # lefties in groups of 10
    assert round(10 * P_L, 2) == 2.88 and round(math.sqrt(10 * P_L * (1 - P_L)), 2) == 1.43
    assert sum(LEFTY_GROUPS.values()) == 239 and [LEFTY_GROUPS.get(k, 0) for k in range(9)] == [4, 32, 64, 65, 49, 15, 8, 2, 0]
    assert [round(e, 1) for e in EXPECTED[:8]] == [8.0, 32.4, 59.0, 63.5, 44.9, 21.8, 7.3, 1.7], [round(e, 1) for e in EXPECTED[:8]]
    assert f"{binom(10, float(P_LEFT), 3):.5f}" == "0.26587" and round(239 * 0.26587, 1) == 63.5
    assert round(sum(k * f for k, f in LEFTY_GROUPS.items()) / 239, 2) == 2.88
    # Q2, Q3
    assert d3(binom(8, .4, 3)) == "0.279" and math.comb(8, 3) == 56
    assert d3(binom(5, .3, 0)) == "0.168" and d3(binom(5, .3, 1)) == "0.360" and d3(binom_cdf(5, .3, 1)) == "0.528"
    assert d3(1 - binom_cdf(5, .3, 1)) == "0.472"
    # Q5
    assert round(200 * P_L, 1) == 57.6 and round(math.sqrt(200 * P_L * (1 - P_L)), 1) == 6.4
    # Q7
    assert round(sum(binom(10, .25, k) for k in range(7, 11)), 4) == 0.0035 and 10 * .25 == 2.5
    assert round(math.sqrt(10 * .25 * .75), 2) == 1.37
    assert d3(binom_cdf(4, P_HIT, 1)) == "0.735" and d3(1 - binom_cdf(4, P_HIT, 1)) == "0.265"
    assert d3(binom(4, P_HIT, 3) + binom(4, P_HIT, 4)) == "0.052"
    gaps = {k: abs(LEFTY_GROUPS.get(k, 0) - EXPECTED[k]) for k in range(11)}
    assert max(gaps, key=gaps.get) == 5 and round(gaps[5], 1) == 6.8 and round(gaps[2], 1) == 5.0
    assert sorted(gaps, key=gaps.get)[-2] == 2
    assert round(sum(EXPECTED[6:]), 1) == 9.3
    # Q8
    assert (round(2.88 - 2 * 1.43, 2), round(2.88 + 2 * 1.43, 2)) == (0.02, 5.74)
    assert sum(f for k, f in LEFTY_GROUPS.items() if k >= 6) == 10


# ---------------------------------------------------------------- figures
def fig_shapes():
    fig, axes = plt.subplots(1, 3, figsize=(10, 2.6), sharey=True)
    for ax, p, c in zip(axes, (.1, .5, .8), (BLUE, GRAY, ORANGE)):
        ks = range(11)
        ax.bar(ks, [binom(10, p, k) for k in ks], width=1, color=c, edgecolor="white")
        ax.set_title(f"n = 10, p = {p}")
        ax.set_xticks(range(0, 11, 2))
        ax.spines["left"].set_visible(True)
        ax.set_xlabel("X")
    axes[0].set_ylabel("P(X)")
    save(fig, IMG / "shapes.png")


def fig_check():
    ks = np.arange(0, 9)
    fig, ax = plt.subplots(figsize=(6.8, 2.9))
    ax.bar(ks - .2, [LEFTY_GROUPS.get(k, 0) for k in ks], width=.4, color=BLUE, label="Observed groups")
    ax.bar(ks + .2, [EXPECTED[k] for k in ks], width=.4, color=GRAY, label="Binomial prediction")
    ax.set_xticks(ks)
    ax.set_xlabel("Left-handed batters in a group of 10")
    ax.set_ylabel("Number of groups")
    ax.spines["left"].set_visible(True)
    ax.grid(axis="y", color="#e8e7e1", lw=.6)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=8.5)
    save(fig, IMG / "check.png")


def check_table():
    head = "".join(f"<th>{k}</th>" for k in range(8))
    obs = "".join(f"<td>{LEFTY_GROUPS.get(k, 0)}</td>" for k in range(8))
    exp = "".join(f"<td>{EXPECTED[k]:.1f}</td>" for k in range(8))
    return f"""<div class="table-wrap"><table>
          <thead><tr><th>Lefties in the group</th>{head}</tr></thead>
          <tbody><tr><th>Observed groups</th>{obs}</tr><tr><th>Expected: 239 · P(X)</th>{exp}</tr></tbody>
        </table></div>"""


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#exp">Binomial experiments</a><a href="#formula">The formula</a><a href="#real">Real data: at-bats</a><a href="#cum">At least, at most</a><a href="#mean">Mean and SD</a><a href="#check">Does it work?</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="exp">1. Binomial experiments</h2>
      <p>Many probability questions have the same structure: repeat a trial a fixed number of times and count the successes. A <strong>binomial experiment</strong> must satisfy four conditions:</p>
      <ol>
        <li>A <strong>fixed number of trials</strong>, <em>n</em>.</li>
        <li>Each trial has <strong>two outcomes</strong>: success or failure.</li>
        <li>The trials are <strong>independent</strong>.</li>
        <li>The probability of success, <em>p</em>, is the <strong>same</strong> on every trial. (q = 1 − p is the probability of failure.)</li>
      </ol>
      <p>X = the number of successes in <em>n</em> trials. Its probability distribution is a <strong>binomial distribution</strong>.</p>
      <p class="note"><span class="label">Remember</span> \"Success\" just means the outcome you're counting. It can be something bad, like a defective part.</p>

      <h2 id="formula">2. The binomial formula</h2>
      <p class="pull">P(X) = ₙCₓ · pˣ · qⁿ⁻ˣ</p>
      <p>Why: any one particular order with X successes and n − X failures has probability pˣqⁿ⁻ˣ (multiplication rule), and there are ₙCₓ orders.</p>
      <p><strong>Example.</strong> P(exactly 2 heads in 5 tosses) = ₅C₂ (0.5)² (0.5)³ = 10 × 0.03125 = <strong>0.3125</strong>.</p>

      <h2 id="real">3. Real data: four at-bats</h2>
      <p>In 2019, major-league batters got a hit in 42,039 of 166,651 at-bats: a league batting average of <strong>p = 0.252</strong>. Model a typical batter's 4 at-bats in a game as a binomial experiment with n = 4, p = 0.252. (It's a simplification: batters differ, and pitchers change.)</p>
      <ul>
        <li>P(0 hits) = ₄C₀ (0.252)⁰ (0.748)⁴ = <strong>0.313</strong></li>
        <li>P(exactly 1 hit) = ₄C₁ (0.252)¹ (0.748)³ = <strong>0.422</strong></li>
        <li>P(at least 1 hit) = 1 − P(0) = 1 − 0.313 = <strong>0.687</strong></li>
      </ul>

      <h2 id="cum">4. At least, at most</h2>
      <p>For \"at most k\" add P(0) through P(k). For \"at least k\" use the complement: 1 − P(at most k − 1).</p>
      <p>P(at most 1 hit in 4) = 0.313 + 0.422 = 0.735. P(at least 2 hits) = 1 − 0.735 = 0.265.</p>

      <h2 id="mean">5. Mean and standard deviation</h2>
      <p>For a binomial distribution, the formulas of 5.2 simplify to</p>
      <p class="pull">μ = np &nbsp;&nbsp; σ² = npq &nbsp;&nbsp; σ = √(npq)</p>
      <p>A typical batter: μ = 4(0.252) = 1.0 hit per game. The shape depends on p: symmetric when p = 0.5, right-skewed when p is small, left-skewed when p is large.</p>
      {figure("shapes.png", "Three binomial probability histograms with n = 10: p = 0.1 piled up at the left and skewed right, p = 0.5 symmetric around 5, p = 0.8 piled up at the right.", "")}

      <h2 id="check">6. Does the model work? A real-data check</h2>
      <p>Of the 2,394 players who debuted in 2010–2019, 28.8% batted left-handed (4.1). The 2,394 players were shuffled at random into 239 groups of 10 (4 left over). If the binomial model is right, the number of lefties in a group should follow a binomial distribution with n = 10, p = 0.288: μ = 10(0.288) = 2.88, σ = √(10 × 0.288 × 0.712) = 1.43.</p>
      {check_table()}
      {figure("check.png", "Side-by-side bars comparing observed and predicted numbers of groups with 0 to 8 left-handed batters. The two sets of bars are close at every value.", "Real groups (blue) vs the binomial prediction (gray). Lahman Baseball Database; the random grouping used a fixed seed.")}
      <p>The match is close: the groups averaged 2.88 lefties, exactly matching μ = 2.88. Expected counts aren't whole numbers and real counts bounce around them (sampling error), but the shape is the same.</p>

      <h2 id="calc">7. On the TI-84</h2>
      <p><code>2nd</code> <code>VARS</code> (DISTR):</p>
      <ul>
        <li><code>binompdf(n, p, x)</code> gives P(X = x). <code>binompdf(4, .252, 1)</code> = 0.422.</li>
        <li><code>binomcdf(n, p, x)</code> gives P(X ≤ x), the cumulative probability. P(X ≥ 2) = 1 − <code>binomcdf(4, .252, 1)</code> = 0.265.</li>
      </ul>
    </section>
"""

QUESTIONS = [
    {
        "title": "Is it binomial?",
        "concept": "Fixed n, two outcomes, independent trials, constant p.",
        "task": """<p>Is each a binomial experiment? If not, which condition fails?</p>
          <ol type="a">
            <li>Rolling a die 10 times and counting the 6s</li>
            <li>Drawing 5 cards from a deck without replacement and counting the hearts</li>
            <li>Asking 1,000 randomly chosen voters whether they support a measure (from millions of voters)</li>
            <li>Rolling a die until a 6 appears and counting the rolls</li>
            <li>Recording the number of hours 20 students sleep</li>
          </ol>""",
        "check": "Two are binomial (one of them approximately).",
        "hint": "Without replacement from 52 cards, p changes noticeably; from millions of voters, barely.",
        "solution": ans(
            "(a) <strong>Binomial</strong>: n = 10, p = 1/6.",
            "(b) Not: without replacement from a small deck, the trials aren't independent and p changes.",
            "(c) <strong>Binomial, approximately</strong>: sampling 1,000 from millions barely changes p.",
            "(d) Not: no fixed number of trials.",
            "(e) Not: hours of sleep isn't a success/failure outcome."),
    },
    {
        "title": "Use the formula",
        "concept": "P(X) = ₙCₓ pˣ qⁿ⁻ˣ",
        "task": "<p>n = 8 and p = 0.4. Find P(X = 3).</p>",
        "check": "The answer is between 0.25 and 0.3.",
        "hint": "₈C₃ = 56; (0.4)³ = 0.064; (0.6)⁵ = 0.07776.",
        "solution": ans("56 × 0.064 × 0.07776 = <strong>0.279</strong>."),
    },
    {
        "title": "At most, at least",
        "concept": "At least k = 1 − P(at most k − 1).",
        "task": "<p>n = 5 and p = 0.3. Find P(X = 0), P(X = 1), P(X ≤ 1) and P(X ≥ 2).</p>",
        "check": "The last two add to 1.",
        "hint": "binomcdf(5, .3, 1).",
        "solution": ans(
            "P(0) = 0.7⁵ = <strong>0.168</strong>. P(1) = 5(0.3)(0.7)⁴ = <strong>0.360</strong>.",
            "P(X ≤ 1) = <strong>0.528</strong>. P(X ≥ 2) = 1 − 0.528 = <strong>0.472</strong>."),
    },
    {
        "title": "Real data: a batter's game",
        "concept": "n = 4 at-bats, p = 0.252, the 2019 league batting average.",
        "task": "<p>Using the binomial model from the notes, find the probability that a typical batter gets (a) exactly 2 hits, (b) 3 or more hits, (c) at least 1 hit in a game with 4 at-bats. (d) Give two reasons the model is only an approximation.</p>",
        "check": "(b) is about 0.05.",
        "hint": "P(2) = 6(0.252)²(0.748)².",
        "solution": ans(
            "(a) <strong>0.213</strong>. (b) P(3) + P(4) = 0.048 + 0.004 = <strong>0.052</strong>. (c) 1 − 0.313 = <strong>0.687</strong>.",
            "(d) Batters aren't identical (a star's p is far above 0.252); and p changes within a game (different pitchers, ballparks, and so on), so the trials aren't exactly identical or independent."),
    },
    {
        "title": "Mean and SD of a binomial",
        "concept": "μ = np, σ = √(npq).",
        "task": "<p>28.8% of the players who debuted in 2010–2019 batted left-handed. In a random group of 200 of them, find the mean and standard deviation of the number of lefties. Would 75 lefties be unusual?</p>",
        "check": "μ is between 55 and 60.",
        "hint": "σ = √(200 × 0.288 × 0.712).",
        "solution": ans(
            "μ = 200 × 0.288 = <strong>57.6</strong>. σ = √41.0 = <strong>6.4</strong>.",
            "μ + 2σ = 70.4, so 75 is more than 2 standard deviations above the mean: <strong>unusual</strong>."),
    },
    {
        "title": "Real data: compare with the prediction",
        "concept": "Expected count = (number of groups) × P(X).",
        "task": "<p>Use the table in the notes (§6). (a) Show how the expected number of groups with exactly 3 lefties, 63.5, was calculated. (b) Which value of X has the biggest gap between observed and expected? (c) Does that gap mean the binomial model is wrong?</p>",
        "check": "P(X = 3) with n = 10, p = 0.288 is about 0.27.",
        "hint": "binompdf(10, .288, 3).",
        "solution": ans(
            "(a) P(3) = ₁₀C₃ (0.288)³ (0.712)⁷ = 0.26587 (using the unrounded p = 689/2,394); 239 × 0.26587 = <strong>63.5</strong>.",
            "(b) X = 5: 15 observed vs 21.8 expected (a gap of 6.8). X = 2 is close behind: 64 vs 59.0.",
            "(c) No. With 239 groups, counts naturally bounce around their expected values. The overall pattern (peak at 2–3, a long right tail, a mean of 2.88, just as predicted) matches. Chapter 8's methods can test whether a gap is too big for chance."),
    },
    {
        "title": "Guessing on a quiz",
        "concept": "Random guessing is a binomial experiment.",
        "task": "<p>A quiz has 10 multiple-choice questions with 4 choices each. A student guesses on every question. (a) Find the mean and standard deviation of the number correct. (b) Find P(7 or more correct).</p>",
        "check": "(b) is less than 1%.",
        "hint": "p = 0.25. P(X ≥ 7) = 1 − binomcdf(10, .25, 6).",
        "solution": ans(
            "(a) μ = 10(0.25) = <strong>2.5</strong>; σ = √(10 × 0.25 × 0.75) = <strong>1.37</strong>.",
            "(b) P(X ≥ 7) = <strong>0.0035</strong>. Passing by pure guessing is extremely unlikely."),
    },
    {
        "title": "Unusual results",
        "concept": "Values more than 2σ from μ are unusual.",
        "task": "<p>For groups of 10 players, μ = 2.88 lefties and σ = 1.43. (a) Which numbers of lefties would be unusual? (b) In the real check, how many of the 239 groups had 6 or more lefties? Is that surprising?</p>",
        "check": "The upper cutoff is between 5 and 6.",
        "hint": "μ ± 2σ.",
        "solution": ans(
            "(a) μ ± 2σ = 0.02 to 5.74. So <strong>6 or more</strong> lefties would be unusual (0 is right at the edge).",
            "(b) 8 + 2 = <strong>10</strong> groups (4%). Not surprising: \"unusual\" doesn't mean impossible. With 239 groups, a handful of unusual ones is expected (the model predicts about 9.3)."),
    },
]

LEDE = ("Binomial experiments, the binomial formula, at-least and at-most probabilities, μ = np and σ = √(npq), and the "
        "TI-84's binompdf and binomcdf. With real data: a batter's chance of a hit, and a test of the model on 239 groups of players.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_shapes()
    fig_check()
    render_section(HERE, 3, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="45–55")


if __name__ == "__main__":
    main()

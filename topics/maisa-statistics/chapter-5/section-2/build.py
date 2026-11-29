"""Builds Maisa Statistics 5.2, Mean, Variance, Standard Deviation, and Expectation: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: 100-win teams per season (1961–2019) and complete
games per team (2019). Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-5/section-2/build.py
"""
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch5 import (CG19, ORANGE, WINS100, ans, d3, dist_from_counts, dist_html, ex2, figure, mu, plt,  # noqa: E402
                 prob_hist, render_section, save, sd, var)

IMG = HERE / "img"
HEADS3 = {0: F(1, 8), 1: F(3, 8), 2: F(3, 8), 3: F(1, 8)}
W100 = dist_from_counts(WINS100)
CG = dist_from_counts(CG19)
Q1 = {0: F(1, 10), 1: F(3, 10), 2: F(4, 10), 3: F(2, 10)}


def numbers():
    assert mu(HEADS3) == F(3, 2) and ex2(HEADS3) == 3 and var(HEADS3) == F(3, 4) and round(sd(HEADS3), 3) == 0.866
    assert mu(W100) == F(66, 59) and round(float(mu(W100)), 3) == 1.119
    assert ex2(W100) == F(138, 59) and round(float(ex2(W100)), 3) == 2.339
    assert round(float(var(W100)), 3) == 1.088 and round(sd(W100), 2) == 1.04
    assert round(float(mu(W100)) ** 2, 3) == 1.251
    assert mu(Q1) == F(17, 10) and ex2(Q1) == F(37, 10) and var(Q1) == F(81, 100) and sd(Q1) == 0.9
    assert mu(CG) == F(3, 2) and ex2(CG) == F(145, 30) and round(float(var(CG)), 3) == 2.583 and round(sd(CG), 2) == 1.61
    # expectation
    assert F(498, 1000) - F(2 * 999, 1000) == F(-3, 2)
    assert F(18, 38) - F(20, 38) == F(-1, 19) and round(-1 / 19, 3) == -0.053 and round(100 / 19, 2) == 5.26
    assert 300 - 100_000 * F(15, 10_000) == 150
    assert F(10) * F(2, 10) == 2
    assert 995 * F(1, 500) + 245 * F(2, 500) - 5 * F(497, 500) == -2 and F(1500, 500) == 3
    assert F(35, 38) - F(37, 38) == F(-2, 38)
    assert F(1, 4) - F(1, 4) * F(3, 4) == F(1, 16) and 1 / 16 == 0.0625
    assert (round(1.1 - 2 * 1.0, 1), round(1.1 + 2 * 1.0, 1)) == (-0.9, 3.1)
    assert F(1, 5) * 1 + F(4, 5) * F(-1, 4) == 0
    assert 5 * F(1, 6) - F(5, 6) == 0 and round(1 / 6 * 5 - 5 / 6 * 1, 3) == 0


def fig_w100():
    fig, ax = plt.subplots(figsize=(5.6, 2.6))
    prob_hist(ax, W100, "100-win teams in a season", color=ORANGE, mark_mu=True, ylim=.42)
    save(fig, IMG / "w100.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#mean">Mean</a><a href="#var">Variance and SD</a><a href="#real">Real data</a><a href="#exp">Expected value</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="mean">1. The mean of a probability distribution</h2>
      <p>The mean of a random variable is its long-run average over many repetitions. Weight each value by its probability:</p>
      <p class="pull">μ = Σ[X · P(X)]</p>
      <p><strong>Example.</strong> Heads in 3 tosses: μ = 0(1/8) + 1(3/8) + 2(3/8) + 3(1/8) = 12/8 = <strong>1.5</strong>. Over many sets of 3 tosses, you average 1.5 heads, even though you can never get exactly 1.5 in one set.</p>
      <p class="note"><span class="label">Rounding</span> Round μ, σ² and σ to one more decimal place than the values of X.</p>

      <h2 id="var">2. Variance and standard deviation</h2>
      <p class="pull">σ² = Σ[X² · P(X)] − μ² &nbsp;&nbsp;&nbsp; σ = √σ²</p>
      <p>Heads in 3 tosses: Σ[X² · P(X)] = 0(1/8) + 1(3/8) + 4(3/8) + 9(1/8) = 24/8 = 3. So σ² = 3 − 1.5² = 0.75, and σ = √0.75 = 0.866 ≈ <strong>0.9</strong> heads.</p>

      <h2 id="real">3. Real data: 100-win teams per season</h2>
      {dist_html(W100, xname="X = 100-win teams", extra=("Seasons", [WINS100[x] for x in W100]))}
      <ul>
        <li>μ = 0(0.339) + 1(0.339) + 2(0.203) + 3(0.102) + 4(0.017) = 66/59 = 1.119 ≈ <strong>1.1</strong> 100-win teams per season.</li>
        <li>Σ[X² · P(X)] = 0 + 1(0.339) + 4(0.203) + 9(0.102) + 16(0.017) = 138/59 = 2.339.</li>
        <li>σ² = 2.339 − 1.119² = 2.339 − 1.251 = 1.088, so σ = 1.04 ≈ <strong>1.0</strong>.</li>
      </ul>
      {figure("w100.png", "Probability histogram of 100-win teams per season with a dashed line at the mean, 1.12.", "1961–2019, Lahman Baseball Database.")}
      <p class="note"><span class="label">Tip</span> Using fractions (counts ÷ 59) avoids rounding errors. With rounded decimals you'll get answers that differ in the last place; that's fine.</p>

      <h2 id="exp">4. Expected value</h2>
      <p>The <strong>expected value</strong> E(X) of a random variable is its mean, μ = Σ[X · P(X)]. It's used for games, insurance and decisions: what you'd gain or lose <em>on average</em> per play over the long run.</p>
      <p><strong>Example: a raffle.</strong> 1,000 tickets are sold at $2 each for a $500 prize. If you buy one ticket, you gain $498 with probability 1/1,000 and lose $2 with probability 999/1,000:</p>
      <p class="pull">E(X) = 498(1/1,000) + (−2)(999/1,000) = 0.498 − 1.998 = −$1.50</p>
      <p>On average, each ticket loses $1.50. (Shortcut: the prize is worth 500/1,000 = $0.50 per ticket, and the ticket costs $2.)</p>
      <p><strong>Example: roulette.</strong> An American wheel has 38 slots, 18 red. A $1 bet on red wins $1 with probability 18/38 and loses $1 with probability 20/38: E(X) = 18/38 − 20/38 = −1/19 ≈ <strong>−$0.053</strong>. Over many bets, the casino keeps about 5.3 cents of every dollar.</p>
      <p>A game is <strong>fair</strong> if E(X) = 0: neither side has an advantage in the long run.</p>

      <h2 id="calc">5. On the TI-84</h2>
      <p>Values of X in L1, probabilities in L2 (fractions are fine: type 3/8), then <code>STAT</code> → <code>CALC</code> → <code>1-Var Stats L1,L2</code>. The calculator shows μ as x̄ and σ as σx. (Ignore Sx: a probability distribution is a population.)</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Mean, variance and SD",
        "concept": "μ = ΣX·P(X); σ² = ΣX²·P(X) − μ².",
        "data": dist_html(Q1, fmt=lambda p: f"{float(p):g}"),
        "task": "<p>Find the mean, variance and standard deviation.</p>",
        "check": "σ is exactly 0.9.",
        "hint": "ΣX²·P(X) = 0 + 0.3 + 1.6 + 1.8.",
        "solution": ans(
            "μ = 0 + 0.3 + 0.8 + 0.6 = <strong>1.7</strong>.",
            "Σ[X² · P(X)] = 3.7. σ² = 3.7 − 1.7² = 3.7 − 2.89 = <strong>0.81</strong>. σ = <strong>0.9</strong>."),
    },
    {
        "title": "Real data: complete games",
        "concept": "Same formulas, real probabilities.",
        "data": "<p class=\"muted\">Complete games per team, 2019 (from 5.1 Q5):</p>\n          " + dist_html(CG, extra=("Teams", [CG19[x] for x in CG])),
        "task": "<p>Find the mean and standard deviation of the number of complete games per team.</p>",
        "check": "The mean is exactly 1.5.",
        "hint": "Use counts ÷ 30: μ = (0·8 + 1·13 + 2·2 + 3·4 + 4·1 + 6·2) ÷ 30.",
        "solution": ans(
            "μ = 45 ÷ 30 = <strong>1.5</strong> complete games.",
            "Σ[X² · P(X)] = (0 + 13 + 8 + 36 + 16 + 72) ÷ 30 = 145 ÷ 30 = 4.833. σ² = 4.833 − 2.25 = 2.583, σ = <strong>1.6</strong>."),
    },
    {
        "title": "A raffle",
        "concept": "E(X) = Σ(gain × probability); losses are negative.",
        "task": "<p>A school sells 500 raffle tickets at $5 each. Prizes: one $1,000 TV and two $250 gift cards. What is the expected value of buying one ticket?</p>",
        "check": "It's negative.",
        "hint": "Total prize value per ticket: $1,500 ÷ 500.",
        "solution": ans(
            "E(X) = 995(1/500) + 245(2/500) + (−5)(497/500) = 1.99 + 0.98 − 4.97 = <strong>−$2.00</strong>.",
            "Shortcut: prizes are worth $1,500 ÷ 500 = $3 per ticket, and each costs $5: −$2."),
    },
    {
        "title": "Roulette",
        "concept": "Casino games have negative expected value for the player.",
        "task": "<p>On an American roulette wheel (38 slots), a $1 bet on a single number pays $35 if it wins. Find the expected value of the bet. How much would you expect to lose on 100 such bets?</p>",
        "check": "It's the same expected value as betting on red.",
        "hint": "Win $35 with probability 1/38; lose $1 with probability 37/38.",
        "solution": ans(
            "E(X) = 35(1/38) − 1(37/38) = −2/38 = <strong>−$0.053</strong>.",
            "On 100 bets: about 100 × 0.053 = <strong>$5.26</strong>. Every bet on an American wheel has this same house edge."),
    },
    {
        "title": "Insurance",
        "concept": "The insurer's expected profit = premium − payout × P(claim).",
        "task": "<p>An insurer sells a one-year $100,000 life policy to a 30-year-old for $300. The probability that a person of that age dies within the year is 0.0015. What is the company's expected profit on the policy?</p>",
        "check": "It's positive.",
        "hint": "The company keeps $300 for sure and pays $100,000 with probability 0.0015.",
        "solution": ans(
            "E(X) = 300 − 100,000(0.0015) = 300 − 150 = <strong>$150</strong>.",
            "Over many policies, the company earns about $150 each (before costs). The customer pays $150 more than the expected payout in exchange for protection against a huge loss."),
    },
    {
        "title": "What makes a game fair?",
        "concept": "A fair game has E(X) = 0.",
        "task": "<p>(a) A game pays $10 with probability 0.2 and nothing otherwise. What should it cost to play for the game to be fair? (b) You roll a die; you win $5 for a 6 and lose $1 otherwise. Is the game fair?</p>",
        "check": "Both answers involve an expected value of 0.",
        "hint": "Fair price = expected winnings.",
        "solution": ans(
            "(a) Expected winnings: 10(0.2) = $2. A $2 cost makes E(X) = 0: <strong>$2</strong>.",
            "(b) E(X) = 5(1/6) − 1(5/6) = 0. <strong>Fair</strong>."),
    },
    {
        "title": "Real data: interpret μ and σ",
        "concept": "μ is the long-run average; σ describes how much it varies from season to season.",
        "task": "<p>For 100-win teams per season (1961–2019), μ = 1.1 and σ = 1.0. (a) Interpret μ. (b) Can a season have exactly 1.1 100-win teams? (c) Use μ ± 2σ to say which counts would be unusual. Was 2019 (four 100-win teams) unusual?</p>",
        "check": "The upper bound is about 3.",
        "hint": "1.1 ± 2(1.0).",
        "solution": ans(
            "(a) Over many seasons, there's an average of about 1.1 100-win teams per season.",
            "(b) No: X is a count. The mean of a discrete variable needn't be a possible value.",
            "(c) μ ± 2σ = −0.9 to 3.1. Four is outside, so <strong>2019 was unusual</strong>: it happened once in 59 seasons."),
    },
    {
        "title": "Guessing on a test",
        "concept": "Expected value can tell you whether a strategy pays off on average.",
        "task": "<p>A test has 5-choice questions. A correct answer earns 1 point and a wrong answer loses 1/4 point. (a) What's the expected score from a random guess? (b) If you can rule out one wrong choice and guess among the other 4, should you guess?</p>",
        "check": "One expected value is 0.",
        "hint": "(b): P(correct) = 1/4, P(wrong) = 3/4.",
        "solution": ans(
            "(a) E = 1(1/5) − 1/4(4/5) = 0.2 − 0.2 = <strong>0</strong>. Random guessing neither helps nor hurts on average.",
            "(b) E = 1(1/4) − 1/4(3/4) = 0.25 − 0.1875 = <strong>+0.0625</strong> points per question. Yes, guess."),
    },
]

LEDE = ("The mean, variance and standard deviation of a discrete distribution, and expected value: raffles, roulette, "
        "insurance and fair games. With real data on how many 100-win teams to expect in a season.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_w100()
    render_section(HERE, 2, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

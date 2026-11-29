"""Builds Maisa Statistics 7.2, Confidence Intervals for the Mean When σ Is Known: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: heights of the 2,394 players who debuted in 2010–2019,
whose standard deviation (σ = 2.3 in) is known because we have the whole population. Samples use fixed seeds.
Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-7/section-2/build.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch7 import MU_H, PLAYERS, SIGMA_H, Z, ans, n_mean, render_section, z_interval  # noqa: E402

S36 = PLAYERS.sample(36, random_state=0).height.to_numpy()
S36B = PLAYERS.sample(36, random_state=2).height.to_numpy()


def r1(x):
    return round(float(x), 1)


def numbers():
    assert round(S36.mean(), 2) == 73.64 and len(S36) == 36
    lo, hi, e = z_interval(S36.mean(), SIGMA_H, 36, 95)
    assert round(e, 2) == 0.75 and round(2.3 / 6, 4) == 0.3833 and (r1(lo), r1(hi)) == (72.9, 74.4)
    assert lo < MU_H < hi
    # calculator
    zc = Z.inv_cdf(.975)
    assert (round(S36.mean() - zc * 2.3 / 6, 1), round(S36.mean() + zc * 2.3 / 6, 1)) == (72.9, 74.4)
    # sample size
    assert round((1.96 * 2.3 / 0.5) ** 2, 2) == 81.29 and n_mean(SIGMA_H, .5, 95) == 82
    # Q1–Q2
    for conf, want in [(95, (24.0, 26.6)), (90, (24.2, 26.4)), (99, (23.6, 27.0))]:
        lo, hi, _ = z_interval(25.3, 4.2, 40, conf)
        assert (r1(lo), r1(hi)) == want, (conf, lo, hi)
    assert round(4.2 / math.sqrt(40), 4) == 0.6641 and round(1.96 * 4.2 / math.sqrt(40), 2) == 1.30
    assert [round(2 * z_interval(25.3, 4.2, 40, c)[2], 1) for c in (90, 95, 99)] == [2.2, 2.6, 3.4]
    # Q3
    assert round((2.58 * 15 / 3) ** 2, 2) == 166.41 and n_mean(15, 3, 99) == 167
    # Q4
    assert n_mean(SIGMA_H, .25, 95) == 326 and round((1.96 * 2.3 / .25) ** 2, 2) == 325.15
    assert n_mean(SIGMA_H, 1, 99) == 36 and round((2.58 * 2.3) ** 2, 2) == 35.21
    # Q5
    assert round(S36B.mean(), 2) == 73.94
    lo, hi, _ = z_interval(S36B.mean(), SIGMA_H, 36, 95)
    assert (round(lo, 2), round(hi, 2)) == (73.19, 74.70) and lo < MU_H < hi
    # Q8
    assert round(1.96 * 8 / math.sqrt(64), 2) == 1.96 and round(1.96 * 8 / math.sqrt(256), 2) == 0.98


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#formula">The formula</a><a href="#example">Real-data example</a><a href="#size">Sample size</a><a href="#tests">Intervals and tests</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="formula">1. The z interval for a mean</h2>
      <p>When the population standard deviation σ is known, a confidence interval for μ is</p>
      <p class="pull">x̄ − z<sub>α/2</sub>(σ ÷ √n) &nbsp;&lt;&nbsp; μ &nbsp;&lt;&nbsp; x̄ + z<sub>α/2</sub>(σ ÷ √n)</p>
      <p>The margin of error is E = z<sub>α/2</sub>(σ ÷ √n): the critical value times the standard error (6.3).</p>
      <p><strong>Conditions:</strong> a random sample; σ known; and either the population is normal or n ≥ 30 (the central limit theorem makes x̄ approximately normal).</p>
      <p class="note"><span class="label">Rounding</span> From raw data, round the interval to one more decimal place than the data. From summary statistics (x̄ given), use the same number of decimals as x̄.</p>

      <h2 id="example">2. Real-data example</h2>
      <p>In practice, σ is rarely known. Here it is: we have all 2,394 players who debuted in 2010–2019 (Lahman Baseball Database), and their heights have σ = 2.3 inches. That lets us pretend we only have a sample and see how well the interval works.</p>
      <p>A random sample of 36 of these players has mean height x̄ = 73.64 inches. Find a 95% confidence interval for μ.</p>
      <ol>
        <li><strong>Conditions.</strong> Random sample, σ known, n = 36 ≥ 30.</li>
        <li><strong>Critical value.</strong> 95% → z<sub>α/2</sub> = 1.96.</li>
        <li><strong>Margin of error.</strong> E = 1.96 × 2.3 ÷ √36 = 1.96 × 0.3833 = 0.75.</li>
        <li><strong>Interval.</strong> 73.64 − 0.75 &lt; μ &lt; 73.64 + 0.75, so <strong>72.9 &lt; μ &lt; 74.4</strong> inches (heights are whole inches, so one decimal).</li>
        <li><strong>Interpret.</strong> We are 95% confident that the mean height of all players who debuted in 2010–2019 is between 72.9 and 74.4 inches.</li>
      </ol>
      <p>Check: the true mean is 73.66, inside the interval. (As 7.1 showed, about 5% of samples would miss.)</p>

      <h2 id="size">3. How big a sample?</h2>
      <p>Solve E = z<sub>α/2</sub>(σ ÷ √n) for n:</p>
      <p class="pull">n = (z<sub>α/2</sub> · σ ÷ E)²</p>
      <p><strong>Always round up</strong>, even if the decimal is small: rounding down would make the margin of error slightly bigger than required.</p>
      <p><strong>Example.</strong> How many players must be sampled to estimate the mean height within 0.5 inch, with 95% confidence? n = (1.96 × 2.3 ÷ 0.5)² = 81.29 → <strong>82 players</strong>.</p>
      <p>Because n depends on E², halving the margin of error requires four times the sample.</p>

      <h2 id="tests">4. Intervals and two-tailed tests</h2>
      <p>A 95% confidence interval and a two-tailed test at α = 0.05 always agree: you reject H₀: μ = k exactly when k is <strong>outside</strong> the interval. From the example, a claim that μ = 72 inches would be rejected (72 isn't in 72.9 to 74.4); a claim that μ = 74 would not.</p>

      <h2 id="calc">5. On the TI-84</h2>
      <p><code>STAT</code> → <code>TESTS</code> → <code>7:ZInterval…</code>. Choose Stats (enter σ, x̄, n) or Data (point to the list), set C-Level (0.95), then Calculate. For the example it gives (72.9, 74.4). It uses z = 1.95996…, so its last digit occasionally differs from a hand calculation with 1.96.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "A 95% interval",
        "concept": "x̄ ± z_{α/2}(σ ÷ √n).",
        "task": "<p>A random sample of 40 has x̄ = 25.3; σ = 4.2. Find the 95% confidence interval for μ.</p>",
        "check": "The margin of error is about 1.3.",
        "hint": "Standard error = 4.2 ÷ √40 = 0.6641.",
        "solution": ans("E = 1.96 × 0.6641 = 1.30. Interval: <strong>24.0 &lt; μ &lt; 26.6</strong>."),
    },
    {
        "title": "90% and 99%",
        "concept": "Only the critical value changes.",
        "task": "<p>Using the data from Q1, find the 90% and 99% confidence intervals. Compare the three widths.</p>",
        "check": "The 99% interval is the widest.",
        "hint": "90%: 1.65. 99%: 2.58.",
        "solution": ans(
            "90%: E = 1.65 × 0.6641 = 1.10, <strong>24.2 &lt; μ &lt; 26.4</strong>.",
            "99%: E = 2.58 × 0.6641 = 1.71, <strong>23.6 &lt; μ &lt; 27.0</strong>.",
            "Widths: 2.2 (90%), 2.6 (95%), 3.4 (99%). More confidence costs precision."),
    },
    {
        "title": "Sample size",
        "concept": "n = (zσ ÷ E)², always rounded up.",
        "task": "<p>σ = 15. How large a sample is needed to estimate μ within 3 units with 99% confidence?</p>",
        "check": "The calculation gives 166.41.",
        "hint": "(2.58 × 15 ÷ 3)².",
        "solution": ans("n = (2.58 × 15 ÷ 3)² = 12.9² = 166.41 → <strong>167</strong>. Rounding down to 166 would leave the error slightly above 3."),
    },
    {
        "title": "Real data: planning a height study",
        "concept": "Precision is expensive: n grows with 1 ÷ E².",
        "task": "<p>Player heights have σ = 2.3 inches. How many players are needed to estimate the mean height (a) within 0.25 inch at 95% confidence, (b) within 1 inch at 99% confidence? (c) Compare (a) with the 82 players needed for ±0.5 inch.</p>",
        "check": "(a) is about four times 82.",
        "hint": "(a): (1.96 × 2.3 ÷ 0.25)².",
        "solution": ans(
            "(a) 325.15 → <strong>326</strong>. (b) (2.58 × 2.3)² = 35.21 → <strong>36</strong>.",
            "(c) Halving E (0.5 → 0.25) roughly quadruples n (82 → 326)."),
    },
    {
        "title": "Real data: a different sample",
        "concept": "Each sample gives a different interval.",
        "task": "<p>Another random sample of 36 players from the same population has x̄ = 73.94 inches (σ = 2.3). (a) Find the 95% confidence interval. (b) Does it contain the true mean, 73.66? (c) How does it compare with the notes' interval, 72.9 to 74.4?</p>",
        "check": "Both intervals have the same width.",
        "hint": "E = 0.75, as in the notes.",
        "solution": ans(
            "(a) 73.94 ± 0.75: <strong>73.19 &lt; μ &lt; 74.70</strong>. (Summary statistics with two decimals, so two decimals.)",
            "(b) Yes, 73.66 is inside.",
            "(c) Same width (1.50, since σ and n are the same), shifted 0.3 inch to the right because this sample's mean was higher."),
    },
    {
        "title": "Use an interval to test a claim",
        "concept": "Reject H₀: μ = k at α = 0.05 (two-tailed) exactly when k is outside the 95% interval.",
        "task": "<p>From the notes, a 95% confidence interval for mean player height is 72.9 to 74.4 inches. At α = 0.05, would you reject each claim? (a) μ = 72, (b) μ = 74, (c) μ = 75.</p>",
        "check": "One claim survives.",
        "hint": "Is each value inside the interval?",
        "solution": ans(
            "(a) 72 is outside: <strong>reject</strong>. (b) 74 is inside: <strong>don't reject</strong>. (c) 75 is outside: <strong>reject</strong>.",
            "(8.3 reached the same conclusion about μ = 72 with a different sample and a t test.)"),
    },
    {
        "title": "Can you use the z interval?",
        "concept": "Need σ known, and a normal population or n ≥ 30.",
        "task": """<ol type="a">
            <li>n = 50 from a skewed population; σ known</li>
            <li>n = 12 from a normal population; σ known</li>
            <li>n = 12 from a strongly skewed population; σ known</li>
            <li>n = 40; σ unknown, s = 6.1</li>
          </ol>""",
        "check": "Two yes.",
        "hint": "(d) is a job for 7.3.",
        "solution": ans(
            "(a) <strong>Yes</strong>: n ≥ 30. (b) <strong>Yes</strong>: normal population. (c) <strong>No</strong>: small and skewed. (d) <strong>No</strong>: σ unknown, so use a t interval (7.3)."),
    },
    {
        "title": "Margin of error and sample size",
        "concept": "E = zσ ÷ √n shrinks as n grows, but slowly.",
        "task": "<p>σ = 8 and the confidence level is 95%. Find the margin of error for n = 64 and for n = 256. How many times as many observations did it take to halve E?</p>",
        "check": "One margin is exactly 1.96.",
        "hint": "√64 = 8, √256 = 16.",
        "solution": ans("n = 64: E = 1.96 × 8 ÷ 8 = <strong>1.96</strong>. n = 256: E = 1.96 × 8 ÷ 16 = <strong>0.98</strong>. Halving E took <strong>4 times</strong> as many observations."),
    },
]

LEDE = ("The z interval for a mean when σ is known: conditions, the margin of error, interpreting the interval, sample-size "
        "planning, and how intervals match two-tailed tests. Tried on real samples of MLB player heights.")


def main():
    numbers()
    render_section(HERE, 2, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

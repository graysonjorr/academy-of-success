"""Builds Maisa Statistics 7.3, Confidence Intervals for the Mean When σ Is Unknown: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: the 12-player height sample from 8.3 (players who debuted in
2010–2019), and a random sample (fixed seed) of 40 of the 2016 salaries. Every number is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-7/section-3/build.py
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch7 import MU_H, SALARIES, TABLE_F, ans, render_section, t_crit, t_interval  # noqa: E402

_rng = np.random.default_rng(40)
SAL40 = _rng.choice(SALARIES, 40, replace=False)
SMALL = [12, 15, 11, 14, 13, 16]


def r2(x):
    return round(float(x), 2)


def numbers():
    # the 8.3 sample
    lo, hi, e = t_interval(73.42, 1.93, 12, 95)
    assert t_crit(.05, 2, 11) == 2.201 and round(1.93 / math.sqrt(12), 4) == 0.5571 and round(e, 2) == 1.23
    assert (r2(lo), r2(hi)) == (72.19, 74.65) and lo < MU_H < hi and not lo < 72 < hi
    lo, hi, e = t_interval(73.42, 1.93, 12, 99)
    assert t_crit(.01, 2, 11) == 3.106 and (r2(lo), r2(hi)) == (71.69, 75.15) and lo < 72 < hi
    # salaries
    assert (r2(SAL40.mean()), r2(SAL40.std(ddof=1))) == (4.33, 5.96) and TABLE_F[30][2] == 2.042
    e = 2.042 * 5.96 / math.sqrt(40)
    assert round(e, 2) == 1.92 and (r2(4.33 - e), r2(4.33 + e)) == (2.41, 6.25)
    assert round(float(np.median(SAL40)), 2) == 2.08 and round(float(SALARIES.mean()), 2) == 4.40
    # Q1
    assert [t_crit(.05, 2, 14), t_crit(.10, 2, 24), t_crit(.01, 2, 7)] == [2.145, 1.711, 3.499]
    # Q2
    lo, hi, e = t_interval(18.6, 3.2, 16, 95)
    assert t_crit(.05, 2, 15) == 2.131 and round(e, 2) == 1.70 and (round(lo, 1), round(hi, 1)) == (16.9, 20.3)
    # Q6
    assert t_crit(.05, 2, 9) == 2.262 and round((2.262 - 1.96) / 1.96 * 100) == 15
    assert round(2.262 * 5 / math.sqrt(10), 2) == 3.58 and round(1.96 * 5 / math.sqrt(10), 2) == 3.10
    # Q7
    assert np.mean(SMALL) == 13.5 and round(float(np.std(SMALL, ddof=1)), 2) == 1.87 and t_crit(.05, 2, 5) == 2.571
    lo, hi, e = t_interval(13.5, float(np.std(SMALL, ddof=1)), 6, 95)
    assert round(e, 2) == 1.96 and (round(lo, 1), round(hi, 1)) == (11.5, 15.5)


NOTES = """
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#t">The t interval</a><a href="#example">Real-data example</a><a href="#which">z or t?</a><a href="#skewed">Skewed data</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="t">1. The t interval for a mean</h2>
      <p>Usually σ is unknown, so you use the sample standard deviation <em>s</em> instead. As in 8.3, that extra uncertainty means using the <strong>t distribution</strong> with d.f. = n − 1:</p>
      <p class="pull">x̄ − t<sub>α/2</sub>(s ÷ √n) &nbsp;&lt;&nbsp; μ &nbsp;&lt;&nbsp; x̄ + t<sub>α/2</sub>(s ÷ √n)</p>
      <p>Find t<sub>α/2</sub> in Table F: the row for d.f. = n − 1, and the <strong>two-tails</strong> column for α (0.05 for 95% confidence, 0.10 for 90%, 0.01 for 99%). If your d.f. isn't in the table, use the next smaller d.f. that is.</p>
      <p><strong>Conditions:</strong> a random sample, σ unknown, and either the population is approximately normal or n ≥ 30.</p>

      <h2 id="example">2. Real-data example</h2>
      <p>In 8.3, a random sample of 12 players who debuted in 2010–2019 had heights with x̄ = 73.42 inches and s = 1.93 inches. Heights are approximately normal (6.2). Find a 95% confidence interval for μ.</p>
      <ol>
        <li><strong>Critical value.</strong> d.f. = 11, two tails, α = 0.05: t = 2.201.</li>
        <li><strong>Margin of error.</strong> E = 2.201 × 1.93 ÷ √12 = 2.201 × 0.5571 = 1.23.</li>
        <li><strong>Interval.</strong> 73.42 ± 1.23: <strong>72.19 &lt; μ &lt; 74.65</strong> inches.</li>
      </ol>
      <ul>
        <li>The true mean of all 2,394 players, 73.66, is inside.</li>
        <li>72 is <em>not</em> inside, which matches 8.3: the t test rejected the claim μ = 72 at α = 0.05.</li>
        <li>With only 12 players, this interval is much wider than 7.2's interval from 36 players (1.23 vs 0.75 on each side): a smaller sample, plus the t penalty for not knowing σ.</li>
      </ul>

      <h2 id="which">3. z or t?</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Situation</th><th>Interval</th></tr></thead>
          <tbody>
            <tr><td>σ known; population normal or n ≥ 30</td><td>z interval (7.2)</td></tr>
            <tr><td>σ unknown; population normal or n ≥ 30</td><td>t interval, d.f. = n − 1</td></tr>
            <tr><td>Small sample, strongly skewed or outliers</td><td>Neither: get more data</td></tr>
          </tbody>
        </table>
      </div>
      <p>For large samples the t and z critical values are nearly equal (d.f. = 30, 95%: 2.042 vs 1.96), and with infinitely many d.f. they're the same (the last row of Table F).</p>

      <h2 id="skewed">4. Skewed data and large samples</h2>
      <p><strong>Real data.</strong> A random sample of 40 of the 2016 salaries has x̄ = $4.33 million and s = $5.96 million. Salaries are strongly skewed, but n = 40 ≥ 30, so the central limit theorem justifies a t interval. d.f. = 39 isn't in Table F, so use d.f. = 30: t = 2.042.</p>
      <p>E = 2.042 × 5.96 ÷ √40 = 1.92, so <strong>$2.41 &lt; μ &lt; $6.25 million</strong>. The true mean, $4.40 million, is inside.</p>
      <p class="note"><span class="label">Watch out</span> The interval is for the <em>mean</em> salary. With skewed data the mean may not describe a typical player: this sample's median was only $2.08 million (3.1).</p>

      <h2 id="calc">5. On the TI-84</h2>
      <p><code>STAT</code> → <code>TESTS</code> → <code>8:TInterval…</code>. Stats (x̄, Sx, n) or Data, C-Level, Calculate. The calculator uses the exact d.f. (39 for the salaries), so its interval can differ slightly from one found with Table F.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "t critical values",
        "concept": "d.f. = n − 1; use the two-tails column.",
        "task": "<p>Find t<sub>α/2</sub> for (a) 95% confidence, n = 15; (b) 90% confidence, n = 25; (c) 99% confidence, n = 8.</p>",
        "check": "The largest value goes with the smallest sample.",
        "hint": "d.f. = 14, 24, 7.",
        "solution": ans("(a) <strong>2.145</strong>. (b) <strong>1.711</strong>. (c) <strong>3.499</strong>."),
    },
    {
        "title": "A t interval from summary statistics",
        "concept": "x̄ ± t(s ÷ √n).",
        "task": "<p>A random sample of 16 from a normal population has x̄ = 18.6 and s = 3.2. Find the 95% confidence interval for μ.</p>",
        "check": "The margin of error is about 1.7.",
        "hint": "d.f. = 15: t = 2.131. Standard error = 3.2 ÷ 4.",
        "solution": ans("E = 2.131 × 0.8 = 1.70. Interval: <strong>16.9 &lt; μ &lt; 20.3</strong>."),
    },
    {
        "title": "z or t?",
        "concept": "z when σ is known; t when only s is known.",
        "task": """<p>Which interval should you use, if any?</p>
          <ol type="a">
            <li>n = 20, normal population, s = 4.5</li>
            <li>n = 50, σ = 12 known</li>
            <li>n = 10, population strongly skewed, s = 30</li>
            <li>n = 45, population skewed, s = 2.1</li>
          </ol>""",
        "check": "Two t intervals.",
        "hint": "Check σ first, then the shape and sample size.",
        "solution": ans("(a) <strong>t</strong>. (b) <strong>z</strong>. (c) <strong>Neither</strong>: small and skewed. (d) <strong>t</strong>: n ≥ 30."),
    },
    {
        "title": "Real data: 99% confidence",
        "concept": "Higher confidence, wider interval; tests at α = 0.01 match 99% intervals.",
        "task": "<p>Using 8.3's sample of 12 heights (x̄ = 73.42, s = 1.93), find the 99% confidence interval for μ. In 8.3 the test of H₀: μ = 72 had P = 0.027. Explain how your interval agrees with that P-value.</p>",
        "check": "This interval contains 72.",
        "hint": "d.f. = 11, two tails 0.01: t = 3.106.",
        "solution": ans(
            "E = 3.106 × 0.5571 = 1.73. Interval: <strong>71.69 &lt; μ &lt; 75.15</strong>.",
            "72 is inside the 99% interval, so a test at α = 0.01 would <em>not</em> reject μ = 72. That matches P = 0.027: it's below 0.05 (reject at α = 0.05, and 72 is outside the 95% interval) but above 0.01 (don't reject at α = 0.01)."),
    },
    {
        "title": "Real data: mean salary",
        "concept": "For skewed data, the CLT needs n ≥ 30.",
        "task": "<p>A random sample of 40 salaries from 2016 has x̄ = $4.33 million and s = $5.96 million. (a) Why is a t interval OK even though salaries are skewed? (b) Find the 95% confidence interval. (c) Why might a news story about a \"typical\" salary not use this interval?</p>",
        "check": "The interval is nearly $4 million wide.",
        "hint": "d.f. = 39 → use 30 from Table F: t = 2.042.",
        "solution": ans(
            "(a) n = 40 ≥ 30, so x̄ is approximately normal by the central limit theorem.",
            "(b) E = 2.042 × 5.96 ÷ √40 = 1.92: <strong>$2.41 &lt; μ &lt; $6.25 million</strong>.",
            "(c) It estimates the mean, which a few stars pull far above the typical salary (the sample median was $2.08 million)."),
    },
    {
        "title": "The cost of not knowing σ",
        "concept": "t critical values are bigger than z, especially for small n.",
        "task": "<p>A sample of 10 has s = 5. Compare the 95% margin of error using t with the one you'd get if σ = 5 were known. By what percent is the t margin larger?</p>",
        "check": "The t margin is about 15% larger.",
        "hint": "t (d.f. = 9) = 2.262; z = 1.96.",
        "solution": ans(
            "t: E = 2.262 × 5 ÷ √10 = 3.58. z: E = 1.96 × 5 ÷ √10 = 3.10.",
            "(2.262 − 1.96) ÷ 1.96 ≈ <strong>15%</strong> larger: the price of estimating σ from just 10 values."),
    },
    {
        "title": "From raw data",
        "concept": "Find x̄ and s first (1-Var Stats), then build the interval.",
        "task": "<p>Six randomly chosen bags of trail mix weigh (ounces) 12, 15, 11, 14, 13, 16. Weights are approximately normal. Find the 95% confidence interval for the mean weight.</p>",
        "check": "x̄ = 13.5.",
        "hint": "s = 1.87; d.f. = 5: t = 2.571.",
        "solution": ans(
            "x̄ = 81 ÷ 6 = 13.5, s = 1.87.",
            "E = 2.571 × 1.87 ÷ √6 = 1.96. Interval: <strong>11.5 &lt; μ &lt; 15.5</strong> ounces (raw data are whole numbers, so one decimal)."),
    },
    {
        "title": "Why wider?",
        "concept": "Two things widen a small-sample t interval.",
        "task": "<p>7.2's z interval from 36 heights had margin 0.75 inch; 7.3's t interval from 12 heights had margin 1.23 inches. Give two reasons the second is wider. As n grows, what happens to t<sub>α/2</sub>?</p>",
        "check": "One reason involves √n.",
        "hint": "Compare the standard errors and the critical values.",
        "solution": ans(
            "(1) A smaller sample: the standard error σ ÷ √n is bigger with n = 12 than with n = 36. (2) σ is estimated by s, so the critical value is t = 2.201 instead of z = 1.96.",
            "As n grows, t<sub>α/2</sub> shrinks toward z<sub>α/2</sub> (Table F's last row)."),
    },
]

LEDE = ("The t interval for a mean when σ is unknown: Table F critical values, conditions, choosing between z and t, and "
        "large-sample intervals for skewed data. With real data: 8.3's player heights and a sample of 2016 salaries.")


def main():
    numbers()
    render_section(HERE, 3, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

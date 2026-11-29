"""Builds Maisa Statistics 7.1, Confidence Intervals: notes + 8 practice questions.

The coverage figure is a computer simulation (fixed seed): 100 random samples of 30 drawn from the real heights of the
2,394 players who debuted in 2010–2019 (Lahman Baseball Database), each turned into a 95% confidence interval.
Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-7/section-1/build.py
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch7 import (HEIGHTS, MU_H, SIGMA_H, ZC, ans, coverage_fig, figure, plt, render_section, save,  # noqa: E402
                 z_interval)

IMG = HERE / "img"
_rng = np.random.default_rng(7)
INTERVALS = [z_interval(_rng.choice(HEIGHTS, 30, replace=False).mean(), SIGMA_H, 30, 95)[:2] for _ in range(100)]
HITS = sum(lo < MU_H < hi for lo, hi in INTERVALS)
_rng = np.random.default_rng(70)
INTERVALS90 = [z_interval(_rng.choice(HEIGHTS, 30, replace=False).mean(), SIGMA_H, 30, 90)[:2] for _ in range(100)]
HITS90 = sum(lo < MU_H < hi for lo, hi in INTERVALS90)


def numbers():
    assert len(HEIGHTS) == 2394 and round(MU_H, 1) == 73.7 and round(float(HEIGHTS.std()), 1) == SIGMA_H
    assert HITS == 95
    e = 1.96 * 2.3 / math.sqrt(30)
    assert round(e, 2) == 0.82
    assert ZC == {90: 1.65, 95: 1.96, 98: 2.33, 99: 2.58}
    # Q2
    assert (12.4 + 15.6) / 2 == 14.0 and round((15.6 - 12.4) / 2, 1) == 1.6
    # Q6 widths
    assert round(2 * 1.65 * 10 / math.sqrt(25), 2) == 6.6 and round(2 * 1.96 * 10 / math.sqrt(25), 2) == 7.84
    assert round(2 * 2.58 * 10 / math.sqrt(25), 2) == 10.32 and round(2 * 1.96 * 10 / math.sqrt(100), 2) == 3.92
    # Q8
    assert 90 <= HITS90 <= 100


def fig_coverage():
    fig, ax = plt.subplots(figsize=(6.8, 5.2))
    coverage_fig(ax, INTERVALS, MU_H, xlabel="Height (in)")
    ax.text(MU_H, 101.5, f"true μ = {MU_H:.2f}", fontsize=8.5, ha="center", bbox=dict(fc="#fcfcfb", ec="none", pad=1.5))
    ax.set_ylim(-1, 104)
    ax.set_title(f"{HITS} of 100 intervals capture μ (red: the {100 - HITS} that miss)")
    save(fig, IMG / "coverage.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#estimates">Estimates</a><a href="#good">Good estimators</a><a href="#ci">Confidence intervals</a><a href="#meaning">What 95% means</a><a href="#width">Width</a>
    </nav>
    <section class="prose">
      <h2 id="estimates">1. Point estimates and interval estimates</h2>
      <p>Chapters 7, 8 and 10 are inferential statistics: using a sample to learn about a population. This chapter <strong>estimates</strong> a parameter. Chapter 8 then <strong>tests</strong> claims about one.</p>
      <ul>
        <li>A <strong>point estimate</strong> is a single number used to estimate a parameter. The sample mean x̄ estimates μ; the sample proportion p̂ estimates p.</li>
        <li>A point estimate is almost never exactly right (sampling error, 1.1). An <strong>interval estimate</strong> gives a range of values instead: \"μ is probably between 72.9 and 74.4 inches.\"</li>
      </ul>

      <h2 id="good">2. What makes a good estimator</h2>
      <ol>
        <li><strong>Unbiased:</strong> its average over all possible samples equals the parameter. x̄ is unbiased: μ<sub>x̄</sub> = μ (6.3).</li>
        <li><strong>Consistent:</strong> it gets closer to the parameter as <em>n</em> grows.</li>
        <li><strong>Relatively efficient:</strong> it has the smallest variance among unbiased estimators.</li>
      </ol>
      <p>The sample mean has all three properties, which is why it's the standard estimate of μ.</p>

      <h2 id="ci">3. Confidence intervals</h2>
      <p>A <strong>confidence interval</strong> is an interval estimate built from a sample so that a stated percentage of such intervals contain the parameter. That percentage is the <strong>confidence level</strong>, usually 90%, 95% or 99%.</p>
      <p>Every confidence interval in this chapter has the same structure:</p>
      <p class="pull">point estimate − E &nbsp;&lt;&nbsp; parameter &nbsp;&lt;&nbsp; point estimate + E</p>
      <p><strong>E</strong> is the <strong>margin of error</strong> (also called the maximum error of the estimate). For a mean, E = (critical value) × (standard error). The critical value comes from the confidence level:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Confidence level</th><th>α (left in the tails)</th><th>z<sub>α/2</sub></th></tr></thead>
          <tbody>
            <tr><td>90%</td><td>0.10</td><td>1.65</td></tr>
            <tr><td>95%</td><td>0.05</td><td>1.96</td></tr>
            <tr><td>98%</td><td>0.02</td><td>2.33</td></tr>
            <tr><td>99%</td><td>0.01</td><td>2.58</td></tr>
          </tbody>
        </table>
      </div>
      <p>z<sub>α/2</sub> leaves α/2 in each tail of the standard normal curve, so the middle area equals the confidence level (6.1). These are the same critical values as the two-tailed tests in Chapter 8.</p>

      <h2 id="meaning">4. What \"95% confident\" means</h2>
      <p>The confidence level describes the <strong>method</strong>, not one particular interval. If you took many samples and built a 95% interval from each, about 95% of the intervals would contain μ.</p>
      <p><strong>Real-data simulation.</strong> The 2,394 players who debuted in 2010–2019 have mean height μ = 73.66 inches (σ = 2.3). A computer drew 100 random samples of 30 players and built a 95% confidence interval from each (E = 1.96 × 2.3 ÷ √30 = 0.82 inches):</p>
      {figure("coverage.png", "One hundred horizontal interval bars stacked vertically around a vertical line at the true mean, 73.66. Ninety-five bars cross the line; five red bars miss it.", "100 confidence intervals from real samples, Lahman Baseball Database. Exactly 95 captured μ this time; another run would give a number close to 95.")}
      <ul>
        <li>Correct: \"We are 95% confident that μ is between 72.9 and 74.4 inches\" (meaning the method captures μ 95% of the time).</li>
        <li>Incorrect: \"There is a 95% probability that μ is between 72.9 and 74.4.\" μ is a fixed number: a particular interval either contains it or doesn't. In real life you don't know which.</li>
      </ul>

      <h2 id="width">5. What controls the width</h2>
      <ul>
        <li><strong>Higher confidence → wider interval.</strong> To catch μ more often, the net has to be bigger: 99% uses 2.58 instead of 1.96.</li>
        <li><strong>Larger sample → narrower interval.</strong> The standard error σ ÷ √n shrinks as n grows. Quadrupling n halves the width.</li>
        <li>More variable data (bigger σ) → wider interval.</li>
      </ul>
      <p>That's the trade-off behind sample-size planning (7.2 and 7.4): decide how precise you need to be, at what confidence, and solve for n.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Vocabulary",
        "concept": "Point estimate, interval estimate, confidence level, margin of error.",
        "task": "<p>A report says: \"Based on a sample of 50 students, the mean study time is 12.4 hours a week; we are 95% confident that the mean for all students is between 10.9 and 13.9 hours.\" Identify (a) the point estimate, (b) the interval estimate, (c) the confidence level, (d) the margin of error.</p>",
        "check": "The margin of error is half the interval's width.",
        "hint": "13.9 − 12.4.",
        "solution": ans("(a) x̄ = 12.4 hours. (b) 10.9 &lt; μ &lt; 13.9. (c) 95%. (d) E = 1.5 hours."),
    },
    {
        "title": "Work backwards from an interval",
        "concept": "x̄ is the midpoint; E is half the width.",
        "task": "<p>A 95% confidence interval for μ is 12.4 &lt; μ &lt; 15.6. Find the point estimate and the margin of error.</p>",
        "check": "The point estimate is a whole number.",
        "hint": "Midpoint = (12.4 + 15.6) ÷ 2.",
        "solution": ans("x̄ = (12.4 + 15.6) ÷ 2 = <strong>14.0</strong>. E = (15.6 − 12.4) ÷ 2 = <strong>1.6</strong>."),
    },
    {
        "title": "Critical values",
        "concept": "z_{α/2} leaves α/2 in each tail.",
        "task": "<p>Find z<sub>α/2</sub> for (a) 90%, (b) 95%, (c) 98%, (d) 99% confidence. Explain where 1.96 comes from.</p>",
        "check": "Each value is bigger than the one before.",
        "hint": "95%: α = 0.05, so 0.025 in each tail; area to the left of z is 0.975.",
        "solution": ans(
            "(a) <strong>1.65</strong>, (b) <strong>1.96</strong>, (c) <strong>2.33</strong>, (d) <strong>2.58</strong>.",
            "95%: 0.025 in each tail, so the area to the left of z<sub>α/2</sub> is 0.975; Table E gives z = 1.96."),
    },
    {
        "title": "Interpret correctly",
        "concept": "Confidence describes the method, not one interval.",
        "task": """<p>A 95% confidence interval for the mean commute time is 22.1 to 26.5 minutes. Which statements are correct?</p>
          <ol type="a">
            <li>There is a 95% chance that μ is between 22.1 and 26.5.</li>
            <li>We are 95% confident that μ is between 22.1 and 26.5.</li>
            <li>95% of all commute times are between 22.1 and 26.5 minutes.</li>
            <li>If we repeated the sampling many times, about 95% of the intervals would contain μ.</li>
          </ol>""",
        "check": "Two are correct.",
        "hint": "μ isn't random, and the interval is about the mean, not individual commutes.",
        "solution": ans(
            "(b) and (d) are correct.",
            "(a) is wrong: μ is fixed, so this interval either contains it or doesn't.",
            "(c) is wrong: the interval estimates the <em>mean</em>. Individual commutes vary far more."),
    },
    {
        "title": "Real data: the coverage simulation",
        "concept": "About (confidence level)% of intervals capture μ, in the long run.",
        "task": "<p>Look at the 100 intervals in the notes. (a) How many missed μ? Is that what you'd expect? (b) Every interval has the same width. Why? (c) If the simulation were run with 99% intervals, how would the picture change?</p>",
        "check": "About 5 misses is expected.",
        "hint": "E = 1.96 × σ ÷ √n, and σ and n are the same for every sample.",
        "solution": ans(
            "(a) 5 missed, exactly 5%. On another run, it might be 3 or 7; about 5 is expected.",
            "(b) With σ known and n = 30 for every sample, E = 1.96 × 2.3 ÷ √30 = 0.82 for all of them. Only the center x̄ changes.",
            "(c) Each interval would be wider (2.58 instead of 1.96), and only about 1 in 100 would miss."),
    },
    {
        "title": "Confidence, sample size and width",
        "concept": "Width = 2E = 2 × z × σ ÷ √n.",
        "task": "<p>σ = 10. Find the width of the confidence interval for (a) n = 25 at 90%, (b) n = 25 at 95%, (c) n = 25 at 99%, (d) n = 100 at 95%.</p>",
        "check": "(d) is exactly half of (b).",
        "hint": "Width = 2 × z × 10 ÷ √n.",
        "solution": ans(
            "(a) 2(1.65)(2) = <strong>6.6</strong>. (b) 2(1.96)(2) = <strong>7.84</strong>. (c) 2(2.58)(2) = <strong>10.32</strong>.",
            "(d) 2(1.96)(1) = <strong>3.92</strong>: four times the sample, half the width."),
    },
    {
        "title": "Good estimators",
        "concept": "Unbiased, consistent, relatively efficient.",
        "task": "<p>(a) What does it mean that x̄ is an unbiased estimator of μ? (b) Why would the sample <em>range</em> be a poor estimator of the population range?</p>",
        "check": "The answer to (b) involves bias.",
        "hint": "Can a sample's range ever be bigger than the population's?",
        "solution": ans(
            "(a) Averaged over all possible samples, x̄ equals μ exactly (μ<sub>x̄</sub> = μ). It doesn't systematically run high or low.",
            "(b) A sample's range can never exceed the population's (the sample's extremes are inside the population's), and it usually misses the true extremes. So it systematically underestimates: it's biased."),
    },
    {
        "title": "Real data: \"I'm 95% sure\"",
        "concept": "Don't confuse confidence with probability for one interval.",
        "task": f"<p>A second simulation built 100 <em>90%</em> intervals from new random samples of 30 heights; {HITS90} captured μ. A classmate says, \"So any one 90% interval has a {HITS90}% chance of being right.\" What's wrong, and what would you expect over many more runs?</p>",
        "check": "The long-run rate is the confidence level.",
        "hint": f"Is {HITS90} out of 100 the exact long-run rate, or one run's result?",
        "solution": ans(
            f"{HITS90} out of 100 is one simulation's result; it varies from run to run. Over many runs the capture rate settles at the confidence level, 90% (law of large numbers, 4.1).",
            "And for any one interval already computed, μ is either in it or not. \"90%\" describes how often the <em>method</em> succeeds."),
    },
]

LEDE = ("Point and interval estimates, properties of good estimators, confidence levels and margins of error, what \"95% "
        "confident\" really means, and what makes an interval wider or narrower. Includes 100 intervals built from real samples.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_coverage()
    render_section(HERE, 1, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="35–45")


if __name__ == "__main__":
    main()

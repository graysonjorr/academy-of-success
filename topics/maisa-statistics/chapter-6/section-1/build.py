"""Builds Maisa Statistics 6.1, Normal Distributions: notes + 8 practice questions.

Areas are read from Table E the textbook way (z rounded to 2 decimals, 4-decimal areas) using Chapter 8's area().
Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-6/section-1/build.py
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch6 import (BLUE, GRAY, INK, ORANGE, Z, ans, area, between, curve, figure, plt, render_section, right,  # noqa: E402
                 save, table_e_html)

IMG = HERE / "img"


def numbers():
    assert area(1.35) == 0.9115 and area(-0.82) == 0.2061 and right(-0.82) == 0.7939
    assert area(-1.20) == 0.1151 and area(0.85) == 0.8023 and between(-1.20, 0.85) == 0.6872
    assert area(-1.96) == 0.0250 and round(2 * area(-1.96), 4) == 0.05
    assert area(1.96) == 0.9750 and area(1.28) == 0.8997 and area(1.29) == 0.9015
    assert area(1.64) == 0.9495 and area(1.65) == 0.9505
    assert round(Z.inv_cdf(.95), 3) == 1.645 and round(Z.inv_cdf(.90), 3) == 1.282
    assert between(-1, 1) == 0.6826 and between(-2, 2) == 0.9544 and between(-3, 3) == 0.9974
    # notes examples
    assert area(-1.37) == 0.0853 and area(0.53) == 0.7019 and right(0.53) == 0.2981
    assert area(-0.47) == 0.3192 and area(1.25) == 0.8944 and between(-0.47, 1.25) == 0.5752
    assert area(-2.33) == 0.0099 and area(-2.32) == 0.0102
    assert round(2 * right(2.50), 4) == 0.0124 and f"{Z.cdf(1.25) - Z.cdf(-0.47):.4f}" == "0.5752" and round(Z.inv_cdf(.9), 4) == 1.2816
    # Q8
    assert area(-3.49) == 0.0002 and area(3.49) == 0.9998
    assert area(2.50) == 0.9938 and right(2.50) == 0.0062 and area(-0.25) == 0.4013 and between(-0.25, 2.50) == 0.5925


def fig_family():
    fig, ax = plt.subplots(figsize=(6.8, 2.6))
    xs = np.linspace(-6, 12, 500)
    for mu, s, c, lab in [(0, 1, BLUE, "μ = 0, σ = 1"), (0, 2, GRAY, "μ = 0, σ = 2"), (5, 1.5, ORANGE, "μ = 5, σ = 1.5")]:
        nd = type(Z)(mu, s)
        ax.plot(xs, [nd.pdf(x) for x in xs], color=c, lw=1.7, label=lab)
    ax.set_yticks([])
    ax.legend(frameon=False, fontsize=8.5)
    ax.set_title("Changing μ moves the curve; changing σ stretches it")
    save(fig, IMG / "family.png")


def fig_areas():
    fig, axes = plt.subplots(1, 4, figsize=(11, 2.3))
    curve(axes[0], hi=0.53, marks=[0.53], title="Left of z = 0.53: 0.7019")
    curve(axes[1], lo=0.53, marks=[0.53], color=ORANGE, title="Right of z = 0.53: 0.2981")
    curve(axes[2], lo=-0.47, hi=1.25, marks=[-0.47, 1.25], title="Between −0.47 and 1.25: 0.5752")
    curve(axes[3], hi=-1.96, color=ORANGE, marks=[-1.96, 1.96], title="Outside ±1.96: 0.05")
    xs = np.linspace(1.96, 3.8, 100)
    axes[3].fill_between(xs, [Z.pdf(x) for x in xs], color=ORANGE, alpha=.4, lw=0)
    save(fig, IMG / "areas.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#props">Properties</a><a href="#std">Standard normal</a><a href="#table">Table E</a><a href="#areas">Finding areas</a><a href="#z">Finding z</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="props">1. The normal distribution</h2>
      <p>Many continuous variables (heights, test scores, measurement errors) have a bell-shaped distribution that a mathematical curve, the <strong>normal distribution</strong>, describes very well. It's determined by two parameters, its mean μ and standard deviation σ.</p>
      {figure("family.png", "Three normal curves: a standard one centered at 0, a wider and flatter one also centered at 0, and one centered at 5.", "")}
      <p>Every normal distribution:</p>
      <ul>
        <li>is bell-shaped, with one peak, and <strong>symmetric</strong> about the mean;</li>
        <li>has mean = median = mode, at the center;</li>
        <li>is continuous, and never touches the horizontal axis (it gets closer and closer as you go out: it's <em>asymptotic</em>);</li>
        <li>has a <strong>total area of 1</strong> under the curve, so area = probability;</li>
        <li>follows the empirical rule: about 68%, 95% and 99.7% of the area lies within 1, 2 and 3 standard deviations of the mean (3.2).</li>
      </ul>

      <h2 id="std">2. The standard normal distribution</h2>
      <p>The <strong>standard normal distribution</strong> has μ = 0 and σ = 1. Its values are z-scores (3.3). Any normal distribution can be turned into the standard one by converting each value to z = (X − μ) ÷ σ (6.2), so one table serves them all.</p>

      <h2 id="table">3. Table E</h2>
      <p>Table E gives the <strong>area under the standard normal curve to the left of z</strong>. Round z to two decimal places, then read the row for the first decimal and the column for the second.</p>
      <p><strong>Example.</strong> z = −1.37: row −1.3, column .07 → <strong>0.0853</strong>. So 8.53% of the area is to the left of −1.37.</p>
      {table_e_html()}

      <h2 id="areas">4. Finding areas</h2>
      <p>Since Table E gives areas to the <em>left</em>, every other area is built from them:</p>
      <ul>
        <li><strong>Left of z:</strong> read it directly. Left of 0.53: <strong>0.7019</strong>.</li>
        <li><strong>Right of z:</strong> 1 − (area to the left). Right of 0.53: 1 − 0.7019 = <strong>0.2981</strong>.</li>
        <li><strong>Between z₁ and z₂:</strong> subtract the two left areas. Between −0.47 and 1.25: 0.8944 − 0.3192 = <strong>0.5752</strong>.</li>
        <li><strong>Outside two values:</strong> 1 − (area between), or add the two tails. Outside ±1.96: 0.0250 + 0.0250 = <strong>0.05</strong>.</li>
      </ul>
      {figure("areas.png", "Four standard normal curves showing the shaded area to the left of 0.53, to the right of 0.53, between −0.47 and 1.25, and in both tails beyond ±1.96.", "")}
      <p>Because area = probability, these are also probabilities: P(z &lt; 0.53) = 0.7019, P(−0.47 &lt; z &lt; 1.25) = 0.5752. For a continuous distribution, P(z ≤ a) = P(z &lt; a): a single point has no area.</p>
      <p class="note"><span class="label">Sketch first</span> Always draw a quick curve and shade the area you want. It tells you which operation to use, and whether your answer should be more or less than 0.5.</p>

      <h2 id="z">5. Finding z for a given area</h2>
      <p>Work backwards: find the area <em>to the left</em> in the body of Table E, then read off z. If the exact area isn't there, use the closest one.</p>
      <ul>
        <li>Area 0.9750 to the left: z = <strong>1.96</strong>.</li>
        <li>Area 0.10 to the <em>right</em>: the area to the left is 0.90. The closest entry is 0.8997, at z = <strong>1.28</strong>.</li>
        <li>Area 0.01 to the left: 0.0099 (z = −2.33) is closer than 0.0102 (z = −2.32), so z = <strong>−2.33</strong>.</li>
      </ul>
      <p>If the area is exactly halfway between two entries (0.9500 is halfway between 0.9495 and 0.9505), books often use the larger z: 1.65. (The calculator gives 1.645.) These are the critical values Chapter 8 uses.</p>

      <h2 id="calc">6. On the TI-84</h2>
      <p><code>2nd</code> <code>VARS</code> (DISTR):</p>
      <ul>
        <li><code>normalcdf(lower, upper)</code> gives the area between two z values. For \"left of z\" use −1E99 as the lower bound; for \"right of z\" use 1E99 as the upper. (E is <code>2nd</code> <code>,</code>.) <code>normalcdf(−0.47, 1.25)</code> = 0.5752.</li>
        <li><code>invNorm(area to the left)</code> gives z. <code>invNorm(0.90)</code> = 1.2816.</li>
      </ul>
      <p>The calculator doesn't round z to two places, so its answers can differ from the table's in the last digit.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Properties",
        "concept": "Normal curves are symmetric and bell-shaped, with total area 1.",
        "task": """<p>True or false? Correct the false ones.</p>
          <ol type="a">
            <li>In a normal distribution, the mean, median and mode are equal.</li>
            <li>The total area under a normal curve depends on σ.</li>
            <li>A normal curve touches the horizontal axis 3 standard deviations from the mean.</li>
            <li>The standard normal distribution has mean 0 and standard deviation 1.</li>
          </ol>""",
        "check": "Two are false.",
        "hint": "Area is always 1. The curve never touches the axis.",
        "solution": ans(
            "(a) True. (b) False: the total area is always 1. (c) False: it gets ever closer but never touches. (d) True."),
    },
    {
        "title": "Left and right",
        "concept": "Left: read Table E. Right: 1 − left.",
        "task": "<p>Find the area under the standard normal curve (a) to the left of z = 1.35, (b) to the right of z = −0.82.</p>",
        "check": "Both answers are above 0.5.",
        "hint": "(b): 1 − 0.2061.",
        "solution": ans("(a) <strong>0.9115</strong>. (b) 1 − 0.2061 = <strong>0.7939</strong>."),
    },
    {
        "title": "Between two values",
        "concept": "Between = larger left area − smaller left area.",
        "task": "<p>Find P(−1.20 &lt; z &lt; 0.85).</p>",
        "check": "The answer is between 0.6 and 0.7.",
        "hint": "0.8023 − 0.1151.",
        "solution": ans("0.8023 − 0.1151 = <strong>0.6872</strong>."),
    },
    {
        "title": "Two tails",
        "concept": "Outside two values: add the two tail areas.",
        "task": "<p>Find P(z &lt; −2.50 or z &gt; 2.50), and P(−0.25 &lt; z &lt; 2.50).</p>",
        "check": "The first answer is about 1%.",
        "hint": "By symmetry, each tail beyond ±2.50 is 0.0062.",
        "solution": ans(
            "Tails: 0.0062 + 0.0062 = <strong>0.0124</strong>.",
            "Between: 0.9938 − 0.4013 = <strong>0.5925</strong>."),
    },
    {
        "title": "Find z",
        "concept": "Look up the area to the left in the body of the table, then read z.",
        "task": "<p>Find z such that (a) the area to the left is 0.9750, (b) the area to the right is 0.10, (c) the area to the left is 0.01.</p>",
        "check": "One answer is negative.",
        "hint": "(b): convert to a left area first: 0.90.",
        "solution": ans(
            "(a) <strong>1.96</strong>. (b) Left area 0.90 → closest 0.8997 → <strong>1.28</strong>. (c) Closest to 0.0100 is 0.0099 → <strong>−2.33</strong>."),
    },
    {
        "title": "The middle 90%",
        "concept": "For a middle area, split what's left equally between the two tails.",
        "task": "<p>Find the z values that bound the middle 90% of the standard normal distribution. What does the calculator give?</p>",
        "check": "The answer is ± one number.",
        "hint": "Each tail has 0.05. Look for 0.0500 or 0.9500.",
        "solution": ans(
            "Left area 0.95 is exactly halfway between 0.9495 (z = 1.64) and 0.9505 (z = 1.65). Books use <strong>±1.65</strong>.",
            "Calculator: invNorm(0.95) = <strong>1.645</strong>."),
    },
    {
        "title": "Check the empirical rule",
        "concept": "The empirical rule comes straight from the normal curve.",
        "task": "<p>Use Table E to find the area within 1, 2 and 3 standard deviations of the mean: P(−1 &lt; z &lt; 1), P(−2 &lt; z &lt; 2), P(−3 &lt; z &lt; 3).</p>",
        "check": "The answers round to 68%, 95% and 99.7%.",
        "hint": "0.8413 − 0.1587.",
        "solution": ans("<strong>0.6826</strong>, <strong>0.9544</strong> and <strong>0.9974</strong>: the 68–95–99.7 rule."),
    },
    {
        "title": "Way out in the tails",
        "concept": "Table E stops at ±3.49; beyond that, areas are essentially 0 or 1.",
        "task": "<p>Find (a) P(z &lt; −3.49), (b) P(z &gt; 4), (c) P(z &lt; 5).</p>",
        "check": "None of the answers needs a calculation.",
        "hint": "Read the last row of the table; beyond it, use 0.0001 and 0.9999.",
        "solution": ans(
            "(a) <strong>0.0002</strong> (the last entry). (b) Essentially 0: use <strong>0.0001</strong>. (c) Essentially 1: use <strong>0.9999</strong>.",
            "Values more than about 3.5 standard deviations from the mean almost never happen in a normal distribution."),
    },
]

LEDE = ("The normal distribution and the standard normal distribution: properties, reading Table E, finding areas to the left, "
        "right, between and outside, finding z for a given area, and normalcdf and invNorm on the TI-84.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_family()
    fig_areas()
    render_section(HERE, 1, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

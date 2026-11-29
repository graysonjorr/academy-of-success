"""Builds Maisa Statistics 6.3, The Central Limit Theorem: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: 2016 salaries (853 players) and heights of the 2,394 players
who debuted in 2010–2019. The sampling distributions are computer simulations (fixed seeds) that draw repeated random
samples from those real populations, labeled as such. Every number is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-6/section-3/build.py
"""
import math
import sys
from collections import Counter
from itertools import product
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch6 import (BLUE, GRAY, HEIGHTS, INK, ORANGE, SALARIES, Z, ans, area, figure, plt, render_section,  # noqa: E402
                 right, save, zval)

IMG = HERE / "img"
POP = [2, 4, 6, 8]
PAIRS = list(product(POP, repeat=2))
MEANS = [sum(p) / 2 for p in PAIRS]

_rng = np.random.default_rng(6)
SAL_MEANS = np.array([_rng.choice(SALARIES, 30, replace=False).mean() for _ in range(2000)])
_rng = np.random.default_rng(16)
HT_MEANS = np.array([_rng.choice(HEIGHTS, 16, replace=False).mean() for _ in range(2000)])


def numbers():
    # small example
    assert len(PAIRS) == 16 and np.mean(POP) == 5 and round(np.std(POP), 3) == 2.236
    assert sorted(Counter(MEANS).items()) == [(2, 1), (3, 2), (4, 3), (5, 4), (6, 3), (7, 2), (8, 1)]
    assert np.mean(MEANS) == 5 and np.var(MEANS) == 2.5 and round(np.std(MEANS), 3) == 1.581
    assert round(math.sqrt(5) / math.sqrt(2), 3) == 1.581
    # salaries
    assert len(SALARIES) == 853 and round(SALARIES.mean(), 2) == 4.40 and round(SALARIES.std(), 2) == 5.90
    assert round(5.90 / math.sqrt(30), 2) == 1.08
    assert (round(SAL_MEANS.mean(), 2), round(SAL_MEANS.std(), 2)) == (4.40, 1.06)
    assert zval(5, 4.40, 1.08) == 0.56 and right(0.56) == 0.2877 and round(float(np.mean(SAL_MEANS > 5)), 3) == 0.269
    assert zval(6, 4.40, 1.08) == 1.48 and right(1.48) == 0.0694 and int(np.sum(SAL_MEANS > 6)) == 145
    # heights
    assert round(2.3 / 4, 3) == 0.575 and zval(74.5, 73.7, 0.575) == 1.39 and right(1.39) == 0.0823
    assert round(float(np.mean(HT_MEANS > 74.5)), 3) == 0.072
    assert zval(74.5, 73.7, 2.3) == 0.35 and right(0.35) == 0.3632 and round(float(np.mean(HEIGHTS > 74.5)), 3) == 0.365
    # Q1
    assert 15 / math.sqrt(25) == 3 and round(12 / math.sqrt(64), 1) == 1.5
    # Q3/Q4
    assert 9 / 6 == 1.5 and zval(70, 72, 1.5) == -1.33 and area(-1.33) == 0.0918
    assert zval(70, 72, 9) == -0.22 and area(-0.22) == 0.4129
    # Q5
    assert zval(73, 73.7, 0.575) == -1.22 and area(-1.22) == 0.1112
    # Q8
    assert np.mean([1, 3, 5]) == 3 and round(np.std([1, 3, 5]), 3) == 1.633
    m2 = [sum(p) / 2 for p in product([1, 3, 5], repeat=2)]
    assert sorted(Counter(m2).items()) == [(1, 1), (2, 2), (3, 3), (4, 2), (5, 1)]
    assert np.mean(m2) == 3 and round(np.std(m2), 3) == 1.155 and round(1.633 / math.sqrt(2), 3) == 1.155


def fig_small():
    c = Counter(MEANS)
    fig, ax = plt.subplots(figsize=(5.8, 2.4))
    ax.bar(sorted(c), [c[k] / 16 for k in sorted(c)], width=.9, color=BLUE, edgecolor="white")
    ax.set_xlabel("x̄ (mean of a sample of 2)")
    ax.set_ylabel("Probability")
    ax.spines["left"].set_visible(True)
    save(fig, IMG / "small.png")


def fig_clt():
    fig, axes = plt.subplots(1, 2, figsize=(10, 2.9))
    axes[0].hist(SALARIES, bins=np.arange(0, 35, 1.25), color=GRAY, edgecolor="white")
    axes[0].set_title("Population: 853 salaries (skewed)")
    axes[0].set_xlabel("Salary (millions of $)")
    axes[1].hist(SAL_MEANS, bins=np.arange(1, 9.5, .25), color=BLUE, edgecolor="white", density=True)
    xs = np.linspace(1, 9, 300)
    nd = type(Z)(4.40, 1.08)
    axes[1].plot(xs, [nd.pdf(x) for x in xs], color=ORANGE, lw=2)
    axes[1].set_title("2,000 sample means, n = 30 (nearly normal)")
    axes[1].set_xlabel("x̄ (millions of $)")
    for ax in axes:
        ax.set_yticks([])
    save(fig, IMG / "clt.png")


def small_table():
    rows = "".join(f"<tr><td>{a}, {b}</td><td>{(a + b) / 2:g}</td></tr>" for a, b in PAIRS[:8])
    rows2 = "".join(f"<tr><td>{a}, {b}</td><td>{(a + b) / 2:g}</td></tr>" for a, b in PAIRS[8:])
    t = '<div class="table-wrap"><table><thead><tr><th>Sample</th><th>x̄</th></tr></thead><tbody>{}</tbody></table></div>'
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px">{t.format(rows)}{t.format(rows2)}</div>'


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#sampling">Sampling distributions</a><a href="#clt">The central limit theorem</a><a href="#real">Real data</a><a href="#using">Using the CLT</a><a href="#one">One value vs a mean</a>
    </nav>
    <section class="prose">
      <h2 id="sampling">1. The sampling distribution of sample means</h2>
      <p>Different random samples from the same population give different means (sampling error, 1.1). The <strong>sampling distribution of sample means</strong> is the distribution of x̄ over all possible samples of size <em>n</em>.</p>
      <p><strong>A small example.</strong> A population has just four values: 2, 4, 6, 8, so μ = 5 and σ = 2.236. List every sample of size 2 (with replacement) and its mean:</p>
      {small_table()}
      {figure("small.png", "Bar chart of the 16 sample means: probabilities 1, 2, 3, 4, 3, 2, 1 sixteenths at 2 through 8, peaked at 5.", "The population is flat (uniform), but the sample means already pile up in the middle.")}
      <ul>
        <li>The mean of the 16 sample means is <strong>5</strong>, the same as μ.</li>
        <li>Their standard deviation is <strong>1.581</strong>, which equals σ ÷ √2 = 2.236 ÷ 1.414.</li>
      </ul>

      <h2 id="clt">2. The central limit theorem</h2>
      <p>For samples of size <em>n</em> from <strong>any</strong> population with mean μ and standard deviation σ:</p>
      <ol>
        <li>The mean of the sample means is μ<sub>x̄</sub> = μ.</li>
        <li>Their standard deviation, called the <strong>standard error of the mean</strong>, is σ<sub>x̄</sub> = σ ÷ √n.</li>
        <li><strong>The central limit theorem (CLT):</strong> as <em>n</em> increases, the distribution of x̄ gets closer and closer to a <strong>normal</strong> distribution, whatever the shape of the population.</li>
      </ol>
      <p class="note"><span class="label">When can you use it?</span> If the population is normal, x̄ is normal for any <em>n</em>. Otherwise, <em>n</em> ≥ 30 is the usual rule of thumb (stronger skew needs bigger samples).</p>

      <h2 id="real">3. Real data: sampling from skewed salaries</h2>
      <p>The 853 MLB salaries of 2016 are about as non-normal as a population gets: μ = $4.40 million, σ = $5.90 million, strongly right-skewed. A computer drew 2,000 random samples of 30 players from this real population and computed each sample's mean:</p>
      {figure("clt.png", "Left: a histogram of the 853 salaries, piled up near zero with a long right tail. Right: a histogram of 2,000 sample means of 30 salaries each, bell-shaped and centered near 4.4, with a normal curve drawn over it.", "A simulation that samples from the real 2016 salaries (Lahman Baseball Database).")}
      <ul>
        <li>The CLT predicts μ<sub>x̄</sub> = 4.40 and σ<sub>x̄</sub> = 5.90 ÷ √30 = <strong>1.08</strong>.</li>
        <li>The 2,000 sample means had mean <strong>4.40</strong> and standard deviation <strong>1.06</strong>. (Slightly smaller, because the samples were drawn without replacement from a population of only 853.)</li>
        <li>Their histogram is close to normal, despite the skewed population. A trace of the skew remains: n = 30 is enough for a good approximation, not a perfect one.</li>
      </ul>

      <h2 id="using">4. Using the CLT</h2>
      <p>Because x̄ is approximately normal with mean μ and standard deviation σ ÷ √n, convert x̄ to z:</p>
      <p class="pull">z = (x̄ − μ) ÷ (σ ÷ √n)</p>
      <p><strong>Example.</strong> For a random sample of 30 players from 2016, what is P(x̄ &gt; $6 million)?</p>
      <ul>
        <li>z = (6 − 4.40) ÷ 1.08 = 1.48. Area to the right: 1 − 0.9306 = <strong>0.0694</strong>.</li>
        <li>In the simulation, 145 of the 2,000 sample means (7.25%) were above $6 million. The CLT gets it about right.</li>
      </ul>

      <h2 id="one">5. One value vs the mean of a sample</h2>
      <p>Be careful which question is being asked. Using the player heights from 6.2 (μ = 73.7 in, σ = 2.3 in):</p>
      <ul>
        <li><strong>One player</strong> taller than 74.5 inches: z = (74.5 − 73.7) ÷ 2.3 = 0.35, area = <strong>0.3632</strong>. (Actual: 36.5% of players.)</li>
        <li><strong>The mean of 16 players</strong> above 74.5 inches: σ<sub>x̄</sub> = 2.3 ÷ √16 = 0.575, z = 0.8 ÷ 0.575 = 1.39, area = <strong>0.0823</strong>. (In a simulation drawing 2,000 real groups of 16, 7.2%.)</li>
      </ul>
      <p>One tall player is common; a whole <em>group</em> averaging that tall is not. Averages vary much less than individual values.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Standard error",
        "concept": "μ_x̄ = μ and σ_x̄ = σ ÷ √n.",
        "task": "<p>Find the mean and standard error of x̄ for (a) μ = 100, σ = 15, n = 25; (b) μ = 50, σ = 12, n = 64.</p>",
        "check": "Both standard errors are smaller than σ.",
        "hint": "√25 = 5, √64 = 8.",
        "solution": ans("(a) μ<sub>x̄</sub> = 100, σ<sub>x̄</sub> = 15 ÷ 5 = <strong>3</strong>. (b) μ<sub>x̄</sub> = 50, σ<sub>x̄</sub> = 12 ÷ 8 = <strong>1.5</strong>."),
    },
    {
        "title": "Bigger samples",
        "concept": "σ_x̄ shrinks like 1 ÷ √n.",
        "task": "<p>A sample of size 25 has standard error 4. What is the standard error if the sample size is (a) 100, (b) 400? (c) How large a sample cuts the standard error to 1?</p>",
        "check": "Quadrupling n halves the standard error.",
        "hint": "σ = 4 × √25 = 20.",
        "solution": ans("σ = 20. (a) 20 ÷ 10 = <strong>2</strong>. (b) 20 ÷ 20 = <strong>1</strong>. (c) <strong>n = 400</strong>."),
    },
    {
        "title": "The probability of a sample mean",
        "concept": "z = (x̄ − μ) ÷ (σ ÷ √n).",
        "task": "<p>Resting heart rates have μ = 72 beats per minute and σ = 9. For a random sample of 36 adults, find P(x̄ &lt; 70).</p>",
        "check": "The answer is under 0.1.",
        "hint": "σ<sub>x̄</sub> = 9 ÷ 6 = 1.5.",
        "solution": ans("z = (70 − 72) ÷ 1.5 = −1.33. Area = <strong>0.0918</strong>."),
    },
    {
        "title": "One person vs a sample",
        "concept": "For a single value, use σ; for a sample mean, use σ ÷ √n.",
        "task": "<p>Heart rates are normal with μ = 72 and σ = 9. Find P(X &lt; 70) for one randomly chosen adult, and compare it with P(x̄ &lt; 70) from Q3.</p>",
        "check": "The single-person probability is more than four times as large.",
        "hint": "z = (70 − 72) ÷ 9.",
        "solution": ans("z = −0.22. Area = <strong>0.4129</strong>. A single adult below 70 is common (41%); a sample of 36 averaging below 70 is unusual (9%)."),
    },
    {
        "title": "Real data: a group of 16 players",
        "concept": "Apply the CLT to real heights (μ = 73.7, σ = 2.3).",
        "task": "<p>A random group of 16 players who debuted in 2010–2019 is chosen. Find P(their mean height is below 73 inches).</p>",
        "check": "The answer is about 11%.",
        "hint": "σ<sub>x̄</sub> = 0.575.",
        "solution": ans("z = (73 − 73.7) ÷ 0.575 = −1.22. Area = <strong>0.1112</strong>."),
    },
    {
        "title": "Real data: why the CLT matters",
        "concept": "The CLT lets you use the normal distribution for means even when the population isn't normal.",
        "task": "<p>2016 salaries: μ = $4.40 million, σ = $5.90 million, strongly right-skewed. (a) Can you use the normal distribution to find P(one player earns more than $6 million)? Why or why not? (b) Can you use it for P(the mean of 30 players exceeds $6 million)? Find it. (c) In the notes' simulation, how did the CLT's answer compare with what actually happened?</p>",
        "check": "One of (a) and (b) can't be done with the normal distribution.",
        "hint": "The CLT is about means, not individual values.",
        "solution": ans(
            "(a) <strong>No.</strong> Individual salaries are strongly skewed (PI = 1.47), not normal.",
            "(b) <strong>Yes</strong>, by the CLT with n = 30: z = (6 − 4.40) ÷ 1.08 = 1.48; P = <strong>0.0694</strong>.",
            "(c) The simulation gave 7.25% (145 of 2,000), close to the CLT's 6.94%."),
    },
    {
        "title": "Does the CLT apply?",
        "concept": "Normal population: any n. Otherwise: n ≥ 30.",
        "task": """<p>Can you use the normal distribution for x̄ in each case?</p>
          <ol type="a">
            <li>A normal population, n = 10</li>
            <li>A strongly skewed population, n = 10</li>
            <li>A skewed population, n = 50</li>
            <li>Shape unknown, n = 5</li>
          </ol>""",
        "check": "Two yes, two no.",
        "hint": "The CLT needs a large n unless the population is already normal.",
        "solution": ans("(a) <strong>Yes</strong>: normal population. (b) <strong>No</strong>: skewed and small n. (c) <strong>Yes</strong>: n ≥ 30. (d) <strong>No</strong>: not enough information."),
    },
    {
        "title": "Build a sampling distribution",
        "concept": "List every sample, find each mean, then check μ_x̄ = μ and σ_x̄ = σ ÷ √n.",
        "task": "<p>A population is {1, 3, 5}. (a) Find μ and σ. (b) List all 9 samples of size 2 (with replacement) and their means. (c) Find the mean and standard deviation of the 9 sample means, and compare with μ and σ ÷ √2.</p>",
        "check": "The standard deviation of the means is about 1.15.",
        "hint": "σ = √[(4 + 0 + 4) ÷ 3].",
        "solution": ans(
            "(a) μ = 3, σ = √(8/3) = <strong>1.633</strong>.",
            "(b) Means: 1, 2, 3, 2, 3, 4, 3, 4, 5.",
            "(c) Mean of the means = <strong>3</strong> = μ. Standard deviation = √(12/9) = <strong>1.155</strong> = 1.633 ÷ √2."),
    },
]

LEDE = ("Sampling distributions of the mean, the standard error σ ÷ √n, and the central limit theorem. Watch it work on real "
        "data: samples from the heavily skewed 2016 MLB salaries produce means that are nearly normal.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_small()
    fig_clt()
    render_section(HERE, 3, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="45–55")


if __name__ == "__main__":
    main()

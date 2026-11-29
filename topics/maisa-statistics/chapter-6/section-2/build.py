"""Builds Maisa Statistics 6.2, Applications of the Normal Distribution: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: heights and weights of the 2,394 players who debuted in
2010–2019, wins of the 300 team-seasons of 2010–2019, and 2016 salaries. Every number is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-6/section-2/build.py
"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch6 import (BLUE, GRAY, HEIGHTS, INK, ORANGE, SALARIES, WEIGHTS, WINS, Z, ans, area, between, curve,  # noqa: E402
                 figure, pearson, plt, render_section, right, save, zval)

IMG = HERE / "img"
MU, SIG = 73.7, 2.3


def frac(mask):
    return round(float(np.mean(mask)), 3)


def numbers():
    assert len(HEIGHTS) == 2394 and (round(HEIGHTS.mean(), 1), round(HEIGHTS.std(ddof=1), 1)) == (MU, SIG)
    # taller than 6'3"
    assert zval(75.5, MU, SIG) == 0.78 and right(0.78) == 0.2177 and frac(HEIGHTS >= 76) == 0.210
    # 72 to 75 inches
    assert zval(71.5, MU, SIG) == -0.96 and area(-0.96) == 0.1685 and between(-0.96, 0.78) == 0.6138
    assert frac((HEIGHTS >= 72) & (HEIGHTS <= 75)) == 0.625
    # at most 5'9"
    assert zval(69.5, MU, SIG) == -1.83 and area(-1.83) == 0.0336 and frac(HEIGHTS <= 69) == 0.038
    # percentiles
    assert round(MU + 1.28 * SIG, 1) == 76.6 and round(MU - 1.28 * SIG, 1) == 70.8
    # wins
    assert len(WINS) == 300 and (round(WINS.mean(), 1), round(WINS.std(ddof=1), 1)) == (81.0, 11.9)
    assert zval(94.5, 81.0, 11.9) == 1.13 and right(1.13) == 0.1292 and (WINS >= 95).sum() == 42
    assert zval(66.5, 81.0, 11.9) == -1.22 and area(-1.22) == 0.1112 and (WINS <= 66).sum() == 33 and round(33 / 300, 3) == 0.110
    # Pearson
    assert round(pearson(HEIGHTS), 2) == -0.44 and round(pearson(WEIGHTS), 2) == 0.17 and round(pearson(SALARIES), 2) == 1.47
    assert (round(WEIGHTS.mean(), 1), float(np.median(WEIGHTS)), round(WEIGHTS.std(ddof=1), 1)) == (211.2, 210.0, 20.7)
    assert (round(SALARIES.mean(), 2), float(np.median(SALARIES)), round(SALARIES.std(ddof=1), 2)) == (4.40, 1.5, 5.90)
    assert round(3 * 2.90 / 5.90, 2) == 1.47 and round(3 * 1.2 / 20.7, 2) == 0.17
    # test scores
    assert zval(650, 500, 100) == 1.5 and right(1.5) == 0.0668
    assert between(-1, 1) == 0.6826 and 500 + 1.65 * 100 == 665 and round(500 + Z.inv_cdf(.95) * 100, 1) == 664.5
    # Q8
    assert round(10 / 1.28, 2) == 7.81


def fig_heights():
    c = Counter(HEIGHTS.tolist())
    hs = list(range(64, 83))
    fig, ax = plt.subplots(figsize=(6.8, 2.9))
    ax.bar(hs, [c[h] for h in hs], width=1, color=GRAY, edgecolor="white", label="Actual players")
    xs = np.linspace(63.5, 82.5, 400)
    nd = type(Z)(MU, SIG)
    ax.plot(xs, [len(HEIGHTS) * nd.pdf(x) for x in xs], color=BLUE, lw=2, label="Normal model, μ = 73.7, σ = 2.3")
    ax.set_xticks(hs[::2])
    ax.spines["left"].set_visible(True)
    ax.set_xlabel("Height (in)")
    ax.set_ylabel("Players")
    ax.legend(frameon=False, fontsize=8.5)
    save(fig, IMG / "heights.png")


def fig_tall():
    fig, ax = plt.subplots(figsize=(6.8, 2.3))
    curve(ax, lo=75.5, mu=MU, sigma=SIG, xlabel="Height (in)", color=ORANGE, marks=[75.5])
    ax.text(77.4, .05, "0.2177", color=ORANGE, fontsize=9)
    save(fig, IMG / "tall.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#convert">Converting to z</a><a href="#real">Real data</a><a href="#percentile">Finding X</a><a href="#normal">Is it normal?</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="convert">1. From any normal distribution to z</h2>
      <p>To find an area under a normal curve with mean μ and standard deviation σ, convert each X value to a z-score:</p>
      <p class="pull">z = (X − μ) ÷ σ</p>
      <p>then use Table E exactly as in 6.1. Draw the curve, shade the area, convert, look up.</p>

      <h2 id="real">2. Real data: player heights</h2>
      <p>Heights of the 2,394 players who debuted in the majors from 2010 to 2019 (Lahman Baseball Database) have mean 73.7 inches and standard deviation 2.3 inches. The histogram is close to a normal curve:</p>
      {figure("heights.png", "Histogram of player heights from 64 to 82 inches with a normal curve drawn over it; the bars follow the curve closely.", "")}
      <p><strong>Example.</strong> What proportion of players are taller than 6′3″ (75 inches)? Heights are recorded to the nearest inch, so \"76 inches or more\" means X &gt; 75.5 (boundaries, 1.2).</p>
      <ul>
        <li>z = (75.5 − 73.7) ÷ 2.3 = 0.78.</li>
        <li>Area to the right: 1 − 0.7823 = <strong>0.2177</strong>.</li>
      </ul>
      {figure("tall.png", "Normal curve of heights with the area to the right of 75.5 inches shaded.", "")}
      <p>Does the model work? In fact <strong>21.0%</strong> of the players were 76 inches or taller: the normal model's 21.8% is very close.</p>
      <p><strong>Example.</strong> Between 72 and 75 inches (71.5 &lt; X &lt; 75.5): z = −0.96 and 0.78, area = 0.7823 − 0.1685 = <strong>0.6138</strong>. Actual: 62.5%.</p>

      <h2 id="percentile">3. Finding X for a given area</h2>
      <p>Go the other way: find z for the area (6.1), then solve the z formula for X:</p>
      <p class="pull">X = μ + z · σ</p>
      <p><strong>Example.</strong> How tall must a player be to be in the tallest 10%? The area to the left is 0.90, so z = 1.28. X = 73.7 + 1.28(2.3) = <strong>76.6 inches</strong>: about 6′5″.</p>

      <h2 id="normal">4. Is the normal model reasonable?</h2>
      <p>Before using the normal distribution on real data, check that the data look normal:</p>
      <ol>
        <li><strong>Draw a histogram.</strong> It should be roughly bell-shaped and symmetric.</li>
        <li><strong>Compute Pearson's index of skewness:</strong>
          <p class="pull">PI = 3(x̄ − median) ÷ s</p>
          If PI ≥ 1 or PI ≤ −1, the data are significantly skewed and not normal.</li>
        <li><strong>Check for outliers</strong> (3.3). Normal data rarely have them.</li>
      </ol>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Real data (Lahman)</th><th>PI</th><th>Normal?</th></tr></thead>
          <tbody>
            <tr><td>Heights, 2010–2019 debuts</td><td>−0.44</td><td>Yes: bell-shaped, mild</td></tr>
            <tr><td>Weights, 2010–2019 debuts</td><td>0.17</td><td>Yes</td></tr>
            <tr><td>Salaries, 2016</td><td>1.47</td><td>No: strongly right-skewed (2.2)</td></tr>
          </tbody>
        </table>
      </div>
      <p>Using a normal model on salaries would give nonsense, such as a sizable probability of a negative salary.</p>

      <h2 id="calc">5. On the TI-84</h2>
      <ul>
        <li><code>normalcdf(lower, upper, μ, σ)</code> gives the area directly, no z needed: <code>normalcdf(75.5, 1E99, 73.7, 2.3)</code>.</li>
        <li><code>invNorm(area to the left, μ, σ)</code> gives X: <code>invNorm(0.90, 73.7, 2.3)</code> = 76.6.</li>
      </ul>
    </section>
"""

QUESTIONS = [
    {
        "title": "Above a value",
        "concept": "Convert to z, then area to the right = 1 − left.",
        "task": "<p>Scores on a standardized test are normal with μ = 500 and σ = 100. What percent of students score above 650?</p>",
        "check": "The answer is under 10%.",
        "hint": "z = (650 − 500) ÷ 100.",
        "solution": ans("z = 1.50. Area to the right = 1 − 0.9332 = <strong>0.0668</strong>, about 6.7%."),
    },
    {
        "title": "Between two values",
        "concept": "Convert both values, then subtract the left areas.",
        "task": "<p>For the same test (μ = 500, σ = 100), what percent score between 400 and 600?</p>",
        "check": "It's the empirical rule's first number.",
        "hint": "z = −1 and z = 1.",
        "solution": ans("0.8413 − 0.1587 = <strong>0.6826</strong>, about 68%."),
    },
    {
        "title": "Real data: 95-win seasons",
        "concept": "Use boundaries for whole-number data: \"95 or more\" means X > 94.5.",
        "task": "<p>The 300 team-seasons from 2010 to 2019 had mean 81.0 wins and standard deviation 11.9, roughly normal. (a) Use the normal model to estimate the proportion of teams that win 95 or more. (b) In fact, 42 of the 300 did. Compare. (c) Estimate the proportion that win 66 or fewer; in fact, 33 did.</p>",
        "check": "Both estimates are within 1.5 percentage points of the actual proportions.",
        "hint": "z = (94.5 − 81.0) ÷ 11.9; z = (66.5 − 81.0) ÷ 11.9.",
        "solution": ans(
            "(a) z = 1.13. 1 − 0.8708 = <strong>0.1292</strong>.",
            "(b) 42 ÷ 300 = 0.140. The model is close: 12.9% predicted, 14.0% actual.",
            "(c) z = −1.22. Area = <strong>0.1112</strong>. Actual: 33 ÷ 300 = 0.110. Very close."),
    },
    {
        "title": "Real data: short players",
        "concept": "The same steps on the left tail.",
        "task": "<p>Using μ = 73.7 in and σ = 2.3 in, estimate the proportion of players who are at most 5′9″ (69 inches). In fact, 3.8% were. How well does the model do?</p>",
        "check": "The model's answer is between 3% and 4%.",
        "hint": "At most 69 inches means X &lt; 69.5.",
        "solution": ans("z = (69.5 − 73.7) ÷ 2.3 = −1.83. Area = <strong>0.0336</strong>, 3.4% vs the actual 3.8%. Close: the real distribution has a slightly fatter left tail than the model."),
    },
    {
        "title": "Find a cutoff",
        "concept": "X = μ + zσ, with z from the area.",
        "task": "<p>For the test with μ = 500 and σ = 100, what score is needed to be in the top 5%?</p>",
        "check": "The answer is just under 670.",
        "hint": "Area to the left = 0.95, so z = 1.65 (book) or 1.645 (calculator).",
        "solution": ans("X = 500 + 1.65(100) = <strong>665</strong>. (With the calculator's 1.645: 664.5.)"),
    },
    {
        "title": "Real data: the shortest 10%",
        "concept": "For the bottom of the distribution, z is negative.",
        "task": "<p>With μ = 73.7 in and σ = 2.3 in, what height marks the shortest 10% of players? What height marks the tallest 10%?</p>",
        "check": "The two answers are equally far from 73.7.",
        "hint": "Area 0.10 to the left: z = −1.28.",
        "solution": ans(
            "Shortest 10%: X = 73.7 − 1.28(2.3) = <strong>70.8 inches</strong> (about 5′11″).",
            "Tallest 10%: 73.7 + 1.28(2.3) = <strong>76.6 inches</strong>. Symmetric around the mean, as normal distributions are."),
    },
    {
        "title": "Real data: which is normal?",
        "concept": "PI = 3(x̄ − median) ÷ s; |PI| ≥ 1 means significantly skewed.",
        "task": "<p>(a) 2016 salaries: x̄ = $4.40M, median $1.50M, s = $5.90M. Find PI. (b) 2010–2019 debut weights: x̄ = 211.2 lb, median 210 lb, s = 20.7 lb. Find PI. (c) Which can reasonably be modeled as normal?</p>",
        "check": "One PI is above 1.",
        "hint": "3(4.40 − 1.50) ÷ 5.90.",
        "solution": ans(
            "(a) PI = 3(2.90) ÷ 5.90 = <strong>1.47</strong>: significantly right-skewed.",
            "(b) PI = 3(1.2) ÷ 20.7 = <strong>0.17</strong>: not significantly skewed.",
            "(c) Weights, not salaries."),
    },
    {
        "title": "Find σ",
        "concept": "If you know μ, one value and its percentile, solve X = μ + zσ for σ.",
        "task": "<p>A normal distribution has μ = 70, and its 90th percentile is 80. Find σ.</p>",
        "check": "σ is between 7 and 8.",
        "hint": "80 = 70 + 1.28σ.",
        "solution": ans("1.28σ = 10, so σ = 10 ÷ 1.28 = <strong>7.81</strong>."),
    },
]

LEDE = ("Use the normal distribution on real variables: convert to z, find proportions and percentiles, and check whether the "
        "normal model is reasonable with histograms and Pearson's index. Tested on real MLB heights and wins.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_heights()
    fig_tall()
    render_section(HERE, 2, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

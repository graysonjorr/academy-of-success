"""Builds Maisa Statistics 3.2, Measures of Variation: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: 2019 team wins by league, and heights and weights of
the 261 players who debuted in 2019. Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-3/section-2/build.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch3 import (AL, BLUE, GRAY, HEIGHTS19, NL, ORANGE, WEIGHTS19, WINS19, ans, deviation_table_html,  # noqa: E402
                 figure, grouped, grouped_html, grouped_stats, mean, plt, render_section, save, sd_p, sd_s, style,
                 values_html, var_p, var_s)

IMG = HERE / "img"
COMMUTE = [10, 12, 15, 18, 20]
SLEEP = [6, 8, 7, 5, 9, 7]
SMALL = [4, 8, 6, 2]
WIN_ROWS = grouped(WINS19, 47, 9, 7)


def within(x, m, s, k):
    return 100 * sum(1 for v in x if m - k * s < v < m + k * s) / len(x)


def numbers():
    # notes example
    assert mean(COMMUTE) == 15 and sum((v - 15) ** 2 for v in COMMUTE) == 68 and var_s(COMMUTE) == 17
    assert round(sd_s(COMMUTE), 2) == 4.12 and sum(v * v for v in COMMUTE) == 1193 and (5 * 1193 - 75 ** 2) / 20 == 17
    # AL vs NL
    assert max(AL) - min(AL) == 60 and max(NL) - min(NL) == 49
    assert round(sd_p(AL), 1) == 18.4 and round(sd_p(NL), 1) == 12.2
    assert round(mean(AL), 1) == 79.9 and round(mean(NL), 1) == 82.1
    assert round((98 - 79.9) / 18.4, 1) == 1.0 and round((98 - 82.1) / 12.2, 1) == 1.3
    # grouped wins
    gm, gv, sfx, sfx2 = grouped_stats([r["mid"] for r in WIN_ROWS], [r["f"] for r in WIN_ROWS])
    assert sfx == 2439 and sfx2 == 205659 and 30 * 205659 - 2439 ** 2 == 221049
    assert round(gv, 2) == 254.08 and round(math.sqrt(gv), 1) == 15.9 and round(sd_s(WINS19), 1) == 15.9
    # range rule of thumb
    assert (107 - 47) / 4 == 15
    # CV
    mh, sh, mw, sw = mean(HEIGHTS19), sd_s(HEIGHTS19), mean(WEIGHTS19), sd_s(WEIGHTS19)
    assert (round(mh, 1), round(sh, 1), round(mw, 1), round(sw, 1)) == (73.6, 2.1, 208.9, 20.2)
    assert round(100 * sh / mh, 1) == 2.8 and round(100 * sw / mw, 1) == 9.7
    # empirical rule on real heights (exact mean and s, and the rounded values used in Q7)
    assert [round(within(HEIGHTS19, mh, sh, k), 1) for k in (1, 2, 3)] == [67.0, 95.0, 99.6]
    assert round(within(HEIGHTS19, 73.6, 2.1, 1), 1) == 67.0 and round(within(HEIGHTS19, 73.6, 2.1, 2), 1) == 95.0
    assert (round(73.6 - 2.1, 1), round(73.6 + 2.1, 1), round(73.6 - 4.2, 1), round(73.6 + 4.2, 1)) == (71.5, 75.7, 69.4, 77.8)
    assert sum(1 for v in HEIGHTS19 if 71.5 < v < 75.7) == 175 and sum(1 for v in HEIGHTS19 if 69.4 < v < 77.8) == 248
    # Chebyshev
    assert round(100 * (1 - 1 / 4), 1) == 75.0 and round(100 * (1 - 1 / 9), 1) == 88.9 and round(100 * (1 - 1 / 1.5 ** 2), 1) == 55.6
    # Q1
    assert mean(SLEEP) == 7 and sum((v - 7) ** 2 for v in SLEEP) == 10 and var_s(SLEEP) == 2 and round(sd_s(SLEEP), 1) == 1.4
    # Q2 shortcut
    assert (10 * 785 - 85 ** 2) == 625 and round(625 / 90, 2) == 6.94 and round(math.sqrt(625 / 90), 2) == 2.64
    # Q3 sample vs population
    assert mean(SMALL) == 5 and var_p(SMALL) == 5 and round(sd_p(SMALL), 2) == 2.24
    assert round(var_s(SMALL), 2) == 6.67 and round(sd_s(SMALL), 2) == 2.58
    # Q8 siblings grouped
    m, v, sfx, sfx2 = grouped_stats([0, 1, 2, 3, 4], [3, 9, 5, 2, 1])
    assert sfx == 29 and sfx2 == 63 and m == 1.45 and round(v, 4) == 1.1026 and round(math.sqrt(v), 2) == 1.05


def fig_leagues():
    fig, axes = plt.subplots(2, 1, figsize=(6.8, 2.9), sharex=True)
    for ax, (name, x, c) in zip(axes, [("AL", AL, BLUE), ("NL", NL, ORANGE)]):
        m = mean(x)
        seen = {}
        ys = []
        for v in x:                                   # stack repeated values
            ys.append(.28 * seen.get(v, 0))
            seen[v] = seen.get(v, 0) + 1
        ax.scatter(x, ys, s=40, color=c, zorder=3)
        ax.axvline(m, color=c, lw=1, ls="--")
        ax.text(m, .62, f"mean {m:.1f}, σ = {sd_p(x):.1f}", ha="center", fontsize=8.5, color=c,
                bbox=dict(fc="#fcfcfb", ec="none", pad=1.5))
        ax.set_yticks([0])
        ax.set_yticklabels([name])
        ax.set_ylim(-.6, 1)
        ax.spines["left"].set_visible(False)
        ax.grid(axis="x", color="#e8e7e1", lw=.6)
    axes[1].set_xlabel("Wins (2019)")
    save(fig, IMG / "leagues.png")


def fig_empirical():
    from collections import Counter
    c = Counter(HEIGHTS19)
    m, s = mean(HEIGHTS19), sd_s(HEIGHTS19)
    fig, ax = plt.subplots(figsize=(6.8, 3.0))
    hs = sorted(c)
    ax.bar(hs, [c[h] for h in hs], width=1, color=GRAY, edgecolor="white")
    for k, col, y in [(1, BLUE, 70), (2, ORANGE, 76), (3, "#52514e", 82)]:
        ax.annotate("", (m - k * s, y), (m + k * s, y), arrowprops=dict(arrowstyle="<->", color=col, lw=1.3))
        ax.text(m + k * s + .15, y, f"±{k}s: {within(HEIGHTS19, m, s, k):.1f}%", fontsize=8.2, color=col, va="center")
    ax.set_ylim(0, 88)
    style(ax, "Height (in)", "Players")
    save(fig, IMG / "empirical.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#why">Why spread matters</a><a href="#range">Range</a><a href="#var">Variance and SD</a><a href="#shortcut">Shortcut formula</a><a href="#grouped">Grouped data</a><a href="#cv">Coefficient of variation</a><a href="#cheb">Chebyshev and the empirical rule</a>
    </nav>
    <section class="prose">
      <h2 id="why">1. Why spread matters</h2>
      <p>In 2019 the AL teams averaged 79.9 wins and the NL teams 82.1: nearly the same center. But 2.3's stem-and-leaf plot showed the leagues were very different. The AL had more great teams <em>and</em> more terrible ones.</p>
      {figure("leagues.png", "Two dot rows of 2019 wins. AL dots spread from 47 to 107. NL dots are mostly bunched between 69 and 93.", "Each dot is one team. A measure of center can't tell these apart; a measure of variation can.")}
      <p>A <strong>measure of variation</strong> (or spread, or dispersion) describes how far the data are spread out.</p>

      <h2 id="range">2. The range</h2>
      <p class="pull">R = highest value − lowest value</p>
      <p>AL: 107 − 47 = <strong>60</strong>. NL: 106 − 57 = <strong>49</strong>. The range is easy, but it uses only two values, so one unusual team can change it completely.</p>

      <h2 id="var">3. Variance and standard deviation</h2>
      <p>The <strong>standard deviation</strong> measures the typical distance of the data values from the mean. Building it takes four steps. Example: commute times (minutes) of a sample of 5 students: 10, 12, 15, 18, 20.</p>
      <ol>
        <li>Find the mean: x̄ = 75 ÷ 5 = 15.</li>
        <li>Subtract the mean from each value to get the <strong>deviations</strong> x − x̄. They always add to 0, which is why we can't just average them.</li>
        <li><strong>Square</strong> each deviation and add them: Σ(x − x̄)² = 68.</li>
        <li>Divide by <em>n</em> − 1 to get the <strong>variance</strong>, then take the square root for the <strong>standard deviation</strong>.</li>
      </ol>
      {deviation_table_html(COMMUTE)}
      <p>s² = 68 ÷ 4 = <strong>17</strong> &nbsp; and &nbsp; s = √17 = 4.12 ≈ <strong>4.1 minutes</strong>.</p>
      <p>The formulas for a <strong>sample</strong> and a <strong>population</strong> differ in one place:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th></th><th>Variance</th><th>Standard deviation</th><th>TI-84 shows</th></tr></thead>
          <tbody>
            <tr><td>Sample</td><td>s² = Σ(x − x̄)² ÷ (n − 1)</td><td>s = √s²</td><td>Sx</td></tr>
            <tr><td>Population</td><td>σ² = Σ(x − μ)² ÷ N</td><td>σ = √σ²</td><td>σx</td></tr>
          </tbody>
        </table>
      </div>
      <p><strong>Why n − 1?</strong> A sample's values tend to sit closer to their own mean x̄ than to the true population mean μ, so dividing by <em>n</em> would underestimate the population's spread. Dividing by the slightly smaller <em>n</em> − 1 corrects for that.</p>
      <p><strong>Real data.</strong> Each league's 15 teams are the whole league, a population, so use σ (σx on the calculator): <strong>AL σ = 18.4 wins, NL σ = 12.2 wins</strong>. A typical AL team was about 18 wins from the AL average; a typical NL team only about 12 from the NL's.</p>
      <p>Variance is in <em>squared</em> units (wins², minutes²), which are hard to interpret. Standard deviation is back in the original units, so it's the one you'll usually report.</p>

      <h2 id="shortcut">4. The shortcut (computing) formula</h2>
      <p>With a calculator, this version is faster and avoids rounding the mean:</p>
      <p class="pull">s² = [nΣx² − (Σx)²] ÷ [n(n − 1)]</p>
      <p>Commute data: Σx = 75, Σx² = 100 + 144 + 225 + 324 + 400 = 1,193. s² = [5(1,193) − 75²] ÷ (5 · 4) = (5,965 − 5,625) ÷ 20 = 340 ÷ 20 = 17. Same answer.</p>

      <h2 id="grouped">5. Variance from grouped data</h2>
      <p>Use the class midpoints X<sub>m</sub> with their frequencies:</p>
      <p class="pull">s² = [n Σ(f · X<sub>m</sub>²) − (Σ f · X<sub>m</sub>)²] ÷ [n(n − 1)]</p>
      <p>For the 2019 wins table (2.1): Σ f · X<sub>m</sub> = 2,439 and Σ f · X<sub>m</sub>² = 205,659. s² = [30(205,659) − 2,439²] ÷ (30 · 29) = 221,049 ÷ 870 = 254.08, so s ≈ <strong>15.9</strong>. That matches the standard deviation of the raw data, 15.9.</p>

      <h2 id="cv">6. The coefficient of variation</h2>
      <p>To compare the spread of variables in <strong>different units</strong>, or with very different means, divide the standard deviation by the mean:</p>
      <p class="pull">CVar = (s ÷ x̄) × 100%</p>
      <p><strong>Real data.</strong> 2019's new players: heights have x̄ = 73.6 in and s = 2.1 in; weights have x̄ = 208.9 lb and s = 20.2 lb. Comparing 2.1 inches with 20.2 pounds means nothing, but the CVar for height is 2.1 ÷ 73.6 = <strong>2.8%</strong> and for weight 20.2 ÷ 208.9 = <strong>9.7%</strong>. Weights vary much more, relative to their mean, than heights do.</p>

      <h2 id="cheb">7. How much data lies near the mean?</h2>
      <p><strong>Range rule of thumb.</strong> For many data sets, s ≈ range ÷ 4. Wins: 60 ÷ 4 = 15, close to the actual 15.9. It's a quick check that your answer is in the right ballpark.</p>
      <p><strong>Chebyshev's theorem</strong> works for <strong>any</strong> shape: the proportion of values within <em>k</em> standard deviations of the mean (<em>k</em> &gt; 1) is <strong>at least</strong></p>
      <p class="pull">1 − 1 ÷ k²</p>
      <p>So at least 75% of any data set lies within 2 standard deviations of the mean, and at least 88.9% within 3.</p>
      <p><strong>The empirical rule</strong> is much more precise, but only for <strong>bell-shaped</strong> data: about <strong>68%</strong> of values lie within 1 standard deviation, <strong>95%</strong> within 2, and <strong>99.7%</strong> within 3.</p>
      {figure("empirical.png", "Histogram of heights of 2019 debut players with arrows marking one, two and three standard deviations around the mean, labeled 67.0%, 95.0% and 99.6%.", "Heights of the 261 players who debuted in 2019 (Lahman Baseball Database) follow the empirical rule almost exactly.")}
      <p>The real heights come remarkably close to the rule: 67.0%, 95.0% and 99.6%.</p>
      <p class="note"><span class="label">TI-84</span> <code>1-Var Stats</code> gives both Sx (sample) and σx (population). Choose the one that matches your data. Square it to get the variance.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Variance and SD by hand",
        "concept": "Deviations, square, add, divide by n − 1, square root.",
        "data": "<p class=\"muted\">Hours of sleep last night for a sample of 6 students:</p>\n          " + values_html(SLEEP),
        "task": "<p>Find the range, the variance and the standard deviation. Show the table of deviations.</p>",
        "check": "The variance is a whole number.",
        "hint": "x̄ = 42 ÷ 6 = 7.",
        "solution": ans(
            "Range: 9 − 5 = <strong>4</strong> hours.",
            deviation_table_html(SLEEP),
            "s² = 10 ÷ 5 = <strong>2</strong>. &nbsp; s = √2 = 1.41 ≈ <strong>1.4 hours</strong>."),
    },
    {
        "title": "The shortcut formula",
        "concept": "s² = [nΣx² − (Σx)²] ÷ [n(n − 1)]",
        "task": "<p>A sample of 10 values has Σx = 85 and Σx² = 785. Find the variance and standard deviation.</p>",
        "check": "s is between 2 and 3.",
        "hint": "nΣx² = 7,850 and (Σx)² = 7,225.",
        "solution": ans(
            "s² = [10(785) − 85²] ÷ (10 · 9) = (7,850 − 7,225) ÷ 90 = 625 ÷ 90 = <strong>6.94</strong>.",
            "s = √6.94 = <strong>2.64</strong>."),
    },
    {
        "title": "Sample or population?",
        "concept": "Divide by N for a population and by n − 1 for a sample.",
        "task": "<p>The data 4, 8, 6, 2 are (a) the ages of all four children in a family, (b) the numbers of books read by a random sample of 4 students. Find the standard deviation in each case. Which is larger, and why?</p>",
        "check": "The two answers use the same Σ(x − x̄)².",
        "hint": "Mean 5; Σ(x − 5)² = 1 + 9 + 1 + 9 = 20.",
        "solution": ans(
            "(a) Population: σ² = 20 ÷ 4 = 5, σ = <strong>2.24</strong>.",
            "(b) Sample: s² = 20 ÷ 3 = 6.67, s = <strong>2.58</strong>.",
            "The sample SD is larger because it divides by <em>n</em> − 1 = 3 instead of 4, which corrects for samples tending to underestimate the population's spread."),
    },
    {
        "title": "Real data: comparing the leagues",
        "concept": "Similar means can hide very different spreads.",
        "task": "<p>2019: AL mean 79.9 wins, range 60, σ = 18.4. NL mean 82.1 wins, range 49, σ = 12.2. (a) Which league's teams were more alike? (b) An AL team won 98 games. About how many standard deviations above the AL mean is that? (c) Would 98 wins be more or less remarkable in the NL? Explain.</p>",
        "check": "In (b) the answer is about 1.",
        "hint": "(98 − 79.9) ÷ 18.4.",
        "solution": ans(
            "(a) The NL: smaller range and a much smaller standard deviation.",
            "(b) (98 − 79.9) ÷ 18.4 ≈ <strong>1.0</strong> standard deviation above the mean.",
            "(c) More remarkable: (98 − 82.1) ÷ 12.2 ≈ 1.3 standard deviations. Because NL teams were bunched together, the same win total stands out more. (3.3 calls these z-scores.)"),
    },
    {
        "title": "Real data: coefficient of variation",
        "concept": "CVar = s ÷ x̄ × 100% compares spread across different units.",
        "task": "<p>For 2019's 261 new players, heights: x̄ = 73.6 in, s = 2.1 in; weights: x̄ = 208.9 lb, s = 20.2 lb. (a) Why can't you compare 2.1 with 20.2 directly? (b) Find each coefficient of variation. Which variable is more variable?</p>",
        "check": "One CVar is more than three times the other.",
        "hint": "2.1 ÷ 73.6 × 100%.",
        "solution": ans(
            "(a) They're in different units (inches and pounds). Even in the same units, a bigger mean usually goes with a bigger SD.",
            "(b) Height: 2.1 ÷ 73.6 = <strong>2.8%</strong>. Weight: 20.2 ÷ 208.9 = <strong>9.7%</strong>. Weight is more variable: big-league players come in a fairly narrow range of heights but a much wider range of builds."),
    },
    {
        "title": "Chebyshev's theorem",
        "concept": "For any shape, at least 1 − 1/k² of the data lies within k standard deviations of the mean.",
        "task": "<p>The mean wait at a clinic is 80 minutes with a standard deviation of 5. Nothing is known about the shape. At least what percent of waits are between (a) 70 and 90 minutes, (b) 65 and 95 minutes, (c) 72.5 and 87.5 minutes?</p>",
        "check": "Answer (c) is just over half.",
        "hint": "Find k for each: (90 − 80) ÷ 5 = 2.",
        "solution": ans(
            "(a) k = 2: 1 − 1/4 = <strong>75%</strong>.",
            "(b) k = 3: 1 − 1/9 = <strong>88.9%</strong>.",
            "(c) k = 1.5: 1 − 1/2.25 = <strong>55.6%</strong>.",
            "These are minimums. For bell-shaped data, the true percents would be much higher (95% and 99.7% for (a) and (b))."),
    },
    {
        "title": "Real data: the empirical rule",
        "concept": "For bell-shaped data: about 68%, 95% and 99.7% within 1, 2 and 3 standard deviations.",
        "task": "<p>Heights of 2019's 261 new players are bell-shaped with x̄ = 73.6 in and s = 2.1 in. (a) Between which two heights should about 68% of the players fall? About 95%? (b) In fact 175 players were strictly between those 68% bounds and 248 between the 95% bounds. What percents are those? (c) Would Chebyshev's theorem have given a useful answer here?</p>",
        "check": "The real percents are within 1 point of the rule.",
        "hint": "73.6 ± 2.1 and 73.6 ± 2(2.1).",
        "solution": ans(
            "(a) 68%: 71.5 to 75.7 inches. 95%: 69.4 to 77.8 inches.",
            "(b) 175 ÷ 261 = <strong>67.0%</strong>; 248 ÷ 261 = <strong>95.0%</strong>. The rule works almost perfectly.",
            "(c) Chebyshev only promises <em>at least</em> 75% within 2 standard deviations. True, but far below the real 95%. When you know the data are bell-shaped, the empirical rule is much more informative."),
    },
    {
        "title": "SD of a frequency distribution",
        "concept": "For frequency data, use Σf·x and Σf·x² in the shortcut formula.",
        "task": "<p>The siblings data from 2.1 Q6: 0 siblings: 3 students; 1: 9; 2: 5; 3: 2; 4: 1. Find the mean and standard deviation.</p>",
        "check": "The standard deviation is about 1.",
        "hint": "Σf·x = 29 and Σf·x² = 63, n = 20.",
        "solution": ans(
            "x̄ = 29 ÷ 20 = <strong>1.45</strong> siblings. (By the rounding rule, report 1.5.)",
            "s² = [20(63) − 29²] ÷ (20 · 19) = (1,260 − 841) ÷ 380 = 419 ÷ 380 = 1.1026.",
            "s = √1.1026 = <strong>1.05</strong> siblings. On the TI-84: values in L1, frequencies in L2, <code>1-Var Stats L1,L2</code>."),
    },
]

LEDE = ("Range, variance, standard deviation (sample and population, by hand and with the shortcut formula), the coefficient "
        "of variation, Chebyshev's theorem and the empirical rule. With real data on AL vs NL wins and player heights.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_leagues()
    fig_empirical()
    render_section(HERE, 2, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="50–60")


if __name__ == "__main__":
    main()

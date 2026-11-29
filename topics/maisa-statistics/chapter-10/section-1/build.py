"""Builds Maisa Statistics 10.1, Correlation: notes + 8 practice questions.

Q6 uses real data from the Lahman Baseball Database in data/lahman/: each team's total listed salaries
(Salaries.csv) and wins (Teams.csv) for the 2015 and 2016 seasons. Every number on the page is computed
here and asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-10/section-1/build.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch10 import (BLUE, DATA, INK, ORANGE, TABLE_F, TABLE_I, data_table_html, figure, plt,  # noqa: E402
                  r_crit, r_exact, r_of, render_section, save, scatter, sums, sums_table_html, t_crit,
                  t_for_r, t_p_exact, t_p_range, table_i_html)

IMG = HERE / "img"

# ---------------------------------------------------------------- data
HOURS, SCORES = [1, 2, 4, 5, 7, 8], [62, 68, 71, 80, 83, 90]          # notes example (also used in 10.2)
TEMPS, COFFEES = [60, 65, 72, 78, 85], [21, 30, 33, 41, 45]           # Q3
SPEEDS, MPG = [30, 40, 50, 60, 70], [24, 28, 30, 28, 24]              # Q8

teams = pd.read_csv(DATA / "lahman" / "Teams.csv")
salaries = pd.read_csv(DATA / "lahman" / "Salaries.csv")
payroll = salaries.groupby(["yearID", "teamID"])["salary"].sum().reset_index()
PAY = teams.merge(payroll, on=["yearID", "teamID"])
PAY["payroll_m"] = PAY["salary"] / 1e6
PAY15, PAY16 = PAY[PAY.yearID == 2015], PAY[PAY.yearID == 2016]
R15 = r_of(list(PAY15.payroll_m), list(PAY15.W))
R16 = r_of(list(PAY16.payroll_m), list(PAY16.W))


def synth(rho, n, seed, curve=False):
    """Made-up points whose sample correlation is exactly rho (or a curved pattern), for the shape figures."""
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 1, n)
    if curve:
        return x, -(x ** 2) + rng.normal(0, .35, n)
    zx = (x - x.mean()) / x.std()
    e = rng.normal(0, 1, n)
    e = e - e.mean() - (e @ zx) / n * zx          # remove any chance correlation with x
    return x, rho * zx + np.sqrt(1 - rho ** 2) * e / e.std()


SHAPES = [("Strong positive", synth(.93, 40, 1)), ("Weak negative", synth(-.45, 40, 2)),
          ("No linear relationship", synth(0, 40, 3)), ("Curved (not linear)", synth(0, 40, 4, curve=True))]
MATCH = {"A": synth(.92, 40, 11), "B": synth(-.55, 40, 12), "C": synth(.05, 40, 13), "D": synth(-.97, 40, 14)}
MATCH_R = {k: round(float(np.corrcoef(*v)[0, 1]), 2) for k, v in MATCH.items()}


def numbers():
    # notes example
    s = sums(HOURS, SCORES)
    assert s == dict(n=6, sx=27, sy=454, sxy=2183, sxx=159, syy=34898)
    assert 6 * 2183 - 27 * 454 == 840 and 6 * 159 - 27 ** 2 == 225 and 6 * 34898 - 454 ** 2 == 3272
    assert round((225 * 3272) ** .5, 2) == 858.02
    assert r_of(HOURS, SCORES) == 0.979 and t_for_r(0.979, 6) == 9.605
    assert t_crit(.05, 2, 4) == 2.776 and TABLE_F[4][4] == 4.604 and t_p_range(9.605, 4, 2) == (None, 0.01)
    assert round(t_p_exact(9.605, 4, "two"), 4) == 0.0007
    assert TABLE_I[6] == (0.811, 0.917)
    # shape figure: labels must describe what's drawn
    rs = [float(np.corrcoef(*xy)[0, 1]) for _, xy in SHAPES]
    assert rs[0] > .85 and -.6 < rs[1] < -.3 and abs(rs[2]) < .15 and abs(rs[3]) < .3, rs
    # Q2 matching
    assert MATCH_R == {"A": 0.92, "B": -0.55, "C": 0.05, "D": -0.97}, MATCH_R
    # Q3 iced coffee
    s = sums(TEMPS, COFFEES)
    assert s == dict(n=5, sx=360, sy=170, sxy=12609, sxx=26318, syy=6136)
    assert 5 * 12609 - 360 * 170 == 1845 and 5 * 26318 - 360 ** 2 == 1990 and 5 * 6136 - 170 ** 2 == 1780
    assert round((1990 * 1780) ** .5, 2) == 1882.07 and r_of(TEMPS, COFFEES) == 0.980
    assert TABLE_I[5] == (0.878, 0.959)
    # Q4 t test for r
    assert t_for_r(-0.588, 14) == -2.518 and t_crit(.05, 2, 12) == 2.179 and t_crit(.01, 2, 12) == 3.055
    assert t_p_range(-2.518, 12, 2) == (0.02, 0.05) and TABLE_F[12][2:4] == [2.179, 2.681]
    assert round(1 - 0.588 ** 2, 4) == 0.6543 and round(12 / (1 - 0.588 ** 2), 2) == 18.34 and round((12 / (1 - 0.588 ** 2)) ** .5, 3) == 4.283
    # Q5 Table I
    assert r_crit(8, .05) == 0.707 and r_crit(10, .01) == 0.765 and r_crit(30, .05) == 0.361 and r_crit(5, .05) == 0.878
    # Q6 real payrolls
    assert len(PAY15) == 30 and len(PAY16) == 30
    assert R15 == 0.239 and R16 == 0.636, (R15, R16)
    assert t_for_r(0.239, 30) == 1.302 and t_for_r(0.636, 30) == 4.361 and t_crit(.05, 2, 28) == 2.048
    assert TABLE_I[30] == (0.361, 0.463)
    assert t_p_range(1.302, 28, 2) == (0.20, None) and t_p_range(4.361, 28, 2) == (None, 0.01)
    assert round(PAY15.payroll_m.min(), 1) == 61.8 and round(PAY15.payroll_m.max(), 1) == 215.8
    top15 = PAY15.loc[PAY15.payroll_m.idxmax()]
    assert top15["name"] == "Los Angeles Dodgers" and top15.W == 92
    top16 = PAY16.loc[PAY16.payroll_m.idxmax()]
    assert top16["name"] == "New York Yankees" and top16.W == 84
    # Q8 speed vs mpg
    s = sums(SPEEDS, MPG)
    assert s == dict(n=5, sx=250, sy=134, sxy=6700, sxx=13500, syy=3620) and 5 * 6700 - 250 * 134 == 0
    assert r_exact(SPEEDS, MPG) == 0


# ---------------------------------------------------------------- figures
def fig_shapes():
    fig, axes = plt.subplots(1, 4, figsize=(9, 2.4))
    for ax, (name, (x, y)) in zip(axes, SHAPES):
        scatter(ax, x, y, s=14, xlabel="", ylabel="")
        ax.set_title(name, fontsize=9.5)
        ax.set_xticks([])
        ax.set_yticks([])
    save(fig, IMG / "shapes.png")


def fig_example():
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    scatter(ax, HOURS, SCORES, s=44, xlabel="Hours studied (x)", ylabel="Exam score (y)",
            title="Study time and exam score, 6 students")
    ax.set_xlim(0, 9)
    ax.set_ylim(55, 95)
    save(fig, IMG / "example.png")


def fig_match():
    fig, axes = plt.subplots(1, 4, figsize=(9, 2.4))
    for ax, (k, (x, y)) in zip(axes, MATCH.items()):
        scatter(ax, x, y, s=14, xlabel="", ylabel="")
        ax.set_title(f"Plot {k}", fontsize=10)
        ax.set_xticks([])
        ax.set_yticks([])
    save(fig, IMG / "match.png")


def fig_payroll():
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.0), sharey=True)
    for ax, (yr, d, r) in zip(axes, [(2015, PAY15, R15), (2016, PAY16, R16)]):
        scatter(ax, d.payroll_m, d.W, s=30, xlabel="Payroll (millions of $)", ylabel="Wins" if yr == 2015 else "",
                title=f"{yr}: r = {r:.3f}")
    save(fig, IMG / "payroll.png")


# ---------------------------------------------------------------- page
NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#scatter">Scatter plots</a><a href="#r">The coefficient r</a><a href="#ex">Example</a><a href="#test">Is r significant?</a><a href="#cause">Causation</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="scatter">1. Scatter plots</h2>
      <p>Chapters 1–8 looked at one variable at a time. This chapter looks at <strong>two quantitative variables measured on the same individuals</strong> and asks whether they're related. Each individual gives a pair (<em>x</em>, <em>y</em>).</p>
      <ul>
        <li>The <strong>independent variable</strong> <em>x</em> (also called the explanatory variable) is the one you think explains or predicts the other. It goes on the horizontal axis.</li>
        <li>The <strong>dependent variable</strong> <em>y</em> (the response variable) is the one you want to explain or predict. It goes on the vertical axis.</li>
      </ul>
      <p>A <strong>scatter plot</strong> shows each pair as one point. Always draw it first, and describe three things:</p>
      <ol>
        <li><strong>Direction.</strong> <em>Positive</em>: as <em>x</em> goes up, <em>y</em> tends to go up. <em>Negative</em>: as <em>x</em> goes up, <em>y</em> tends to go down.</li>
        <li><strong>Form.</strong> Do the points follow a straight line (linear), a curve, or no pattern at all?</li>
        <li><strong>Strength.</strong> How tightly do the points hug the pattern?</li>
      </ol>
      {figure("shapes.png", "Four scatter plots. First: points rising tightly from lower left to upper right. Second: points falling loosely from upper left to lower right. Third: a round cloud with no trend. Fourth: points forming an upside-down U.", "Made-up data showing the patterns you'll see most often. The last one is a strong relationship, but not a straight-line one.")}

      <h2 id="r">2. The correlation coefficient r</h2>
      <p>The <strong>correlation coefficient</strong> <em>r</em> (Pearson's r) measures the <strong>strength and direction of a linear relationship</strong> with one number.</p>
      <p class="pull">r = [nΣxy − (Σx)(Σy)] ÷ √( [nΣx² − (Σx)²] · [nΣy² − (Σy)²] )</p>
      <p>Here <em>n</em> is the number of <strong>pairs</strong>. Properties of <em>r</em>:</p>
      <ul>
        <li>It's always between <strong>−1 and +1</strong>.</li>
        <li>The sign gives the direction: positive <em>r</em>, positive relationship; negative <em>r</em>, negative relationship.</li>
        <li>Close to +1 or −1 means the points lie close to a straight line. <em>r</em> = ±1 means they lie exactly on one.</li>
        <li>Close to 0 means <strong>no linear</strong> relationship. There could still be a curved one (fourth plot above).</li>
        <li><em>r</em> has no units, and swapping <em>x</em> and <em>y</em> doesn't change it.</li>
      </ul>
      <p class="note"><span class="label">Watch out</span> <em>r</em> only measures straight-line patterns, and one outlier can change it a lot. That's why you draw the scatter plot before you trust <em>r</em>.</p>

      <h2 id="ex">3. Example: computing r by hand</h2>
      <p>Six students report how many hours they studied for an exam and their score.</p>
      {figure("example.png", "Scatter plot of six points rising from (1, 62) to (8, 90). The pattern is a fairly tight upward line.", "")}
      <p>The scatter plot shows a strong positive linear pattern. Build a table with columns for <em>x</em>, <em>y</em>, <em>xy</em>, <em>x</em>² and <em>y</em>², then add each column:</p>
      {sums_table_html(HOURS, SCORES, "Hours (x)", "Score (y)")}
      <p>With <em>n</em> = 6:</p>
      <ul>
        <li>nΣxy − (Σx)(Σy) = 6(2,183) − (27)(454) = 13,098 − 12,258 = <strong>840</strong></li>
        <li>nΣx² − (Σx)² = 6(159) − 27² = 954 − 729 = <strong>225</strong></li>
        <li>nΣy² − (Σy)² = 6(34,898) − 454² = 209,388 − 206,116 = <strong>3,272</strong></li>
      </ul>
      <p><em>r</em> = 840 ÷ √(225 × 3,272) = 840 ÷ 858.02 = <strong>0.979</strong>. A very strong positive linear relationship.</p>
      <p class="note"><span class="label">Tip</span> Find those three pieces separately before dividing. The middle one, nΣx² − (Σx)², shows up again in 10.2, so keep it.</p>

      <h2 id="test">4. Is the correlation significant?</h2>
      <p><em>r</em> comes from a sample. Even if two variables are completely unrelated in the population, a small sample can show a sizable <em>r</em> just by chance. So you test it. The population correlation coefficient is written <strong>ρ</strong> (rho).</p>
      <p class="pull">H₀: ρ = 0 &nbsp;(no linear relationship) &nbsp;&nbsp; H₁: ρ ≠ 0 &nbsp;(a significant linear relationship)</p>
      <p><strong>Method 1: t test.</strong> Use the same five steps as Chapter 8, with Table F and two tails:</p>
      <p class="pull">t = r √( (n − 2) ÷ (1 − r²) ), &nbsp;with d.f. = n − 2</p>
      <p>For the study-time example at α = 0.05:</p>
      <ol>
        <li><strong>Hypotheses.</strong> H₀: ρ = 0, H₁: ρ ≠ 0.</li>
        <li><strong>Critical values.</strong> d.f. = 6 − 2 = 4, two tails 0.05: ±2.776.</li>
        <li><strong>Test value.</strong> <em>t</em> = 0.979 √(4 ÷ (1 − 0.979²)) = 9.605.</li>
        <li><strong>Decision.</strong> 9.605 &gt; 2.776. Reject H₀.</li>
        <li><strong>Summary.</strong> There is a significant linear relationship between hours studied and exam score.</li>
      </ol>
      <p>P-value: in row 4 of Table F, 9.605 is past 4.604 (two tails 0.01), so <strong>P &lt; 0.01</strong>. (Calculator: P = 0.0007.)</p>
      <p><strong>Method 2: Table I (a shortcut).</strong> Table I lists the critical value of <em>r</em> for each sample size. If |<em>r</em>| is <strong>greater than</strong> the table value, the correlation is significant. For <em>n</em> = 6 at α = 0.05 it's 0.811, and 0.979 &gt; 0.811, so the correlation is significant. Same answer, no <em>t</em> needed. Note that Table I is read by <em>n</em>, the number of pairs, not by d.f.</p>
      <details>
        <summary>Table I: critical values of r (two-tailed)</summary>
        {table_i_html(range(4, 33))}
      </details>
      <p>Notice how big <em>r</em> must be with a small sample: with 5 pairs you need |<em>r</em>| &gt; 0.878, but with 30 pairs 0.361 is enough.</p>
      <p class="note"><span class="label">Conditions</span> The pairs come from a random sample, the scatter plot looks roughly linear, and there are no extreme outliers.</p>

      <h2 id="cause">5. Correlation is not causation</h2>
      <p>A significant correlation says two variables move together. It does <strong>not</strong> say that one causes the other. When <em>x</em> and <em>y</em> are related, any of these could be the reason:</p>
      <ol>
        <li><strong>Direct cause and effect.</strong> <em>x</em> causes <em>y</em>. (More study time leads to higher scores.)</li>
        <li><strong>Reverse cause and effect.</strong> <em>y</em> causes <em>x</em>. (Students who already understand the material may enjoy it and study longer.)</li>
        <li><strong>A lurking variable.</strong> A third variable drives both. (Hot weather raises both ice-cream sales and the number of swimmers, so ice-cream sales and drownings are correlated.)</li>
        <li><strong>Many interrelated variables.</strong> Several factors tangle together.</li>
        <li><strong>Coincidence.</strong> The relationship happened by chance in this sample.</li>
      </ol>
      <p>Only a well-designed experiment (Chapter 1) can establish cause and effect.</p>

      <h2 id="calc">6. On the TI-84</h2>
      <p>Enter the <em>x</em> values in L1 and the <em>y</em> values in L2 (<code>STAT</code> → <code>1:Edit…</code>).</p>
      <ul>
        <li><strong>Just r:</strong> <code>STAT</code> → <code>CALC</code> → <code>8:LinReg(a+bx)</code>. If <em>r</em> doesn't appear, turn diagnostics on once: <code>2nd</code> <code>0</code> (CATALOG) → <code>DiagnosticOn</code> → <code>ENTER</code> <code>ENTER</code>. (On newer TI-84 Plus CE models, set STAT DIAGNOSTICS to ON in <code>MODE</code>.)</li>
        <li><strong>The significance test:</strong> <code>STAT</code> → <code>TESTS</code> → scroll down to <code>LinRegTTest</code>. Xlist L1, Ylist L2, choose β &amp; ρ: <strong>≠0</strong>, then <strong>Calculate</strong>.</li>
      </ul>
      <p>LinRegTTest shows <em>t</em>, <em>p</em>, d.f., and further down <em>r</em>. For the example: <em>t</em> = 9.60, <em>p</em> = 0.0007, <em>r</em> = 0.979. (The calculator's <em>t</em> differs from 9.605 in the last digit because it doesn't round <em>r</em> first.) It also shows <em>a</em> and <em>b</em>: that's the regression line, coming up in 10.2.</p>
    </section>
"""


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


R_ORDER = sorted(MATCH_R.values())
QUESTIONS = [
    {
        "title": "Which variable is x, and which direction?",
        "concept": "x is the variable that explains or predicts; y is the one being predicted.",
        "task": """<p>For each pair, name the independent variable (<em>x</em>) and say whether you expect a positive, negative, or no linear relationship.</p>
          <ol type="a">
            <li>A café's daily cups of hot chocolate sold and the day's high temperature</li>
            <li>Hours a basketball player practices free throws in a week and free-throw percentage</li>
            <li>A student's height and the last digit of their phone number</li>
            <li>A car's age and its resale value</li>
          </ol>""",
        "check": "Two of the four are negative.",
        "hint": "Ask which variable could reasonably be used to predict the other.",
        "solution": ans(
            "(a) <em>x</em> = temperature, <em>y</em> = hot chocolate sold. <strong>Negative</strong>: warmer days, fewer hot chocolates.",
            "(b) <em>x</em> = practice hours, <em>y</em> = free-throw percentage. <strong>Positive</strong>.",
            "(c) Either could be <em>x</em>. <strong>No relationship</strong>: the last digit of a phone number is essentially random.",
            "(d) <em>x</em> = age, <em>y</em> = resale value. <strong>Negative</strong>: older cars are worth less."),
    },
    {
        "title": "Match the plots to r",
        "concept": "The sign of r gives the direction; how close it is to ±1 gives how tightly the points follow a line.",
        "data": figure("match.png", "Four scatter plots labeled A to D. A rises tightly. B falls loosely. C is a shapeless cloud. D falls very tightly.", ""),
        "task": f"<p>The four plots above have correlation coefficients {', '.join(f'{v:.2f}'.replace('-', '−') for v in R_ORDER)}. Match each plot to its <em>r</em>.</p>",
        "check": "Exactly two of the plots go downhill.",
        "hint": "First sort by direction (uphill, downhill, neither), then by how tight the points are.",
        "solution": ans(
            f"<strong>A: {MATCH_R['A']:.2f}</strong>. Uphill and tight.",
            f"<strong>B: −{abs(MATCH_R['B']):.2f}</strong>. Downhill, but loose.",
            f"<strong>C: {MATCH_R['C']:.2f}</strong>. No trend.",
            f"<strong>D: −{abs(MATCH_R['D']):.2f}</strong>. Downhill and very tight, almost a straight line."),
    },
    {
        "title": "Compute r by hand",
        "concept": "Build the xy, x² and y² columns, add them, then use the formula one piece at a time.",
        "data": "<p class=\"muted\">A coffee stand records the day's high temperature (°F) and the number of iced coffees sold on five days:</p>\n          "
                + data_table_html(TEMPS, COFFEES, "Temp (x)", "Iced coffees (y)", labels=["Mon", "Tue", "Wed", "Thu", "Fri"]),
        "task": "<p>(a) Compute <em>r</em>. (b) Use Table I to decide whether the correlation is significant at α = 0.05 and at α = 0.01.</p>",
        "check": "r is between 0.95 and 1.",
        "hint": "Σx = 360, Σy = 170. You still need Σxy, Σx² and Σy².",
        "solution": ans(
            "(a) Σx = 360, Σy = 170, Σxy = 12,609, Σx² = 26,318, Σy² = 6,136, <em>n</em> = 5.",
            "nΣxy − (Σx)(Σy) = 5(12,609) − (360)(170) = 63,045 − 61,200 = 1,845.",
            "nΣx² − (Σx)² = 5(26,318) − 360² = 131,590 − 129,600 = 1,990. &nbsp; nΣy² − (Σy)² = 5(6,136) − 170² = 30,680 − 28,900 = 1,780.",
            "<em>r</em> = 1,845 ÷ √(1,990 × 1,780) = 1,845 ÷ 1,882.07 = <strong>0.980</strong>.",
            "(b) Table I, <em>n</em> = 5: 0.878 at α = 0.05 and 0.959 at α = 0.01. 0.980 is bigger than both, so the correlation is significant at both levels."),
    },
    {
        "title": "The t test for r",
        "concept": "t = r√((n − 2)/(1 − r²)) with d.f. = n − 2, always two-tailed for H₁: ρ ≠ 0.",
        "task": "<p>A random sample of 14 adults gives <em>r</em> = −0.588 between hours of screen time a day and hours of sleep a night. Test for a significant linear relationship at α = 0.05 and at α = 0.01. Give a P-value range.</p>",
        "check": "The two α levels give different decisions.",
        "hint": "d.f. = 12. 1 − (−0.588)² = 0.6543.",
        "solution": ans(
            "H₀: ρ = 0, H₁: ρ ≠ 0.",
            "<em>t</em> = −0.588 √(12 ÷ 0.6543) = −0.588 √18.34 = −0.588 × 4.283 = <strong>−2.518</strong>.",
            "d.f. = 12, two tails: critical values ±2.179 at α = 0.05 and ±3.055 at α = 0.01.",
            "α = 0.05: −2.518 is past −2.179, so reject H₀. There is a significant negative linear relationship.",
            "α = 0.01: −2.518 is not past −3.055, so do not reject H₀.",
            "P-value: in row 12, 2.518 is between 2.179 (two tails 0.05) and 2.681 (two tails 0.02), so <strong>0.02 &lt; P &lt; 0.05</strong>. That's consistent with both decisions."),
    },
    {
        "title": "Quick decisions with Table I",
        "concept": "Significant when |r| is bigger than Table I's value for your n and α.",
        "task": """<p>Use Table I to decide whether each correlation is significant.</p>
          <ol type="a">
            <li><em>r</em> = 0.70, <em>n</em> = 8, α = 0.05</li>
            <li><em>r</em> = −0.80, <em>n</em> = 10, α = 0.01</li>
            <li><em>r</em> = 0.40, <em>n</em> = 30, α = 0.05</li>
            <li><em>r</em> = 0.85, <em>n</em> = 5, α = 0.05</li>
          </ol>""",
        "check": "The two weakest-looking correlations aren't the two that fail.",
        "hint": "Compare the absolute value of r. The critical values are 0.707, 0.765, 0.361 and 0.878.",
        "solution": ans(
            "(a) 0.70 &lt; 0.707. <strong>Not significant</strong>, though only just.",
            "(b) |−0.80| = 0.80 &gt; 0.765. <strong>Significant</strong> (a negative relationship).",
            "(c) 0.40 &gt; 0.361. <strong>Significant</strong>.",
            "(d) 0.85 &lt; 0.878. <strong>Not significant</strong>.",
            "The lesson: sample size matters. A modest <em>r</em> = 0.40 is significant with 30 pairs, while a large <em>r</em> = 0.85 isn't with only 5."),
    },
    {
        "title": "Real data: does money buy wins?",
        "concept": "Same test, real data: the answer can change from one season to the next.",
        "data": figure("payroll.png", "Two scatter plots of team wins against payroll in millions of dollars, 30 teams each. The 2015 plot is a loose cloud with only a slight upward tilt. The 2016 plot tilts upward more clearly.",
                       "Each point is one MLB team: the total of its players' salaries listed in the Lahman Baseball Database, and its wins that season."),
        "task": f"<p>For the 30 teams, the correlation between payroll and wins was <em>r</em> = {R15:.3f} in 2015 and <em>r</em> = {R16:.3f} in 2016. At α = 0.05, test each season for a significant linear relationship, using the t test. Check your answer with Table I.</p>",
        "check": "One season is significant and one isn't.",
        "hint": "n = 30, so d.f. = 28 and the critical values are ±2.048. Table I: 0.361.",
        "note": "Thirty teams is every team, not a random sample. Treat each season as one sample of what payroll and wins look like, and the test asks whether the pattern is stronger than chance alone would give.",
        "note_label": "About the data",
        "solution": ans(
            "H₀: ρ = 0, H₁: ρ ≠ 0. d.f. = 28, critical values ±2.048.",
            f"<strong>2015:</strong> <em>t</em> = {R15:.3f} √(28 ÷ (1 − {R15:.3f}²)) = 1.302. 1.302 &lt; 2.048, so do not reject H₀. No significant linear relationship. (Table I: {R15:.3f} &lt; 0.361. P &gt; 0.20.)",
            f"<strong>2016:</strong> <em>t</em> = {R16:.3f} √(28 ÷ (1 − {R16:.3f}²)) = 4.361. 4.361 &gt; 2.048, so reject H₀. There is a significant positive linear relationship. (Table I: {R16:.3f} &gt; 0.361. P &lt; 0.01.)",
            "So money helps, but it's far from a guarantee: in 2015 the biggest payroll (the Dodgers, $215.8 million) won 92 games, and in 2016 the biggest payroll (the Yankees, $223.0 million) won 84. And even a significant correlation wouldn't prove that spending causes winning. Winning teams also earn more and can afford to spend more (reverse cause)."),
    },
    {
        "title": "Lurking variables",
        "concept": "A strong correlation can come from a third variable driving both.",
        "task": """<ol type="a">
            <li>Over one summer, a beach town finds a strong positive correlation between daily ice-cream sales and daily rescues by lifeguards. Should the town limit ice-cream sales to cut down on rescues? Explain.</li>
            <li>Among elementary-school students, shoe size and reading score have a strong positive correlation. Name a lurking variable.</li>
            <li>A survey finds a significant positive correlation between hours of sleep and GPA among college students. Give one explanation other than "more sleep raises GPA."</li>
          </ol>""",
        "check": "None of the three correlations shows that x causes y.",
        "hint": "For each, ask: what else changes along with both variables?",
        "solution": ans(
            "(a) No. Hot weather is a lurking variable: on hot days more people buy ice cream <em>and</em> more people swim. Banning ice cream wouldn't change the number of swimmers.",
            "(b) <strong>Age</strong> (or grade level). Older children have bigger feet and also read better.",
            "(c) Reverse cause: students who keep up with their work may not have to stay up late. Or a lurking variable such as working a job, which could cut both sleep and study time. Only an experiment could show that sleep itself raises GPA."),
    },
    {
        "title": "When r = 0 isn't the whole story",
        "concept": "r measures straight-line relationships only. Always look at the scatter plot.",
        "data": "<p class=\"muted\">A driver measures fuel efficiency at five steady speeds:</p>\n          "
                + data_table_html(SPEEDS, MPG, "Speed, mph (x)", "Miles per gallon (y)"),
        "task": "<p>(a) Compute <em>r</em>. (b) A classmate concludes, \"Speed has no effect on fuel efficiency.\" Sketch the scatter plot and explain why the classmate is wrong.</p>",
        "check": "r comes out exactly 0.",
        "hint": "Σx = 250, Σy = 134, Σxy = 6,700. Look at the numerator first.",
        "solution": ans(
            "(a) nΣxy − (Σx)(Σy) = 5(6,700) − (250)(134) = 33,500 − 33,500 = 0. So <em>r</em> = 0, no matter what the denominator is.",
            "(b) The scatter plot is an upside-down U: mileage rises from 24 to 30 mpg as speed goes from 30 to 50 mph, then falls back to 24 at 70 mph. Speed clearly affects mileage; the relationship just isn't a straight line, so <em>r</em> can't see it. <em>r</em> = 0 means no <em>linear</em> relationship, not no relationship."),
    },
]

LEDE = ("Measure how two variables move together. Covers scatter plots, computing r by hand, testing whether r is significant "
        "with the t test and Table I, why correlation isn't causation, and the TI-84 LinRegTTest. Includes real MLB payroll and win data.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_shapes()
    fig_example()
    fig_match()
    fig_payroll()
    render_section(HERE, 1, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="50–60")


if __name__ == "__main__":
    main()

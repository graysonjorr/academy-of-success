"""Builds Maisa Statistics 10.2, Regression: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/:
  - notes §6 and Q7: run differential (runs scored − runs allowed) and wins for all 300 team-seasons, 2010–2019
  - Q6: a random sample (fixed seed) of 8 teams from the 2019 season
  - Q8: 2016 team payrolls (total listed salaries, Salaries.csv) and wins
Every number on the page is computed here and asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-10/section-2/build.py
"""
import math
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch10 import (BLUE, DATA, TABLE_I, data_table_html, figure, line_exact, line_of, plt, r_exact,  # noqa: E402
                  r_of, render_section, save, scatter, sums, t_p_exact)

IMG = HERE / "img"

# ---------------------------------------------------------------- data
HOURS, SCORES = [1, 2, 4, 5, 7, 8], [62, 68, 71, 80, 83, 90]          # same as the 10.1 example
TEMPS, COFFEES = [60, 65, 72, 78, 85], [21, 30, 33, 41, 45]           # same as 10.1 Q3

teams = pd.read_csv(DATA / "lahman" / "Teams.csv")
teams["RD"] = teams["R"] - teams["RA"]
DECADE = teams[teams.yearID.between(2010, 2019)]
SAMPLE = teams[teams.yearID == 2019].sample(8, random_state=1)
SX, SY, SNAMES = list(SAMPLE.RD), list(SAMPLE.W), list(SAMPLE.name)

salaries = pd.read_csv(DATA / "lahman" / "Salaries.csv")
payroll = salaries.groupby(["yearID", "teamID"])["salary"].sum().reset_index()
PAY16 = teams.merge(payroll, on=["yearID", "teamID"]).query("yearID == 2016")
PX, PY = list(PAY16.salary / 1e6), list(PAY16.W)


def calc_screen():
    """What LinRegTTest shows for the 2016 payroll data (unrounded r, as the calculator works)."""
    a, b = line_exact(PX, PY)
    r = r_exact(PX, PY)
    n = len(PX)
    t = r * math.sqrt((n - 2) / (1 - r * r))
    s = math.sqrt(sum((y - (a + b * x)) ** 2 for x, y in zip(PX, PY)) / (n - 2))
    return dict(t=t, p=t_p_exact(t, n - 2, "two"), df=n - 2, a=a, b=b, s=s, r2=r * r, r=r)


SCREEN = calc_screen()


def numbers():
    # notes example
    assert 6 * 2183 - 27 * 454 == 840 and 6 * 159 - 27 ** 2 == 225 and 454 * 159 - 27 * 2183 == 13245
    assert line_of(HOURS, SCORES) == (58.867, 3.733)
    a, b = line_exact(HOURS, SCORES)
    assert round(sum(SCORES) / 6 - b * 27 / 6, 3) == 58.867 and round(sum(SCORES) / 6, 3) == 75.667
    assert round(58.867 + 3.733 * 6, 3) == 81.265 and round(a + b * 6, 2) == 81.27   # by hand / calculator Y1(6)
    assert round(58.867 + 3.733 * 15, 1) == 114.9 and min(HOURS) == 1 and max(HOURS) == 8
    assert round(r_exact(HOURS, SCORES) ** 2, 3) == 0.958 and round(0.979 ** 2, 3) == 0.958
    # Q1 car values
    assert round(24.8 - 1.9 * 5, 1) == 15.3
    # Q2 iced coffee
    assert 5 * 12609 - 360 * 170 == 1845 and 5 * 26318 - 360 ** 2 == 1990 and 170 * 26318 - 360 * 12609 == -65180
    assert line_of(TEMPS, COFFEES) == (-32.754, 0.927)
    assert round(-32.754 + 0.927 * 80, 3) == 41.406
    # Q3 residuals on the notes line
    assert round(58.867 + 3.733 * 5, 3) == 77.532 and round(80 - 77.532, 2) == 2.47
    assert round(58.867 + 3.733 * 4, 3) == 73.799 and round(71 - 73.799, 2) == -2.80
    res = sorted(((abs(y - (a + b * x)), x) for x, y in zip(HOURS, SCORES)), reverse=True)
    assert {res[0][1], res[1][1]} == {4, 5}, res          # "the two longest orange segments"
    # Q4: r = 0.42 with n = 12 isn't significant; r = 0.71 with n = 20 is
    assert TABLE_I[12][0] == 0.576 and TABLE_I[20][0] == 0.444
    # Q5
    assert round(0.80 ** 2, 2) == 0.64 and round(0.81 ** .5, 1) == 0.9
    # Q6 real sample
    assert SNAMES == ["Chicago Cubs", "Miami Marlins", "Oakland Athletics", "Colorado Rockies", "Toronto Blue Jays",
                      "Los Angeles Dodgers", "San Diego Padres", "Cleveland Indians"], SNAMES
    assert sums(SX, SY) == dict(n=8, sx=122, sy=645, sxy=29449, sxx=197938, syy=54029)
    assert 8 * 29449 - 122 * 645 == 156902 and 8 * 197938 - 122 ** 2 == 1568620 and 645 * 197938 - 122 * 29449 == 124077232
    assert line_of(SX, SY) == (79.100, 0.100) and r_of(SX, SY) == 0.984
    assert round(79.1 + 0.1 * 100, 1) == 89.1
    # notes §6 and Q7: the decade
    assert len(DECADE) == 300 and line_of(list(DECADE.RD), list(DECADE.W)) == (80.987, 0.099)
    assert r_of(list(DECADE.RD), list(DECADE.W)) == 0.943 and round(0.943 ** 2, 3) == 0.889
    assert DECADE.RD.min() == -333 and DECADE.RD.max() == 280 and DECADE.W.min() == 47 and DECADE.W.max() == 108
    assert round(80.987 + 0.099 * 1000, 1) == 180.0 and round(80.987 + 0.099 * -150, 1) == 66.1
    # Q8 calculator screen
    sc = SCREEN
    assert (round(sc["a"], 3), round(sc["b"], 3), round(sc["r"], 3), round(sc["r2"], 3)) == (62.703, 0.146, 0.636, 0.405)
    assert round(sc["t"], 3) == 4.364 and round(sc["p"], 6) == 0.000157 and round(sc["s"], 3) == 8.376
    assert round(62.703 + 0.146 * 150, 1) == 84.6 and round(min(PX), 1) == 57.1 and round(max(PX), 1) == 223.0


# ---------------------------------------------------------------- figures
def fig_residuals():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    scatter(ax, HOURS, SCORES, line=line_exact(HOURS, SCORES), residuals=True, s=44,
            xlabel="Hours studied (x)", ylabel="Exam score (y)", title="y′ = 58.867 + 3.733x, with residuals")
    ax.set_xlim(0, 9)
    ax.set_ylim(55, 95)
    ax.annotate("residual = y − y′", (5, 79), xytext=(5.4, 64), color="#d9822b", fontsize=8.5,
                arrowprops=dict(arrowstyle="-", color="#d9822b", lw=.8))
    save(fig, IMG / "residuals.png")


def fig_decade():
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    scatter(ax, DECADE.RD, DECADE.W, line=line_exact(list(DECADE.RD), list(DECADE.W)), s=14, alpha=.55,
            xlabel="Run differential (runs scored − runs allowed)", ylabel="Wins",
            title="Every MLB team, 2010–2019 (300 team-seasons)")
    ax.axvline(0, color="#c3c2b7", lw=.8, zorder=1)
    ax.annotate("W′ = 80.987 + 0.099x", (200, 80.987 + 0.099 * 200), xytext=(95, 56), color=BLUE, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=.8))
    save(fig, IMG / "decade.png")


# ---------------------------------------------------------------- page
NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#line">The regression line</a><a href="#formulas">Finding a and b</a><a href="#interpret">Slope and intercept</a><a href="#predict">Predictions</a><a href="#r2">r²</a><a href="#real">Real data</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="line">1. The regression line</h2>
      <p>In 10.1 you measured <em>whether</em> two variables have a linear relationship. When the relationship is significant, you can go further and draw the line that best fits the points, then use it to <strong>predict <em>y</em> from <em>x</em></strong>. That line is the <strong>regression line</strong> (or line of best fit):</p>
      <p class="pull">y′ = a + bx</p>
      <ul>
        <li><em>y</em>′ (read "y prime") is the <strong>predicted</strong> value of <em>y</em>.</li>
        <li><em>b</em> is the <strong>slope</strong>: how much <em>y</em>′ changes when <em>x</em> goes up by 1.</li>
        <li><em>a</em> is the <strong><em>y</em>-intercept</strong>: the value of <em>y</em>′ when <em>x</em> = 0.</li>
      </ul>
      <p>No line goes through every point. The vertical gap between a point and the line is a <strong>residual</strong>: residual = <em>y</em> − <em>y</em>′. A point above the line has a positive residual; a point below has a negative one.</p>
      {figure("residuals.png", "The six study-time points with the regression line through them. Short orange vertical segments join each point to the line.", "Each orange segment is a residual. The regression line makes the sum of their squares as small as possible.")}
      <p>Out of all possible lines, the regression line is the one that makes <strong>the sum of the squared residuals as small as possible</strong>. That's why it's also called the <strong>least-squares line</strong>.</p>

      <h2 id="formulas">2. Finding a and b</h2>
      <p>Use the same column sums as for <em>r</em>:</p>
      <p class="pull">b = [nΣxy − (Σx)(Σy)] ÷ [nΣx² − (Σx)²]</p>
      <p class="pull">a = [(Σy)(Σx²) − (Σx)(Σxy)] ÷ [nΣx² − (Σx)²]</p>
      <p>Both have the same denominator, and the numerator of <em>b</em> is the numerator of <em>r</em>. If you've already computed <em>r</em>, you have most of the work done.</p>
      <p><strong>Example.</strong> The study-time data from 10.1: <em>n</em> = 6, Σx = 27, Σy = 454, Σxy = 2,183, Σx² = 159.</p>
      <ul>
        <li>Denominator: 6(159) − 27² = <strong>225</strong> (same as in 10.1).</li>
        <li><em>b</em> = [6(2,183) − (27)(454)] ÷ 225 = 840 ÷ 225 = <strong>3.733</strong></li>
        <li><em>a</em> = [(454)(159) − (27)(2,183)] ÷ 225 = (72,186 − 58,941) ÷ 225 = 13,245 ÷ 225 = <strong>58.867</strong></li>
      </ul>
      <p>The regression line is <strong><em>y</em>′ = 58.867 + 3.733<em>x</em></strong>.</p>
      <p class="note"><span class="label">Shortcut</span> The regression line always passes through the point (x̄, ȳ). So you can also find <em>a</em> = ȳ − <em>b</em>x̄ = 75.667 − 3.7333(4.5) = 58.867. If you use the shortcut, keep <em>b</em> unrounded, or your <em>a</em> may be off in the last digit.</p>
      <p>The slope <em>b</em> always has the same sign as <em>r</em>: a positive relationship gives an uphill line, a negative one a downhill line.</p>

      <h2 id="interpret">3. Interpreting the slope and intercept</h2>
      <p>Always say what they mean in context, with units:</p>
      <ul>
        <li><strong>Slope:</strong> "For each additional hour studied, the predicted exam score goes up by about 3.7 points."</li>
        <li><strong>Intercept:</strong> "A student who studies 0 hours has a predicted score of about 58.9."</li>
      </ul>
      <p>The intercept only makes sense if <em>x</em> = 0 is a realistic value inside your data. Often it isn't (a car with 0 miles per gallon, a person 0 inches tall), and then the intercept is just where the line crosses the axis, with no real meaning.</p>

      <h2 id="predict">4. Making predictions</h2>
      <p>To predict, substitute <em>x</em> into the equation. For a student who studies 6 hours: <em>y</em>′ = 58.867 + 3.733(6) = 81.265, so about <strong>81.3 points</strong>. Read it as the predicted <em>average</em> score for students who study 6 hours; individual students will score above or below it.</p>
      <p>Three rules before you predict:</p>
      <ol>
        <li><strong>Only use the line if <em>r</em> is significant.</strong> If it isn't, the line is no better than chance, and the best prediction for any <em>x</em> is just ȳ, the mean of the <em>y</em> values.</li>
        <li><strong>Stay inside the range of the <em>x</em> data.</strong> Predicting outside it is <strong>extrapolation</strong>: the pattern may not continue. The study data runs from 1 to 8 hours. The line predicts 58.867 + 3.733(15) ≈ 114.9 for 15 hours, which is impossible on a 100-point exam.</li>
        <li><strong>Predict <em>y</em> from <em>x</em>, not the other way round.</strong> The line for predicting <em>x</em> from <em>y</em> is a different line.</li>
      </ol>

      <h2 id="r2">5. The coefficient of determination, r²</h2>
      <p>Square the correlation coefficient and you get <strong>r²</strong>, the <strong>coefficient of determination</strong>. It's the <strong>proportion of the variation in <em>y</em> that is explained by the regression line</strong> (that is, by the linear relationship with <em>x</em>).</p>
      <p>For the study data, <em>r</em>² = 0.979² = <strong>0.958</strong>. About 95.8% of the variation in exam scores is explained by the linear relationship with study time. The other 4.2%, 1 − <em>r</em>², is due to other things: sleep, prior knowledge, luck.</p>
      <ul>
        <li><em>r</em>² is always between 0 and 1, and it's often given as a percent.</li>
        <li>It loses the sign: <em>r</em> = 0.8 and <em>r</em> = −0.8 both give <em>r</em>² = 0.64. To get <em>r</em> back from <em>r</em>², take the square root and use the sign of the slope.</li>
      </ul>

      <h2 id="real">6. Real data: runs and wins</h2>
      <p>A team's <strong>run differential</strong> is runs scored minus runs allowed over a season. Here are all 300 team-seasons from 2010 to 2019:</p>
      {figure("decade.png", "Scatter plot of 300 teams' wins against run differential. The points form a tight band rising from about 50 wins at minus 300 runs to about 105 wins at plus 280 runs, with the regression line through them.", "Source: Lahman Baseball Database.")}
      <p>Here <em>r</em> = 0.943 and the regression line is <strong>W′ = 80.987 + 0.099<em>x</em></strong>.</p>
      <ul>
        <li><strong>Slope:</strong> each extra run of differential is worth about 0.099 wins. Put another way, about <strong>10 extra runs ≈ 1 extra win</strong>, a well-known rule of thumb in baseball.</li>
        <li><strong>Intercept:</strong> a team that scores exactly as many runs as it allows is predicted to win about 81 games, which is half of a 162-game season. Here the intercept makes real sense, because <em>x</em> = 0 is right in the middle of the data.</li>
        <li><strong><em>r</em>² = 0.943² = 0.889:</strong> about 89% of the variation in wins is explained by run differential. The rest is things like how teams do in close games.</li>
      </ul>

      <h2 id="calc">7. On the TI-84</h2>
      <p>Enter <em>x</em> in L1 and <em>y</em> in L2.</p>
      <ul>
        <li><strong>Find the line:</strong> <code>STAT</code> → <code>CALC</code> → <code>8:LinReg(a+bx)</code>. Xlist L1, Ylist L2, and for Store RegEQ press <code>VARS</code> → <code>Y-VARS</code> → <code>1:Function</code> → <code>1:Y1</code>. Then <strong>Calculate</strong>. It shows <em>a</em>, <em>b</em>, <em>r</em>² and <em>r</em>.</li>
        <li><strong>Predict:</strong> on the home screen, type <code>Y1(6)</code> (Y1 from <code>VARS</code> → <code>Y-VARS</code> → <code>1:Function</code>) and press <code>ENTER</code>. For the study data it gives 81.27. It uses the unrounded <em>a</em> and <em>b</em>, so the last digit can differ from yours.</li>
        <li><strong>See it:</strong> turn on Plot1 (<code>2nd</code> <code>Y=</code>) as a scatter plot of L1 and L2, then <code>ZOOM</code> → <code>9:ZoomStat</code>. The line from Y1 is drawn through the points.</li>
      </ul>
      <p>LinRegTTest (10.1) shows the same <em>a</em> and <em>b</em>, plus the test of whether the relationship is significant, so it gives you everything in one screen.</p>
    </section>
"""


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


SAMPLE_TABLE = data_table_html(SX, SY, "Run diff. (x)", "Wins (y)",
                               labels=["Cubs", "Marlins", "Athletics", "Rockies", "Blue Jays", "Dodgers", "Padres", "Indians"])
sc = SCREEN
SCREEN_HTML = f"""<pre><code>LinRegTTest
 y=a+bx
 β≠0 and ρ≠0
 t={sc['t']:.3f}
 p={sc['p']:.6f}
 df={sc['df']}
 a={sc['a']:.3f}
 b={sc['b']:.3f}
 s={sc['s']:.3f}
 r²={sc['r2']:.3f}
 r={sc['r']:.3f}</code></pre>"""

QUESTIONS = [
    {
        "title": "Read a regression line",
        "concept": "The slope is the change in y′ for each 1-unit increase in x; the intercept is y′ when x = 0.",
        "task": "<p>For used cars of one model, the regression line for predicting value (thousands of dollars) from age (years) is <em>y</em>′ = 24.8 − 1.9<em>x</em>. The cars in the data are 1 to 10 years old, and <em>r</em> is significant.</p><ol type=\"a\"><li>Interpret the slope.</li><li>Interpret the intercept. Is it meaningful here?</li><li>Predict the value of a 5-year-old car.</li></ol>",
        "check": "The predicted value is between $15,000 and $16,000.",
        "hint": "The slope is −1.9 and the units are thousands of dollars per year.",
        "solution": ans(
            "(a) For each additional year of age, the predicted value goes <strong>down</strong> by about $1,900.",
            "(b) A car 0 years old (brand new) has a predicted value of $24,800. That's roughly meaningful (a new car is just outside the 1–10 year range), but treat it with care since it's a slight extrapolation.",
            "(c) <em>y</em>′ = 24.8 − 1.9(5) = 15.3, so about <strong>$15,300</strong>."),
    },
    {
        "title": "Find the line by hand",
        "concept": "b and a share the denominator nΣx² − (Σx)².",
        "data": "<p class=\"muted\">The iced-coffee data from 10.1 Q3:</p>\n          " + data_table_html(TEMPS, COFFEES, "Temp (x)", "Iced coffees (y)"),
        "task": "<p>Σx = 360, Σy = 170, Σxy = 12,609, Σx² = 26,318. (a) Find the regression line. (b) Predict sales on an 80°F day. (c) What does the intercept say, and does it make sense?</p>",
        "check": "The slope is a little under 1, and the intercept is negative.",
        "hint": "The denominator is 5(26,318) − 360² = 1,990.",
        "solution": ans(
            "(a) <em>b</em> = [5(12,609) − (360)(170)] ÷ 1,990 = 1,845 ÷ 1,990 = <strong>0.927</strong>.",
            "<em>a</em> = [(170)(26,318) − (360)(12,609)] ÷ 1,990 = (4,474,060 − 4,539,240) ÷ 1,990 = −65,180 ÷ 1,990 = <strong>−32.754</strong>.",
            "<em>y</em>′ = −32.754 + 0.927<em>x</em>. (Check: the line passes through (x̄, ȳ) = (72, 34): −32.754 + 0.927 × 72 ≈ 34.0.)",
            "(b) <em>y</em>′ = −32.754 + 0.927(80) = 41.406, so about <strong>41 iced coffees</strong>. 80°F is inside the data's range (60 to 85°F), and 10.1 Q3 showed <em>r</em> is significant, so the prediction is reasonable.",
            "(c) At 0°F the line predicts about −33 iced coffees, which is impossible. 0°F is far outside the data, so the intercept has no real meaning. It's just where the line crosses the axis."),
    },
    {
        "title": "Residuals",
        "concept": "residual = y − y′. Positive means the point is above the line.",
        "task": "<p>Use the study-time line from the notes, <em>y</em>′ = 58.867 + 3.733<em>x</em>. Find the residual for (a) the student who studied 5 hours and scored 80 and (b) the student who studied 4 hours and scored 71. Did each do better or worse than the line predicts?</p>",
        "check": "One residual is positive and one is negative, both under 3 in size.",
        "hint": "Find y′ first, then subtract it from the actual y.",
        "solution": ans(
            "(a) <em>y</em>′ = 58.867 + 3.733(5) = 77.532. Residual = 80 − 77.532 = <strong>2.47</strong>. The student scored about 2.5 points <strong>better</strong> than predicted (the point is above the line).",
            "(b) <em>y</em>′ = 58.867 + 3.733(4) = 73.799. Residual = 71 − 73.799 = <strong>−2.80</strong>. The student scored about 2.8 points <strong>worse</strong> than predicted (below the line).",
            "Look back at the residual plot in the notes: these are the two longest orange segments."),
    },
    {
        "title": "Should you use the line?",
        "concept": "Predict with the line only when r is significant and x is inside the data's range. If r isn't significant, predict ȳ.",
        "task": """<p>For each, give the best prediction or explain why you shouldn't make one. Use α = 0.05.</p>
          <ol type="a">
            <li>A random sample of 12 students: hours of sleep (4 to 9) and quiz score. <em>r</em> = 0.42, <em>y</em>′ = 61.2 + 2.4<em>x</em>, and ȳ = 78.5. Predict the score for 7 hours of sleep.</li>
            <li>A random sample of 20 houses with 1,200 to 3,400 square feet. <em>r</em> = 0.71, <em>y</em>′ = 48 + 0.11<em>x</em> (price in thousands). Predict the price of a 2,000-square-foot house.</li>
            <li>The same 20 houses. Predict the price of a 9,000-square-foot mansion.</li>
          </ol>""",
        "check": "Only one of the three uses the regression line.",
        "hint": "Table I: n = 12 needs |r| > 0.576; n = 20 needs |r| > 0.444.",
        "solution": ans(
            "(a) 0.42 &lt; 0.576, so <em>r</em> is not significant. Don't use the line; the best prediction is <strong>ȳ = 78.5</strong>.",
            "(b) 0.71 &gt; 0.444, so <em>r</em> is significant, and 2,000 is inside the range. <em>y</em>′ = 48 + 0.11(2,000) = 268, so about <strong>$268,000</strong>.",
            "(c) Don't predict. 9,000 square feet is far outside the data (1,200 to 3,400). That's extrapolation, and the pattern for ordinary houses may not hold for mansions."),
    },
    {
        "title": "Interpreting r²",
        "concept": "r² is the share of the variation in y explained by the line. r has the same sign as the slope.",
        "task": "<ol type=\"a\"><li>For a group of used cars, <em>r</em> = −0.80 between mileage and price. Find and interpret <em>r</em>².</li><li>A regression of a city's daily electricity use on the day's high temperature has <em>r</em>² = 0.81 and a positive slope. Find <em>r</em>.</li><li>A student says, \"<em>r</em>² = 0.64, so 64% of the cars' prices are correct.\" What's wrong?</li></ol>",
        "check": "In (b), r is 0.9.",
        "hint": "Square in (a). Take the square root in (b), then use the slope's sign.",
        "solution": ans(
            "(a) <em>r</em>² = (−0.80)² = <strong>0.64</strong>. About 64% of the variation in price is explained by the linear relationship with mileage. The other 36% comes from other things (condition, options, location).",
            "(b) √0.81 = 0.9, and the slope is positive, so <strong><em>r</em> = 0.9</strong>.",
            "(c) <em>r</em>² isn't about individual cars being \"correct.\" It describes how much of the overall <em>variation</em> in prices the line accounts for."),
    },
    {
        "title": "Real data: 10 runs = 1 win?",
        "concept": "With real data, the slope often has a story behind it.",
        "data": "<p class=\"muted\">Run differential (runs scored − runs allowed) and wins for a random sample of 8 teams from the 2019 MLB season, from the Lahman Baseball Database:</p>\n          " + SAMPLE_TABLE,
        "task": "<p>The sums are <em>n</em> = 8, Σx = 122, Σy = 645, Σxy = 29,449, Σx² = 197,938, and <em>r</em> = 0.984 (significant). (a) Find the regression line. (b) Interpret the slope and the intercept. (c) Predict the wins of a team with a run differential of +100.</p>",
        "check": "The slope rounds to exactly 0.100.",
        "hint": "Denominator: 8(197,938) − 122² = 1,568,620.",
        "solution": ans(
            "(a) <em>b</em> = [8(29,449) − (122)(645)] ÷ 1,568,620 = 156,902 ÷ 1,568,620 = <strong>0.100</strong>.",
            "<em>a</em> = [(645)(197,938) − (122)(29,449)] ÷ 1,568,620 = 124,077,232 ÷ 1,568,620 = <strong>79.100</strong>. So <em>y</em>′ = 79.100 + 0.100<em>x</em>.",
            "(b) Slope: each extra run of differential adds about 0.1 predicted wins, so <strong>about 10 runs per win</strong>. Intercept: a team that scores as many runs as it allows is predicted to win about 79 games, close to the 81 you'd expect from a .500 team.",
            "(c) <em>y</em>′ = 79.100 + 0.100(100) = <strong>89.1 wins</strong>.",
            "Compare with all 300 team-seasons from 2010 to 2019 (notes §6): W′ = 80.987 + 0.099<em>x</em>. A sample of just 8 teams came very close."),
    },
    {
        "title": "How far can you push the line?",
        "concept": "Outside the range of the data, a regression line can predict nonsense.",
        "task": "<p>Use the 2010–2019 line from the notes, W′ = 80.987 + 0.099<em>x</em>. In that data, run differentials ran from −333 to +280. (a) Predict wins for a team with a run differential of −150. (b) Predict wins for a run differential of +1,000. (c) Explain what went wrong in (b).</p>",
        "check": "One answer is impossible in a 162-game season.",
        "hint": "Just substitute, then think about the length of the season.",
        "solution": ans(
            "(a) W′ = 80.987 + 0.099(−150) = 66.137, so about <strong>66 wins</strong>. −150 is inside the data, so this is a sensible prediction.",
            "(b) W′ = 80.987 + 0.099(1,000) = <strong>180.0 wins</strong>.",
            "(c) A season has only 162 games, so 180 wins is impossible. +1,000 is far outside the data (the best was +280), so this is extrapolation. The straight-line pattern can't continue forever: wins have a ceiling, so the real relationship must bend at the extremes."),
    },
    {
        "title": "Read a calculator screen",
        "concept": "LinRegTTest gives the line, r, r² and the significance test on one screen.",
        "data": "<p class=\"muted\">A student enters the 2016 payroll (millions of $) and wins for all 30 MLB teams from 10.1 Q6 into L1 and L2 and runs LinRegTTest. The screen (rounded):</p>\n          " + SCREEN_HTML,
        "task": "<p>(a) Write the regression line. (b) Is the relationship significant at α = 0.05? (c) Interpret the slope. (d) Predict wins for a $150 million payroll. (e) Interpret <em>r</em>².</p>",
        "check": "The predicted wins are between 84 and 85.",
        "hint": "The slope is in wins per million dollars. For (b), compare p with α.",
        "solution": ans(
            "(a) <em>y</em>′ = 62.703 + 0.146<em>x</em>.",
            f"(b) <em>p</em> = {sc['p']:.6f} &lt; 0.05. Reject H₀: ρ = 0. The relationship is significant. (Matches 10.1 Q6, where <em>t</em> = 4.361 from the rounded <em>r</em>.)",
            "(c) Each extra $1 million in payroll goes with about 0.146 more predicted wins; equivalently, about 1.5 wins per extra $10 million.",
            "(d) <em>y</em>′ = 62.703 + 0.146(150) = 84.603, so about <strong>84.6 wins</strong>. $150 million is inside the data's range ($57.1 to $223.0 million).",
            "(e) <em>r</em>² = 0.405: about 40% of the variation in 2016 wins is explained by payroll. The other 60% is everything else: player development, trades, injuries, luck. Money matters, but it's well under half the story."),
    },
]

LEDE = ("Fit the line that best predicts y from x. Covers the least-squares line, finding a and b by hand, interpreting slope "
        "and intercept, when it's safe to predict, residuals, r², and the TI-84 LinReg. Includes real MLB data showing that about 10 runs make 1 win.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_residuals()
    fig_decade()
    render_section(HERE, 2, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="50–60")


if __name__ == "__main__":
    main()

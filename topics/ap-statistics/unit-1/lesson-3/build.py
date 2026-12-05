"""Builds AP Statistics Lesson 1.3, The normal distribution: baseball edition.

Outputs:
  img/*.png      the histogram with a normal curve, shaded-area sketches and normal probability plots
  index.html     the lesson page

Every number in a check or model answer is computed from the Lahman data in data/lahman/ (or from the
normal model the question states) and asserted in numbers(). Normal areas come from statistics.NormalDist,
which matches the TI-84's normalcdf / invNorm; "by hand" answers round z to 2 decimals, like a z-table.

Covers topic 1.10 (density curves, the empirical rule, z-scores, normal calculations, assessing normality),
notes section 11. Lessons 1.1 and 1.2 cover 1.1–1.9.

Run from anywhere:  python3 topics/ap-statistics/unit-1/lesson-3/build.py   (needs pandas, matplotlib)
"""
import statistics as st
import sys
from pathlib import Path
from statistics import NormalDist

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from unit1 import BLUE, INK, MUTED, ORANGE, SURFACE, _curve, fig, heights, plt, sal16, save, t23, table, teams  # noqa: E402
from lessonkit import render_practice_page  # noqa: E402

IMG = HERE / "img"
KEY = "apstat-1-3"

Z = NormalDist()
H = NormalDist(73.7, 2.3)          # heights of 2010s debuts, rounded from the data
WINS = teams.loc[teams["yearID"].between(1998, 2019), "W"].tolist()
W = NormalDist(81, 11.9)           # team wins 1998–2019, rounded from the data
hr23 = t23["HR"].tolist()
hr27 = teams.loc[teams["yearID"] == 1927, "HR"].tolist()


def ztab(z):
    """Area to the left of z rounded to 2 decimals, as a z-table gives it."""
    return Z.cdf(round(z, 2))


def r4(x):
    return round(x, 4)


def numbers():
    """Every number quoted on the page, checked against the data or the stated model."""
    # the model's parameters come from the data
    assert len(heights) == 2394 and round(st.mean(heights), 1) == 73.7 and round(st.stdev(heights), 1) == 2.3

    # Q2: empirical rule against the data
    m, s = st.mean(heights), st.stdev(heights)
    assert (round(m, 2), round(s, 2)) == (73.66, 2.30)
    assert [round(m + k * s, 2) for k in (-1, 1, -2, 2, -3, 3)] == [71.36, 75.97, 69.06, 78.27, 66.76, 80.57]
    within = [sum(m - k * s <= h <= m + k * s for h in heights) for k in (1, 2, 3)]
    assert within == [1497, 2263, 2386]
    assert [round(100 * c / 2394, 1) for c in within] == [62.5, 94.5, 99.7]
    assert heights.count(76) == 270 and round(100 * (1497 + 270) / 2394, 1) == 73.8
    # Q3 uses the rounded model
    assert [round(73.7 + k * 2.3, 1) for k in (-1, 2)] == [71.4, 78.3]

    # Q4: z-scores
    assert round((66 - 73.7) / 2.3, 2) == -3.35 and round((79 - 73.7) / 2.3, 2) == 2.30

    # Q5: 2023 Braves vs 1927 Yankees
    assert len(hr23) == 30 and (round(st.mean(hr23), 1), round(st.stdev(hr23), 1)) == (195.6, 36.9)
    assert len(hr27) == 16 and (round(st.mean(hr27), 1), round(st.stdev(hr27), 1)) == (57.6, 35.1)
    assert max(hr27) == 158 and teams.loc[(teams["yearID"] == 1927) & (teams["HR"] == 158), "name"].item() == "New York Yankees"
    assert sorted(hr27)[-2] == 109 and round(158 / 109, 2) == 1.45 and round(307 / 249, 2) == 1.23
    assert round((307 - 195.6) / 36.9, 2) == 3.02 and round((158 - 57.6) / 35.1, 2) == 2.86

    # Q6: P(X > 77)
    assert round((77 - 73.7) / 2.3, 2) == 1.43
    assert r4(1 - H.cdf(77)) == 0.0757 and r4(ztab(1.43)) == 0.9236 and r4(1 - ztab(1.43)) == 0.0764

    # Q7: P(72 < X < 75)
    assert (round((72 - 73.7) / 2.3, 2), round((75 - 73.7) / 2.3, 2)) == (-0.74, 0.57)
    assert r4(H.cdf(75) - H.cdf(72)) == 0.4841
    assert (r4(ztab(0.57)), r4(ztab(-0.74))) == (0.7157, 0.2296) and round(0.7157 - 0.2296, 4) == 0.4861
    assert round(H.cdf(75.5) - H.cdf(71.5), 4) == 0.6137

    # Q8: wins model
    assert len(WINS) == 660 and round(st.mean(WINS)) == 81 and round(st.stdev(WINS), 1) == 11.9
    assert round(Z.inv_cdf(0.90), 2) == 1.28 and round(W.inv_cdf(0.90), 2) == 96.25 and round(81 + 1.28 * 11.9, 2) == 96.23
    assert sum(w >= 97 for w in WINS) == 60 and round(100 * 60 / 660, 1) == 9.1
    assert round((100 - 81) / 11.9, 2) == 1.60 and r4(1 - W.cdf(100)) == 0.0552 and r4(1 - ztab(1.60)) == 0.0548
    assert round(660 * (1 - W.cdf(100))) == 36 and sum(w >= 100 for w in WINS) == 31 and round(100 * 31 / 660, 1) == 4.7

    # Q10: a normal model for salaries
    assert round(st.mean(sal16) / 1e6, 2) == 4.40 and round(st.stdev(sal16) / 1e6, 2) == 5.90
    S = NormalDist(4.40, 5.90)
    assert round((0 - 4.40) / 5.90, 2) == -0.75 and r4(S.cdf(0)) == 0.2279 and r4(ztab(-0.75)) == 0.2266
    assert min(sal16) > 0
    m, s = st.mean(sal16), st.stdev(sal16)
    assert round(100 * sum(abs(x - m) <= s for x in sal16) / 853, 1) == 85.8


# ---------------------------------------------------------------------------- figures
def fig_heights_normal():
    counts = {h: heights.count(h) for h in set(heights)}
    xs = sorted(counts)
    f, ax = plt.subplots(figsize=(9, 3.6))
    ax.bar(xs, [100 * counts[x] / 2394 for x in xs], width=1.0, color=BLUE, alpha=0.75, edgecolor=SURFACE, linewidth=1.2)
    grid = np.linspace(64, 84, 400)
    ax.plot(grid, [100 * H.pdf(g) for g in grid], color=INK, linewidth=2)
    ax.text(77.6, 100 * H.pdf(77.6) + 2.2, "normal curve\nN(73.7, 2.3)", fontsize=9, color=INK)
    ax.set_title("Heights of MLB players who debuted 2010–2019 (n = 2,394)")
    ax.set_xlabel("Height (inches)")
    ax.set_ylabel("Percent of players")
    ax.set_xticks(range(64, 85, 2))
    ax.grid(axis="x", visible=False)
    save(f, IMG / "heights-normal.png")


def fig_empirical():
    f, ax = plt.subplots(figsize=(9, 3.2))
    xs, ys = _curve(ax, H)
    m = (xs >= 71.4) & (xs <= 78.3)
    ax.fill_between(xs[m], ys[m], color=BLUE, alpha=0.45, linewidth=0)
    ax.text(74.4, max(ys) * 0.35, "34% + 47.5%\n= 81.5%", ha="center", fontsize=9.5, color=INK)
    ticks = [73.7 + k * 2.3 for k in range(-3, 4)]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:.1f}\n({k:+d} SD)" if k else f"{t:.1f}\n(mean)" for t, k in zip(ticks, range(-3, 4))])
    ax.set_xlabel("Height (inches)")
    ax.set_title("P(71.4 < X < 78.3): from 1 SD below the mean to 2 SD above")
    save(f, IMG / "empirical.png")


def fig_areas():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3))
    for ax, lo, hi, color, title, label in [
        (a1, 77, 90, BLUE, "P(X > 77)", "area = 0.0757"),
        (a2, 72, 75, ORANGE, "P(72 < X < 75)", "area = 0.4841"),
    ]:
        xs, ys = _curve(ax, H)
        m = (xs >= lo) & (xs <= hi)
        ax.fill_between(xs[m], ys[m], color=color, alpha=0.5, linewidth=0)
        ax.set_title(title)
        ax.set_xlabel("Height (inches)")
        ax.text(0.97, 0.9, label, transform=ax.transAxes, ha="right", fontsize=9.5, color=INK)
    a1.set_xticks([73.7, 77])
    a2.set_xticks([72, 73.7, 75])
    f.tight_layout(w_pad=3)
    save(f, IMG / "areas.png")


def qq(ax, xs, color, title, xlabel):
    xs = sorted(xs)
    n = len(xs)
    expected = [Z.inv_cdf((i + 0.5) / n) for i in range(n)]
    ax.scatter(xs, expected, s=7, color=color, alpha=0.6, linewidth=0)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Expected z-score")
    ax.set_yticks(range(-3, 4))


def fig_qq():
    f, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.8))
    qq(a1, heights, BLUE, "A: heights, 2010s debuts (n = 2,394)", "Height (inches)")
    qq(a2, [s / 1e6 for s in sal16], ORANGE, "B: salaries, 2016 (n = 853)", "Salary ($ millions)")
    f.tight_layout(w_pad=3)
    save(f, IMG / "qq.png")


# ---------------------------------------------------------------------------- questions
COUNTS = table(["Height (in)", "Players", "Height (in)", "Players"], [
    [str(a), f"{heights.count(a):,}", str(b) if b else "", f"{heights.count(b):,}" if b else ""]
    for a, b in zip(range(66, 75), [*range(75, 83), None])
])

QUESTIONS = [
    dict(
        title="Density curves and the normal model",
        concept="a **density curve** has total area 1; the area over an interval is the proportion of values in it",
        data=fig("heights-normal.png", "Histogram of player heights in percent, with a smooth bell-shaped normal curve centered at 73.7 inches drawn over it. The bars follow the curve closely.",
                 "The heights from Lesson 1.1, Q7, now in percent, with a normal curve N(73.7, 2.3) drawn on top. The mean of the data is 73.66 inches and the standard deviation 2.30 inches."),
        task="""<p>(a) Explain why a normal curve is a reasonable model for these heights.</p>
          <p>(b) What is the total area under the curve? What would the area under the curve between 72 and 75 inches represent?</p>
          <p>(c) Where are the mean and the median of the normal curve? Why is it N(73.7, 2.3) and not some other pair of numbers?</p>""",
        check="(b) The total area is 1, the same for every density curve.",
        hint="Compare the shape of the histogram to the curve: symmetric? single-peaked? any outliers?",
        solution="""<p>(a) The histogram is roughly symmetric and single-peaked (bell-shaped), with no strong skew or outliers, and the bars follow the curve closely.</p>
          <p>(b) Exactly <strong>1</strong> (100%). The area between 72 and 75 inches would be the model's estimate of the proportion of players between 72 and 75 inches tall.</p>
          <p>(c) Both are at the center, <strong>73.7 inches</strong>: a normal curve is symmetric, so its mean and median are equal. The model uses the data's own mean (73.66, rounded) and standard deviation (2.30), so it's centered and spread out like the data.</p>""",
    ),
    dict(
        title="Check the empirical rule against the data",
        concept="in a normal distribution about **68%, 95% and 99.7%** of values fall within 1, 2 and 3 SD of the mean",
        data=COUNTS + '<p class="muted">The same 2,394 heights. Mean 73.66 inches, standard deviation 2.30 inches.</p>',
        task="""<p>(a) Find the intervals mean ± 1 SD, mean ± 2 SD and mean ± 3 SD.</p>
          <p>(b) Use the table to find the actual percent of players in each interval. (Heights are whole inches, so, for example, "within 1 SD" means the heights from 72 to 75.)</p>
          <p>(c) Do these heights follow the empirical rule? Why might the first percentage be a bit off?</p>""",
        check="Within 2 SD, the data has 94.5%.",
        hint="Within 2 SD is 69.06 to 78.27 inches, so it holds the players from 70 to 78 inches. Add those counts and divide by 2,394.",
        solution="""<p>(a) 1 SD: 73.66 ± 2.30 = 71.36 to 75.97. 2 SD: 69.06 to 78.27. 3 SD: 66.76 to 80.57 inches.</p>
          <p>(b) 72–75 inches: 336 + 359 + 430 + 372 = 1,497, so <strong>62.5%</strong>. 70–78 inches: 1,497 + 120 + 184 + 270 + 140 + 52 = 2,263, so <strong>94.5%</strong>. 67–80 inches: everyone except the 3 at 66, 3 at 81 and 2 at 82, so 2,386, or <strong>99.7%</strong>.</p>
          <p>(c) Yes, closely: 62.5%, 94.5% and 99.7% compared with 68%, 95% and 99.7%. The first is low because heights are recorded in whole inches: the 1-SD interval ends at 75.97, just short of 76, so the 270 players listed at 76 inches fall outside it. Count them and it jumps to 73.8%. Data rounded to whole inches can't match a smooth curve exactly.</p>""",
    ),
    dict(
        title="Use the empirical rule",
        concept="split 68–95–99.7 in half by symmetry: **34%** from the mean to 1 SD, **47.5%** to 2 SD, **49.85%** to 3 SD",
        data='<p>Model the heights of players who debuted 2010–2019 as N(73.7, 2.3).</p>',
        task="""<p>Use the empirical rule (no calculator) to find the percent of players who are:</p>
          <p>(a) taller than 78.3 inches.</p>
          <p>(b) between 71.4 and 78.3 inches.</p>
          <p>(c) shorter than 71.4 inches.</p>
          <p>Sketch and label a normal curve for each.</p>""",
        check="The three answers add up to 100%.",
        hint="Work out how many SDs from the mean each value is first. 78.3 = 73.7 + 2(2.3).",
        solution=fig("empirical.png", "A normal curve with the x-axis labeled from 66.8 to 80.6 inches in steps of one SD; the region from 71.4 (minus 1 SD) to 78.3 (plus 2 SD) is shaded, labeled 34% plus 47.5% equals 81.5%.")
        + """<p>(a) 78.3 is 2 SD above the mean. 95% are within 2 SD, so 5% are outside, half in each tail: <strong>2.5%</strong>.</p>
          <p>(b) 71.4 is 1 SD below. From −1 SD to the mean is 34%; from the mean to +2 SD is 47.5%. Total <strong>81.5%</strong>.</p>
          <p>(c) 50% are below the mean, and 34% are between 71.4 and the mean, so 50% − 34% = <strong>16%</strong>. Check: 2.5% + 81.5% + 16% = 100%.</p>""",
    ),
    dict(
        title="z-scores: how unusual?",
        concept="a **z-score** = (value − mean) / SD: how many standard deviations a value is from the mean",
        data='<p>Heights of players who debuted 2010–2019: mean 73.7 inches, SD 2.3 inches. José Altuve is listed at 66 inches and Aaron Judge at 79 inches.</p>',
        task="""<p>(a) Find the z-score for each player's height.</p>
          <p>(b) Interpret Judge's z-score in context.</p>
          <p>(c) Whose height is more unusual for an MLB player? Explain.</p>""",
        check="One z-score is about −3.35.",
        hint="Altuve: (66 − 73.7) / 2.3. A negative z means below the mean.",
        solution="""<p>(a) Altuve: z = (66 − 73.7) / 2.3 = <strong>−3.35</strong>. Judge: z = (79 − 73.7) / 2.3 = <strong>2.30</strong>.</p>
          <p>(b) Aaron Judge's height is 2.30 standard deviations above the mean height of MLB players who debuted from 2010 to 2019.</p>
          <p>(c) <strong>Altuve's</strong>. His height is 3.35 SDs from the mean, compared with 2.30 for Judge: more than 3 SDs from the mean is very rare (in a normal distribution, 99.7% of values are within 3 SDs). Judge is 5.3 inches above average and Altuve 7.7 inches below, but the z-scores make the comparison in standard units.</p>""",
    ),
    dict(
        title="Compare across eras with z-scores",
        concept="z-scores compare values from **different distributions** fairly",
        data=table(["Team", "Home runs", "That season's teams", "Mean", "SD"],
                   [["2023 Atlanta Braves", "307", "30", "195.6", "36.9"], ["1927 New York Yankees", "158", "16", "57.6", "35.1"]])
        + '<p class="muted">The 1927 Yankees, with Babe Ruth hitting 60 home runs, are often called the greatest lineup ever.</p>',
        task="""<p>(a) Why can't you decide which team was more dominant at hitting home runs by comparing 307 to 158?</p>
          <p>(b) Find each team's z-score.</p>
          <p>(c) Relative to its own season, which team stood out more?</p>""",
        check="Both z-scores are between 2.8 and 3.1.",
        hint="z = (value − that season's mean) / that season's SD.",
        solution="""<p>(a) The game changed. Teams in 2023 hit over three times as many home runs on average (195.6 vs 57.6), so 158 home runs means something very different in 1927 than in 2023. You need to measure each team against its own season.</p>
          <p>(b) Braves: z = (307 − 195.6) / 36.9 = <strong>3.02</strong>. Yankees: z = (158 − 57.6) / 35.1 = <strong>2.86</strong>.</p>
          <p>(c) The <strong>Braves</strong>, narrowly: 3.02 SDs above their season's mean, compared with 2.86 for the Yankees. The two are close, and with only 16 teams the 1927 SD is not very precise, so "about equally dominant" is also a fair conclusion.</p>""",
        note="The 1927 Yankees hit 45% more home runs than the next best team (158 vs 109); the 2023 Braves hit 23% more (307 vs 249). By that measure the Yankees stood out more. Different summaries can tell different stories, which is why you say which one you used. The 1927 distribution is also skewed right, so don't turn these z-scores into percentiles with a normal table.",
        note_label="Another view",
    ),
    dict(
        title="Normal calculations: value → area",
        concept="**normalcdf**(lower, upper, μ, σ) gives the area between two values; follow the four steps",
        data='<p>Model the heights of players who debuted 2010–2019 as N(73.7, 2.3).</p>',
        task="""<p>What proportion of these players are taller than 6 feet 5 inches (77 inches)? Show all four steps: sketch, name the distribution and the area, calculate, and answer in context.</p>""",
        check="The answer is between 7% and 8%.",
        hint="z = (77 − 73.7) / 2.3. Find the area to the *right* of it.",
        solution=fig("areas.png", "Two normal curves of heights. Left: the area to the right of 77 inches is shaded, labeled area = 0.0757. Right: the area between 72 and 75 inches is shaded, labeled area = 0.4841.")
        + """<p><strong>1. Sketch:</strong> the left curve above, with the area to the right of 77 shaded.</p>
          <p><strong>2. Name it:</strong> Let X = height. X ~ N(73.7, 2.3). Find P(X &gt; 77).</p>
          <p><strong>3. Calculate:</strong> z = (77 − 73.7) / 2.3 = 1.43. P(Z &gt; 1.43) = 1 − 0.9236 = 0.0764 from the table, or normalcdf(lower: 77, upper: 1E99, μ: 73.7, σ: 2.3) = <strong>0.0757</strong>.</p>
          <p><strong>4. In context:</strong> About 7.6% of MLB players who debuted 2010–2019 are taller than 6 feet 5 inches.</p>
          <p>Either answer earns full credit: the table answer is slightly different because z was rounded to 2 decimal places.</p>""",
    ),
    dict(
        title="Normal calculations: area between two values",
        concept="for an area **between** two values, give normalcdf both bounds (or subtract two table areas)",
        data='<p>Model the heights of players who debuted 2010–2019 as N(73.7, 2.3).</p>',
        task="""<p>(a) What proportion of players are between 6 feet (72 inches) and 6 feet 3 inches (75 inches) tall? Show your work.</p>
          <p>(b) In Q2 you counted 62.5% of players at 72, 73, 74 or 75 inches. Why doesn't that match your answer to (a)?</p>""",
        check="(a) is a little under one half.",
        hint="Find both z-scores. From a table: (area left of the upper z) − (area left of the lower z).",
        solution="""<p>(a) X ~ N(73.7, 2.3); find P(72 &lt; X &lt; 75). z = (72 − 73.7) / 2.3 = −0.74 and z = (75 − 73.7) / 2.3 = 0.57. Table: 0.7157 − 0.2296 = 0.4861. Calculator: normalcdf(lower: 72, upper: 75, μ: 73.7, σ: 2.3) = <strong>0.4841</strong>. About 48% of these players are between 6 feet and 6 feet 3 inches tall. (The right-hand curve in Q6's sketch shows this area.)</p>
          <p>(b) Heights are recorded to the nearest inch, so a "72" is anyone from 71.5 to 72.5 inches and a "75" anyone from 74.5 to 75.5. The 62.5% covers 71.5 to 75.5 inches, a 4-inch range, while (a) covers only the 3 inches from 72 to 75. normalcdf(71.5, 75.5, 73.7, 2.3) = 0.6137, close to the data's 62.5%.</p>""",
    ),
    dict(
        title="Normal calculations: area → value",
        concept="**invNorm**(area to the left, μ, σ) gives the value at a percentile",
        data='<p>From 1998 to 2019 there were 660 team-seasons (30 teams × 22 seasons). Their win totals are roughly symmetric and single-peaked, with mean 81 and standard deviation 11.9 wins. Model them as N(81, 11.9).</p>',
        task="""<p>(a) How many wins does a team need to be in the top 10% of team-seasons, according to the model?</p>
          <p>(b) What proportion of team-seasons does the model predict will win 100 games or more? In the data, 31 of the 660 did. How well does the model do?</p>""",
        check="(a) The cutoff is just over 96 wins.",
        hint="The top 10% has 90% of the area to its left, so use 0.90 in invNorm, not 0.10.",
        solution="""<p>(a) Let X = wins, X ~ N(81, 11.9). The cutoff has 90% below it. invNorm(area: 0.90, μ: 81, σ: 11.9) = <strong>96.25</strong>. (By hand: z = 1.28, so x = 81 + 1.28(11.9) = 96.23.) Wins are whole numbers, so a team needs <strong>97 wins</strong> to be in the top 10% according to the model. In the data, 60 of the 660 team-seasons (9.1%) had 97 wins or more, close to the 10% the model predicts.</p>
          <p>(b) z = (100 − 81) / 11.9 = 1.60. normalcdf(lower: 100, upper: 1E99, μ: 81, σ: 11.9) = <strong>0.0552</strong> (table: 0.0548). The model predicts about 0.0552 × 660 ≈ 36 team-seasons with 100+ wins; there were actually 31, or 4.7%. The model is close, but slightly overestimates how often teams reach 100 wins.</p>""",
    ),
    dict(
        title="Normal probability plots",
        concept="on a **normal probability plot**, a roughly **straight** line means approximately normal; a **curve** means skew",
        data=fig("qq.png", "Two normal probability plots. A, heights: the points rise in a straight diagonal line, in horizontal steps because heights are whole inches. B, salaries: the points rise steeply at the left then bend sharply and flatten to the right, a strong curve.",
                 "Each point is one player: the actual value (across) against the z-score it would have if the data were exactly normal (up)."),
        task="""<p>(a) Which plot, A or B, shows data that is approximately normal? Explain.</p>
          <p>(b) Describe what the shape of the other plot tells you about its distribution.</p>
          <p>(c) Why are the points in plot A arranged in horizontal steps?</p>""",
        check="Plot B is the salaries from Lesson 1.1, Q8.",
        hint="Ignore the steps in A and look at the overall pattern. In B, compare how fast the points rise on the left vs the right.",
        solution="""<p>(a) <strong>Plot A</strong> (heights). Its points follow a roughly straight line from bottom left to top right, which is what normal data looks like on this plot.</p>
          <p>(b) Plot B (salaries) is strongly <strong>curved</strong>. On the left, the expected z-scores rise steeply while salaries barely change: many players are packed near the minimum. On the right, the points flatten out: salaries stretch far apart while the z-scores hardly rise. That's a long right tail, so the salaries are strongly skewed right and not normal.</p>
          <p>(c) Heights are recorded in whole inches, so hundreds of players share each value, such as 430 players at 74 inches. They form a stack at the same x-value with different expected z-scores. The steps don't mean the data is non-normal: the steps themselves follow a straight line.</p>""",
    ),
    dict(
        title="When the normal model fails",
        concept="normal calculations are only valid if the distribution is **approximately normal**: check first",
        data='<p>The 853 salaries in 2016 have mean $4.40 million and standard deviation $5.90 million. A student models them as N(4.40, 5.90) to answer some questions.</p>',
        task="""<p>(a) Use the student's model to find the proportion of players who earned less than $0.</p>
          <p>(b) What proportion actually earned less than $0? What does this tell you about the model?</p>
          <p>(c) In the data, 85.8% of salaries are within 1 SD of the mean. How does that compare with a normal distribution?</p>
          <p>(d) Give two more pieces of evidence, from earlier questions, that the normal model is not appropriate for salaries.</p>""",
        check="The model says more than a fifth of players earn a negative salary.",
        hint="z = (0 − 4.40) / 5.90. The real minimum salary was $507,500.",
        solution="""<p>(a) z = (0 − 4.40) / 5.90 = −0.75. P(Z &lt; −0.75) = 0.2266, or normalcdf(lower: −1E99, upper: 0, μ: 4.40, σ: 5.90) = <strong>0.2279</strong>. The model says about 23% of players earned less than nothing.</p>
          <p>(b) <strong>0%</strong>: no one can earn a negative salary, and the minimum was $507,500. The model is badly wrong: it is symmetric, so it puts as much area below the mean as above it, while the real salaries are piled up just above the minimum.</p>
          <p>(c) A normal distribution has about 68% within 1 SD; the salaries have 85.8%. The big SD comes from a few huge salaries, so most of the data sits close to the mean while a few values are very far away.</p>
          <p>(d) Any two of: the histogram is strongly skewed right (Lesson 1.1, Q8); the mean ($4.40M) is much bigger than the median ($1.5M) (Lesson 1.2, Q2); there are 70 high outliers (Lesson 1.2, Q7); the normal probability plot is strongly curved (Q9). The mean minus 1 SD is already negative, which a normal model of a variable that can't go below zero can't handle.</p>""",
        note="Always check normality before you use normalcdf or invNorm. With a strongly skewed variable, use the data directly (percentiles, the median and IQR) instead of a normal model.",
        note_label="The habit",
    ),
]

INTRO = """
    <p class="check"><span class="label">Before you start</span> Read the
      <a href="../index.html#normal">Unit 1 notes, section 11: normal distributions</a> (about 15 minutes), and the
      <a href="../index.html#calculator">calculator reference</a> for normalcdf and invNorm. You'll need a calculator with
      those commands, or a standard normal table.</p>

    <section>
      <h2>The data</h2>
      <p>Real data again, from the <a href="https://sabr.org/lahman-database/">Lahman Baseball Database</a>. When a question says "model the heights as N(73.7, 2.3)," that's the normal curve with the same mean and standard deviation as the real heights; Q1 and Q2 check how well it fits.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Questions</th><th>Individuals</th><th>Variable</th></tr></thead>
          <tbody>
            <tr><td>Q1–Q4, Q6, Q7, Q9</td><td>the 2,394 players who debuted 2010–2019</td><td>height</td></tr>
            <tr><td>Q5</td><td>MLB teams in 2023 and in 1927</td><td>home runs</td></tr>
            <tr><td>Q8</td><td>the 660 team-seasons from 1998 to 2019</td><td>wins</td></tr>
            <tr><td>Q9, Q10</td><td>the 853 players paid by an MLB team in 2016</td><td>salary</td></tr>
          </tbody>
        </table>
      </div>
    </section>
"""

AFTER = """
    <section class="prose">
      <h2>Up next</h2>
      <ul>
        <li><strong><a href="../quiz.html">Unit 1 quiz</a>:</strong> 15 multiple-choice questions on the whole unit</li>
        <li><strong>Unit 2: Exploring Two-Variable Data.</strong> Two-way tables, scatterplots, correlation and regression <span class="muted">(coming soon)</span></li>
      </ul>
      <p><a href="../lesson-2/index.html">← Lesson 1.2</a> · <a href="../index.html">Unit 1 notes</a> · <a href="../../index.html">AP Statistics course</a></p>
    </section>
"""


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    for draw in (fig_heights_normal, fig_empirical, fig_areas, fig_qq):
        draw()
    render_practice_page(
        HERE / "index.html",
        key=KEY,
        page_title="Lesson 1.3: The Normal Distribution",
        crumbs=[("ap statistics", "../../index.html"), ("unit 1", "../index.html"), ("lesson 1.3", None)],
        badges=[("AP Statistics", ""), ("Unit 1 · Lesson 1.3", ""), ("Topic 1.10", "")],
        heading_html='Lesson 1.3: <span class="gradient-text">The normal distribution.</span>',
        lede_html="Ten questions on real Major League Baseball data. You'll test a normal model against real heights, use the empirical rule and z-scores, compare the 2023 Braves with the 1927 Yankees, do normal calculations both ways, read normal probability plots, and see what goes wrong when the data isn't normal.",
        stats=[(len(QUESTIONS), "questions"), ("45–60", "minutes"), ("100%", "real data")],
        intro_html=INTRO,
        questions=QUESTIONS,
        after_html=AFTER,
        root="../../../../",
    )
    print(f"All numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'index.html'}")


if __name__ == "__main__":
    main()

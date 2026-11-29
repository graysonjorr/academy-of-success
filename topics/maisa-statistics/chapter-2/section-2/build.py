"""Builds Maisa Statistics 2.2, Histograms, Frequency Polygons, and Ogives: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: 2019 team wins and home runs, heights and birth
months of the players who debuted in 2019 and in 1950–1959, and 2016 player salaries. Every number on the page
is computed here and asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-2/section-2/build.py
"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch2 import (BLUE, DATA, DEBUT19, GRAY, HR19, INK, ORANGE, SAL16, WINS19, ans, figure, grouped,  # noqa: E402
                 grouped_html, histogram, ogive, plt, polygon, render_section, save, style)

IMG = HERE / "img"
WIN_ROWS = grouped(WINS19, 47, 9, 7)
HR_ROWS = grouped(HR19, 146, 24, 7)

SAL_EDGES = np.arange(0, 37.5, 2.5)
SAL_COUNTS = np.histogram(SAL16, bins=SAL_EDGES)[0].tolist()

_p = pd.read_csv(DATA / "lahman" / "People.csv")
_p["debut_year"] = pd.to_datetime(_p["debut"], errors="coerce").dt.year
FIFTIES = _p[_p.debut_year.between(1950, 1959)].dropna(subset=["height"])
GAEDEL = FIFTIES[FIFTIES.height < 60]
H50 = Counter(int(h) for h in FIFTIES.height if h >= 60)
H19 = Counter(int(h) for h in DEBUT19.height)
MONTHS = Counter(int(m) for m in DEBUT19.birthMonth)


def numbers():
    assert [r["f"] for r in WIN_ROWS] == [2, 2, 7, 4, 6, 5, 4]
    assert [r["bhi"] for r in WIN_ROWS] == [55.5, 64.5, 73.5, 82.5, 91.5, 100.5, 109.5]
    assert [r["mid"] for r in WIN_ROWS] == [51, 60, 69, 78, 87, 96, 105]
    assert [round(r["f"] / 30, 2) for r in WIN_ROWS] == [0.07, 0.07, 0.23, 0.13, 0.2, 0.17, 0.13]
    # Q1–Q3 home runs (the 2.1 Q4 table)
    assert [r["f"] for r in HR_ROWS] == [5, 1, 4, 9, 7, 2, 2] and [r["cf"] for r in HR_ROWS] == [5, 6, 10, 19, 26, 28, 30]
    assert [r["mid"] for r in HR_ROWS] == [157.5, 181.5, 205.5, 229.5, 253.5, 277.5, 301.5]
    assert HR_ROWS[0]["blo"] == 145.5 and HR_ROWS[3]["bhi"] == 241.5
    assert [round(r["f"] / 30, 2) for r in HR_ROWS] == [0.17, 0.03, 0.13, 0.3, 0.23, 0.07, 0.07]
    # Q7 reading the wins ogive
    assert WIN_ROWS[2]["cf"] == 11 and WIN_ROWS[4]["cf"] - WIN_ROWS[1]["cf"] == 17
    # salaries
    assert len(SAL16) == 853 and SAL_COUNTS[:3] == [480, 120, 79] and SAL_COUNTS[-1] == 1 and sum(SAL_COUNTS) == 853
    assert round(100 * 480 / 853, 1) == 56.3 and round(SAL16.max(), 1) == 33.0 and round(100 * (SAL16 < 1).mean()) == 43
    assert round(SAL16.min(), 2) == 0.51
    # heights
    assert sum(H19.values()) == 261 and max(H19, key=H19.get) == 74
    assert len(FIFTIES) == 1070 and len(GAEDEL) == 1 and GAEDEL.iloc[0].nameLast == "Gaedel" and int(GAEDEL.iloc[0].height) == 43
    assert GAEDEL.iloc[0].debut_year == 1951 and sum(H50.values()) == 1069 and max(H50, key=H50.get) == 72
    assert round(100 * H50[72] / 1069, 1) == 21.1 and round(100 * H19[74] / 261, 1) == 24.1
    assert round(100 * sum(f for h, f in H50.items() if h >= 75) / 1069, 1) == 17.9
    assert round(100 * sum(f for h, f in H19.items() if h >= 75) / 261, 1) == 31.0
    # months
    assert sum(MONTHS.values()) == 261 and min(MONTHS.values()) == 15 and max(MONTHS.values()) == 30


# ---------------------------------------------------------------- figures
def fig_wins():
    for name, draw in [("wins-hist.png", histogram), ("wins-poly.png", polygon), ("wins-ogive.png", ogive)]:
        fig, ax = plt.subplots(figsize=(6.4, 2.7))
        draw(ax, WIN_ROWS, "Wins (2019)")
        save(fig, IMG / name)


def fig_hr_solutions():
    fig, axes = plt.subplots(1, 3, figsize=(11, 2.8))
    histogram(axes[0], HR_ROWS, "Home runs")
    polygon(axes[1], HR_ROWS, "Home runs")
    ogive(axes[2], HR_ROWS, "Home runs")
    for ax, t in zip(axes, ["Histogram", "Frequency polygon", "Ogive"]):
        ax.set_title(t)
        ax.tick_params(axis="x", labelrotation=60, labelsize=7.5)
    save(fig, IMG / "hr-solutions.png")


def fig_shapes():
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 2.9))
    hs = sorted(H19)
    axes[0].bar(hs, [H19[h] for h in hs], width=1, color=BLUE, edgecolor="white")
    style(axes[0], "Height (in)", "Frequency")
    axes[0].set_title("Heights: bell-shaped")
    axes[1].bar(SAL_EDGES[:-1], SAL_COUNTS, width=2.5, align="edge", color=ORANGE, edgecolor="white")
    style(axes[1], "Salary (millions of $)", "Frequency")
    axes[1].set_title("Salaries: right-skewed")
    ms = range(1, 13)
    axes[2].bar(ms, [MONTHS[m] for m in ms], width=1, color=GRAY, edgecolor="white")
    axes[2].set_xticks(list(ms))
    axes[2].set_xticklabels("JFMAMJJASOND")
    axes[2].set_ylim(0, 40)
    style(axes[2], "Birth month", "Frequency")
    axes[2].set_title("Birth months: roughly uniform")
    save(fig, IMG / "shapes.png")


def fig_salaries():
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    ax.bar(SAL_EDGES[:-1], SAL_COUNTS, width=2.5, align="edge", color=ORANGE, edgecolor="white")
    ax.set_xticks(SAL_EDGES)
    style(ax, "Salary (millions of $)", "Frequency")
    for x, c in zip(SAL_EDGES[:-1], SAL_COUNTS):
        ax.text(x + 1.25, c + 6, str(c), ha="center", fontsize=7.5, color=INK)
    save(fig, IMG / "salaries.png")


def fig_heights_compare():
    hs = list(range(63, 81))
    fig, ax = plt.subplots(figsize=(6.8, 2.9))
    ax.bar([h - .2 for h in hs], [H50[h] / 1069 for h in hs], width=.4, color=GRAY, label="Debuted 1950–1959 (n = 1,069)")
    ax.bar([h + .2 for h in hs], [H19[h] / 261 for h in hs], width=.4, color=BLUE, label="Debuted 2019 (n = 261)")
    ax.set_xticks(hs[::2])
    ax.legend(frameon=False, fontsize=8.5)
    style(ax, "Height (in)", "Relative frequency")
    save(fig, IMG / "heights.png")


# ---------------------------------------------------------------- page
NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#hist">Histogram</a><a href="#poly">Frequency polygon</a><a href="#ogive">Ogive</a><a href="#rel">Relative frequency</a><a href="#shapes">Shapes</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <p>All three graphs in this section are drawn from a grouped frequency distribution. The example is the 2019 wins table from 2.1:</p>
      {grouped_html(WIN_ROWS, ("limits", "boundaries", "mid", "f", "cf"))}

      <h2 id="hist">1. The histogram</h2>
      <p>A <strong>histogram</strong> shows each class as a bar whose height is the class frequency.</p>
      <ul>
        <li>The horizontal axis is marked with the <strong>class boundaries</strong> (46.5, 55.5, 64.5, …), so the bars <strong>touch</strong>. There are no gaps between classes, so there are none between bars.</li>
        <li>The vertical axis shows frequency.</li>
      </ul>
      {figure("wins-hist.png", "Histogram of 2019 wins with seven touching bars at heights 2, 2, 7, 4, 6, 5 and 4, from 46.5 to 109.5 wins.", "")}
      <p>The histogram shows what the table only hinted at: wins were spread widely, with a peak at 65–73 and a second bump at 83–91. In 2019 there was no big cluster of teams around .500.</p>

      <h2 id="poly">2. The frequency polygon</h2>
      <p>A <strong>frequency polygon</strong> plots a point above each <strong>class midpoint</strong> at the height of its frequency, then connects the points with lines.</p>
      <ul>
        <li>Anchor both ends on the horizontal axis at frequency 0: one class width below the first midpoint (51 − 9 = 42) and one above the last (105 + 9 = 114).</li>
        <li>Polygons are handy for comparing two distributions on the same axes, since two lines are easier to read than overlapping bars.</li>
      </ul>
      {figure("wins-poly.png", "Frequency polygon of 2019 wins: points at midpoints 51 to 105 joined by lines, starting and ending at zero at 42 and 114.", "")}

      <h2 id="ogive">3. The ogive</h2>
      <p>An <strong>ogive</strong> (pronounced "oh-jive") is a cumulative frequency graph. It shows how many values are <strong>below</strong> each class boundary.</p>
      <ul>
        <li>Plot the cumulative frequency above each <strong>upper class boundary</strong>, and start at 0 above the first lower boundary (46.5).</li>
        <li>Connect the points. The graph always rises (or stays level), ending at <em>n</em>.</li>
      </ul>
      {figure("wins-ogive.png", "Ogive of 2019 wins rising from 0 at 46.5 to 30 at 109.5, through 2, 4, 11, 15, 21 and 26.", "")}
      <p>Read it like this: above 82.5 the ogive is at 15, so <strong>15 teams won fewer than 82.5 games</strong> (that is, 82 or fewer). Half the league was at or below 82 wins.</p>

      <h2 id="rel">4. Relative frequency graphs</h2>
      <p>Replace each frequency by its <strong>relative frequency</strong>, f ÷ n: the proportion of the data in that class. The graph keeps exactly the same shape; only the vertical scale changes. For the wins, the relative frequencies are 0.07, 0.07, 0.23, 0.13, 0.20, 0.17 and 0.13.</p>
      <p>Relative frequencies are essential when you compare two data sets of <strong>different sizes</strong>: 20 out of 50 and 200 out of 500 are both 0.40.</p>

      <h2 id="shapes">5. Distribution shapes</h2>
      <p>Once the histogram is drawn, describe its <strong>shape</strong>. Three real examples:</p>
      {figure("shapes.png", "Three histograms. Heights of 2019 debut players peak at 74 inches and fall off evenly on both sides. 2016 salaries have a tall bar near zero and a long tail stretching right to 33 million dollars. Birth months of 2019 debut players are roughly level across all twelve months.", "Real data from the Lahman Baseball Database: heights and birth months of the 261 players who debuted in 2019, and the 853 salaries listed for 2016.")}
      <ul>
        <li><strong>Bell-shaped:</strong> a single peak in the middle, tapering evenly on both sides (heights). This is the shape of the normal distribution, Chapter 6.</li>
        <li><strong>Right-skewed</strong> (positively skewed): most values are low, with a long tail to the right (salaries: 43% of players earned under $1 million, while a few earned over $30 million).</li>
        <li><strong>Left-skewed</strong> (negatively skewed): the long tail is on the left, for example scores on a very easy test.</li>
        <li><strong>Uniform:</strong> all classes have about the same frequency (birth months).</li>
        <li><strong>Bimodal:</strong> two peaks, often a sign that two different groups are mixed together.</li>
        <li><strong>J-shaped</strong> and <strong>reverse J-shaped:</strong> frequencies rising (or falling) steadily from one end to the other.</li>
      </ul>
      <p class="note"><span class="label">Remember</span> The skew is named for the side the <strong>tail</strong> is on, not the side where the peak is.</p>

      <h2 id="calc">6. On the TI-84</h2>
      <p>Put the class <strong>midpoints</strong> in L1 and the <strong>frequencies</strong> in L2.</p>
      <ol>
        <li><code>2nd</code> <code>Y=</code> (STAT PLOT) → <code>1:Plot1</code>: turn it On, choose the histogram icon, Xlist L1, Freq L2.</li>
        <li><code>WINDOW</code>: Xmin = first lower boundary (46.5), Xmax = last upper boundary (109.5), <strong>Xscl = class width (9)</strong>, Ymin = 0, Ymax a little above the largest frequency.</li>
        <li><code>GRAPH</code>, then <code>TRACE</code> to read each bar's class and frequency.</li>
      </ol>
      <p>For a frequency polygon choose the line-plot icon instead. If Xscl isn't the class width, the calculator regroups the data into different classes.</p>
    </section>
"""

HR_TABLE = grouped_html(HR_ROWS, ("limits", "boundaries", "mid", "f", "cf"))

QUESTIONS = [
    {
        "title": "Real data: draw the histogram",
        "concept": "Bars over the class boundaries, touching, with height = frequency.",
        "data": "<p class=\"muted\">The 2019 team home-run distribution from 2.1 Q4:</p>\n          " + HR_TABLE,
        "task": "<p>Draw a histogram. What numbers go on the horizontal axis? Describe the shape.</p>",
        "check": "The axis starts at 145.5 and ends at 313.5.",
        "hint": "Use the boundaries, not the limits.",
        "solution": ans(
            "Mark the boundaries 145.5, 169.5, 193.5, 217.5, 241.5, 265.5, 289.5, 313.5, and draw touching bars of heights 5, 1, 4, 9, 7, 2, 2.",
            figure("hr-solutions.png", "Three graphs of 2019 team home runs: a histogram, a frequency polygon and an ogive.", "Histogram, polygon and ogive for Q1–Q3."),
            "Shape: one main peak at 218–265, a smaller group of low-power teams at 146–169, and a short tail of big hitters on the right. Roughly mound-shaped, but not perfectly symmetric."),
    },
    {
        "title": "Draw the frequency polygon",
        "concept": "Points above the midpoints, anchored at 0 one class width beyond each end.",
        "task": "<p>Draw a frequency polygon for the same home-run table. Where do the two anchor points go?</p>",
        "check": "The polygon starts and ends on the axis.",
        "hint": "The width is 24. First midpoint 157.5, last 301.5.",
        "solution": ans(
            "Plot (157.5, 5), (181.5, 1), (205.5, 4), (229.5, 9), (253.5, 7), (277.5, 2), (301.5, 2).",
            "Anchors: 157.5 − 24 = <strong>133.5</strong> and 301.5 + 24 = <strong>325.5</strong>, both at frequency 0. (See the middle graph in Q1's answer.)"),
    },
    {
        "title": "Draw and read the ogive",
        "concept": "Cumulative frequencies above the upper boundaries, starting from 0.",
        "task": "<p>Draw an ogive for the home-run table. Use it to answer: (a) How many teams hit fewer than 241.5 home runs? (b) How many hit more than 265.5?</p>",
        "check": "The answers to (a) and (b) add to less than 30.",
        "hint": "Start at (145.5, 0). Cumulative frequencies: 5, 6, 10, 19, 26, 28, 30.",
        "solution": ans(
            "Plot (145.5, 0), (169.5, 5), (193.5, 6), (217.5, 10), (241.5, 19), (265.5, 26), (289.5, 28), (313.5, 30). (Right-hand graph in Q1's answer.)",
            "(a) <strong>19</strong> teams. (b) 30 − 26 = <strong>4</strong> teams."),
    },
    {
        "title": "Relative frequencies",
        "concept": "Relative frequency = f ÷ n; the graph's shape doesn't change.",
        "task": "<p>Find the relative frequency of each class in the home-run table (to 2 decimal places). What do they add up to? If you drew a relative frequency histogram, how would it differ from the one in Q1?</p>",
        "check": "The largest relative frequency is 0.30.",
        "hint": "Divide each frequency by 30.",
        "solution": ans(
            "0.17, 0.03, 0.13, 0.30, 0.23, 0.07, 0.07. They add to 1.00 (allowing for rounding).",
            "The bars have exactly the same shape; only the numbers on the vertical axis change (0 to 0.30 instead of 0 to 9)."),
    },
    {
        "title": "Predict the shape",
        "concept": "Bell, uniform, right-skewed, left-skewed, bimodal: think about where most values fall and where the tail is.",
        "task": """<p>Predict the shape of a histogram of each.</p>
          <ol type="a">
            <li>Scores on a quiz that almost everyone found easy</li>
            <li>Household incomes in a large city</li>
            <li>The results of rolling a fair die 600 times</li>
            <li>Heights of all the adults at a high school graduation (graduates and their families)</li>
            <li>Weights of 1,000 bags of flour from a machine set to fill 5 pounds</li>
          </ol>""",
        "check": "Each of the five shapes is used once.",
        "hint": "Where's the tail? Are two groups mixed?",
        "solution": ans(
            "(a) Left-skewed: most scores are high, a few low scores make a tail on the left.",
            "(b) Right-skewed: most incomes are moderate, a few very high incomes stretch the tail right.",
            "(c) Uniform: each face comes up about 100 times.",
            "(d) Bimodal: adult women and men have different typical heights, so there may be two peaks.",
            "(e) Bell-shaped: small random errors above and below 5 pounds."),
    },
    {
        "title": "Real data: what a skewed histogram tells you",
        "concept": "A long right tail means a few very large values.",
        "data": figure("salaries.png", "Histogram of 853 MLB salaries in 2016 in classes 2.5 million dollars wide. The first bar, 0 to 2.5 million, has 480 players; the bars shrink steadily to a single player in the 32.5 to 35 million class.", "2016 salaries listed in the Lahman Baseball Database (853 players)."),
        "task": "<p>(a) Describe the shape. (b) What percent of these players earned less than $2.5 million? (c) The lowest salary was $0.51 million. Why can't the distribution have a long tail to the left?</p>",
        "check": "More than half of the players are in the first class.",
        "hint": "480 out of 853.",
        "solution": ans(
            "(a) Strongly right-skewed: a huge first bar and a long tail of high salaries stretching to $33 million.",
            "(b) 480 ÷ 853 = <strong>56.3%</strong>.",
            "(c) There's a floor: MLB has a minimum salary (about $0.5 million in 2016), and no player can earn less. But there's no ceiling, so a few stars stretch the right tail. Variables with a floor and no ceiling (incomes, prices, waiting times) are very often right-skewed."),
    },
    {
        "title": "Read the wins ogive",
        "concept": "An ogive turns \"how many below this boundary?\" into a single reading.",
        "task": "<p>Use the wins ogive in the notes (§3). (a) How many teams won fewer than 73.5 games? (b) How many won between 64.5 and 91.5 games? (c) What percent won more than 100.5 games?</p>",
        "check": "The answer to (b) is more than half the teams.",
        "hint": "(b) is the reading at 91.5 minus the reading at 64.5.",
        "solution": ans(
            "(a) <strong>11</strong>.",
            "(b) 21 − 4 = <strong>17</strong>.",
            "(c) 30 − 26 = 4 teams; 4 ÷ 30 = <strong>13.3%</strong>."),
    },
    {
        "title": "Real data: have players gotten taller?",
        "concept": "To compare groups of different sizes, use relative frequencies.",
        "data": figure("heights.png", "Side-by-side relative frequency bars for heights from 63 to 80 inches. The 1950s players peak at 72 inches; the 2019 players peak at 74 inches, and the 2019 bars are shifted to the right overall.", "Heights of players who debuted in 1950–1959 (1,069 players) and in 2019 (261), Lahman Baseball Database."),
        "task": "<p>(a) Why does the graph use relative frequency instead of frequency? (b) Compare the two distributions. (c) 21.1% of the 1950s players were 72 inches tall, and 24.1% of the 2019 players were 74 inches. 17.9% of the 1950s players were 75 inches or taller, compared with 31.0% in 2019. What do these numbers say?</p>",
        "check": "The peak moved by 2 inches.",
        "hint": "There are about 4 times as many 1950s players.",
        "solution": ans(
            "(a) There are 1,069 players from the 1950s but only 261 from 2019. With raw frequencies, the 1950s bars would be about 4 times taller just because there are more players, which would hide the comparison.",
            "(b) Both are roughly bell-shaped, but the 2019 distribution is shifted about 2 inches to the right: its peak is at 74 inches instead of 72.",
            "(c) Players have gotten taller: the share of players 6′3″ or taller nearly doubled, from 17.9% to 31.0%.",
            "(One 1950s player isn't on the graph: Eddie Gaedel, listed at 43 inches, who batted once in 1951 as a publicity stunt. An outlier like that is worth noticing, and here, worth leaving out of the picture.)"),
    },
]

LEDE = ("Turn a frequency distribution into a picture: histograms, frequency polygons, ogives and relative frequency graphs, "
        "plus how to describe a distribution's shape. With real MLB wins, home runs, heights and salaries.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_wins()
    fig_hr_solutions()
    fig_shapes()
    fig_salaries()
    fig_heights_compare()
    render_section(HERE, 2, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="45–55")


if __name__ == "__main__":
    main()

"""Builds Maisa Statistics 2.3, Other Types of Graphs: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: birth countries and batting sides of the 261
players who debuted in 2019, 2019 team wins by league, and league-wide home runs per team per game,
1950–2019. Every number on the page is computed here and asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-2/section-3/build.py
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch2 import (BLUE, DEBUT19, GRAY, HR_PER_GAME, INK, MUTED, ORANGE, SURFACE, TEAMS19, WINS19, ans,  # noqa: E402
                 categorical, figure, plt, render_section, save, style)

IMG = HERE / "img"
COUNTRY_NAMES = {"D.R.": "Dominican Rep.", "CAN": "Canada", "P.R.": "Puerto Rico"}
COUNTRIES = [(COUNTRY_NAMES.get(k, k), f) for k, f in categorical(DEBUT19.birthCountry, other_below=5)]
BATS = categorical(DEBUT19.bats, order=["R", "L", "B"])
AL = sorted(int(w) for w in TEAMS19[TEAMS19.lgID == "AL"].W)
NL = sorted(int(w) for w in TEAMS19[TEAMS19.lgID == "NL"].W)
SIBLINGS = [1, 2, 0, 1, 3, 1, 2, 2, 0, 1, 4, 1, 2, 1, 0, 3, 1, 2, 1, 1]          # same as 2.1 Q6
COMPLAINTS = [("Long wait", 42), ("Wrong order", 27), ("Price", 15), ("Rude staff", 9), ("Cleanliness", 7)]


def stems(values):
    d = defaultdict(list)
    for v in sorted(values):
        d[v // 10].append(v % 10)
    return d


def stem_text(values, lo, hi):
    d = stems(values)
    return "\n".join(f"{s:>3} | {' '.join(str(x) for x in d.get(s, []))}" for s in range(lo, hi + 1))


def back_to_back(left, right, lo, hi):
    dl, dr = stems(left), stems(right)
    lines = []
    for s in range(lo, hi + 1):
        l = " ".join(str(x) for x in reversed(dl.get(s, [])))
        r = " ".join(str(x) for x in dr.get(s, []))
        lines.append(f"{l:>15} | {s:>2} | {r}")
    return "\n".join(lines)


def numbers():
    assert COUNTRIES[0] == ("USA", 196) and COUNTRIES[-1] == ("Other", 17)
    assert BATS == [("R", 175), ("L", 73), ("B", 13)]
    assert [round(f / 261 * 360, 1) for _, f in BATS] == [241.4, 100.7, 17.9]
    assert round(sum(f / 261 * 360 for _, f in BATS)) == 360
    assert stem_text(WINS19, 4, 10).split("\n")[3] == "  7 | 0 1 2 2 5 7 8"
    assert AL == [47, 54, 59, 67, 68, 72, 72, 78, 84, 93, 96, 97, 101, 103, 107]
    assert NL == [57, 69, 70, 71, 75, 77, 81, 84, 85, 86, 89, 91, 93, 97, 106]
    assert sum(w < 70 for w in AL) == 5 and sum(w < 70 for w in NL) == 2
    assert sum(w >= 90 for w in AL) == 6 and sum(w >= 90 for w in NL) == 4
    assert sum(70 <= w <= 89 for w in NL) == 9 and sum(70 <= w <= 89 for w in AL) == 4
    r = HR_PER_GAME
    assert len(r) == 70 and r.idxmin() == 1976 and r.min() == 0.576 and r.idxmax() == 2019 and r.max() == 1.395
    assert r[1968] == 0.614 and r[2000] == 1.172 and r[2014] == 0.861 and r[2018] == 1.149 and r[1950] == 0.837
    assert round(100 * (1.395 - 0.861) / 0.861) == 62 and round(100 * (1.395 - 0.837) / 0.837) == 67
    s = Counter(SIBLINGS)
    assert [s[k] for k in range(5)] == [3, 9, 5, 2, 1]
    assert sum(f for _, f in COMPLAINTS) == 100


# ---------------------------------------------------------------- figures
def fig_bar_pareto():
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.0))
    alpha = sorted(COUNTRIES[:-1], key=lambda kv: kv[0]) + [COUNTRIES[-1]]
    axes[0].bar([k for k, _ in alpha], [f for _, f in alpha], color=GRAY, width=.6)
    axes[0].set_title("Bar graph (alphabetical)")
    axes[1].bar([k for k, _ in COUNTRIES], [f for _, f in COUNTRIES], color=BLUE, width=.6)
    axes[1].set_title("Pareto chart (largest to smallest)")
    for ax in axes:
        style(ax, "", "Players")
        ax.tick_params(axis="x", labelsize=8, labelrotation=25)
    save(fig, IMG / "bar-pareto.png")


def fig_time():
    fig, ax = plt.subplots(figsize=(7.2, 2.9))
    ax.plot(HR_PER_GAME.index, HR_PER_GAME.values, color=BLUE, lw=1.6)
    spots = {1968: ("1968: 0.614\n\"Year of the Pitcher\"", 1960, 0.40, "center"),
             1976: ("1976: 0.576\n(lowest)", 1982, 0.40, "center"),
             2000: ("2000: 1.172", 2000, 1.28, "center"),
             2019: ("2019: 1.395\n(highest)", 2017, 1.47, "right")}
    for yr, (txt, tx, ty, ha) in spots.items():
        v = HR_PER_GAME[yr]
        ax.plot(yr, v, "o", color=ORANGE, ms=4.5, zorder=3)
        ax.annotate(txt, (yr, v), xytext=(tx, ty), ha=ha, fontsize=7.6, color=INK,
                    arrowprops=dict(arrowstyle="-", color=MUTED, lw=.6))
    ax.set_ylim(0.3, 1.6)
    style(ax, "Season", "Home runs per team per game")
    save(fig, IMG / "time.png")


def fig_pie():
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    labels = [f"Right ({f})" if k == "R" else f"Left ({f})" if k == "L" else f"Both ({f})" for k, f in BATS]
    ax.pie([f for _, f in BATS], labels=labels, colors=[BLUE, ORANGE, GRAY], startangle=90, counterclock=False,
           autopct="%1.1f%%", pctdistance=.7, textprops=dict(fontsize=8.5, color=INK),
           wedgeprops=dict(edgecolor="white", linewidth=1.5))
    ax.set_title("How the 2019 debut players bat")
    save(fig, IMG / "pie.png")


def fig_dotplot():
    fig, ax = plt.subplots(figsize=(7.2, 1.9))
    c = Counter(WINS19)
    for v, k in c.items():
        ax.scatter([v] * k, [i + 1 for i in range(k)], s=36, color=BLUE, zorder=3)
    ax.set_yticks([])
    ax.set_ylim(0.3, 3)
    ax.set_xlim(44, 110)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Wins (2019)")
    save(fig, IMG / "dotplot.png")


def fig_siblings_dot():
    fig, ax = plt.subplots(figsize=(4.4, 2.4))
    c = Counter(SIBLINGS)
    for v, k in c.items():
        ax.scatter([v] * k, [i + 1 for i in range(k)], s=50, color=BLUE, zorder=3)
    ax.set_yticks([])
    ax.set_xticks(range(5))
    ax.set_xlim(-.6, 4.6)
    ax.set_ylim(.3, 10)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Number of siblings")
    save(fig, IMG / "siblings.png")


def fig_complaints():
    fig, ax = plt.subplots(figsize=(5.6, 2.7))
    ax.bar([k for k, _ in COMPLAINTS], [f for _, f in COMPLAINTS], color=BLUE, width=.6)
    style(ax, "", "Complaints")
    ax.tick_params(axis="x", labelsize=8.5)
    save(fig, IMG / "complaints.png")


def fig_cherry():
    sub = HR_PER_GAME.loc[2014:2019]
    fig, axes = plt.subplots(1, 2, figsize=(9, 2.8))
    axes[0].plot(sub.index, sub.values, color="#c8553d", lw=2, marker="o")
    axes[0].set_ylim(0.8, 1.45)
    axes[0].set_title("Graph A: 2014–2019")
    axes[1].plot(HR_PER_GAME.index, HR_PER_GAME.values, color=BLUE, lw=1.5)
    axes[1].set_ylim(0, 1.6)
    axes[1].set_title("Graph B: 1950–2019")
    for ax in axes:
        style(ax, "Season", "HR per team per game")
    save(fig, IMG / "cherry.png")


# ---------------------------------------------------------------- page
def pre(text):
    return f"<pre><code>{text}</code></pre>"


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#bar">Bar and Pareto</a><a href="#time">Time series</a><a href="#pie">Pie</a><a href="#dot">Dotplot</a><a href="#stem">Stem-and-leaf</a><a href="#choose">Choosing a graph</a>
    </nav>
    <section class="prose">
      <h2 id="bar">1. Bar graphs and Pareto charts</h2>
      <p>A <strong>bar graph</strong> shows <strong>categorical</strong> data: one bar per category, with height (or length, if the bars are horizontal) showing the frequency. Unlike a histogram, the bars are <strong>separated</strong>: the categories aren't points on a number line.</p>
      <p>A <strong>Pareto chart</strong> is a bar graph with the bars arranged from <strong>tallest to shortest</strong>. (A catch-all \"Other\" bar usually goes last.) It shows at a glance which categories matter most, which is why businesses use it to decide which problem to fix first.</p>
      {figure("bar-pareto.png", "Two bar graphs of birth countries of the 261 players who debuted in 2019. The left one lists countries alphabetically; the right one is sorted from USA (196) down to Canada (5), with Other (17) last.", "Birth countries of the players who debuted in 2019 (Lahman Baseball Database), the 2.1 table drawn two ways.")}

      <h2 id="time">2. Time series graphs</h2>
      <p>A <strong>time series graph</strong> shows how a quantity changes <strong>over time</strong>: time on the horizontal axis, the quantity on the vertical axis, with the points connected by lines. Look for <strong>trends</strong> (steady rises or falls), <strong>cycles</strong> and sudden changes.</p>
      {figure("time.png", "Line graph of home runs per team per game from 1950 to 2019. It falls to a low near 0.6 in the late 1960s and mid-1970s, climbs to about 1.17 in 2000, dips to 0.86 in 2014, then rises steeply to a record 1.395 in 2019.", "Every MLB team-season from 1950 to 2019, Lahman Baseball Database.")}
      <p>Seventy seasons tell a story: home runs fell to a low in the 1960s and '70s (1968 was nicknamed the \"Year of the Pitcher\"), rose through the 1990s to a peak around 2000, dipped, then surged to an all-time high in 2019. Two or more series on the same axes (say, home runs and strikeouts) make a <strong>compound time series graph</strong>.</p>

      <h2 id="pie">3. Pie graphs</h2>
      <p>A <strong>pie graph</strong> is a circle divided into sections that show the <strong>parts of a whole</strong>. Each section's angle is its share of 360°:</p>
      <p class="pull">degrees = (f ÷ n) × 360°</p>
      <p><strong>Example.</strong> Of the 261 players who debuted in 2019, 175 bat right-handed, 73 left-handed and 13 both ways. Right: (175 ÷ 261) × 360° = 241.4°. Left: 100.7°. Both: 17.9°. They add to 360°.</p>
      {figure("pie.png", "Pie graph: right-handed batters 67.0%, left-handed 28.0%, switch-hitters 5.0%.", "")}
      <p>Pie graphs only make sense when the categories don't overlap and together make up the whole. They're also hard to read with many small slices: compare a pie with 15 country slices to the Pareto chart above.</p>

      <h2 id="dot">4. Dotplots</h2>
      <p>A <strong>dotplot</strong> places one dot for each data value above a number line, stacking dots for repeated values. It shows every value, so it's best for small data sets.</p>
      {figure("dotplot.png", "Dotplot of the 30 team win totals of 2019, spread from 47 to 107, with four values (72, 84, 93, 97) having two dots each.", "Wins of the 30 MLB teams in 2019.")}

      <h2 id="stem">5. Stem-and-leaf plots</h2>
      <p>A <strong>stem-and-leaf plot</strong> splits each value into a <strong>stem</strong> (the leading digit or digits) and a <strong>leaf</strong> (the last digit). Write the stems in a column and each value's leaf beside its stem, in order. It's like a histogram turned on its side that keeps the actual data.</p>
      <p><strong>Example.</strong> The 2019 wins: 47 has stem 4 and leaf 7; 107 has stem 10 and leaf 7.</p>
      {pre(stem_text(WINS19, 4, 10))}
      <p class="muted">Key: 7 | 2 means 72 wins.</p>
      <ul>
        <li>Always include a <strong>key</strong>, and include stems with no leaves so the spacing is honest.</li>
        <li>A <strong>back-to-back</strong> stem-and-leaf plot puts two data sets on either side of the same stems for comparison (Q4).</li>
      </ul>

      <h2 id="choose">6. Choosing a graph</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Data</th><th>Good graphs</th></tr></thead>
          <tbody>
            <tr><td>Categorical: compare categories</td><td>Bar graph, Pareto chart</td></tr>
            <tr><td>Categorical: parts of a whole</td><td>Pie graph (few categories), bar graph</td></tr>
            <tr><td>Quantitative, large data set</td><td>Histogram, frequency polygon, ogive (2.2)</td></tr>
            <tr><td>Quantitative, small data set</td><td>Dotplot, stem-and-leaf plot</td></tr>
            <tr><td>Change over time</td><td>Time series graph</td></tr>
            <tr><td>Two quantitative variables</td><td>Scatter plot (10.1)</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note"><span class="label">Watch out</span> Graphs can mislead (1.4): a vertical axis that doesn't start at zero, a time window chosen to exaggerate a trend, or 3-D pies that make the front slices look bigger.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Pick the graph",
        "concept": "The type of data and the question decide the graph.",
        "task": """<p>Which graph would you use, and why?</p>
          <ol type="a">
            <li>A city's monthly unemployment rate over the past 10 years</li>
            <li>How a school's budget is split among salaries, buildings, supplies and transportation</li>
            <li>The test scores of the 22 students in one class</li>
            <li>The causes of 500 car accidents, to decide where to focus safety efforts</li>
            <li>The commute times of 2,000 employees</li>
          </ol>""",
        "check": "Each answer is a different graph.",
        "hint": "Over time? Parts of a whole? Small or large data set? Most important first?",
        "solution": ans(
            "(a) Time series graph. (b) Pie graph: parts of a whole budget.",
            "(c) Stem-and-leaf plot or dotplot: small data set, keeps every score.",
            "(d) Pareto chart: shows the biggest causes first.",
            "(e) Histogram: large quantitative data set."),
    },
    {
        "title": "Real data: compute the pie",
        "concept": "Each slice's angle = (f ÷ n) × 360°.",
        "task": "<p>Of the 261 players who debuted in 2019, 175 bat right-handed, 73 left-handed and 13 both. Find each slice's angle and percent. Check that the angles add to 360°.</p>",
        "check": "The left-handed slice is just over 100°.",
        "hint": "175 ÷ 261 × 360.",
        "solution": ans(
            "Right: 241.4° (67.0%). Left: 100.7° (28.0%). Both: 17.9° (5.0%).",
            "241.4 + 100.7 + 17.9 = 360.0°.",
            figure("pie.png", "Pie graph of batting sides.", "")),
    },
    {
        "title": "Make a Pareto chart",
        "concept": "Sort the bars from largest to smallest.",
        "task": "<p>A restaurant logged 100 complaints in a month: rude staff 9, long wait 42, price 15, cleanliness 7, wrong order 27. Draw a Pareto chart. If the owner can fix only two problems, which should they be, and what share of complaints would that address?</p>",
        "check": "Fixing two problems addresses more than two-thirds of complaints.",
        "hint": "Order: 42, 27, 15, 9, 7.",
        "solution": ans(
            figure("complaints.png", "Pareto chart of complaints: long wait 42, wrong order 27, price 15, rude staff 9, cleanliness 7.", ""),
            "Fix long waits and wrong orders: 42 + 27 = 69 of 100 complaints, <strong>69%</strong>."),
    },
    {
        "title": "Real data: back-to-back stem-and-leaf",
        "concept": "Two data sets share one column of stems: leaves go left for one, right for the other.",
        "data": "<p class=\"muted\">2019 wins by league (Lahman Baseball Database):</p>\n          "
                + f"<p><strong>AL:</strong> {', '.join(map(str, AL))}</p><p><strong>NL:</strong> {', '.join(map(str, NL))}</p>",
        "task": "<p>Construct a back-to-back stem-and-leaf plot with stems 4 to 10. Compare the two leagues: which had more very good and very bad teams, and which had more teams in the middle?</p>",
        "check": "The AL has leaves on stem 4; the NL doesn't.",
        "hint": "On the left side, write the AL leaves in reverse order so they grow outward from the stem.",
        "solution": ans(
            pre("             AL |    | NL\n" + back_to_back(AL, NL, 4, 10)),
            "Key: 2 | 7 | means 72 (AL) and 7 | 0 means 70 (NL).",
            "The AL was much more spread out: 5 teams under 70 wins and 6 with 90 or more, but only 4 between 70 and 89. The NL bunched in the middle: 9 of its 15 teams won 70 to 89. In 2019 the AL had more powerhouses and more doormats."),
    },
    {
        "title": "Real data: read the time series",
        "concept": "Describe trends, peaks and lows, with numbers.",
        "task": "<p>Use the home-runs-per-game graph in the notes (§2). (a) In which year were home runs per game lowest, and what was the value? (b) Describe the overall trend from 1976 to 2019. (c) By what percent did home runs per game rise from 2014 (0.861) to 2019 (1.395)?</p>",
        "check": "The increase in (c) is more than 50%.",
        "hint": "Percent change = (new − old) ÷ old × 100%.",
        "solution": ans(
            "(a) 1976, at <strong>0.576</strong> home runs per team per game.",
            "(b) Generally upward, with ups and downs: rising through the 1980s and '90s to about 1.17 in 2000, easing off to 0.86 by 2014, then climbing steeply to a record 1.395 in 2019, well over double the 1976 rate.",
            "(c) (1.395 − 0.861) ÷ 0.861 = 0.62, a <strong>62%</strong> increase in five seasons."),
    },
    {
        "title": "Draw a dotplot",
        "concept": "One dot per value, stacked over a number line.",
        "task": "<p>Draw a dotplot of the siblings data from 2.1 Q6: 1, 2, 0, 1, 3, 1, 2, 2, 0, 1, 4, 1, 2, 1, 0, 3, 1, 2, 1, 1. Describe the shape.</p>",
        "check": "The tallest stack has 9 dots.",
        "hint": "Frequencies: 0 → 3, 1 → 9, 2 → 5, 3 → 2, 4 → 1.",
        "solution": ans(
            figure("siblings.png", "Dotplot of siblings: 3 dots at 0, 9 at 1, 5 at 2, 2 at 3, 1 at 4.", ""),
            "Right-skewed: most students have 1 or 2 siblings, with a tail stretching right to 4. There's a floor at 0 but no fixed ceiling, the same pattern as salaries in 2.2."),
    },
    {
        "title": "Real data: a cherry-picked time window",
        "concept": "Choosing where a time series starts can change the story it tells.",
        "data": figure("cherry.png", "Two line graphs of home runs per game. Graph A covers only 2014 to 2019 on an axis from 0.8 to 1.45 and shows a steep rise. Graph B covers 1950 to 2019 on an axis from 0 and shows long ups and downs ending in the 2019 peak.", "The same Lahman data, two windows."),
        "task": "<p>A headline reads: \"Home runs have exploded: up 62% in five years!\" next to Graph A. (a) Is the 62% correct? (b) What two choices make Graph A look so dramatic? (c) What does Graph B add?</p>",
        "check": "The headline's number is accurate.",
        "hint": "Look at where each graph starts, in time and on the vertical axis.",
        "solution": ans(
            "(a) Yes: 0.861 to 1.395 is a 62% increase (Q5).",
            "(b) The window starts in 2014, an unusually low year, and the vertical axis starts at 0.8 instead of 0. Both make the rise look steeper.",
            "(c) Context: home-run rates have swung up and down for decades, and 2000 (1.172) wasn't far below 2019. 2019 really was a record, but \"exploded\" leaves out that 2014 was a dip. The fact is true; the picture is selective."),
    },
    {
        "title": "Pie or bar?",
        "concept": "A pie graph needs categories that don't overlap and add up to a whole.",
        "task": "<p>A survey reports the percent of adults who own each device: smartphone 85%, laptop 74%, tablet 53%, smartwatch 29%. A student wants to make a pie graph. Explain why that won't work and what to use instead.</p>",
        "check": "Add up the percents.",
        "hint": "Can one person own a smartphone and a laptop?",
        "solution": ans(
            "The percents add to 241%. People own more than one device, so the categories overlap and don't form parts of one whole. A pie graph would be meaningless.",
            "Use a bar graph (one bar per device, height = percent who own it), ideally in Pareto order."),
    },
]

LEDE = ("Bar graphs, Pareto charts, time series graphs, pie graphs, dotplots and stem-and-leaf plots, and how to choose among them. "
        "With real data: where 2019's new players came from, 70 years of home runs, and AL vs NL wins.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_bar_pareto()
    fig_time()
    fig_pie()
    fig_dotplot()
    fig_siblings_dot()
    fig_complaints()
    fig_cherry()
    render_section(HERE, 3, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

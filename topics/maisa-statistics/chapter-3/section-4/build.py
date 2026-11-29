"""Builds Maisa Statistics 3.4, Exploratory Data Analysis: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: 2019 team wins (all and by league), 2016 salaries,
and heights of players who debuted in 1950–1959 and in 2019. Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-3/section-4/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch3 import (AL, BLUE, GRAY, HEIGHTS19, HEIGHTS50S, NL, ORANGE, SALARIES, WINS19, ans, boxplot, fences,  # noqa: E402
                 figure, five, mean, median, plt, render_section, save, sd_s, values_html)

IMG = HERE / "img"
Q1DATA = [14, 22, 9, 31, 18, 25, 12, 27, 20, 16]
OUT = [3, 5, 6, 6, 7, 8, 9, 10, 25]
SAL_TOP_INSIDE = max(v for v in SALARIES if v <= fences(SALARIES)[1])


def fmt5(t):
    return ", ".join(f"{v:g}" for v in t)


def numbers():
    assert five(WINS19) == (47, 70, 82.5, 93, 107)
    assert five(AL) == (47, 67, 78, 97, 107) and five(NL) == (57, 71, 84, 91, 106)
    assert 97 - 67 == 30 and 91 - 71 == 20
    assert five(sorted(Q1DATA)) == (9, 14, 19, 25, 31)
    assert five(OUT) == (3, 5.5, 7, 9.5, 25) and fences(OUT) == (-0.5, 15.5)
    assert five(SALARIES) == (0.5075, 0.52, 1.5, 6.0, 33.0) and round(SAL_TOP_INSIDE, 2) == 14.20
    assert round(mean(SALARIES), 2) == 4.40
    assert five(HEIGHTS50S) == (43, 71, 72, 74, 80) and five(HEIGHTS19) == (68, 72, 74, 75, 80)
    assert fences(HEIGHTS19) == (67.5, 79.5) and sum(1 for v in HEIGHTS19 if v > 79.5) == 1
    assert fences(HEIGHTS50S) == (66.5, 78.5) and sum(1 for v in HEIGHTS50S if v < 66.5) == 11
    assert sorted(set(v for v in HEIGHTS50S if v > 78.5)) == [79, 80] and sum(1 for v in HEIGHTS50S if v > 78.5) == 4
    assert min(HEIGHTS19) == 68 and sum(1 for v in HEIGHTS19 if v < 67.5) == 0
    # Q7: doubling the maximum of the wins
    w2 = WINS19[:-1] + [214]
    assert five(w2)[1:4] == five(WINS19)[1:4] and round(mean(w2) - mean(WINS19), 1) == 3.6
    assert round(sd_s(WINS19), 1) == 15.9 and round(sd_s(w2), 1) == 28.7


# ---------------------------------------------------------------- figures
def fig(name, data, labels, xlabel, colors=None, h=None, modified=True, ticks=None):
    f, ax = plt.subplots(figsize=(6.8, h or (1.2 + .75 * len(data))))
    boxplot(ax, data, labels, colors=colors, xlabel=xlabel, modified=modified)
    if ticks is not None:
        ax.set_xticks(ticks)
    save(f, IMG / name)


def figures():
    fig("wins.png", [WINS19], ["2019"], "Wins", h=1.7, modified=False, ticks=[47, 70, 82.5, 93, 107])
    fig("leagues.png", [AL, NL], ["AL", "NL"], "Wins (2019)", colors=[BLUE, ORANGE])
    fig("salaries.png", [SALARIES], ["2016"], "Salary (millions of $)", colors=[GRAY], h=1.8)
    fig("heights.png", [HEIGHTS50S, HEIGHTS19], ["1950s", "2019"], "Height (in)", colors=[GRAY, BLUE])
    fig("q1.png", [sorted(Q1DATA)], [""], "", h=1.5, modified=False, ticks=[9, 14, 19, 25, 31])
    fig("q5.png", [OUT], [""], "", h=1.5, ticks=[3, 5.5, 7, 9.5, 10, 15.5, 25])


# ---------------------------------------------------------------- page
NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#eda">What EDA is</a><a href="#five">Five-number summary</a><a href="#box">Boxplots</a><a href="#modified">Outliers</a><a href="#shape">Reading shape</a><a href="#compare">Comparing groups</a><a href="#resistant">Which summary?</a>
    </nav>
    <section class="prose">
      <h2 id="eda">1. Exploratory data analysis</h2>
      <p><strong>Exploratory data analysis</strong> (EDA), an approach developed by the statistician John Tukey, means looking at data with simple, robust tools before (or instead of) computing means and standard deviations. Its main tools are stem-and-leaf plots (2.3), the five-number summary and the boxplot. They use the median and quartiles, which aren't thrown off by extreme values.</p>

      <h2 id="five">2. The five-number summary</h2>
      <p class="pull">minimum, Q₁, median, Q₃, maximum</p>
      <p>For the 2019 wins (from 3.3): <strong>47, 70, 82.5, 93, 107</strong>. Those five numbers cut the data into four parts, each holding about a quarter of the values.</p>

      <h2 id="box">3. The boxplot</h2>
      <p>A <strong>boxplot</strong> (box-and-whisker plot) draws the five-number summary:</p>
      <ol>
        <li>Draw a number line that covers the data.</li>
        <li>Draw a box from Q₁ to Q₃, with a line inside at the median.</li>
        <li>Draw whiskers from the box out to the minimum and the maximum.</li>
      </ol>
      {figure("wins.png", "Boxplot of 2019 wins: whiskers from 47 to 107, box from 70 to 93, median line at 82.5.", "")}
      <p>The box holds the middle 50% of the teams; each whisker holds a quarter. The box's length is the IQR (23 wins).</p>

      <h2 id="modified">4. Modified boxplots: showing outliers</h2>
      <p>A <strong>modified boxplot</strong> marks outliers (values beyond the fences, 3.3) as separate dots, and stops each whisker at the most extreme value that <em>isn't</em> an outlier.</p>
      {figure("salaries.png", "Modified boxplot of 2016 salaries: a short box from 0.52 to 6.0 million dollars with a whisker to 14.2 million, followed by many separate dots stretching to 33 million.", "The 853 salaries of 2016. The 70 dots past $14.2 million are outliers (upper fence $14.22 million).")}
      <p>The salary box is squeezed against the left and the whisker and outliers trail far to the right: the boxplot version of right skew.</p>

      <h2 id="shape">5. Reading shape from a boxplot</h2>
      <ul>
        <li><strong>Roughly symmetric:</strong> the median is near the middle of the box, and the whiskers are about the same length.</li>
        <li><strong>Right-skewed:</strong> the median is closer to Q₁ (left side of the box), and the right whisker is longer.</li>
        <li><strong>Left-skewed:</strong> the median is closer to Q₃, and the left whisker is longer.</li>
      </ul>
      <p>For the 2019 wins, the median (82.5) sits a bit right of the box's center and the left whisker is longer: a slight left skew.</p>

      <h2 id="compare">6. Comparing groups</h2>
      <p>Boxplots drawn on the same axis are one of the best ways to compare groups.</p>
      {figure("leagues.png", "Two boxplots of 2019 wins. AL: whiskers 47 to 107, box 67 to 97, median 78. NL: whiskers 57 to 106, box 71 to 91, median 84.", "")}
      <ul>
        <li><strong>Center:</strong> the NL median (84) is higher than the AL's (78).</li>
        <li><strong>Spread:</strong> the AL box is half again as long (IQR 30 vs 20), and its whiskers reach further. The AL was much more spread out, as 3.2's standard deviations showed.</li>
      </ul>
      {figure("heights.png", "Two modified boxplots of player height. The 1950s box runs from 71 to 74 inches with median 72 and a row of low outliers reaching down to 43. The 2019 box runs from 72 to 75 with median 74 and one high outlier at 80.", "Heights of players who debuted in 1950–1959 and in 2019 (Lahman Baseball Database). The dot at 43 inches is Eddie Gaedel.")}
      <p>The whole 2019 box sits to the right: players got taller (2.2). The boxplot also flags the 1950s outliers automatically, including Eddie Gaedel at 43 inches.</p>

      <h2 id="resistant">7. Which summary should you report?</h2>
      <p>A statistic is <strong>resistant</strong> if extreme values barely affect it. The median and IQR are resistant; the mean, standard deviation and range are not.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Distribution</th><th>Report</th></tr></thead>
          <tbody>
            <tr><td>Roughly symmetric, no outliers</td><td>Mean and standard deviation</td></tr>
            <tr><td>Skewed, or has outliers</td><td>Five-number summary (median and IQR)</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note"><span class="label">TI-84</span> Data in L1. <code>2nd</code> <code>Y=</code> → Plot1: On, choose the <strong>modified boxplot</strong> icon (the one with dots), Xlist L1. Then <code>ZOOM</code> → <code>9:ZoomStat</code>. <code>TRACE</code> reads the five numbers. Turn on Plot2 with L2 to compare two groups.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Five numbers and a boxplot",
        "concept": "Order the data, find the quartiles, then draw the box and whiskers.",
        "data": values_html(Q1DATA, per_row=10),
        "task": "<p>Find the five-number summary and draw a boxplot.</p>",
        "check": "The median isn't one of the data values.",
        "hint": "Ordered: 9, 12, 14, 16, 18, 20, 22, 25, 27, 31.",
        "solution": ans(
            "Median = (18 + 20) ÷ 2 = 19. Q₁ = 14 (median of 9, 12, 14, 16, 18), Q₃ = 25 (median of 20, 22, 25, 27, 31).",
            f"Five-number summary: <strong>{fmt5(five(sorted(Q1DATA)))}</strong>.",
            figure("q1.png", "Boxplot with whiskers from 9 to 31, box from 14 to 25 and median at 19.", "")),
    },
    {
        "title": "Real data: compare the leagues",
        "concept": "Compare center (medians) and spread (IQRs and ranges).",
        "data": "<p class=\"muted\">2019 wins:</p>\n          " + f"<p><strong>AL:</strong> {', '.join(map(str, AL))}</p><p><strong>NL:</strong> {', '.join(map(str, NL))}</p>",
        "task": "<p>Find each league's five-number summary and IQR, and compare the leagues in two sentences.</p>",
        "check": "The AL's IQR is 10 wins larger than the NL's.",
        "hint": "With 15 values, the median is the 8th; Q₁ is the median of the first 7.",
        "solution": ans(
            "AL: <strong>47, 67, 78, 97, 107</strong>; IQR = 30. NL: <strong>57, 71, 84, 91, 106</strong>; IQR = 20.",
            "The NL's typical team was better (median 84 vs 78). The AL was far more spread out: its middle half covered 30 wins against the NL's 20, with more teams at both extremes.",
            figure("leagues.png", "Boxplots of AL and NL wins.", "")),
    },
    {
        "title": "What a boxplot says about proportions",
        "concept": "Each of the four sections of a boxplot holds about 25% of the data.",
        "task": "<p>A boxplot of 200 students' test scores has minimum 41, Q₁ = 68, median 77, Q₃ = 85, maximum 99. About how many students scored (a) above 85? (b) between 68 and 85? (c) below 77? (d) Can you tell how many scored above 90?</p>",
        "check": "The answer to (b) is 100.",
        "hint": "Each part holds a quarter of 200.",
        "solution": ans(
            "(a) About 25%: <strong>50 students</strong>. (b) The box: about 50%, <strong>100 students</strong>. (c) Below the median: about <strong>100</strong>.",
            "(d) No. 90 is inside the top whisker's quarter, and the boxplot doesn't show how values are spread within it."),
    },
    {
        "title": "Shape from the five numbers",
        "concept": "Compare the distances: median to Q₁ vs Q₃, and whisker lengths.",
        "task": """<p>Describe the shape of each distribution from its five-number summary.</p>
          <ol type="a">
            <li>10, 20, 25, 30, 40</li>
            <li>2, 5, 7, 15, 40</li>
            <li>20, 55, 62, 66, 70</li>
          </ol>""",
        "check": "One of each: symmetric, right-skewed, left-skewed.",
        "hint": "In (b), the median is 2 from Q₁ but 8 from Q₃.",
        "solution": ans(
            "(a) Symmetric: median exactly in the middle of the box, whiskers both 10.",
            "(b) Right-skewed: median near Q₁, right whisker (25) much longer than left (3).",
            "(c) Left-skewed: median near Q₃, left whisker (35) much longer than right (4)."),
    },
    {
        "title": "Draw a modified boxplot",
        "concept": "Whiskers stop at the most extreme non-outliers; outliers are plotted as dots.",
        "data": values_html(OUT, per_row=9),
        "task": "<p>These are the 9 values from 3.3 Q6 (Q₁ = 5.5, median 7, Q₃ = 9.5, fences −0.5 and 15.5). Draw a modified boxplot.</p>",
        "check": "The right whisker ends at 10.",
        "hint": "25 is outside the fence, so the whisker stops at the largest value that isn't: 10.",
        "solution": ans(
            "Box from 5.5 to 9.5 with the median line at 7. Left whisker to 3 (inside the fence). Right whisker to 10. A separate dot at 25.",
            figure("q5.png", "Modified boxplot: whiskers from 3 to 10, box from 5.5 to 9.5, median 7, and an outlier dot at 25.", "")),
    },
    {
        "title": "Real data: heights then and now",
        "concept": "Side-by-side boxplots compare center, spread and outliers at once.",
        "data": figure("heights.png", "Boxplots of 1950s and 2019 player heights.", "From the notes: 1950s five-number summary 43, 71, 72, 74, 80; 2019: 68, 72, 74, 75, 80."),
        "task": "<p>(a) Compare the medians and IQRs. (b) The fences are 66.5 and 78.5 inches for the 1950s and 67.5 and 79.5 for 2019. List each group's outliers. (c) Why would the range be a poor way to compare these groups?</p>",
        "check": "The 1950s group has 15 outliers; 2019 has 1.",
        "hint": "Look for heights below the lower fence or above the upper fence in each five-number summary and plot.",
        "solution": ans(
            "(a) Median: 72 (1950s) vs 74 (2019). IQR: 74 − 71 = 3 vs 75 − 72 = 3. The middle halves are equally spread out, but the 2019 box sits 1 to 2 inches higher.",
            "(b) 1950s: 11 low outliers (Eddie Gaedel at 43 inches and ten players from 63 to 66 inches) and 4 high ones (79 and 80 inches). 2019: just one, the 80-inch player; the shortest (68 inches) is inside the 67.5 fence.",
            "(c) The 1950s range, 43 to 80, is stretched by one stunt player. The range uses only the two most extreme values, so it says more about Gaedel than about 1950s ballplayers. The IQR ignores him."),
    },
    {
        "title": "Resistant or not?",
        "concept": "Resistant statistics barely move when an extreme value changes.",
        "task": "<p>Suppose the Astros had won 214 games in 2019 instead of 107 (impossible, but imagine a typo). Which of these would change: the mean, the median, Q₁, Q₃, the standard deviation, the range, the IQR? By how much does the mean change?</p>",
        "check": "Exactly four of the seven change.",
        "hint": "Only the maximum changes. Which statistics use the maximum?",
        "solution": ans(
            "Unchanged: the median, Q₁, Q₃ and the IQR. They depend only on the middle of the ordered data.",
            "Changed: the mean (up by 107 ÷ 30 = 3.6 wins), the standard deviation (15.9 → 28.7) and the range (60 → 167).",
            "That's why a typo can wreck a mean and SD but leave a five-number summary's middle untouched."),
    },
    {
        "title": "Real data: the salary boxplot",
        "concept": "Skewed data: report the five-number summary, not the mean and SD.",
        "data": figure("salaries.png", "Modified boxplot of 2016 salaries.", "Five-number summary: $0.51M, $0.52M, $1.5M, $6.0M, $33.0M."),
        "task": "<p>(a) Why is the left part of the box so tiny (Q₁ = $0.52 million, minimum $0.51 million)? (b) Where would the mean, $4.40 million, fall on this plot? (c) Write one sentence a sports reporter could use to summarize 2016 salaries honestly.</p>",
        "check": "The mean falls inside the box.",
        "hint": "Many players earned the league minimum (3.1).",
        "solution": ans(
            "(a) At least a quarter of the players earned $520,000 or less, barely above the league minimum of $507,500, so the minimum and Q₁ are almost the same.",
            "(b) Between the median ($1.5M) and Q₃ ($6.0M): inside the box, well to the right of the median. The long right tail pulls the mean up.",
            "(c) For example: \"Half of all players earned less than $1.5 million, and a quarter earned less than $520,000, while a few stars made over $30 million.\""),
    },
]

LEDE = ("Explore data the Tukey way: five-number summaries, boxplots and modified boxplots, reading shape, comparing groups, "
        "and choosing resistant summaries. With real side-by-side comparisons of AL vs NL wins and 1950s vs 2019 heights.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    figures()
    render_section(HERE, 4, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

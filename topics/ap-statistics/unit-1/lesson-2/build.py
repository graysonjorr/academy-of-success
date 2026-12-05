"""Builds AP Statistics Lesson 1.2, Summary statistics and comparing groups: baseball edition.

Outputs:
  img/*.png      the boxplots and histograms students read in Q6, Q7 and Q9
  index.html     the lesson page

Every number in a check or model answer is computed from the Lahman data in data/lahman/ and asserted in
numbers(), so if the data changes the build fails instead of the page going wrong. Quartiles use the
median-of-halves method from the notes (the TI-84's), via five_number() in ../make_figures.py.

Covers topics 1.7–1.9 (summary statistics, boxplots and outliers, comparing distributions) and the
linear-transformation rules from notes section 10. Lesson 1.1 covers 1.1–1.6; normal is 1.3.

Run from anywhere:  python3 topics/ap-statistics/unit-1/lesson-2/build.py   (needs pandas, matplotlib)
"""
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from unit1 import (  # noqa: E402
    BLUE, INK, ORANGE, GRAY, _boxplot, debut_10s, debut_50s, fences, fig, five_number, heights, plt, sal16, save,
    strip_axis, t23, table,
)
from lessonkit import render_practice_page  # noqa: E402

IMG = HERE / "img"
KEY = "apstat-1-2"

nl = t23[t23["lgID"] == "NL"].sort_values("name")
al = t23[t23["lgID"] == "AL"].sort_values("name")
ne = t23[(t23["lgID"] == "NL") & (t23["divID"] == "E")].sort_values("W", ascending=False)
nc = t23[(t23["lgID"] == "NL") & (t23["divID"] == "C")]
hr = t23["HR"].tolist()
wins = t23["W"].tolist()
w50 = debut_50s["weight"].dropna().tolist()
w10 = debut_10s["weight"].dropna().tolist()


def numbers():
    """Every number quoted on the page, checked against the data."""
    # Q1: NL home runs, and the "what if the Braves hit 207" version
    h = nl["HR"].tolist()
    assert len(h) == 15 and sum(h) == 2943 and st.mean(h) == 196.2 and st.median(h) == 196
    assert sorted(h)[7] == 196 and nl.loc[nl["HR"] == 196, "name"].item() == "Chicago Cubs"
    h207 = [207 if x == 307 else x for x in h]
    assert sum(h207) == 2843 and round(st.mean(h207), 1) == 189.5 and st.median(h207) == 196

    # Q2: 2016 salaries
    assert len(sal16) == 853 and round(st.mean(sal16)) == 4_396_410 and st.median(sal16) == 1_500_000
    assert round(sum(sal16) / 1e9, 2) == 3.75 and round(100 * sum(x < st.mean(sal16) for x in sal16) / 853) == 69

    # Q3: NL East wins by hand
    w = ne["W"].tolist()
    assert w == [104, 90, 84, 75, 71] and ne["name"].tolist()[0] == "Atlanta Braves"
    m = st.mean(w)
    assert m == 84.8 and [round(x - m, 1) for x in w] == [19.2, 5.2, -0.8, -9.8, -13.8]
    assert [round((x - m) ** 2, 2) for x in w] == [368.64, 27.04, 0.64, 96.04, 190.44]
    assert round(sum((x - m) ** 2 for x in w), 2) == 682.8 and round(st.variance(w), 2) == 170.7
    assert round(st.stdev(w), 2) == 13.07 and round(st.stdev(nc["W"]), 2) == 7.92 and st.mean(nc["W"]) == 80.8

    # Q4: AL home runs
    a = al["HR"].tolist()
    assert five_number(a) == (124, 171, 188, 230, 233)

    # Q5, Q6: all 30 teams, 1.5 × IQR rule
    assert five_number(hr) == (124, 166, 192, 220, 307)
    assert fences(hr) == (85, 301)
    assert sorted(hr)[-2] == 249 and [x for x in hr if x > 301] == [307]

    # Q7: salary boxplot
    s = five_number(sal16)
    assert s == (507_500, 520_000, 1_500_000, 6_000_000, 33_000_000)
    assert fences(sal16)[1] == 14_220_000 and sum(x > 14_220_000 for x in sal16) == 70
    assert round(100 * 70 / 853, 1) == 8.2
    assert sum(x <= 520_000 for x in sal16) == 218 and sum(x == 507_500 for x in sal16) == 33

    # Q8: height percentiles
    assert len(heights) == 2394
    assert sum(x <= 79 for x in heights) == 2377 and round(100 * 2377 / 2394, 1) == 99.3
    assert sum(x <= 66 for x in heights) == 3 and round(100 * 3 / 2394, 1) == 0.1
    assert sum(x <= 70 for x in heights) == 211 and round(100 * 211 / 2394, 1) == 8.8
    assert five_number(heights)[1:4] == (72, 74, 75)
    assert [round(100 * sum(x <= h for x in heights) / 2394, 1) for h in (71, 72, 74, 75)] == [16.5, 30.5, 63.5, 79.0]

    # Q9: weights, 1950s vs 2010s
    assert (len(w50), round(st.mean(w50), 1), round(st.stdev(w50), 1)) == (1070, 184.4, 15.4)
    assert (len(w10), round(st.mean(w10), 1), round(st.stdev(w10), 1)) == (2394, 211.2, 20.7)
    assert five_number(w50) == (65, 175, 185, 195, 255) and five_number(w10) == (155, 195, 210, 225, 315)
    assert fences(w50) == (145, 225) and fences(w10) == (150, 270)
    assert sorted(x for x in w50 if x < 145) == [65, 140, 140] and sum(x > 225 for x in w50) == 7
    assert sum(x < 150 for x in w10) == 0 and sum(x > 270 for x in w10) == 16
    gaedel = debut_50s[debut_50s["weight"] == 65]
    assert gaedel["nameLast"].item() == "Gaedel" and gaedel["height"].item() == 43 and gaedel["debut_year"].item() == 1951

    # Q10: wins, linear transformations
    assert st.mean(wins) == 81 and st.median(wins) == 82 and round(st.stdev(wins), 2) == 13.12
    _, q1, _, q3, _ = five_number(wins)
    assert (q1, q3, q3 - q1) == (75, 90, 15)
    assert round(st.median(wins) / 162, 3) == 0.506 and round(st.stdev(wins) / 162, 3) == 0.081
    assert round(15 / 162, 3) == 0.093


# ---------------------------------------------------------------------------- figures
def fig_hr_boxplot():
    f, ax = plt.subplots(figsize=(9, 2.6))
    mn, q1, med, q3, mx, lo, hi, out = _boxplot(ax, hr, 0, BLUE)
    assert (lo, hi, out) == (124, 249, [307])
    for x, lab in [(mn, "Min = 124"), (q1, "Q1 = 166"), (med, "Median = 192"), (q3, "Q3 = 220"),
                   (hi, "largest non-outlier = 249"), (307, "outlier = 307")]:
        up = lab.startswith(("Q1", "Q3", "outlier"))
        ax.annotate(lab, xy=(x, 0.17 if up else -0.17), xytext=(x, 0.42 if up else -0.42), ha="center", fontsize=8.8,
                    color=INK, va="bottom" if up else "top", arrowprops=dict(arrowstyle="-", color=GRAY))
    ax.axvline(301, color=ORANGE, linestyle=":", linewidth=1.3)
    ax.text(299, 0.62, "upper fence = 301", fontsize=8.5, color=ORANGE, va="top", ha="right")
    ax.set_title("Home runs by MLB team, 2023 season (30 teams)")
    ax.set_xlabel("Team home runs")
    ax.set_ylim(-0.75, 0.75)
    ax.set_xlim(100, 320)
    strip_axis(ax)
    save(f, IMG / "hr-boxplot.png")


def fig_salary_boxplot():
    f, ax = plt.subplots(figsize=(9, 2.4))
    _boxplot(ax, [x / 1e6 for x in sal16], 0, BLUE)
    ax.set_title("Salaries of MLB players, 2016 season (n = 853)")
    ax.set_xlabel("Salary ($ millions)")
    ax.set_xticks(range(0, 35, 2))
    ax.set_ylim(-0.5, 0.5)
    ax.set_xlim(-0.5, 34.5)
    strip_axis(ax)
    save(f, IMG / "salary-boxplot.png")


def fig_weights():
    bins = range(60, 330, 10)
    f, axes = plt.subplots(3, 1, figsize=(9, 6.4), sharex=True, gridspec_kw=dict(height_ratios=[1, 1, 0.9]))
    for ax, xs, color, label in [(axes[0], w50, ORANGE, "Debuted 1950–1959 (n = 1,070)"),
                                 (axes[1], w10, BLUE, "Debuted 2010–2019 (n = 2,394)")]:
        ax.hist(xs, bins=bins, weights=[100 / len(xs)] * len(xs), color=color, edgecolor="#fcfcfb", linewidth=1)
        ax.set_title(label)
        ax.set_ylabel("Percent of players")
        ax.set_ylim(0, 40)
        ax.grid(axis="x", visible=False)
    ax = axes[2]
    _boxplot(ax, w50, 1, ORANGE)
    _boxplot(ax, w10, 0, BLUE)
    ax.set_yticks([1, 0])
    ax.set_yticklabels(["1950s", "2010s"])
    ax.tick_params(axis="y", length=0, labelsize=10, labelcolor=INK)
    ax.set_ylim(-0.5, 1.5)
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.set_title("The same data as parallel boxplots")
    ax.set_xlabel("Listed weight (pounds)")
    ax.set_xlim(55, 325)
    save(f, IMG / "weights.png")


# ---------------------------------------------------------------------------- page pieces
def two_col(rows, head):
    half = (len(rows) + 1) // 2
    out = [[*rows[i], *(rows[i + half] if i + half < len(rows) else ["", ""])] for i in range(half)]
    return table(head + head, out)


def hr_table(df):
    return two_col(df[["name", "HR"]].values.tolist(), ["Team", "HR"])


def height_counts():
    counts = sorted({h: heights.count(h) for h in set(heights)}.items())
    rows = [[f"{int(h)}", f"{c:,}"] for h, c in counts]
    return two_col(rows, ["Height (in)", "Players"])


HR_SORTED = ", ".join(str(x) for x in sorted(hr))

QUESTIONS = [
    dict(
        title="Mean and median by hand",
        concept="the **mean** is the balance point; the **median** is the middle value of the sorted data, and it's **resistant**",
        data=hr_table(nl) + '<p class="muted">Home runs by each of the 15 National League teams, 2023 season.</p>',
        task="""<p>(a) Find the mean and the median number of home runs.</p>
          <p>(b) Suppose the Atlanta Braves had hit 207 home runs instead of 307. Find the new mean and median.</p>
          <p>(c) Use your answers to explain what it means for a statistic to be <em>resistant</em>.</p>""",
        check="The median is the Chicago Cubs' total. In (b), one of the two statistics doesn't change at all.",
        hint="Sort the 15 values first. With n = 15, the median is in position (15 + 1)/2 = 8.",
        solution="""<p>(a) The 15 totals add to 2,943, so the mean is 2,943 / 15 = <strong>196.2 home runs</strong>. Sorted, the 8th value is <strong>196</strong> (the Cubs), so the median is 196 home runs.</p>
          <p>(b) The total drops by 100 to 2,843, so the mean drops to 2,843 / 15 = <strong>189.5</strong>. The Braves are still above the middle, so the 8th value is still 196: the median is <strong>196</strong>, unchanged.</p>
          <p>(c) Changing one extreme value by 100 home runs moved the mean by 6.7 but didn't move the median at all. The median only depends on which value is in the middle, not on how far away the extreme values are, so it's resistant to them. The mean uses every value's size, so it isn't.</p>""",
    ),
    dict(
        title="Which center tells the story?",
        concept="in a **right-skewed** distribution the mean is pulled toward the tail, above the median",
        data=fig("../../lesson-1/img/salaries.png", "Histogram of 2016 MLB salaries, strongly skewed right: most players in the lowest bin, a long tail out to 33 million dollars.",
                 "The 2016 salaries from Lesson 1.1, Q8 (n = 853)."),
        task="""<p>For these 853 salaries, one center is $1,500,000 and the other is $4,396,410.</p>
          <p>(a) Which is the mean and which is the median? Explain how you know without calculating.</p>
          <p>(b) A sports-radio host says "the typical MLB player makes about $4.4 million." Is that a fair summary? What would you report instead?</p>
          <p>(c) A team owner wants to know the total amount paid to all 853 players. Which center is more useful for that, and what's the total?</p>""",
        check="The total in (c) is about $3.75 billion.",
        hint="Which direction is the long tail? The mean gets pulled toward it. For (c), mean = total ÷ n, so total = mean × n.",
        solution="""<p>(a) The distribution is strongly skewed right, and the few huge salaries pull the mean up toward the tail. So the larger value, <strong>$4,396,410, is the mean</strong>, and <strong>$1,500,000 is the median</strong>.</p>
          <p>(b) Not really. In the data, 69% of players earned less than the mean, so it isn't typical. The <strong>median, $1.5 million</strong>, is a better description of a typical player: half earned less and half earned more, and it's resistant to the stars' salaries.</p>
          <p>(c) The <strong>mean</strong>: since mean = total ÷ n, the total is 853 × $4,396,410 ≈ <strong>$3.75 billion</strong>. You can't recover the total from the median. The mean isn't wrong for skewed data; it answers a different question.</p>""",
    ),
    dict(
        title="Standard deviation by hand",
        concept="the **standard deviation** s is the typical distance of the values from the mean: s = √(Σ(x − x̄)² / (n − 1))",
        data=table(["Team", "Wins"], [[n, w] for n, w in ne[["name", "W"]].values.tolist()])
        + '<p class="muted">Wins by the five teams in the National League East, 2023 season.</p>',
        task="""<p>(a) Calculate the standard deviation of the wins by hand. Show a table of deviations and squared deviations.</p>
          <p>(b) Interpret the standard deviation in context.</p>
          <p>(c) The five NL Central teams averaged 80.8 wins with a standard deviation of 7.92 wins. What does that say about the two divisions?</p>""",
        check="The squared deviations add to 682.8, and s is just over 13 wins.",
        hint="Mean first: 424 / 5 = 84.8. Then for each team, x − 84.8, square it, add the squares, divide by n − 1 = 4, and take the square root.",
        solution="""<div class="table-wrap"><table><thead><tr><th>Wins x</th><th>x − x̄</th><th>(x − x̄)²</th></tr></thead><tbody>
          <tr><td>104</td><td>19.2</td><td>368.64</td></tr><tr><td>90</td><td>5.2</td><td>27.04</td></tr>
          <tr><td>84</td><td>−0.8</td><td>0.64</td></tr><tr><td>75</td><td>−9.8</td><td>96.04</td></tr>
          <tr><td>71</td><td>−13.8</td><td>190.44</td></tr><tr><td><strong>Sum</strong></td><td>0</td><td><strong>682.8</strong></td></tr></tbody></table></div>
          <p>(a) Variance s² = 682.8 / 4 = 170.7, so s = √170.7 ≈ <strong>13.07 wins</strong>. (Check: 1-Var Stats gives Sx = 13.07.) The deviations add to 0, as they always do.</p>
          <p>(b) The number of wins for NL East teams in 2023 typically varied from the mean of 84.8 wins by about 13.07 wins.</p>
          <p>(c) The NL Central's win totals were much less spread out (7.92 vs 13.07 wins): its teams were closer to each other in quality. The NL East had a wider gap between its best team (the Braves, 104 wins) and its worst (the Nationals, 71).</p>""",
    ),
    dict(
        title="Quartiles and the IQR",
        concept="**Q1** and **Q3** are the medians of the lower and upper halves; the **IQR** = Q3 − Q1 is the spread of the middle half",
        data=hr_table(al) + '<p class="muted">Home runs by each of the 15 American League teams, 2023 season.</p>',
        task="""<p>(a) Find the five-number summary.</p>
          <p>(b) Find and interpret the IQR.</p>
          <p>(c) Find the range. Why is the range so much bigger than the IQR here?</p>""",
        check="The median is 188 home runs (the Blue Jays).",
        hint="n = 15 is odd, so leave the median (the 8th value) out of both halves. Each half then has 7 values, and its median is its 4th value.",
        solution="""<p>Sorted: 124, 163, 165, 171, 171, 182, 183, <strong>188</strong>, 210, 219, 222, 230, 231, 233, 233.</p>
          <p>(a) Min = <strong>124</strong>. The lower half is the first 7 values, with middle value Q1 = <strong>171</strong>. Median = <strong>188</strong>. The upper half is the last 7, with middle value Q3 = <strong>230</strong>. Max = <strong>233</strong>.</p>
          <p>(b) IQR = 230 − 171 = <strong>59 home runs</strong>. The middle 50% of American League teams' home run totals in 2023 span 59 home runs.</p>
          <p>(c) Range = 233 − 124 = <strong>109 home runs</strong>. The range depends only on the two most extreme teams, and Cleveland's 124 is far below everyone else (the next lowest is 163). The IQR ignores the top and bottom quarters, so Cleveland doesn't affect it.</p>""",
    ),
    dict(
        title="Is it really an outlier? The 1.5 × IQR rule",
        concept="a value is an **outlier** if it's below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR",
        data=f'<p>All 30 MLB teams\' home runs in 2023, sorted:</p><p><code>{HR_SORTED}</code></p>'
        '<p class="muted">The same data as the dotplot in Lesson 1.1, Q5. The 307 is the Atlanta Braves; the 124 is the Cleveland Guardians.</p>',
        task="""<p>In Lesson 1.1 you saw that the Braves and the Guardians stand apart from the other teams.</p>
          <p>(a) Find the five-number summary.</p>
          <p>(b) Use the 1.5 × IQR rule to decide whether each of the two teams is an outlier. Show your work the way you would on the AP exam.</p>""",
        check="Only one of the two teams is an outlier, and the fence it crosses is 301.",
        hint="n = 30 is even, so the lower half is the first 15 values and Q1 is the 8th value. Q3 is the 8th value of the upper 15.",
        solution="""<p>(a) Min = <strong>124</strong>, Q1 = <strong>166</strong> (8th value), median = (188 + 196)/2 = <strong>192</strong>, Q3 = <strong>220</strong> (23rd value), max = <strong>307</strong>.</p>
          <p>(b) IQR = 220 − 166 = 54, so 1.5 × IQR = 81.</p>
          <p>Lower fence: Q1 − 1.5(IQR) = 166 − 81 = <strong>85</strong>. Since 124 &gt; 85, the Guardians are <strong>not</strong> an outlier.</p>
          <p>Upper fence: Q3 + 1.5(IQR) = 220 + 81 = <strong>301</strong>. Since 307 &gt; 301, the Braves' 307 home runs <strong>are</strong> an outlier.</p>
          <p>A value can look unusual on a graph without being an outlier by the rule. On the exam, always show the fence calculation and compare the value to it.</p>""",
    ),
    dict(
        title="Draw a modified boxplot",
        concept="a **modified boxplot**: whiskers stop at the most extreme values that aren't outliers; each outlier gets its own mark",
        data='<p>Use your five-number summary and fences from Q5 (all 30 teams\' 2023 home runs).</p>',
        task="""<p>(a) Draw a modified boxplot of the 30 home run totals, on a labeled number line.</p>
          <p>(b) Where does the right whisker end, and why there and not at 307?</p>
          <p>(c) What does the boxplot hide that the dotplot in Lesson 1.1 showed?</p>""",
        check="The right whisker ends at 249 (the Dodgers).",
        hint="The whisker goes to the largest value that is still inside the fence of 301. Look at the second-largest value in the list.",
        solution=fig("hr-boxplot.png", "Modified boxplot of 2023 team home runs: whiskers from 124 to 249, box from 166 to 220 with the median at 192, and a separate dot at 307 beyond the upper fence of 301.")
        + """<p>(b) The right whisker ends at <strong>249</strong>, the Dodgers, the largest value that isn't an outlier. 307 is beyond the upper fence of 301, so it gets its own dot. If the whisker went to 307, the outlier would be hidden. The left whisker goes all the way to 124, since that isn't an outlier.</p>
          <p>(c) The individual values, the clusters (around 165 and 220–235) and the gap between 249 and 307. A boxplot only shows five numbers and the outliers.</p>""",
    ),
    dict(
        title="Read a boxplot",
        concept="each of the four sections of a boxplot holds **about 25%** of the data, however long it is",
        data=fig("salary-boxplot.png", "Modified boxplot of 2016 salaries: a very short left whisker and lower box from about 0.5 to 1.5 million, a longer upper box to 6 million, a whisker to about 14 million, then many separate outlier dots stretching out to 33 million.",
                 "The same 853 salaries as Q2. Five-number summary: $507,500, $520,000, $1,500,000, $6,000,000, $33,000,000."),
        task="""<p>(a) Q1 is $520,000, barely above the minimum of $507,500. What does that tell you about the players at the bottom?</p>
          <p>(b) A student says: "The right part of the box is much longer than the left part, so more players earn between $1.5 million and $6 million than between $520,000 and $1.5 million." Is the student right?</p>
          <p>(c) Find the upper fence. In the data, 70 players are above it. What percent of players is that?</p>
          <p>(d) Some people say an outlier is a mistake that should be removed. Should these 70 salaries be removed?</p>""",
        check="(c) The upper fence is $14.22 million.",
        hint="For (b), each section between two of the five numbers holds about a quarter of the values. Length shows spread, not count.",
        solution="""<p>(a) At least a quarter of the players (in fact 218 of them) earned between $507,500 and $520,000. $507,500 was the league minimum salary, and 33 players earned exactly that, so the bottom of the distribution is packed against the minimum.</p>
          <p>(b) No. Each part of the box holds about 25% of the players. The right part is longer because those salaries are more <em>spread out</em>, not because there are more of them. This is the most common misreading of a boxplot.</p>
          <p>(c) IQR = $6,000,000 − $520,000 = $5,480,000. Upper fence = $6,000,000 + 1.5($5,480,000) = <strong>$14,220,000</strong>. 70/853 = <strong>8.2%</strong> of players are outliers.</p>
          <p>(d) No. They're real salaries, paid to the best players. In a strongly right-skewed distribution the 1.5 × IQR rule flags many real values. An outlier is a value worth a second look. Only remove it if it's a mistake, like a typo.</p>""",
    ),
    dict(
        title="Percentiles: where does one value stand?",
        concept="the **pth percentile** is the value with p% of the data **at or below** it",
        data=height_counts() + '<p class="muted">Heights of the 2,394 players who debuted 2010–2019 (the data from Lesson 1.1, Q7).</p>',
        task="""<p>(a) Aaron Judge is listed at 79 inches. At what percentile is his height?</p>
          <p>(b) José Altuve is listed at 66 inches, the shortest in the data. At what percentile is his height?</p>
          <p>(c) A 70-inch player says, "I'm at the 9th percentile, so I'm only 9% as tall as everyone else." Find his actual percentile and fix his interpretation.</p>
          <p>(d) The quartiles are Q1 = 72 and Q3 = 75 inches. Roughly what percentiles are they?</p>""",
        check="Judge is above the 99th percentile.",
        hint="Count the players at or below the height, then divide by 2,394. For (a), it's easier to count the players above 79 and subtract.",
        solution="""<p>(a) 12 + 3 + 2 = 17 players are taller than 79 inches, so 2,394 − 17 = 2,377 are at or below. 2,377/2,394 = 99.3%: Judge is at about the <strong>99th percentile</strong>.</p>
          <p>(b) 3 players are 66 inches, so 3/2,394 = 0.1%: Altuve is at about the <strong>0th percentile</strong> (0.1%).</p>
          <p>(c) 3 + 6 + 27 + 55 + 120 = 211 players are 70 inches or shorter. 211/2,394 = 8.8%, the <strong>9th percentile</strong>. It means about 9% of these players are as short as he is or shorter (about 91% are taller), not that he's 9% as tall.</p>
          <p>(d) Q1 is roughly the <strong>25th</strong> percentile and Q3 roughly the <strong>75th</strong>. With hundreds of players tied at each inch, it's only rough: 16.5% of players are 71 inches or less and 30.5% are 72 or less, so a 72-inch player is somewhere between the 17th and 31st percentiles. Likewise 75 inches covers the 64th to 79th.</p>""",
    ),
    dict(
        title="Compare two distributions",
        concept="compare **SOCS** with **comparison words** (greater than, more variable), and use the same measures for both groups",
        data=fig("weights.png", "Two histograms and parallel boxplots of player weights. The 1950s distribution is centered near 185 pounds and the 2010s distribution near 210 pounds and is more spread out. The 1950s boxplot has a low outlier far to the left at 65 pounds plus two at 140, and several high outliers; the 2010s has only high outliers.",
                 "Listed weights of MLB players by decade of debut. Data: Lahman Baseball Database.")
        + table(["Debuted", "n", "Mean", "SD", "Min", "Q1", "Median", "Q3", "Max"],
                [["1950s", "1,070", "184.4", "15.4", "65", "175", "185", "195", "255"],
                 ["2010s", "2,394", "211.2", "20.7", "155", "195", "210", "225", "315"]]),
        task="""<p>(a) Use the 1.5 × IQR rule to identify outliers in each group. (In the data, the 1950s group has 3 low and 7 high outliers.)</p>
          <p>(b) Compare the distributions of weight for players who debuted in the 1950s and the 2010s. Write it as you would on the AP exam.</p>""",
        check="The 1950s fences are 145 and 225 pounds; the 2010s fences are 150 and 270 pounds.",
        hint="Address shape, outliers, center and spread, each as a comparison. Since there are outliers, compare medians and IQRs.",
        solution="""<p>(a) <strong>1950s:</strong> IQR = 195 − 175 = 20, fences 175 − 30 = 145 and 195 + 30 = 225. The minimum, 65, is far below 145, and players over 225 pounds (up to 255) are high outliers. <strong>2010s:</strong> IQR = 225 − 195 = 30, fences 195 − 45 = 150 and 225 + 45 = 270. The minimum, 155, isn't an outlier; the 16 players over 270 pounds (up to 315) are.</p>
          <p class="check"><span class="label">Model answer</span> <strong>Shape:</strong> Both distributions are roughly symmetric and single-peaked; the 2010s weights are slightly skewed right. <strong>Outliers:</strong> The 1950s group has low outliers, including an extreme one at 65 pounds, and high outliers above 225 pounds; the 2010s group has only high outliers, above 270 pounds. <strong>Center:</strong> The median weight of players who debuted in the 2010s (210 pounds) is 25 pounds greater than the median for the 1950s (185 pounds). <strong>Spread:</strong> The weights of 2010s players are more variable (IQR = 30 pounds) than those of 1950s players (IQR = 20 pounds).</p>
          <p>Each part compares the two groups directly. Listing "the 1950s median is 185 and the 2010s median is 210" without saying which is greater doesn't earn credit.</p>""",
        note="The 65-pound player is Eddie Gaedel, who was 3 feet 7 inches tall. In 1951 the St. Louis Browns sent him up to bat once as a publicity stunt. He walked on four pitches and never played again. His record is correct, but he's nothing like the other players: report the outlier and say why it's there, rather than quietly deleting it.",
        note_label="Who weighed 65 pounds?",
    ),
    dict(
        title="Changing units: linear transformations",
        concept="adding a constant shifts center but not spread; multiplying by a constant scales both",
        data=table(["Statistic", "Wins"], [["Mean", "81"], ["Median", "82"], ["Standard deviation", "13.12"], ["IQR", "15"]])
        + '<p class="muted">Wins by the 30 MLB teams in 2023. Every team played 162 games.</p>',
        task="""<p>(a) Baseball fans often talk about "games above .500": wins − 81. Find the mean, median, standard deviation and IQR of games above .500.</p>
          <p>(b) Winning percentage is wins ÷ 162. Find the mean, median, standard deviation and IQR of winning percentage, to 3 decimal places.</p>
          <p>(c) How does the shape of the distribution of winning percentage compare to the shape of wins?</p>""",
        check="The mean winning percentage is exactly .500.",
        hint="Subtracting 81 changes measures of center and position, not spread. Dividing by 162 changes both.",
        solution="""<p>(a) Mean 81 − 81 = <strong>0</strong>, median 82 − 81 = <strong>1</strong>. Spread doesn't change: SD = <strong>13.12</strong> and IQR = <strong>15</strong> games.</p>
          <p>(b) Divide everything by 162: mean 81/162 = <strong>.500</strong>, median 82/162 = <strong>.506</strong>, SD 13.12/162 = <strong>.081</strong>, IQR 15/162 = <strong>.093</strong>.</p>
          <p>(c) The <strong>same</strong>. Adding, subtracting, multiplying or dividing every value by a constant never changes the shape of a distribution, only where it is and how wide it is.</p>""",
        note="Converting to percentages is what lets you compare teams across seasons of different lengths, like the 60-game 2020 season.",
        note_label="Why bother?",
    ),
]

INTRO = """
    <p class="check"><span class="label">Before you start</span> Read the
      <a href="../index.html">Unit 1 notes</a>, sections 6–10 (about 25 minutes):
      <a href="../index.html#center">center</a>, <a href="../index.html#spread">spread and position</a>,
      <a href="../index.html#boxplots">outliers and boxplots</a>, <a href="../index.html#compare">comparing distributions</a> and
      <a href="../index.html#transform">linear transformations</a>. You'll need paper, a pencil and a calculator.</p>

    <section>
      <h2>The data</h2>
      <p>Like Lesson 1.1, everything is real, from the <a href="https://sabr.org/lahman-database/">Lahman Baseball Database</a>. Several questions reuse Lesson 1.1's data, so you can see what the summary statistics add to the graphs you've already drawn.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Questions</th><th>Individuals</th><th>Variables used</th></tr></thead>
          <tbody>
            <tr><td>Q1, Q3–Q6, Q10</td><td>MLB teams in 2023 (all 30, or one league or division)</td><td>home runs, wins</td></tr>
            <tr><td>Q2, Q7</td><td>the 853 players paid by an MLB team in 2016</td><td>salary</td></tr>
            <tr><td>Q8</td><td>the 2,394 players who debuted 2010–2019</td><td>height</td></tr>
            <tr><td>Q9</td><td>players who debuted in the 1950s or 2010s</td><td>weight</td></tr>
          </tbody>
        </table>
      </div>
    </section>
"""

AFTER = """
    <section class="prose">
      <h2>Up next</h2>
      <ul>
        <li><strong>1.3 <a href="../lesson-3/index.html">The normal distribution</a>:</strong> z-scores, the empirical rule and normal calculations</li>
        <li><strong><a href="../quiz.html">Unit 1 quiz</a>:</strong> 15 multiple-choice questions on the whole unit</li>
      </ul>
      <p><a href="../lesson-1/index.html">← Lesson 1.1</a> · <a href="../index.html">Unit 1 notes</a> · <a href="../../index.html">AP Statistics course</a></p>
    </section>
"""


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    for draw in (fig_hr_boxplot, fig_salary_boxplot, fig_weights):
        draw()
    render_practice_page(
        HERE / "index.html",
        key=KEY,
        page_title="Lesson 1.2: Summary Statistics and Comparing Groups",
        crumbs=[("ap statistics", "../../index.html"), ("unit 1", "../index.html"), ("lesson 1.2", None)],
        badges=[("AP Statistics", ""), ("Unit 1 · Lesson 1.2", ""), ("Topics 1.7–1.9", "")],
        heading_html='Lesson 1.2: <span class="gradient-text">Summary statistics and comparing groups.</span>',
        lede_html="Ten questions on real Major League Baseball data. You'll calculate means, medians, standard deviations and quartiles by hand, test outliers with the 1.5 × IQR rule, draw and read boxplots, write an exam-style comparison of two groups, and change units.",
        stats=[(len(QUESTIONS), "questions"), ("50–60", "minutes"), ("100%", "real data")],
        intro_html=INTRO,
        questions=QUESTIONS,
        after_html=AFTER,
        root="../../../../",
    )
    print(f"All numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'index.html'}")


if __name__ == "__main__":
    main()

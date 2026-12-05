"""Builds AP Statistics Lesson 1.1, Graphing and describing data: baseball edition.

Outputs:
  img/*.png      the graphs students read in Q4, Q5, Q7, Q8 and Q9
  index.html     the lesson page

Everything lives in this file: the questions, the model answers, and the figures. Every number
in a check or model answer is computed from the Lahman data in data/lahman/ and asserted in
numbers(), so if the data changes the build fails instead of the page going wrong.

Covers topics 1.1–1.6 (variables, categorical tables and graphs, graphs of quantitative data,
describing a distribution). Summary statistics and boxplots are Lesson 1.2; normal is 1.3.

Run from anywhere:  python topics/ap-statistics/unit-1/lesson-1/build.py   (needs pandas, matplotlib)
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "tools"))
from lessonkit import DATA, render_practice_page  # noqa: E402

IMG = HERE / "img"
KEY = "apstat-1-1"
LAHMAN = DATA / "lahman"

BLUE, GRAY, INK, MUTED, SURFACE, ORANGE = "#2a78d6", "#c3c2b7", "#52514e", "#898781", "#fcfcfb", "#d9822b"
plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 200,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GRAY,
    "axes.grid": True, "axes.axisbelow": True, "grid.color": "#e1e0d9", "grid.linewidth": 0.8,
    "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "font.size": 9.5,
})


# ---------------------------------------------------------------------------- data
def load():
    people = pd.read_csv(LAHMAN / "People.csv")
    people["debut_year"] = pd.to_datetime(people["debut"], errors="coerce").dt.year
    teams = pd.read_csv(LAHMAN / "Teams.csv")
    salaries = pd.read_csv(LAHMAN / "Salaries.csv")
    return people, teams, salaries


people, teams, salaries = load()
debut_50s = people[people["debut_year"].between(1950, 1959)]
debut_10s = people[people["debut_year"].between(2010, 2019)]
t23 = teams[teams["yearID"] == 2023]
sal16 = salaries.loc[salaries["yearID"] == 2016, "salary"]
heights = debut_10s["height"]
SAMPLE_ROWS = [("Byron", "Buxton"), ("Joey", "Gallo"), ("Miguel", "Castro"), ("Elvis", "Araujo"), ("Odubel", "Herrera")]
SAL_EDGES = np.arange(0, 35e6, 2.5e6)


def pct(n, total):
    return round(100 * n / total, 1)


def numbers():
    """Every number quoted on the page, checked against the data."""
    b50 = debut_50s["bats"].value_counts()
    b10 = debut_10s["bats"].value_counts()
    assert debut_50s["bats"].notna().all() and debut_10s["bats"].notna().all()
    assert (len(debut_50s), b50["R"], b50["L"], b50["B"]) == (1070, 725, 308, 37)
    assert (len(debut_10s), b10["R"], b10["L"], b10["B"]) == (2394, 1569, 689, 136)
    assert [pct(b50[k], 1070) for k in "RLB"] == [67.8, 28.8, 3.5]
    assert [pct(b10[k], 2394) for k in "RLB"] == [65.5, 28.8, 5.7]
    assert len(teams.loc[teams["yearID"] == 1955]) == 16 and len(t23) == 30

    hr = t23.set_index("name")["HR"].sort_values()
    assert hr.iloc[-1] == 307 and hr.index[-1] == "Atlanta Braves"
    assert hr.iloc[-2] == 249 and hr.index[-2] == "Los Angeles Dodgers"
    assert hr.iloc[0] == 124 and hr.index[0] == "Cleveland Guardians" and hr.iloc[1] == 151
    assert teams["HR"].max() == 307 and set(teams.loc[teams["HR"] == 307, "yearID"]) == {2019, 2023}

    w = sorted(t23["W"])
    assert (t23["G"] == 162).all() and t23["W"].mean() == 81
    assert w[:3] == [50, 56, 59] and w[-3:] == [100, 101, 104] and w[14] == w[15] == 82
    assert t23.loc[t23["W"] == 50, "name"].item() == "Oakland Athletics"
    assert t23.loc[t23["W"] == 104, "name"].item() == "Atlanta Braves"
    assert [sum(s * 10 <= x < s * 10 + 10 for x in w) for s in range(5, 11)] == [3, 1, 9, 9, 5, 3]

    assert heights.notna().all() and len(heights) == 2394
    assert (heights.min(), heights.max(), heights.median(), heights.mode().item()) == (66, 82, 74, 74)
    assert (heights >= 72).sum() == 1999 and pct(1999, 2394) == 83.5

    assert len(sal16) == 853 and sal16.min() == 507_500 and sal16.max() == 33_000_000 and sal16.median() == 1_500_000
    assert np.histogram(sal16, bins=SAL_EDGES)[0][0] == 480 and pct(480, 853) == 56.3
    assert round((sal16 < 1e6).mean(), 2) == 0.43 and round((sal16 < 5e6).mean(), 2) == 0.70
    assert round((sal16 >= 10e6).mean(), 2) == 0.15
    kershaw = salaries[(salaries["yearID"] == 2016) & (salaries["salary"] == 33_000_000)]["playerID"].item()
    assert people.loc[people["playerID"] == kershaw, "nameLast"].item() == "Kershaw"


# ---------------------------------------------------------------------------- figures
def fig_misleading():
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    vals = [67.8, 65.5]
    ax.bar(["1950s debuts", "2010s debuts"], vals, color=["#c0392b", "#c0392b"], width=0.55)
    ax.set_ylim(65, 68.5)
    ax.set_title("RIGHT-HANDED HITTERS ARE DISAPPEARING!")
    ax.set_ylabel("% of new players who bat right-handed")
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    fig.savefig(IMG / "misleading.png", bbox_inches="tight")
    plt.close(fig)


def fig_hr_dotplot():
    fig, ax = plt.subplots(figsize=(10, 2.6))
    seen = {}
    for x in sorted(5 * round(v / 5) for v in t23["HR"]):  # rounded to the nearest 5 so near-ties stack
        seen[x] = seen.get(x, 0) + 1
        ax.scatter(x, seen[x], s=40, color=BLUE, edgecolor=SURFACE, linewidth=1)
    ax.set_title("Home runs hit by each MLB team, 2023 season (30 teams)")
    ax.set_xlabel("Team home runs (rounded to the nearest 5)")
    ax.set_xlim(110, 320)
    ax.set_ylim(0.4, 7.5)
    ax.set_yticks([])
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMG / "hr-dotplot.png", bbox_inches="tight")
    plt.close(fig)


def fig_heights():
    counts = heights.value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(9, 3.4))
    ax.bar(counts.index, counts.values, width=1.0, color=BLUE, edgecolor=SURFACE, linewidth=1.2)
    for x, c in counts.items():
        ax.text(x, c + 8, str(c), ha="center", fontsize=7.8, color=INK)
    ax.set_title("Heights of MLB players who debuted 2010–2019 (n = 2,394)")
    ax.set_xlabel("Height (inches)")
    ax.set_ylabel("Number of players")
    ax.set_xticks(range(66, 83))
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    fig.savefig(IMG / "heights.png", bbox_inches="tight")
    plt.close(fig)


def fig_salaries():
    fig, ax = plt.subplots(figsize=(9, 3.4))
    ax.hist(sal16 / 1e6, bins=SAL_EDGES / 1e6, color=BLUE, edgecolor=SURFACE, linewidth=1.2)
    ax.set_title("Salaries of MLB players, 2016 season (n = 853)")
    ax.set_xlabel("Salary ($ millions)")
    ax.set_ylabel("Number of players")
    ax.set_xticks(SAL_EDGES[::2] / 1e6)
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    fig.savefig(IMG / "salaries.png", bbox_inches="tight")
    plt.close(fig)


def fig_salary_cumulative():
    xs = np.arange(0, 35, 1)
    ys = [(sal16 < x * 1e6).mean() for x in xs]
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.plot(xs, ys, color=BLUE, marker="o", markersize=3.5, linewidth=2)
    ax.set_title("Cumulative relative frequency of 2016 MLB salaries")
    ax.set_xlabel("Salary ($ millions)")
    ax.set_ylabel("Proportion of players earning less")
    ax.set_xlim(0, 34)
    ax.set_ylim(0, 1.02)
    ax.set_xticks(range(0, 35, 2))
    ax.set_yticks(np.arange(0, 1.01, 0.1))
    fig.tight_layout()
    fig.savefig(IMG / "salary-cumulative.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------------------- page pieces
def fig(src, alt, caption=""):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure class="target"><img src="img/{src}" alt="{alt}" loading="lazy">{cap}</figure>'


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def sample_table():
    rows = []
    for first, last in SAMPLE_ROWS:
        r = people[(people["nameFirst"] == first) & (people["nameLast"] == last) & (people["debut_year"] == 2015)].iloc[0]
        rows.append([f"{first} {last}", r["birthCountry"], r["bats"], r["throws"], int(r["height"]), int(r["weight"])])
    return table(["Player", "Birth country", "Bats", "Throws", "Height (in)", "Weight (lb)"], rows)


def wins_table():
    w = t23.sort_values("name")[["name", "W"]].values.tolist()
    half = (len(w) + 1) // 2
    rows = [[*w[i], *(w[i + half] if i + half < len(w) else ["", ""])] for i in range(half)]
    return table(["Team", "Wins", "Team", "Wins"], rows)


STEMPLOT = """<pre><code> 5 | 0 6 9
 6 | 1
 7 | 1 1 3 5 6 6 8 8 9
 8 | 2 2 2 3 4 4 7 8 9
 9 | 0 0 0 2 9
10 | 0 1 4          Key: 7 | 1 = 71 wins</code></pre>"""


# ---------------------------------------------------------------------------- questions
QUESTIONS = [
    dict(
        title="Who and what: individuals and variables",
        concept="**individuals** are who or what the data describes; **variables** are what's recorded about each one",
        data=sample_table() + '<p class="muted">Five of the players who made their MLB debut in 2015, from the Lahman Baseball Database.</p>',
        task="""<p>(a) What are the individuals in this table?</p>
          <p>(b) Classify each of the five variables as categorical or quantitative.</p>
          <p>(c) A classmate recodes Bats as 1 = R, 2 = L, 3 = B so it's "a number now." Does that make it quantitative?</p>""",
        check="Three of the five variables are categorical.",
        hint="For each column, ask: would an average of this column mean anything?",
        solution="""<p>(a) The individuals are MLB players (here, five players who debuted in 2015). Each row is one player.</p>
          <p>(b) <strong>Categorical:</strong> birth country, bats, throws. <strong>Quantitative:</strong> height (inches) and weight (pounds).</p>
          <p>(c) No. The numbers are just labels for groups. An "average batting hand" of 1.6 means nothing, so Bats is still categorical, the same way zip codes and jersey numbers are.</p>""",
    ),
    dict(
        title="Count it up: frequency tables",
        concept="**relative frequency** = category count ÷ total",
        data=table(["Bats", "Number of players"], [["Right (R)", "1,569"], ["Left (L)", "689"], ["Both / switch hitter (B)", "136"], ["<strong>Total</strong>", "<strong>2,394</strong>"]])
        + '<p class="muted">Batting hand of every player who debuted in MLB from 2010 to 2019.</p>',
        task="""<p>(a) Add a relative frequency column, as percentages to one decimal place.</p>
          <p>(b) Sketch a bar chart of the relative frequencies. Label both axes.</p>
          <p>(c) Write one sentence describing the distribution of batting hand, in context.</p>""",
        check="Left-handed hitters are 28.8%. Your three percentages should add to 100%.",
        hint="Divide each count by 2,394, the total, then multiply by 100.",
        solution="""<p>(a) Right: 1,569/2,394 = <strong>65.5%</strong>. Left: 689/2,394 = <strong>28.8%</strong>. Both: 136/2,394 = <strong>5.7%</strong>.</p>
          <p>(b) Three separate bars (with gaps between them, since these are categories), heights 65.5, 28.8 and 5.7. Vertical axis: "Percent of players," starting at 0. Horizontal axis: "Batting hand."</p>
          <p>(c) Most players who debuted in the 2010s bat right-handed (65.5%), a bit more than a quarter bat left-handed (28.8%), and only 5.7% are switch hitters.</p>""",
    ),
    dict(
        title="Compare fairly: counts vs percentages",
        concept="compare groups of **different sizes** with relative frequencies, not counts",
        data=table(["Bats", "1950s debuts", "2010s debuts"], [["Right", "725", "1,569"], ["Left", "308", "689"], ["Both", "37", "136"], ["<strong>Total</strong>", "<strong>1,070</strong>", "<strong>2,394</strong>"]]),
        task="""<p>A sports blog writes: <em>"Switch hitting is booming. There were 136 new switch hitters in the 2010s, almost four times as many as the 37 in the 1950s."</em></p>
          <p>(a) Why is comparing 136 to 37 misleading?</p>
          <p>(b) Make a fair comparison of switch hitters in the two decades, and say whether the blog's claim holds up.</p>""",
        check="Switch hitters went from 3.5% to 5.7% of new players.",
        hint="How many players debuted in each decade in total? MLB had 16 teams in the 1950s and 30 in the 2010s.",
        solution="""<p>(a) Far more players debuted in the 2010s (2,394) than in the 1950s (1,070), partly because MLB grew from 16 teams to 30. With more than twice as many players, you'd expect more of every kind, so the raw counts can't be compared directly.</p>
          <p>(b) 37/1,070 = <strong>3.5%</strong> of 1950s debuts were switch hitters, compared with 136/2,394 = <strong>5.7%</strong> of 2010s debuts. Switch hitting did become more common, but the share grew about 1.6 times (5.7 ÷ 3.5), not almost 4 times. The blog's claim exaggerates the change.</p>""",
        note="The right-handed share fell slightly (67.8% → 65.5%) and the left-handed share was the same both decades (28.8%).",
        note_label="Also notice",
    ),
    dict(
        title="Spot the trick: misleading graphs",
        concept="a bar chart's vertical axis must **start at zero**",
        data=fig("misleading.png", "A red bar chart titled RIGHT-HANDED HITTERS ARE DISAPPEARING! The vertical axis runs only from 65 to 68.5 percent. The 1950s bar reaches 67.8 and the 2010s bar reaches 65.5, so the 2010s bar looks tiny.",
                 "A graph made from the real percentages in Q3."),
        task="""<p>(a) Looking only at the bars, about how many times taller is the 1950s bar than the 2010s bar? What are the actual percentages?</p>
          <p>(b) Explain what makes this graph misleading, and how to fix it.</p>""",
        check="The actual drop is 2.3 percentage points.",
        hint="Look at where the vertical axis starts.",
        solution="""<p>(a) The 1950s bar looks more than 5 times taller (it rises about 2.8 units above the bottom of the axis; the 2010s bar rises about 0.5). The actual percentages are 67.8% and 65.5%, a difference of only 2.3 percentage points.</p>
          <p>(b) The vertical axis starts at 65% instead of 0. A bar's height is supposed to represent its value, so cutting off the bottom makes a small difference look huge. The fix is to start the axis at 0%, which shows two bars of almost equal height. (The all-caps title also claims more than the data shows: two-thirds of new players still bat right-handed.)</p>""",
    ),
    dict(
        title="Dotplots: gaps and outliers",
        concept="read a **dotplot** for **gaps**, **clusters** and **outliers**: values that stand apart from the rest",
        data=fig("hr-dotplot.png", "Dotplot of 2023 team home runs. Most teams fall between about 150 and 250 home runs. One dot sits alone at 124 on the left, and one sits far to the right at 307.",
                 "Each dot is one team. Data: Lahman Baseball Database."),
        task="""<p>(a) Identify any values that stand apart from the overall pattern, and estimate them from the graph.</p>
          <p>(b) Describe any gaps.</p>
          <p>(c) Without the unusual values, how would you describe the shape?</p>""",
        check="The dot on the far right is about 180 home runs more than the one on the far left.",
        hint="Look for dots with empty space between them and the rest of the data.",
        solution="""<p>(a) One team, at about 305 on the graph, stands far above every other team. That's the Atlanta Braves, with exactly <strong>307</strong> home runs. The next highest is the Dodgers with 249. At the low end, the Cleveland Guardians' <strong>124</strong> home runs are somewhat separate from the next lowest team (151). Both are possible outliers. (You'll test them with the 1.5 × IQR rule in Lesson 1.2.)</p>
          <p>(b) There's a large gap between about 250 and 307 home runs, with no teams in it, and a smaller gap between 124 and 151.</p>
          <p>(c) The other 28 teams spread out from about 150 to 250 home runs without one clear peak: there's a cluster of teams around 165 home runs and a smaller one around 220–235. Overall it's roughly symmetric, centered near 200 home runs. Clusters like these in a small dataset (28 teams) can easily be chance, so don't read too much into them.</p>""",
        note="The Braves' 307 home runs tied the all-time record for a team in a season, set by the 2019 Minnesota Twins. Outliers are often the most interesting values in the data, not mistakes.",
        note_label="Context",
    ),
    dict(
        title="Build a stemplot",
        concept="a **stemplot** keeps every value: stems are the tens digits, leaves the ones digits, plus a **key**",
        data=wins_table() + '<p class="muted">Wins by each MLB team in the 2023 season. Every team played 162 games.</p>',
        task="""<p>Make a stemplot of the 30 win totals. Put the leaves on each stem in order, and include a key.</p>""",
        check="Your stems should run 5 to 10 and hold 3, 1, 9, 9, 5 and 3 leaves.",
        hint="Write the stems 5, 6, 7, 8, 9, 10 in a column first. Then go down the table once, adding each team's ones digit to its stem, and sort the leaves at the end.",
        solution=STEMPLOT + """<p>Common mistakes: forgetting the key (without it, 7 | 1 could mean 7.1 or 710), leaving leaves unsorted, and writing two-digit leaves for 100, 101 and 104. Those three go on a stem of 10, with leaves 0, 1 and 4.</p>""",
        note="Try it with split stems (each stem twice: leaves 0–4, then 5–9). With 30 values, does it show the shape better or worse?",
        note_label="Extension",
    ),
    dict(
        title="Read a histogram",
        concept="a **histogram** groups values into bins, which works for big datasets where a dotplot or stemplot would be too crowded",
        data=fig("heights.png", "Histogram of player heights from 66 to 82 inches, each bar one inch wide and labeled with its count: 3, 6, 27, 55, 120, 184, 336, 359, 430, 372, 270, 140, 52, 23, 12, 3, 2. The tallest bar is 74 inches.",
                 "Each bar is one inch of height. Data: Lahman Baseball Database."),
        task="""<p>(a) Why is a histogram a better choice than a dotplot for this data?</p>
          <p>(b) Describe the shape of the distribution.</p>
          <p>(c) What percent of these players are at least 6 feet (72 inches) tall?</p>
          <p>(d) Can you tell from the histogram how many players are exactly 6 feet 1½ inches tall? Why or why not?</p>""",
        check="(c) is between 80% and 85%.",
        hint="For (c), add the counts for the bars from 72 inches up, then divide by the total, 2,394.",
        solution="""<p>(a) There are 2,394 players. A dotplot would need 2,394 dots, with 430 stacked on one value; a histogram summarizes them in a few bars.</p>
          <p>(b) The distribution of heights is roughly symmetric and single-peaked, centered around 74 inches, with heights ranging from 66 to 82 inches.</p>
          <p>(c) 336 + 359 + 430 + 372 + 270 + 140 + 52 + 23 + 12 + 3 + 2 = 1,999 players. 1,999/2,394 = <strong>83.5%</strong> of these players are at least 6 feet tall.</p>
          <p>(d) No. A histogram shows how many values fall in each bin, not the individual values. (This dataset records heights in whole inches anyway.)</p>""",
    ),
    dict(
        title="Skewed distributions",
        concept="**skewed right** means a long tail toward larger values; the skew is named for the **tail**, not the peak",
        data=fig("salaries.png", "Histogram of 2016 MLB salaries in bins of 2.5 million dollars. The first bar, 0 to 2.5 million, is by far the tallest at 480 players. Bars get shorter moving right, with a few players spread out to 33 million.",
                 "Each bar covers $2.5 million. Data: Lahman Baseball Database."),
        task="""<p>(a) Describe the shape of the distribution of salaries.</p>
          <p>(b) The lowest salary in the data is $507,500 and the highest is $33,000,000. Use the context to explain why salaries have this shape.</p>
          <p>(c) The first bar holds 480 players. What percent of players is that?</p>""",
        check="(c) is just over half of the 853 players.",
        hint="Which direction does the long tail go? For (b), think about what stops salaries going any lower, and what lets a few go very high.",
        solution="""<p>(a) The distribution of 2016 MLB salaries is strongly <strong>skewed right</strong>, with a single peak in the lowest bin ($0 to $2.5 million) and a long tail stretching out to $33 million.</p>
          <p>(b) $507,500 was MLB's minimum salary in 2016, so no player could earn less, and many players (rookies and players early in their careers) earn at or near it. Salaries are bunched up against that floor. There's no ceiling, though: a few star players earn many times the minimum, such as Clayton Kershaw at $33 million. That produces the long right tail.</p>
          <p>(c) 480/853 = <strong>56.3%</strong> of players earned less than $2.5 million.</p>""",
        note="Incomes, house prices and wait times are usually skewed right for the same reason: a hard floor, and no ceiling.",
        note_label="Pattern",
    ),
    dict(
        title="Cumulative relative frequency",
        concept="a **cumulative relative frequency graph** shows what proportion of values are below each value, so you can read percentiles off it",
        data=fig("salary-cumulative.png", "A curve that rises steeply from 0 at 0 dollars to about 0.43 at 1 million and 0.70 at 5 million, then flattens, reaching about 0.85 at 10 million and 1.0 at 34 million.",
                 "The same 853 salaries as Q8."),
        task="""<p>Estimate from the graph:</p>
          <p>(a) the percent of players who earned less than $5 million.</p>
          <p>(b) the median salary (the 50th percentile).</p>
          <p>(c) the percent of players who earned $10 million or more.</p>
          <p>(d) Why is the graph steepest on the far left?</p>""",
        check="(a) is about 70%.",
        hint="For (a), go up from $5 million to the curve, then across. For (b), go across from 0.5 to the curve, then down. For (c), find the percent below $10 million and subtract from 100%.",
        solution="""<p>(a) At $5 million the curve is at about 0.70, so about <strong>70%</strong> of players earned less than $5 million.</p>
          <p>(b) The curve crosses 0.5 between $1 million and $2 million, just before $2 million, so the median salary is roughly <strong>$1.8–1.9 million</strong>. (The exact median is $1,500,000. The graph only has a point every $1 million and connects them with straight lines, so any estimate between $1 million and $2 million is reasonable. Readings from a cumulative graph are always estimates.)</p>
          <p>(c) About 85% earned less than $10 million, so about <strong>15%</strong> earned $10 million or more.</p>
          <p>(d) A steep section means many players have salaries in that range. Most players earn close to the minimum, so the curve climbs fast at low salaries and then flattens out across the long right tail, where there are few players.</p>""",
    ),
    dict(
        title="Put it together: describe a distribution",
        concept="a full description uses **SOCS** (shape, outliers, center, spread) **in context**",
        data=STEMPLOT + '<p class="muted">Your stemplot from Q6: wins by each MLB team, 2023.</p>',
        task="""<p>Describe the distribution of team wins in the 2023 MLB season. This is a free-response question: write it in full sentences as you would on the AP exam.</p>""",
        check="Your answer should include all four parts of SOCS, and say \"wins\" and \"2023 MLB teams\" (or similar).",
        hint="The median is the average of the 15th and 16th values. For spread, the range is enough for now. You'll learn the IQR and standard deviation in Lesson 1.2.",
        solution="""<p class="check"><span class="label">Model answer</span> The distribution of wins for the 30 MLB teams in 2023 is roughly symmetric and single-peaked, with most teams winning between 71 and 92 games. It may be slightly skewed left, because three teams won far fewer games than the rest: the Oakland Athletics' 50 wins are a possible low outlier. The median is 82 wins, and the number of wins ranges from 50 (Oakland) to 104 (Atlanta), a range of 54 wins.</p>
          <p>What a reader would check for: <strong>shape</strong> (roughly symmetric or slightly left-skewed are both reasonable here), <strong>outliers</strong> (mentioning the low values or saying there are no clear outliers, either justified from the graph), <strong>center</strong> (a correct median of 82, or an estimate near it), <strong>spread</strong> (a range or the minimum and maximum), and <strong>context</strong> throughout. An answer that leaves out any of the four, or never mentions wins, loses credit.</p>""",
        note="The mean is exactly 81 wins, not by chance: every game has one winner and one loser, so across all teams wins equal losses, and each team played 162 games. The median (82) is close to it, as you'd expect for a roughly symmetric distribution.",
        note_label="Why 81?",
    ),
]

INTRO = """
    <p class="check"><span class="label">Before you start</span> Read the
      <a href="../index.html">Unit 1 notes</a>, sections 1–5 (about 25 minutes). This lesson practices
      <a href="../index.html#variables">variables</a>, <a href="../index.html#categorical">categorical data</a>,
      <a href="../index.html#graphs">graphs of quantitative data</a> and <a href="../index.html#describe">describing a distribution</a>.
      You'll need paper and a pencil; a calculator helps for the percentages.</p>

    <section>
      <h2>The data</h2>
      <p>All the data is real, from the <a href="https://sabr.org/lahman-database/">Lahman Baseball Database</a>, a free record of every Major League Baseball player, team and season. You don't need to know anything about baseball. The questions use four pieces of it:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Questions</th><th>Individuals</th><th>Variables used</th></tr></thead>
          <tbody>
            <tr><td>Q1–Q4</td><td>players who debuted in the 1950s or 2010s</td><td>birth country, batting hand (right, left or both), throwing hand, height, weight</td></tr>
            <tr><td>Q5, Q6, Q10</td><td>the 30 MLB teams in 2023</td><td>home runs, wins</td></tr>
            <tr><td>Q7</td><td>the 2,394 players who debuted 2010–2019</td><td>height</td></tr>
            <tr><td>Q8, Q9</td><td>the 853 players paid by an MLB team in 2016</td><td>salary</td></tr>
          </tbody>
        </table>
      </div>
    </section>
"""

AFTER = """
    <section class="prose">
      <h2>Up next</h2>
      <ul>
        <li><strong>1.2 <a href="../lesson-2/index.html">Summary statistics and comparing groups</a>:</strong> mean vs median, standard deviation and IQR, outliers, boxplots</li>
        <li><strong>1.3 <a href="../lesson-3/index.html">The normal distribution</a>:</strong> z-scores, the empirical rule and normal calculations</li>
        <li><strong><a href="../quiz.html">Unit 1 quiz</a>:</strong> 15 multiple-choice questions on the whole unit</li>
      </ul>
      <p><a href="../index.html">← Unit 1 notes</a> · <a href="../../index.html">AP Statistics course</a></p>
    </section>
"""


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    for draw in (fig_misleading, fig_hr_dotplot, fig_heights, fig_salaries, fig_salary_cumulative):
        draw()
    render_practice_page(
        HERE / "index.html",
        key=KEY,
        page_title="Lesson 1.1: Graphing and Describing Data",
        crumbs=[("ap statistics", "../../index.html"), ("unit 1", "../index.html"), ("lesson 1.1", None)],
        badges=[("AP Statistics", ""), ("Unit 1 · Lesson 1.1", ""), ("Topics 1.1–1.6", "")],
        heading_html='Lesson 1.1: <span class="gradient-text">Graphing and describing data.</span>',
        lede_html="Ten questions on real Major League Baseball data. You'll classify variables, build frequency tables and stemplots, read dotplots, histograms and cumulative graphs, catch a misleading chart, and finish with a full exam-style description of a distribution.",
        stats=[(len(QUESTIONS), "questions"), ("45–60", "minutes"), ("100%", "real data")],
        intro_html=INTRO,
        questions=QUESTIONS,
        after_html=AFTER,
        root="../../../../",
    )
    print(f"All numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'index.html'}")


if __name__ == "__main__":
    main()

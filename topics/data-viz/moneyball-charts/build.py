"""Builds everything for the Moneyball Charts lesson (intermediate data visualization in Python).

Outputs:
  downloads/moneyball-charts-starter.zip       blank notebook + the CSVs it reads
  downloads/moneyball-charts-solutions.ipynb   answers filled in and executed
  img/q1.png ... img/q10.png                   target charts, pulled from the executed solutions
  index.html                                   the lesson page

Everything lives in this file: questions, solutions, and the notebook setup.

Run from anywhere:  python topics/data-viz/moneyball-charts/build.py
(needs pandas, numpy, matplotlib, nbformat, nbconvert, ipykernel)
"""
import base64
import sys
from pathlib import Path

import nbformat as nbf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from lessonkit import Notebook, execute, render_lesson_page, write_starter_zip  # noqa: E402

DOWNLOADS = HERE / "downloads"
IMG = HERE / "img"
TABLES = ["Teams", "Salaries", "TeamsFranchises"]
STARTER_NAME = "moneyball-charts-starter"
SOLUTIONS_NAME = "moneyball-charts-solutions"

SETUP = '''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, PercentFormatter

# --- Colors: one job each ----------------------------------------------------
BLUE = "#2a78d6"   # the thing the chart is about
GRAY = "#c3c2b7"   # context: everything else
RED = "#e34948"    # the opposite of blue (below zero, below expected)
INK = "#52514e"    # text and annotations
MUTED = "#898781"  # reference lines

# --- A clean house style, applied to every chart -----------------------------
plt.rcParams.update({
    "figure.figsize": (8, 4.5),
    "figure.dpi": 110,
    "figure.facecolor": "#fcfcfb",
    "axes.facecolor": "#fcfcfb",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": GRAY,
    "axes.grid": True,
    "axes.axisbelow": True,
    "grid.color": "#e1e0d9",
    "grid.linewidth": 0.8,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.titlelocation": "left",
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "font.size": 10,
    "lines.linewidth": 2,
})

millions = FuncFormatter(lambda v, _: f"${v:,.0f}M")

# --- Data: one row per team-season, 1985-2016 --------------------------------
teams = pd.read_csv("data/Teams.csv")
salaries = pd.read_csv("data/Salaries.csv")
franchises = pd.read_csv("data/TeamsFranchises.csv")

payrolls = (salaries.groupby(["yearID", "teamID"], as_index=False)["salary"].sum()
                    .rename(columns={"salary": "payroll"}))
seasons = (teams.merge(payrolls, on=["yearID", "teamID"])
                .merge(franchises[["franchID", "franchName"]], on="franchID"))
seasons["win_pct"] = seasons["W"] / (seasons["W"] + seasons["L"])
seasons["rel_payroll"] = seasons["payroll"] / seasons.groupby("yearID")["payroll"].transform("mean")
seasons = seasons[["yearID", "teamID", "franchID", "franchName", "name",
                   "W", "L", "WSWin", "payroll", "win_pct", "rel_payroll"]]
seasons.head()
'''

COLUMNS = [
    ("seasons", "team per season (918 rows)",
     "yearID, teamID, franchID, franchName, name, W, L, WSWin, payroll, win_pct, rel_payroll"),
]

QUESTIONS = [
    dict(
        title="How fast did payrolls grow?",
        concept="`fig, ax = plt.subplots()`, line charts, axis formatters",
        task="Plot the **average team payroll** for each season, 1985–2016, as a line. Give it a title, show the y-axis in millions of dollars, and start the y-axis at zero.",
        hint="`seasons.groupby(\"yearID\")[\"payroll\"].mean() / 1e6` gives one value per year. Then `ax.plot(avg.index, avg.values)`. The setup cell defines a `millions` formatter: `ax.yaxis.set_major_formatter(millions)`. `ax.set_ylim(bottom=0)` pins the baseline.",
        check="One rising blue line, from about $10M in 1985 to $125M in 2016.",
        note="Always work with an `ax` object rather than `plt.` calls. Every chart below builds on it, and it's what makes multi-panel figures possible.",
        solution='''avg = seasons.groupby("yearID")["payroll"].mean() / 1e6

fig, ax = plt.subplots()
ax.plot(avg.index, avg.values, color=BLUE)
ax.set_title("Average MLB team payroll, 1985–2016")
ax.set_xlabel("Season")
ax.yaxis.set_major_formatter(millions)
ax.set_ylim(bottom=0)
plt.show()''',
    ),
    dict(
        title="Averages hide the spread",
        concept="`groupby().agg()` + `fill_between` for ranges",
        task="Show the **lowest, median, and highest** payroll in each season: a shaded band from lowest to highest, with the median as a line on top. Add a legend.",
        hint="`.agg([\"min\", \"median\", \"max\"])` gives three columns. `ax.fill_between(x, low, high, alpha=0.15)` draws the band; pass `label=` to each layer so `ax.legend()` can name them.",
        check="The band runs from $4.6M–$14.8M in 1985 to $57.1M–$223.0M in 2016. It widens much faster than the median rises.",
        note="Use a light tint of the *same* color for the band so it reads as \"the range of the line\", not a second series.",
        solution='''spread = seasons.groupby("yearID")["payroll"].agg(["min", "median", "max"]) / 1e6

fig, ax = plt.subplots()
ax.fill_between(spread.index, spread["min"], spread["max"], color=BLUE, alpha=0.15,
                linewidth=0, label="Lowest to highest payroll")
ax.plot(spread.index, spread["median"], color=BLUE, label="Median team")
ax.set_title("The gap between the richest and poorest teams kept widening")
ax.yaxis.set_major_formatter(millions)
ax.set_ylim(bottom=0)
ax.legend(loc="upper left", frameon=False)
plt.show()''',
    ),
    dict(
        title="Highlight the one that matters",
        concept="sorted horizontal bars, color for emphasis",
        task="Make a horizontal bar chart of every team's **2016 payroll**, sorted so the biggest is at the top. Color the World Series winner blue and every other team gray, and put the takeaway in the title.",
        hint="Filter to 2016 and `sort_values(\"payroll\")`: `barh` draws the first row at the bottom, so ascending order puts the biggest on top. Build a list of colors with `[BLUE if w == \"Y\" else GRAY for w in y2016[\"WSWin\"]]`.",
        check="30 bars. Yankees ($223M) and Dodgers ($221M) on top. The blue Cubs bar is 8th, at $154M.",
        note="When the story is about one bar, gray out the rest. Thirty different colors would make the reader hunt for it.",
        solution='''y2016 = seasons[seasons["yearID"] == 2016].sort_values("payroll")
colors = [BLUE if won == "Y" else GRAY for won in y2016["WSWin"]]

fig, ax = plt.subplots(figsize=(8, 8))
ax.barh(y2016["name"], y2016["payroll"] / 1e6, color=colors, height=0.7)
ax.set_title("2016: the champion Cubs had only the 8th-biggest payroll")
ax.xaxis.set_major_formatter(millions)
ax.grid(axis="y", visible=False)
ax.margins(y=0.01)
plt.show()''',
    ),
    dict(
        title="Does money buy wins?",
        concept="scatter plots, `alpha` for overplotting, reference lines",
        task="Scatter every team-season: **relative payroll** (x) against **win %** (y). Make the dots semi-transparent and add dashed reference lines at an average payroll (1.0) and a .500 record.",
        hint="`ax.scatter(x, y, alpha=0.35)` lets dense areas show up darker. `ax.axvline(1)` and `ax.axhline(0.5)` draw the reference lines. `PercentFormatter(1.0)` turns 0.55 into 55%.",
        check="918 dots, mostly between 0.5× and 1.5× payroll. A loose upward drift, plus one dot far to the right near 2.9× (the 2005 Yankees).",
        note="Relative payroll (team ÷ that year's average) is what makes 1985 and 2016 comparable on one axis. Raw dollars would split the plot into eras.",
        solution='''fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(seasons["rel_payroll"], seasons["win_pct"], s=24, color=BLUE, alpha=0.35, linewidths=0)
ax.axvline(1, color=MUTED, linewidth=1, linestyle="--")
ax.axhline(0.5, color=MUTED, linewidth=1, linestyle="--")
ax.set_title("Payroll vs. winning, every team-season 1985–2016")
ax.set_xlabel("Payroll relative to that season's league average (1.0 = average)")
ax.set_ylabel("Win %")
ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
plt.show()''',
    ),
    dict(
        title="Add the trend",
        concept="layering marks, `np.polyfit`, computed titles",
        task="Redraw the scatter with **gray** dots and add a **blue line of best fit**. Put the correlation in the title.",
        hint="`slope, intercept = np.polyfit(x, y, 1)` fits a straight line. Draw it over `x = np.linspace(x.min(), x.max(), 100)`. `seasons[\"rel_payroll\"].corr(seasons[\"win_pct\"])` gives r. Use an f-string for the title.",
        check="Slope ≈ 0.071 and r = 0.38. Going from average payroll to double the average buys about 7 points of win %, roughly 11–12 wins a season.",
        note="The dots become context, so they go gray; the line is the finding, so it gets the color.",
        solution='''x, y = seasons["rel_payroll"], seasons["win_pct"]
slope, intercept = np.polyfit(x, y, 1)
r = x.corr(y)
line_x = np.linspace(x.min(), x.max(), 100)

fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(x, y, s=24, color=GRAY, alpha=0.6, linewidths=0)
ax.plot(line_x, intercept + slope * line_x, color=BLUE)
ax.set_title(f"Money helps, but less than you'd think (r = {r:.2f})")
ax.set_xlabel("Payroll relative to league average")
ax.set_ylabel("Win %")
ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
plt.show()''',
    ),
    dict(
        title="Call out the stories",
        concept="`ax.annotate` with offsets and leader lines",
        task="On the gray scatter, highlight and label three team-seasons: the **2001 Mariners** (116 wins), the **2002 A's** (the *Moneyball* team), and the **2005 Yankees** (the biggest relative payroll ever).",
        hint="Look up each point with `seasons[(seasons[\"yearID\"] == 2001) & (seasons[\"teamID\"] == \"SEA\")]`. `ax.annotate(text, xy=(x, y), xytext=(dx, dy), textcoords=\"offset points\", arrowprops=dict(arrowstyle=\"-\"))` places a label nudged away from its point with a thin leader line.",
        check="Three blue dots with labels: the Mariners top-center (~72%), the A's on the left (~0.6× payroll, 64%), and the Yankees alone on the far right.",
        note="Label a few points that carry the story, never all of them. Keep label text in a neutral ink color; the dot carries the highlight.",
        solution='''callouts = {
    (2001, "SEA"): ("2001 Mariners: 116 wins", (14, -3)),
    (2002, "OAK"): ("2002 A's: the Moneyball team", (-20, 30)),
    (2005, "NYA"): ("2005 Yankees: 2.9× average payroll", (-170, 30)),
}

fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(seasons["rel_payroll"], seasons["win_pct"], s=24, color=GRAY, alpha=0.6, linewidths=0)
for (year, team), (label, offset) in callouts.items():
    row = seasons[(seasons["yearID"] == year) & (seasons["teamID"] == team)].iloc[0]
    point = (row["rel_payroll"], row["win_pct"])
    ax.scatter(*point, s=60, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
    ax.annotate(label, xy=point, xytext=offset, textcoords="offset points", fontsize=9, color=INK,
                arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=1))
ax.set_title("Three seasons that tell the story")
ax.set_xlabel("Payroll relative to league average")
ax.set_ylabel("Win %")
ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
plt.show()''',
    ),
    dict(
        title="One chart per decade",
        concept="small multiples: `plt.subplots(1, 4, sharex=True, sharey=True)`",
        task="Split the scatter into **four panels, one per decade**, side by side on shared axes. Title each panel with its decade and correlation, and give the figure an overall title.",
        hint="`axes` comes back as an array, so loop with `for ax, (decade, group) in zip(axes, seasons.groupby(seasons[\"yearID\"] // 10 * 10))`. Use `fig.suptitle()` for the overall title and `fig.supxlabel()` for one shared x label.",
        check="Four panels with identical axes. r = 0.19 (1980s), 0.40 (1990s), 0.43 (2000s), 0.35 (2010s). These match SQL lesson Q8.",
        note="Shared axes are the whole point: the eye compares the clouds directly. Small multiples beat stacking four colors in one crowded scatter.",
        solution='''decade = seasons["yearID"] // 10 * 10

fig, axes = plt.subplots(1, 4, figsize=(12, 3.8), sharex=True, sharey=True)
for ax, (start, group) in zip(axes, seasons.groupby(decade)):
    r = group["rel_payroll"].corr(group["win_pct"])
    ax.scatter(group["rel_payroll"], group["win_pct"], s=14, color=BLUE, alpha=0.4, linewidths=0)
    ax.set_title(f"{start}s   r = {r:.2f}", fontsize=11)
axes[0].set_ylabel("Win %")
axes[0].yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
fig.supxlabel("Payroll relative to league average", color=INK, fontsize=10)
fig.suptitle("Money mattered most in the 2000s", x=0.01, ha="left", fontweight="bold", fontsize=13)
fig.tight_layout()
plt.show()''',
    ),
    dict(
        title="Two measures, two panels",
        concept="stacked panels with `sharex=True` instead of a dual axis",
        task="Show the **Yankees' payroll** and **win %** over time. Don't put them on one chart with two y-axes. Stack two panels that share the x-axis instead.",
        hint="`fig, (top, bottom) = plt.subplots(2, 1, sharex=True)`. Use win % rather than wins: the 1994 and 1995 seasons were cut short by a strike, so raw win totals dip for reasons that have nothing to do with performance.",
        check="Top: payroll climbs to about $200M+ in the late 2000s. Bottom: win % stays above .500 in every season after 1992.",
        note="Two y-axes on one chart (`ax.twinx()`) let you make any two lines appear correlated just by rescaling one axis. Separate panels on a shared x-axis are honest.",
        solution='''nyy = seasons[seasons["teamID"] == "NYA"].set_index("yearID")

fig, (top, bottom) = plt.subplots(2, 1, figsize=(8, 5.5), sharex=True)
top.plot(nyy.index, nyy["payroll"] / 1e6, color=BLUE)
top.set_title("Yankees payroll")
top.yaxis.set_major_formatter(millions)
top.set_ylim(bottom=0)

bottom.plot(nyy.index, nyy["win_pct"], color=BLUE)
bottom.axhline(0.5, color=MUTED, linewidth=1, linestyle="--")
bottom.set_title("Yankees win % (dashed line = .500)")
bottom.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
fig.tight_layout()
plt.show()''',
    ),
    dict(
        title="Every franchise, every season",
        concept="`pivot_table` + `imshow` heatmaps, sequential colormaps, colorbars",
        task="Build a heatmap of each franchise's **payroll rank** (1 = biggest) in every season: franchises as rows, seasons as columns. Sort rows by average rank and use a single-hue colormap where darker means richer.",
        hint="Add a rank with `seasons.groupby(\"yearID\")[\"payroll\"].rank(ascending=False)`, then `pivot_table(index=\"franchName\", columns=\"yearID\", values=\"rank\")`. Reorder rows with `grid.loc[grid.mean(axis=1).sort_values().index]`. `ax.imshow(grid, cmap=\"Blues_r\", aspect=\"auto\")` plus `fig.colorbar(im)`.",
        check="30 rows. The Yankees' row on top is almost solid dark (#1 in 20 of 32 seasons). Blank cells are seasons before a team existed (the Rockies and Marlins start in 1993).",
        note="Rank is ordered magnitude, so it gets one hue from light to dark. A rainbow colormap would invent boundaries that aren't in the data.",
        solution='''ranked = seasons.assign(rank=seasons.groupby("yearID")["payroll"].rank(ascending=False))
grid = ranked.pivot_table(index="franchName", columns="yearID", values="rank")
grid = grid.loc[grid.mean(axis=1).sort_values().index]

fig, ax = plt.subplots(figsize=(11, 8))
im = ax.imshow(grid, cmap="Blues_r", aspect="auto", vmin=1, vmax=30)
ax.set_yticks(range(len(grid)), grid.index)
ax.set_xticks(range(0, len(grid.columns), 5), grid.columns[::5])
ax.grid(False)
ax.tick_params(length=0)
for spine in ax.spines.values():
    spine.set_visible(False)
ax.set_title("Payroll rank by season: the Yankees led in 20 of 32 years")
fig.colorbar(im, ax=ax, label="Payroll rank (1 = biggest)", shrink=0.6)
plt.show()''',
    ),
    dict(
        title="The Moneyball chart",
        concept="diverging bars (conditional color around zero), `savefig`",
        task="For the **Oakland A's**, chart each season's **wins above or below** what their payroll predicted, using the line from Q5. Color seasons above expectations blue and below red, then save the figure as `athletics.png`.",
        hint="Expected wins = `(intercept + slope * rel_payroll) * (W + L)`. `np.where(diff >= 0, BLUE, RED)` builds the color list. Draw a zero line with `ax.axhline(0)`. Save with `fig.savefig(\"athletics.png\", dpi=200, bbox_inches=\"tight\")` **before** `plt.show()`.",
        check="32 bars: 17 above zero and 15 below. The tallest is 2002 at +26.7 wins, just ahead of 2001 (+26.6); the deepest is 1993 at −15.0. An `athletics.png` file appears next to the notebook.",
        note="Blue vs. red works because the two read as opposites, and zero is the neutral midpoint. Call `savefig` before `show`, because `show` can clear the figure.",
        solution='''x, y = seasons["rel_payroll"], seasons["win_pct"]
slope, intercept = np.polyfit(x, y, 1)

oak = seasons[seasons["franchID"] == "OAK"].set_index("yearID")
expected = (intercept + slope * oak["rel_payroll"]) * (oak["W"] + oak["L"])
diff = oak["W"] - expected

fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(diff.index, diff, color=np.where(diff >= 0, BLUE, RED), width=0.75)
ax.axhline(0, color=INK, linewidth=1)
ax.annotate(f"2002: +{diff[2002]:.1f} wins", xy=(2002, diff[2002]), xytext=(0, 6),
            textcoords="offset points", ha="center", fontsize=9, color=INK)
ax.margins(y=0.12)
ax.set_title("Oakland A's: wins above what their payroll predicted")
ax.set_ylabel("Wins vs. expected")
ax.grid(axis="x", visible=False)
fig.savefig("athletics.png", dpi=200, bbox_inches="tight")
plt.show()''',
    ),
]


def build_notebook(solutions=False):
    nb = Notebook()
    if solutions:
        nb.md("""
# Moneyball Charts — Solutions

Worked answers for every question, with the charts. **Try the starter notebook first.**

To re-run this notebook, put it in the same folder as the starter (next to the `data/` folder).
""")
    else:
        nb.md("""
# Moneyball Charts: telling the payroll story

You know the numbers: payroll explains only part of winning (r ≈ 0.38). Now **show** it. Ten charts, each adding one new matplotlib idea and one design idea, ending with the chart that sums up *Moneyball*.

**How to use this notebook**
1. Install once: `pip install pandas matplotlib` (or run the commented cell below).
2. Run the setup cell. It loads `data/` into one DataFrame, `seasons`, and sets a clean chart style.
3. Answer each question in the empty cell below it. Compare your chart with the **check**, and with the target chart on the lesson page.

*Data: [Lahman Baseball Database](https://sabr.org/lahman-database/), salaries 1985–2016.*
""")
    nb.code("# %pip install pandas matplotlib")
    nb.code(SETUP)
    nb.md("""
## What's in `seasons`

One row per team per season (918 rows):

| Column | Meaning |
|---|---|
| `yearID`, `teamID`, `name` | season, team code, team name |
| `franchID`, `franchName` | franchise (Expos and Nationals share one) |
| `W`, `L`, `win_pct` | wins, losses, W ÷ (W + L) |
| `WSWin` | `"Y"` if they won the World Series |
| `payroll` | total salaries, in dollars |
| `rel_payroll` | payroll ÷ that season's league average (1.0 = average) |

**Colors** are set up for you, each with one job: `BLUE` for the thing the chart is about, `GRAY` for context, and `RED` for the opposite of blue. `INK` and `MUTED` are for text and reference lines.
""")
    for i, q in enumerate(QUESTIONS, 1):
        nb.md(f"""
## Q{i}: {q["title"]}
**New idea:** {q["concept"]}

{q["task"]}

<details><summary>Hint</summary>

{q["hint"]}
</details>

**Check:** {q["check"]}

> **Design note:** {q["note"]}
""")
        nb.code(q["solution"] if solutions else "# Your chart here\n", tag=f"q{i}")
    nb.md("""
## Done? Next steps
- Restyle one chart for a dark background, or swap `BLUE` for your own color and see what still works.
- Pick your three strongest charts and write a one-paragraph story around each. That's a portfolio piece.
""")
    return nb.nb


def export_targets(nb):
    """Save each question's chart from the executed solutions as img/q{i}.png."""
    IMG.mkdir(exist_ok=True)
    for cell in nb.cells:
        tags = cell.get("metadata", {}).get("tags", [])
        if cell.cell_type != "code" or not tags:
            continue
        pngs = [o["data"]["image/png"] for o in cell.outputs if "image/png" in o.get("data", {})]
        assert len(pngs) == 1, f"{tags[0]} should produce exactly one chart, got {len(pngs)}"
        (IMG / f"{tags[0]}.png").write_bytes(base64.b64decode(pngs[0]))


def build_page():
    zip_mb = (DOWNLOADS / f"{STARTER_NAME}.zip").stat().st_size / 1e6
    questions = [dict(q, target=f"img/q{i}.png") for i, q in enumerate(QUESTIONS, 1)]
    render_lesson_page(
        HERE / "index.html",
        key="viz-moneyball",
        lang="python",
        page_title="Moneyball Charts",
        crumbs=[("data analytics", "../../data-analytics/index.html"), ("moneyball charts", None)],
        badges=[("Intermediate", "level-intermediate"), ("Python · pandas · matplotlib", "")],
        heading_html='Moneyball Charts: <span class="gradient-text">show, don\'t tell</span>',
        lede_html="Same baseball data as the SQL lesson, now as ten charts. Each one adds a matplotlib skill "
                  "(formatters, layering, annotation, small multiples, heatmaps) and a design habit "
                  "that makes the chart easier to read.",
        stats=[(len(QUESTIONS), "charts"), (1, "DataFrame"), (918, "team-seasons"), (0, "dual axes")],
        downloads=[
            dict(href=f"downloads/{STARTER_NAME}.zip", title="Starter notebook", primary=True,
                 desc=f"Blank notebook + the {len(TABLES)} CSV tables it reads", meta=f".zip · {zip_mb:.1f} MB"),
            dict(href=f"downloads/{SOLUTIONS_NAME}.ipynb", title="Solutions notebook",
                 desc="Every chart, already drawn, with code", meta=".ipynb"),
        ],
        steps=[
            "Download and unzip the starter. Keep the notebook next to its <code>data/</code> folder.",
            "Install once: <code>pip install pandas matplotlib jupyter</code>",
            "Run the setup cell. It builds the <code>seasons</code> DataFrame and a clean chart style.",
            "Draw each chart in the empty cell, then compare it with the target here.",
        ],
        tables=COLUMNS,
        tables_note_html='Built for you in the setup cell from the Teams, Salaries, and TeamsFranchises tables. '
                         'New to this data? Start with the <a href="../../sql/moneyball/index.html">Moneyball SQL</a> lesson.',
        questions=questions,
    )


if __name__ == "__main__":
    DOWNLOADS.mkdir(exist_ok=True)
    write_starter_zip(DOWNLOADS / f"{STARTER_NAME}.zip", STARTER_NAME, build_notebook(), TABLES)
    solved = execute(build_notebook(solutions=True), TABLES)
    nbf.write(solved, DOWNLOADS / f"{SOLUTIONS_NAME}.ipynb")
    export_targets(solved)
    build_page()
    print("Built downloads/, img/ and index.html")

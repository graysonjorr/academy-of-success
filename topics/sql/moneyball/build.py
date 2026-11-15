"""Builds everything for the Moneyball SQL lesson from one source of truth.

Outputs:
  downloads/moneyball-sql-starter.zip       blank notebook + the CSVs it reads
  downloads/moneyball-sql-solutions.ipynb   answers filled in and executed
  index.html                                the lesson page

Questions live in QUESTIONS below; answers live in solutions.sql (split on "-- Qn:" headers).

Run from anywhere:  python topics/sql/moneyball/build.py
(needs pandas, nbformat, nbconvert, ipykernel; SQLite comes with Python)
"""
import re
import sys
from pathlib import Path

import nbformat as nbf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from lessonkit import Notebook, execute, render_lesson_page, write_starter_zip  # noqa: E402

DOWNLOADS = HERE / "downloads"
TABLES = ["Teams", "Salaries", "People", "TeamsFranchises"]
STARTER_NAME = "moneyball-sql-starter"
SOLUTIONS_NAME = "moneyball-sql-solutions"

# (title, new SQL idea, task, hint, check)
QUESTIONS = [
    ("2016 standings", "`SELECT`, `WHERE`, `ORDER BY`",
     "List every team from 2016 with its team ID, name, wins, and losses — most wins first.",
     "Everything's in `Teams`. Filter on `yearID`; sort with `ORDER BY W DESC`.",
     "30 rows. Top row: Chicago Cubs, 103–58."),
    ("The highest-paid players of 2016", "`JOIN`, `LIMIT`",
     "Show the 10 biggest salaries in 2016 with the player's first and last name, team, and salary.",
     "`Salaries` has the money but only a `playerID`. `JOIN People p ON s.playerID = p.playerID` to get names. Give tables short aliases (`Salaries s`).",
     "10 rows. Top row: Clayton Kershaw, LAN, 33,000,000."),
    ("Team payrolls", "`GROUP BY` + `SUM`",
     "Total payroll for each team in 2016, biggest first.",
     "One row per team means `GROUP BY teamID`. Name your total with `SUM(salary) AS payroll`.",
     "30 rows. Top row: NYA (Yankees), about $223.0M."),
    ("Payroll next to wins", "joining on **two** columns, grouping after a join",
     "For 2016, show each team's name, wins, and total payroll on one row.",
     "A team-season is identified by `yearID` **and** `teamID`, so join on both: `ON t.yearID = s.yearID AND t.teamID = s.teamID`. Every non-aggregated column you SELECT must be in the GROUP BY.",
     "30 rows. Yankees: 84 wins on $223.0M. Texas: 95 wins on $176.0M."),
    ("Cost per win", "CTEs (`WITH ... AS`)",
     "Which 2016 teams paid the least per win? Show name, wins, payroll, and payroll ÷ wins, cheapest first.",
     "First build a named step: `WITH payrolls AS (SELECT yearID, teamID, SUM(salary) AS payroll FROM Salaries GROUP BY yearID, teamID)`. Then join `Teams` to `payrolls` like it's a normal table. You'll reuse this CTE in every question from here on. Divide with `p.payroll * 1.0 / t.W`: in SQLite a whole number divided by a whole number drops the decimals, and `* 1.0` makes it a decimal first.",
     "Top row: Cleveland Indians, 94 wins, about $791K per win."),
    ("Does the richest team win it all?", "window functions: `RANK() OVER (PARTITION BY ...)`",
     "Rank every team's payroll within its own season. Then list each World Series winner with its payroll rank that year. How many were #1?",
     "`RANK() OVER (PARTITION BY t.yearID ORDER BY p.payroll DESC)` ranks teams *within each year* without collapsing rows like GROUP BY would. Put that in a second CTE, then filter `WHERE WSWin = 'Y'` in the final SELECT (you can't filter on a window function in the same query's WHERE).",
     "31 rows (no World Series in 1994). 1985 Royals ranked 17th. Count the 1s yourself."),
    ("How much does money matter overall?", "window `AVG() OVER`, `CORR()`",
     "A $100M payroll meant something very different in 1990 than 2016. Compute each team-season's **relative payroll** (its payroll ÷ that season's league average) and its **win %** (W ÷ (W+L)). Then find the correlation between them across all seasons.",
     "`p.payroll / AVG(p.payroll) OVER (PARTITION BY t.yearID)` gives relative payroll. Use `t.W * 1.0 / (t.W + t.L)`: the same `* 1.0` trick from Q5, or every win % comes out as 0. Then `SELECT CORR(rel_payroll, win_pct) FROM ...`.",
     "One row: correlation ≈ 0.375 over 918 team-seasons."),
    ("Has money mattered more in some eras?", "grouping by a calculated column",
     "Repeat Q7's correlation, but per decade.",
     "`(yearID / 10) * 10 AS decade` turns 1997 into 1990: dividing whole numbers drops the remainder (1997 / 10 = 199). Then `GROUP BY decade`.",
     "4 rows: 1980s ≈ 0.185, 1990s ≈ 0.404, 2000s ≈ 0.434, 2010s ≈ 0.348."),
    ("The Moneyball question — who beat their payroll?", "regression in SQL (`REGR_SLOPE`, `REGR_INTERCEPT`), `CROSS JOIN`",
     "Fit a line predicting win % from relative payroll. Turn the prediction into **expected wins** (predicted win % × games played) and find the 10 team-seasons with the most wins above expected.",
     "One CTE computes `REGR_SLOPE(win_pct, rel_payroll)` and `REGR_INTERCEPT(win_pct, rel_payroll)` — a single row. `CROSS JOIN` that row onto every team-season so each row can use the slope and intercept.",
     "Top row: 2001 Seattle Mariners, 116 wins, ~33 above expected. Look for the 2002 Oakland A's in the top 3."),
    ("The most efficient franchises", "joining three tables",
     "Across all of 1985–2016, which franchises paid the least per win? Use franchise names, not team IDs (the Expos and Nationals should count as one franchise).",
     "`Teams.franchID` links to `TeamsFranchises.franchID`, which has `franchName`. Group by franchise, then total payroll ÷ total wins.",
     "30 rows. Top row: Pittsburgh Pirates, about $499K per win, with Oakland right behind."),
]

TABLE_GUIDE = [
    ("Teams", "team per season", "yearID, teamID, name, W, L, WSWin, franchID"),
    ("Salaries", "player per team per season", "yearID, teamID, playerID, salary"),
    ("People", "player", "playerID, nameFirst, nameLast"),
    ("TeamsFranchises", "franchise", "franchID, franchName"),
]


def load_solutions():
    """Split solutions.sql into {question number: SQL}, dropping each block's header comment."""
    text = (HERE / "solutions.sql").read_text()
    blocks = re.split(r"^-- Q(\d+):.*$", text, flags=re.M)[1:]
    return {int(n): body.strip() for n, body in zip(blocks[::2], blocks[1::2])}


def build_notebook(solutions=None):
    nb = Notebook()
    md, code = nb.md, nb.code

    if solutions:
        md("""
# Moneyball SQL — Solutions

Worked answers for every question, with results. **Try the starter notebook first** — you'll learn far more from getting stuck than from reading these.

To re-run this notebook, put it in the same folder as the starter (next to the `data/` folder).
""")
    else:
        md("""
# Moneyball SQL: are teams buying wins?

**The question:** From 1985 to 2016, how much did payroll actually buy in wins — and which teams beat the odds?

**How to use this notebook**
1. Install pandas once: `pip install pandas` (or run the commented cell below). The database, SQLite, comes with Python.
2. Run the setup cell (Shift+Enter). It loads the CSVs in `data/` into a database.
3. For each question, write your SQL between the triple quotes in `q(\"\"\" ... \"\"\")` and run the cell.
4. Each question has a **check** so you know if you got it right. Stuck? Read the hint first.

Questions build on each other: each one introduces one new SQL idea.

*Data: [Lahman Baseball Database](https://sabr.org/lahman-database/), salaries 1985–2016.*
""")

    code("# %pip install pandas")
    code(f"""
import sqlite3
import pandas as pd

# Load each CSV in data/ into a SQLite database in memory (sqlite3 comes with Python)
con = sqlite3.connect(":memory:")
for table in {TABLES!r}:
    pd.read_csv(f"data/{{table}}.csv").to_sql(table, con, index=False)

def q(sql):
    \"\"\"Run a SQL query and show the result as a table.\"\"\"
    if not sql.strip():
        print("Write your query between the triple quotes first.")
        return None
    return pd.read_sql_query(sql, con)

# SQLite doesn't have CORR, REGR_SLOPE or REGR_INTERCEPT built in (you'll need them in Q7-Q9),
# so we add them here. You don't need to understand this part.
class _Pairs:
    def __init__(self):
        self.xs, self.ys = [], []
    def step(self, y, x):
        if x is not None and y is not None:
            self.xs.append(x)
            self.ys.append(y)
    def sums(self):
        n = len(self.xs)
        mx, my = sum(self.xs) / n, sum(self.ys) / n
        sxx = sum((x - mx) ** 2 for x in self.xs)
        syy = sum((y - my) ** 2 for y in self.ys)
        sxy = sum((x - mx) * (y - my) for x, y in zip(self.xs, self.ys))
        return mx, my, sxx, syy, sxy

class _Corr(_Pairs):
    def finalize(self):
        if len(self.xs) < 2: return None
        mx, my, sxx, syy, sxy = self.sums()
        return sxy / (sxx * syy) ** 0.5

class _Slope(_Pairs):
    def finalize(self):
        if len(self.xs) < 2: return None
        mx, my, sxx, syy, sxy = self.sums()
        return sxy / sxx

class _Intercept(_Pairs):
    def finalize(self):
        if len(self.xs) < 2: return None
        mx, my, sxx, syy, sxy = self.sums()
        return my - sxy / sxx * mx

con.create_aggregate("CORR", 2, _Corr)
con.create_aggregate("REGR_SLOPE", 2, _Slope)
con.create_aggregate("REGR_INTERCEPT", 2, _Intercept)
""")

    guide = "\n".join(f"| `{t}` | {row} | {cols} |" for t, row, cols in TABLE_GUIDE)
    md(f"""
## Warm-up: look around the database

Before writing queries, see what's there. Run these three cells as-is.
- `sqlite_master` is SQLite's list of every table in the database.
- `pragma_table_info` shows a table's columns and types.
- `SELECT * ... LIMIT 5` shows a few sample rows.

| Table | One row per | Key columns |
|---|---|---|
{guide}

Salaries only cover **1985–2016**.
""")
    code('q("SELECT name FROM sqlite_master WHERE type = \'table\'")')
    code('q("SELECT name, type FROM pragma_table_info(\'Salaries\')")')
    code('q("SELECT * FROM Teams WHERE yearID = 2016 LIMIT 5")')

    for i, (title, concept, task, hint, check) in enumerate(QUESTIONS, 1):
        md(f"""
## Q{i}: {title}
**New idea:** {concept}

{task}

<details><summary>Hint</summary>

{hint}
</details>

**Check:** {check}
""")
        answer = f"\n{solutions[i]}\n" if solutions else "\n\n"
        code(f'q("""{answer}""")')

    md("""
## Done? Next steps
- Pick your 3–4 most interesting results and chart them (payroll vs. win % scatter, correlation by decade, top overachievers).
- Write it up as a project page — question, data, key queries, findings — and add it to your portfolio.
""")

    return nb.nb


def build_page(solutions):
    zip_mb = (DOWNLOADS / f"{STARTER_NAME}.zip").stat().st_size / 1e6
    questions = [
        dict(title=title, concept=concept, task=task, hint=hint, check=check, solution=solutions[i])
        for i, (title, concept, task, hint, check) in enumerate(QUESTIONS, 1)
    ]
    render_lesson_page(
        HERE / "index.html",
        key="sql-moneyball",
        lang="sql",
        page_title="Moneyball SQL",
        crumbs=[("data analytics", "../../data-analytics/index.html"), ("moneyball sql", None)],
        badges=[("Intermediate", "level-intermediate"), ("SQL · SQLite", "")],
        heading_html='Moneyball SQL: are teams <span class="gradient-text">buying wins?</span>',
        lede_html="From 1985 to 2016, how much did payroll actually buy in wins, and which teams beat the odds? "
                  "Each question on real MLB data adds a new SQL idea, from <code>JOIN</code>s to window functions "
                  "to a regression in pure SQL.",
        stats=[(len(QUESTIONS), "questions"), (len(TABLE_GUIDE), "tables"), (32, "seasons of salaries"), (918, "team-seasons")],
        downloads=[
            dict(href=f"downloads/{STARTER_NAME}.zip", title="Starter notebook", primary=True,
                 desc=f"Blank notebook + the {len(TABLES)} CSV tables it reads", meta=f".zip · {zip_mb:.1f} MB"),
            dict(href=f"downloads/{SOLUTIONS_NAME}.ipynb", title="Solutions notebook",
                 desc="Every answer, already run, with results", meta=".ipynb"),
        ],
        steps=[
            "Download and unzip the starter. Keep the notebook next to its <code>data/</code> folder.",
            "Install once: <code>pip install pandas jupyter</code> (SQLite comes with Python)",
            "Open the notebook in Jupyter or VS Code and run the setup cell.",
            'Write each answer inside <code>q(""" ... """)</code> and compare it to the check.',
        ],
        tables=TABLE_GUIDE,
        tables_note_html='Salaries cover 1985–2016. Data: <a href="https://sabr.org/lahman-database/">Lahman Baseball Database</a>.',
        questions=questions,
    )


if __name__ == "__main__":
    solutions = load_solutions()
    assert sorted(solutions) == list(range(1, len(QUESTIONS) + 1)), "solutions.sql must have one block per question"
    DOWNLOADS.mkdir(exist_ok=True)
    write_starter_zip(DOWNLOADS / f"{STARTER_NAME}.zip", STARTER_NAME, build_notebook(), TABLES)
    nbf.write(execute(build_notebook(solutions), TABLES), DOWNLOADS / f"{SOLUTIONS_NAME}.ipynb")
    build_page(solutions)
    print("Built downloads/ and index.html")

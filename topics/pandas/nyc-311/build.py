"""Builds everything for Lesson 1.1, Spreadsheet to pandas: what do New Yorkers complain about?

Outputs:
  downloads/nyc-311-starter.zip         blank notebook + requests.csv
  downloads/nyc-311-solutions.ipynb     answers filled in and executed
  index.html                            the lesson page

Everything lives in this file: questions, solutions, and the notebook text.
Data: data/nyc311/requests.csv (see data/nyc311/SOURCE.md). The checks below are
verified against that file by verify_checks() on every build.

Run from anywhere:  python topics/pandas/nyc-311/build.py
(needs pandas, nbformat, nbconvert, ipykernel)
"""
import sys
from pathlib import Path

import nbformat as nbf
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from lessonkit import DATA, Notebook, execute, render_lesson_page, write_starter_zip  # noqa: E402

DATASET = "nyc311"
TABLES = ["requests"]
DOWNLOADS = HERE / "downloads"
STARTER_NAME = "nyc-311-starter"
SOLUTIONS_NAME = "nyc-311-solutions"

COLUMNS = [
    ("unique_key", "the request's ID number"),
    ("created_date", "when the request came in"),
    ("closed_date", "when the city marked it closed (blank if it's still open)"),
    ("agency", "the city agency that handled it, e.g. NYPD (police), HPD (housing), DSNY (sanitation)"),
    ("complaint_type", "the kind of problem, e.g. Illegal Parking"),
    ("descriptor", "more detail, e.g. Blocked Hydrant"),
    ("location_type", "where it happened, e.g. Street/Sidewalk, Residential Building"),
    ("incident_zip", "zip code"),
    ("borough", "BRONX, BROOKLYN, MANHATTAN, QUEENS or STATEN ISLAND"),
    ("status", "Closed, Open, In Progress, …"),
]

QUESTIONS = [
    dict(
        title="Open the file",
        concept="`import pandas as pd`, `pd.read_csv()`, `.shape`",
        task="Load `data/requests.csv` into a DataFrame called `df`. How many complaints (rows) and columns are there?",
        hint="`df = pd.read_csv(\"data/requests.csv\")` loads it. `df.shape` gives `(rows, columns)`. "
             "Note there are no parentheses after `shape`: it's a fact about `df`, not an action.",
        check="`(64629, 10)`: 64,629 complaints in one week, with 10 columns.",
        solution='''import pandas as pd

df = pd.read_csv("data/requests.csv")
df.shape''',
    ),
    dict(
        title="Take a first look",
        concept="`.head()` and picking one column with `df[\"column\"]`",
        task="Show the first 5 rows of the table. Then show just the `complaint_type` column.",
        hint="`df.head()` shows the top 5 rows. A column name in square brackets and quotes, `df[\"complaint_type\"]`, "
             "gives you one column. A notebook only shows the last line of a cell, so either use two cells or wrap "
             "the first one in `display( )`.",
        check="The first row is an Abandoned Vehicle in Brooklyn, created 2024-01-08 at 00:10. The column comes back as "
              "a list of complaint types ending in `Length: 64629`.",
        note_label="Why it matters",
        note="Always look at a few real rows before doing anything else. It's the fastest way to learn what one row is "
             "(here: one complaint) and to spot anything odd.",
        solution='''display(df.head())   # display() shows a result that isn't on the last line
df["complaint_type"]''',
    ),
    dict(
        title="Check the types",
        concept="`.dtypes`, and fixing a type while loading with `dtype=`",
        task="What type did pandas give each column? Two of them look wrong. Which ones, and why? "
             "Then reload the file so that `incident_zip` is read as text.",
        hint="`df.dtypes` lists each column's type. `object` means text. Look at `incident_zip` and `created_date`. "
             "To choose a type while loading: `pd.read_csv(\"data/requests.csv\", dtype={\"incident_zip\": str})`.",
        check="Before: `incident_zip` is `float64` (so 11238 shows as 11238.0) and `created_date` is `object` (text, not a date). "
              "After reloading, `incident_zip` is `object`. We'll fix the dates in Q8.",
        note_label="Why it matters",
        note="Zip codes are labels, not amounts. You'd never add two of them together. pandas made them decimals "
             "because some are blank, and a blank number has to be stored as a decimal (`NaN`).",
        solution='''display(df.dtypes)   # before: incident_zip is float64, created_date is object (text)

df = pd.read_csv("data/requests.csv", dtype={"incident_zip": str})
df.dtypes            # after: incident_zip is object (text)''',
    ),
    dict(
        title="What do New Yorkers complain about?",
        concept="`.value_counts()`",
        task="List the 10 most common complaint types and how many of each there were.",
        hint="`df[\"complaint_type\"].value_counts()` counts every value, biggest first. Add `.head(10)` to keep the top 10.",
        check="Illegal Parking is first with 9,963, then HEAT/HOT WATER with 8,396 and Noise - Residential with 4,511. "
              "Number 10 is Traffic Signal Condition (1,197).",
        note_label="Notice",
        note="Some types are in capitals (HEAT/HOT WATER) and some aren't. Different agencies type them differently. "
             "That's the kind of thing Lesson 1.2 is about. And remember this is a January week: heat is a winter complaint.",
        solution='''df["complaint_type"].value_counts().head(10)''',
    ),
    dict(
        title="Which borough complains the most?",
        concept="percentages with `value_counts(normalize=True)`",
        task="What share of all complaints came from each borough?",
        hint="`normalize=True` turns counts into fractions that add up to 1. Multiply by 100 and `.round(1)` to read them as percentages.",
        check="Brooklyn 32.0%, Queens 24.1%, Bronx 20.3%, Manhattan 20.0%, Staten Island 3.5%, and 0.1% Unspecified.",
        note_label="Think about it",
        note="Brooklyn also has the most people. Does it complain the most, or just have the most people? "
             "There's a stretch question about this at the end of the notebook.",
        solution='''(df["borough"].value_counts(normalize=True) * 100).round(1)''',
    ),
    dict(
        title="Just the noise complaints",
        concept="filtering rows: `df[df[\"column\"] == value]`",
        task="Make a new DataFrame called `noise` with only the `Noise - Residential` complaints. How many are there?",
        hint="`df[\"complaint_type\"] == \"Noise - Residential\"` gives True or False for every row. Putting it inside "
             "`df[ ... ]` keeps the True rows. `len(noise)` counts them.",
        check="4,511 residential noise complaints.",
        note_label="Watch out",
        note="Two equals signs: `==` asks \"is it equal?\". One equals sign, `=`, saves something to a name.",
        solution='''noise = df[df["complaint_type"] == "Noise - Residential"]
len(noise)''',
    ),
    dict(
        title="Noise complaints in Brooklyn",
        concept="combining conditions with `&`",
        task="How many residential noise complaints came from Brooklyn?",
        hint="Put each condition in its own parentheses and join them with `&` (and): "
             "`df[(condition one) & (condition two)]`. Boroughs are stored in capitals: `\"BROOKLYN\"`.",
        check="1,388, about 31% of all residential noise complaints.",
        note_label="Watch out",
        note="Text has to match exactly. `\"Brooklyn\"` finds 0 rows, and pandas won't warn you. If a filter gives 0, "
             "check the real values with `value_counts()` first.",
        solution='''brooklyn_noise = df[(df["complaint_type"] == "Noise - Residential") & (df["borough"] == "BROOKLYN")]
len(brooklyn_noise)''',
    ),
    dict(
        title="What time of day do complaints come in?",
        concept="`pd.to_datetime()` and `.dt.hour`",
        task="Turn `created_date` into a real date-time column. Then count the complaints that came in during each hour of the day (0 = midnight, 23 = 11pm).",
        hint="`df[\"created_date\"] = pd.to_datetime(df[\"created_date\"])` replaces the text column with real dates. "
             "Now `df[\"created_date\"].dt.hour` gives each complaint's hour. Count with `value_counts()`, then "
             "`.sort_index()` to put the hours in order instead of biggest first.",
        check="24 rows, 0 through 23. The busiest hour is 9 (9–10am, 4,379 complaints). The quietest is 4 (4–5am, 700).",
        note_label="Notice",
        note="There's a bump at midnight (1,866) before things go quiet. Try the same thing on your `noise` DataFrame: "
             "noise complaints keep a very different schedule.",
        solution='''df["created_date"] = pd.to_datetime(df["created_date"])
df["created_date"].dt.hour.value_counts().sort_index()''',
    ),
    dict(
        title="How long does it take to close a complaint?",
        concept="making a new column from other columns",
        task="Convert `closed_date` to a date too. Then add a column `hours_to_close` = closed date minus created date, in hours. "
             "What's the median?",
        hint="Subtracting two date columns gives a length of time. `.dt.total_seconds() / 3600` turns it into hours. "
             "Save it with `df[\"hours_to_close\"] = ...`, then use `.median()`.",
        check="Median ≈ 17.4 hours. Run `df[\"hours_to_close\"].describe()` too: the mean is about 348 hours, and the minimum is negative.",
        note_label="Think about it",
        note="Why is the mean so much bigger than the median? A few complaints took months, and they pull the mean up. "
             "The median is the middle complaint, so it isn't thrown off by them. And a negative time means a complaint "
             "was closed before it was opened. That's a data problem, and Lesson 1.2 is about what to do with it.",
        solution='''df["closed_date"] = pd.to_datetime(df["closed_date"])
df["hours_to_close"] = (df["closed_date"] - df["created_date"]).dt.total_seconds() / 3600
df["hours_to_close"].median()''',
    ),
    dict(
        title="Which agency is fastest?",
        concept="`groupby()`: a pivot table in code",
        task="Find the median hours to close for each agency, fastest first.",
        hint="`df.groupby(\"agency\")[\"hours_to_close\"].median()` splits the rows by agency and takes the median of each group. "
             "Finish with `.sort_values()`.",
        check="14 agencies. NYPD is fastest at about 0.8 hours (under an hour). HPD (housing) takes about 66 hours. "
              "TLC (taxis) is slowest at about 1,953 hours.",
        note_label="Think about it",
        note="Is NYPD really that fast, or does \"closed\" mean something different for a parking complaint than for a broken "
             "boiler? Also check how many complaints each agency had with `value_counts()`: OTI had just 1, so its median means very little.",
        solution='''df.groupby("agency")["hours_to_close"].median().sort_values()''',
    ),
]


def verify_checks():
    """Recompute the numbers quoted in the checks so they can't drift from the data."""
    df = pd.read_csv(DATA / DATASET / "requests.csv", dtype={"incident_zip": str})
    raw = pd.read_csv(DATA / DATASET / "requests.csv")
    created = pd.to_datetime(df["created_date"])
    hours = (pd.to_datetime(df["closed_date"]) - created).dt.total_seconds() / 3600
    top = df["complaint_type"].value_counts()
    share = (df["borough"].value_counts(normalize=True) * 100).round(1)
    by_hour = created.dt.hour.value_counts()
    res_noise = df["complaint_type"] == "Noise - Residential"
    agency = hours.groupby(df["agency"]).median()
    got = {
        "shape": df.shape, "zip dtype raw": str(raw["incident_zip"].dtype),
        "first row": (df.loc[0, "complaint_type"], df.loc[0, "borough"], df.loc[0, "created_date"][:16]),
        "top3": list(top.head(3).items()), "10th": (top.index[9], top.iloc[9]),
        "share": share.to_dict(),
        "noise": res_noise.sum(), "bk noise": (res_noise & (df["borough"] == "BROOKLYN")).sum(),
        "busiest hour": (by_hour.idxmax(), by_hour.max()), "quietest hour": (by_hour.idxmin(), by_hour.min()),
        "midnight": by_hour[0],
        "median h": round(hours.median(), 1), "mean h": round(hours.mean()), "min h < 0": hours.min() < 0,
        "agencies": len(agency), "nypd": round(agency["NYPD"], 1), "hpd": round(agency["HPD"]),
        "slowest": (agency.idxmax(), round(agency.max())), "oti n": (df["agency"] == "OTI").sum(),
    }
    want = {
        "shape": (64629, 10), "zip dtype raw": "float64",
        "first row": ("Abandoned Vehicle", "BROOKLYN", "2024-01-08T00:10"),
        "top3": [("Illegal Parking", 9963), ("HEAT/HOT WATER", 8396), ("Noise - Residential", 4511)],
        "10th": ("Traffic Signal Condition", 1197),
        "share": {"BROOKLYN": 32.0, "QUEENS": 24.1, "BRONX": 20.3, "MANHATTAN": 20.0, "STATEN ISLAND": 3.5, "Unspecified": 0.1},
        "noise": 4511, "bk noise": 1388,
        "busiest hour": (9, 4379), "quietest hour": (4, 700), "midnight": 1866,
        "median h": 17.4, "mean h": 348, "min h < 0": True,
        "agencies": 14, "nypd": 0.8, "hpd": 66, "slowest": ("TLC", 1953), "oti n": 1,
    }
    bad = {k: (got[k], want[k]) for k in want if got[k] != want[k]}
    if bad:
        raise AssertionError(f"Checks don't match the data: {bad}")


def build_notebook(solutions=False):
    nb = Notebook()
    if solutions:
        nb.md("""
# NYC 311 — Solutions

Worked answers for every question, with results. **Try the starter notebook first.** You'll learn far more from getting stuck than from reading these.

To re-run this notebook, put it in the same folder as the starter (next to the `data/` folder).
""")
    else:
        nb.md("""
# Spreadsheet to pandas: what do New Yorkers complain about?

When something's wrong in New York City (a car blocking a driveway, no heat, a neighbor's party at 2am), people call or text **311**. Every request gets logged, and the city publishes them all. This notebook has one full week of them: **64,629 complaints from January 8–14, 2024**.

You'll use **pandas** to answer real questions about them: what people complain about, where, when, and how fast the city responds.

**How to use this notebook**
1. New to all this? Read the Module 1 notes on the course site first, especially sections 3 and 5.
2. Run a cell with **Shift + Enter**. Run them in order, top to bottom: later questions use what earlier ones made.
3. Write your answer in the empty cell under each question. Compare your result with the **check**.
4. Stuck? Open the hint. Still stuck? The lesson page has the solution, but try the hint first.

*Data: [NYC Open Data, 311 Service Requests](https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2010-to-Present/erm2-nwe9).*
""")
    nb.code("# Run this once if pandas isn't installed yet (remove the # first):\n# %pip install pandas")
    guide = "\n".join(f"| `{c}` | {m} |" for c, m in COLUMNS)
    nb.md(f"""
## The data

`data/requests.csv` has **one row per complaint**. The columns:

| Column | What it holds |
|---|---|
{guide}
""")
    for i, q in enumerate(QUESTIONS, 1):
        note = f"\n\n> **{q['note_label']}:** {q['note']}" if q.get("note") else ""
        nb.md(f"""
## Q{i}: {q["title"]}
**New idea:** {q["concept"]}

{q["task"]}

<details><summary>Hint</summary>

{q["hint"]}
</details>

**Check:** {q["check"]}{note}
""")
        nb.code(q["solution"] if solutions else "# Your code here\n", tag=f"q{i}")
    nb.md("""
## Write it up

Numbers aren't the finish line. Write **three sentences** a city council member could read in 20 seconds:
1. What New Yorkers complain about most that week, with a number.
2. Where and when complaints come in.
3. Something about how fast the city responds, and one reason to be careful about that number.

Remember: a number, a comparison, and a "so what".

## Stretch questions
- **Per person.** Brooklyn files the most complaints, but it also has the most people. Using 2020 Census populations (Brooklyn 2,736,074; Queens 2,405,464; Manhattan 1,694,251; Bronx 1,472,654; Staten Island 495,747), which borough files the most complaints per 1,000 residents?
- **Night owls.** Repeat Q8 for your `noise` DataFrame. When do noise complaints peak?
- **Day of the week.** `.dt.day_name()` gives "Monday", "Tuesday", … Which day is busiest?
- **Your own question.** Pick a complaint type that interests you and find out where and when it happens.
""")
    return nb.nb


def build_page():
    zip_mb = (DOWNLOADS / f"{STARTER_NAME}.zip").stat().st_size / 1e6
    render_lesson_page(
        HERE / "index.html",
        key="pandas-nyc311",
        lang="python",
        page_title="NYC 311 with pandas",
        crumbs=[("data analytics", "../../data-analytics/index.html"), ("nyc 311", None)],
        badges=[("Beginner", "level-beginner"), ("Python · pandas", ""), ("Lesson 1.1", "")],
        heading_html='Spreadsheet to pandas: what do <span class="gradient-text">New Yorkers complain about?</span>',
        lede_html="One week of real complaints to New York City's 311 line: 64,629 of them. Load the file, check its types, "
                  "count, filter, and group your way to what people complain about, where, when, and how fast the city responds.",
        stats=[(len(QUESTIONS), "questions"), ("64,629", "complaints"), (7, "days"), (5, "boroughs")],
        downloads=[
            dict(href=f"downloads/{STARTER_NAME}.zip", title="Starter notebook", primary=True,
                 desc="Blank notebook + one week of 311 complaints", meta=f".zip · {zip_mb:.1f} MB"),
            dict(href=f"downloads/{SOLUTIONS_NAME}.ipynb", title="Solutions notebook",
                 desc="Every answer, already run, with results", meta=".ipynb"),
        ],
        intro_html='''
    <p class="check"><span class="label">Before you start</span> New to data analysis? Read the
      <a href="../../data-analytics/module-1/index.html">Module 1 notes</a> first, especially
      <a href="../../data-analytics/module-1/index.html#types">data types</a> and
      <a href="../../data-analytics/module-1/index.html#pandas">spreadsheet to pandas</a>. About 25 minutes.</p>
''',
        steps=[
            "Download and unzip the starter. Keep the notebook next to its <code>data/</code> folder.",
            "Install once: <code>pip install pandas jupyter</code>",
            "Open the notebook in Jupyter or VS Code. Run cells with <strong>Shift + Enter</strong>, top to bottom.",
            "Answer each question in the empty cell below it and compare with the check.",
            "Finish by writing three sentences about what you found. The notebook's last cell explains how.",
        ],
        tables=[("requests", "complaint (64,629 rows)", ", ".join(c for c, _ in COLUMNS))],
        tables_note_html='One week, Monday Jan 8 – Sunday Jan 14, 2024, exactly as the city published it. '
                         'Data: <a href="https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2010-to-Present/erm2-nwe9">NYC Open Data</a>.',
        questions=QUESTIONS,
    )


if __name__ == "__main__":
    verify_checks()
    DOWNLOADS.mkdir(exist_ok=True)
    write_starter_zip(DOWNLOADS / f"{STARTER_NAME}.zip", STARTER_NAME, build_notebook(), TABLES, DATASET)
    nbf.write(execute(build_notebook(solutions=True), TABLES, DATASET), DOWNLOADS / f"{SOLUTIONS_NAME}.ipynb")
    build_page()
    print("Built downloads/ and index.html")

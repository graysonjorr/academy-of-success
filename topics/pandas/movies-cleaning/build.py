"""Builds everything for Lesson 1.2, Cleaning messy data: movies.

Outputs:
  downloads/movies-cleaning-starter.zip       blank notebook + the MovieLens CSVs (+ their license README)
  downloads/movies-cleaning-solutions.ipynb   answers filled in and executed
  index.html                                  the lesson page

Everything lives in this file: questions, solutions, and the notebook text.
Data: data/movielens/ (see data/movielens/SOURCE.md, including the license terms).
The checks below are verified against the data by verify_checks() on every build.

Run from anywhere:  python topics/pandas/movies-cleaning/build.py
(needs pandas, nbformat, nbconvert, ipykernel)
"""
import sys
from pathlib import Path

import nbformat as nbf
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from lessonkit import DATA, Notebook, execute, render_lesson_page, write_starter_zip  # noqa: E402

DATASET = "movielens"
TABLES = ["movies", "ratings", "tags", "links"]
EXTRAS = ["README.txt"]  # the MovieLens license has to ship with the data
DOWNLOADS = HERE / "downloads"
STARTER_NAME = "movies-cleaning-starter"
SOLUTIONS_NAME = "movies-cleaning-solutions"

CITATION = ("F. Maxwell Harper and Joseph A. Konstan. 2015. The MovieLens Datasets: History and Context. "
            "ACM Transactions on Interactive Intelligent Systems (TiiS) 5, 4: 19:1–19:19.")
DOI = "https://doi.org/10.1145/2827872"

TABLE_GUIDE = [
    ("movies", "movie (9,742)", "movieId, title, genres"),
    ("ratings", "rating one user gave one movie (100,836)", "userId, movieId, rating, timestamp"),
    ("tags", "word one user attached to one movie (3,683)", "userId, movieId, tag, timestamp"),
    ("links", "movie (9,742)", "movieId, imdbId, tmdbId"),
]

SETUP = '''
import pandas as pd

movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")
tags = pd.read_csv("data/tags.csv")
links = pd.read_csv("data/links.csv")

movies.head()
'''

QUESTIONS = [
    dict(
        title="The first check-up",
        concept="`.info()` and `.isna().sum()`",
        task="How many rows does `movies` have, what type is each column, and how many values are missing in each column?",
        hint="`movies.info()` shows rows, columns, types and non-missing counts all at once. "
             "`movies.isna().sum()` counts the blanks in each column: `.isna()` marks every blank True, and `.sum()` counts the Trues.",
        check="9,742 rows and 3 columns. Zero missing values in every column.",
        note_label="Don't be fooled",
        note="No blanks doesn't mean clean. Every question below finds a problem that `.isna()` can't see.",
        solution='''movies.info()
movies.isna().sum()''',
    ),
    dict(
        title="Missing values in disguise",
        concept="hidden missing values: `.replace(..., pd.NA)`",
        task="Some movies have the genres `(no genres listed)`. That's a missing value pretending to be a genre. "
             "How many movies have it? Replace it with a real missing value and check `isna()` again.",
        hint="`(movies[\"genres\"] == \"(no genres listed)\").sum()` counts them. "
             "`movies[\"genres\"] = movies[\"genres\"].replace(\"(no genres listed)\", pd.NA)` swaps them for `pd.NA`, pandas' missing value. "
             "(You could also do it while loading: `pd.read_csv(..., na_values=[\"(no genres listed)\"])`.)",
        check="34 movies. Afterwards `movies.isna().sum()` shows 34 missing in `genres`.",
        note_label="Why it matters",
        note="Left in, `(no genres listed)` would show up as a genre with 34 movies when you count genres in Q7. "
             "Real data hides missing values as \"N/A\", \"unknown\", \"-\", 0 or 999. Always look at the rarest values in a column.",
        solution='''print((movies["genres"] == "(no genres listed)").sum())

movies["genres"] = movies["genres"].replace("(no genres listed)", pd.NA)
movies.isna().sum()''',
    ),
    dict(
        title="Invisible spaces",
        concept="`.str.strip()`",
        task="Some titles have stray spaces at the start or end. How many? Show them, then remove the spaces.",
        hint="`movies[\"title\"].str.strip()` is each title with the outside spaces removed. Where that's different from the "
             "original (`!=`), there were spaces. `.sum()` counts the Trues. Then save the stripped version back into `movies[\"title\"]`.",
        check="11 titles, all with a space at the end, like `Runaway Brain (1995) `.",
        note_label="Why it matters",
        note="You can't see a trailing space, but the computer can: `\"Runaway Brain (1995) \"` isn't equal to `\"Runaway Brain (1995)\"`, "
             "so searches and joins quietly miss it. Q5 breaks without this fix.",
        solution='''has_spaces = movies["title"] != movies["title"].str.strip()
display(movies[has_spaces])

movies["title"] = movies["title"].str.strip()
has_spaces.sum()''',
    ),
    dict(
        title="The same movie twice?",
        concept="`.duplicated()`",
        task="First, are any rows exact copies of each other? Then: do any titles appear more than once? Show every row involved, sorted by title.",
        hint="`movies.duplicated().sum()` counts rows that are exact copies of an earlier row. For one column, use "
             "`movies[\"title\"].duplicated(keep=False)`: `keep=False` marks every copy, not just the second one. Put it inside `movies[ ... ]` "
             "and finish with `.sort_values(\"title\")`.",
        check="0 exact copies, since every row has its own `movieId`. But 10 rows share a title: 5 titles appear twice. "
              "They are Confessions of a Dangerous Mind (2002), Emma (1996), Eros (2004), Saturn 3 (1980) and War of the Worlds (2005).",
        note_label="Think about it",
        note="Should you delete one of each pair? Not without checking. Every pair has different IMDb IDs in `links`, and some really are "
             "different films: two different *Emma*s came out in 1996, for example. Others, like the two Confessions of a Dangerous Mind rows, "
             "share a TMDB ID, which suggests one movie entered twice. Duplicates are a question to investigate, not a button to press.",
        solution='''print(movies.duplicated().sum())

movies[movies["title"].duplicated(keep=False)].sort_values("title")''',
    ),
    dict(
        title="Pull the year out of the title",
        concept="`.str.extract()` and `pd.to_numeric()`",
        task="Each title ends with its year in parentheses, like `Toy Story (1995)`. Put the year in its own column, `year`, as a number. "
             "What are the earliest and latest years, and how many movies have no year?",
        hint="`movies[\"title\"].str.extract(r\"\\((\\d{4})\\)$\", expand=False)` pulls out the year. The pattern reads: "
             "`\\(` an opening parenthesis, `(\\d{4})` four digits (the part we keep), `\\)` a closing parenthesis, `$` at the very end. "
             "That gives text like `\"1995\"`, so wrap it in `pd.to_numeric( )`. `.describe()` summarizes the result.",
        check="9,729 movies have a year (count in `describe()`), from 1902 to 2018. 13 have none.",
        note_label="Notice",
        note="If you skipped Q3, 24 movies would come out with no year: the trailing space comes after the `)`, so `$` (end of text) doesn't match. "
             "Cleaning steps depend on each other, which is why order matters.",
        solution='''movies["year"] = pd.to_numeric(movies["title"].str.extract(r"\\((\\d{4})\\)$", expand=False))
movies["year"].describe()''',
    ),
    dict(
        title="Drop, fill or flag?",
        concept="choosing what to do with missing values: flag, `.dropna()`, `.fillna()`",
        task="Add a True/False column `year_missing` and look at the 13 movies with no year. Then make a DataFrame `dated` "
             "without them, for questions about years. How many movies does it have?",
        hint="`movies[\"year\"].isna()` is already the True/False column you need. `movies.dropna(subset=[\"year\"])` drops "
             "rows missing a year but keeps rows missing other things.",
        check="13 movies, including Moonlight, Paterson and Black Mirror. `dated` has 9,729 movies.",
        note_label="Think about it",
        note="Why not fill the blanks with the median year (1999)? Because it would be wrong: Moonlight came out in 2016. "
             "Dropping 13 of 9,742 movies barely changes anything, and the flag keeps them in `movies` for everything else. "
             "With only 13, you could also look the years up by hand. Whatever you choose, write it down.",
        solution='''movies["year_missing"] = movies["year"].isna()
display(movies[movies["year_missing"]])

dated = movies.dropna(subset=["year"])
len(dated)''',
    ),
    dict(
        title="One column, many genres",
        concept="`.str.split()` + `.explode()`",
        task="`genres` packs several genres into one cell: `Adventure|Animation|Children`. Make a new DataFrame `movie_genres` with one row "
             "per movie per genre. Then count how many movies are in each genre.",
        hint="Make a copy with `movie_genres = movies.copy()`. `movie_genres[\"genres\"].str.split(\"|\")` turns each cell into a list. "
             "Save it as a `genre` column, then `movie_genres.explode(\"genre\")` gives each item in the list its own row. "
             "Count with `value_counts()`.",
        check="22,084 rows. 19 genres: Drama is biggest (4,361 movies), then Comedy (3,756). Film-Noir is smallest (87). "
              "`(no genres listed)` is gone because Q2 made it a real missing value.",
        note_label="Grain check",
        note="`movies` has one row per movie. `movie_genres` has one row per movie per genre. Counting rows in `movie_genres` "
             "doesn't count movies anymore. Keep both tables and use the right one for each question.",
        solution='''movie_genres = movies.copy()
movie_genres["genre"] = movie_genres["genres"].str.split("|")
movie_genres = movie_genres.explode("genre")

print(len(movie_genres))
movie_genres["genre"].value_counts()''',
    ),
    dict(
        title="Tags typed by humans",
        concept="`.str.lower()`",
        task="In `tags`, users typed their own words about movies. How many different tags are there? Make every tag lowercase "
             "with no outside spaces, then count again. What are the 10 most common tags now?",
        hint="`.nunique()` counts different values. Text methods chain: `tags[\"tag\"].str.strip().str.lower()`. "
             "Save it back into `tags[\"tag\"]`, then `value_counts().head(10)`.",
        check="1,589 different tags before, 1,475 after: 114 were the same word typed differently, like \"Atmospheric\" and \"atmospheric\". "
              "The top tag is \"in netflix queue\" (131), then \"atmospheric\" (41, up from 36).",
        note_label="Think about it",
        note="\"in netflix queue\" isn't an opinion about a movie. It's a reminder someone saved. If your question is "
             "\"how do people describe movies?\", you'd filter it out. Cleaning depends on the question.",
        solution='''print(tags["tag"].nunique())

tags["tag"] = tags["tag"].str.strip().str.lower()
print(tags["tag"].nunique())
tags["tag"].value_counts().head(10)''',
    ),
    dict(
        title="Timestamps into dates",
        concept="`pd.to_datetime(..., unit=\"s\")`",
        task="`ratings[\"timestamp\"]` looks like `964982703`. That's the number of seconds since January 1, 1970, a common way computers store time. "
             "Turn it into a real date column `rated_at`. When was the first rating, when was the last, and which year had the most ratings?",
        hint="`pd.to_datetime(ratings[\"timestamp\"], unit=\"s\")` converts seconds into dates. `.min()` and `.max()` find the ends, "
             "and `.dt.year.value_counts()` counts by year.",
        check="First rating 1996-03-29, last 2018-09-24. The busiest year is 2000, with 10,061 ratings.",
        solution='''ratings["rated_at"] = pd.to_datetime(ratings["timestamp"], unit="s")
print(ratings["rated_at"].min(), ratings["rated_at"].max())
ratings["rated_at"].dt.year.value_counts().head()''',
    ),
    dict(
        title="The best-rated movie",
        concept="`.merge()` two tables, and why small groups mislead",
        task="For each movie, find its average rating and number of ratings, and add its title. Which movies rate highest? "
             "Now keep only movies with at least 50 ratings and ask again.",
        hint="`ratings.groupby(\"movieId\")[\"rating\"].agg([\"mean\", \"count\"])` gives both numbers per movie. "
             "Add `.reset_index()` so `movieId` is a normal column, then `movies.merge(stats, on=\"movieId\")` lines the two tables up, "
             "like a SQL JOIN. Filter with `rated[rated[\"count\"] >= 50]` and sort by `mean`.",
        check="Without the filter, 296 movies tie at a perfect 5.0, and the ones at the top have a single rating each. With at least 50 ratings, "
              "450 movies remain, and the top three are The Shawshank Redemption (4.43, 317 ratings), The Godfather (4.29) and Fight Club (4.27).",
        note_label="Think about it",
        note="One person loving a movie isn't evidence that it's great. Averages of tiny groups jump around. "
             "Also notice `rated` has 18 fewer movies than `movies`: those were never rated, and `merge` drops rows with no match, just like a JOIN.",
        solution='''stats = ratings.groupby("movieId")["rating"].agg(["mean", "count"]).reset_index()
rated = movies.merge(stats, on="movieId")

display(rated.sort_values("mean", ascending=False).head())
rated[rated["count"] >= 50].sort_values("mean", ascending=False).head(10)''',
    ),
]


def verify_checks():
    """Recompute the numbers quoted in the checks so they can't drift from the data."""
    d = DATA / DATASET
    movies, ratings, tags, links = (pd.read_csv(d / f"{t}.csv") for t in TABLES)
    pattern = r"\((\d{4})\)$"
    got = {"rows": movies.shape, "blanks": int(movies.isna().sum().sum()),
           "no genres": int((movies["genres"] == "(no genres listed)").sum()),
           "spaces": int((movies["title"] != movies["title"].str.strip()).sum()),
           "no year unstripped": int(movies["title"].str.extract(pattern, expand=False).isna().sum())}
    movies["genres"] = movies["genres"].replace("(no genres listed)", pd.NA)
    movies["title"] = movies["title"].str.strip()
    dupes = movies[movies["title"].duplicated(keep=False)]
    pairs = dupes.merge(links, on="movieId").groupby("title")
    movies["year"] = pd.to_numeric(movies["title"].str.extract(pattern, expand=False))
    g = movies.assign(genre=movies["genres"].str.split("|")).explode("genre")["genre"].value_counts()
    rated_at = pd.to_datetime(ratings["timestamp"], unit="s")
    by_year = rated_at.dt.year.value_counts()
    lowered = tags["tag"].str.strip().str.lower()
    stats = ratings.groupby("movieId")["rating"].agg(["mean", "count"]).reset_index()
    rated = movies.merge(stats, on="movieId")
    top = rated[rated["count"] >= 50].sort_values("mean", ascending=False)
    got |= {
        "exact dupes": int(movies.duplicated().sum()), "dupe titles": sorted(dupes["title"].unique()),
        "all pairs differ on imdb": bool((pairs["imdbId"].nunique() == 2).all()),
        "confessions same tmdb": int(pairs["tmdbId"].nunique()["Confessions of a Dangerous Mind (2002)"]),
        "years": (int(movies["year"].count()), int(movies["year"].min()), int(movies["year"].max()), int(movies["year"].isna().sum())),
        "median year": movies["year"].median(),
        "no-year has": {"Moonlight", "Paterson", "Black Mirror"} <= set(movies.loc[movies["year"].isna(), "title"]),
        "genre rows": int(len(movies.assign(genre=movies["genres"].str.split("|")).explode("genre"))),
        "genres": (len(g), g.index[0], int(g.iloc[0]), g.index[1], int(g.iloc[1]), g.index[-1], int(g.iloc[-1])),
        "tags": (tags["tag"].nunique(), lowered.nunique(), lowered.value_counts().index[0], int(lowered.value_counts().iloc[0]),
                 int((tags["tag"] == "atmospheric").sum()), int((lowered == "atmospheric").sum())),
        "dates": (str(rated_at.min().date()), str(rated_at.max().date()), int(by_year.idxmax()), int(by_year.max())),
        "perfect": int((rated["mean"] == 5).sum()),
        "perfect top single": bool((rated.sort_values("mean", ascending=False).head()["count"] == 1).all()),
        "50+": len(top), "top3": [(t, round(m, 2)) for t, m in zip(top["title"].head(3), top["mean"].head(3))],
        "shawshank n": int(top["count"].iloc[0]), "unrated": len(movies) - len(rated),
    }
    want = {
        "rows": (9742, 3), "blanks": 0, "no genres": 34, "spaces": 11, "no year unstripped": 24,
        "exact dupes": 0,
        "dupe titles": ["Confessions of a Dangerous Mind (2002)", "Emma (1996)", "Eros (2004)", "Saturn 3 (1980)", "War of the Worlds (2005)"],
        "all pairs differ on imdb": True, "confessions same tmdb": 1,
        "years": (9729, 1902, 2018, 13), "median year": 1999.0, "no-year has": True,
        "genre rows": 22084, "genres": (19, "Drama", 4361, "Comedy", 3756, "Film-Noir", 87),
        "tags": (1589, 1475, "in netflix queue", 131, 36, 41),
        "dates": ("1996-03-29", "2018-09-24", 2000, 10061),
        "perfect": 296, "perfect top single": True, "50+": 450,
        "top3": [("Shawshank Redemption, The (1994)", 4.43), ("Godfather, The (1972)", 4.29), ("Fight Club (1999)", 4.27)],
        "shawshank n": 317, "unrated": 18,
    }
    bad = {k: (got[k], want[k]) for k in want if got[k] != want[k]}
    if bad:
        raise AssertionError(f"Checks don't match the data: {bad}")


def build_notebook(solutions=False):
    nb = Notebook()
    if solutions:
        nb.md("""
# Cleaning Messy Movies — Solutions

Worked answers for every question, with results. **Try the starter notebook first.**

Run the cells in order: each cleaning step builds on the one before. To re-run this notebook, put it in the same folder as the starter (next to the `data/` folder).
""")
    else:
        nb.md(f"""
# Cleaning messy data: movies

Real data is rarely ready to use. This notebook has **9,742 movies, 100,836 ratings and 3,683 tags** from MovieLens, a movie-recommendation website run by researchers. It looks tidy at first glance. It isn't.

Every problem you'll find here is real: nothing was added to make the lesson harder. By the end you'll have clean tables and a fair answer to "what's the best-rated movie?"

**How to use this notebook**
1. Run the setup cell (**Shift + Enter**). It loads all four files: you learned `read_csv` in Lesson 1.1.
2. Answer each question in the empty cell below it. **Run them in order.** Each fix builds on the one before, just like a real cleaning job.
3. Compare with the **check**. Stuck? Open the hint first.
4. Section 6 of the Module 1 notes covers every idea used here.

*Data: [MovieLens](https://grouplens.org/datasets/movielens/) "latest-small", GroupLens Research, University of Minnesota. {CITATION} <{DOI}>. Used under its license (see `data/README.txt`). GroupLens does not endorse this lesson.*
""")
    nb.code("# Run this once if pandas isn't installed yet (remove the # first):\n# %pip install pandas")
    nb.code(SETUP)
    guide = "\n".join(f"| `{t}` | {row} | {cols} |" for t, row, cols in TABLE_GUIDE)
    nb.md(f"""
## The data

| Table | One row per | Columns |
|---|---|---|
{guide}

`movieId` connects all four tables. Ratings go from 0.5 to 5 stars, in half stars.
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
## Write it up: a cleaning log

Analysts keep a short record of every change they made, so anyone can trust (or question) the results. Write one line per fix, like:

- *Replaced `(no genres listed)` with a missing value: 34 movies.*

Then add **two sentences** answering "what's the best-rated movie?", including why you needed at least 50 ratings.

## Stretch questions
- **Best genre.** Merge `movie_genres` (Q7) with `stats` (Q10). Which genre has the highest average rating? Count every rating, not every movie.
- **Settle the duplicates.** `links[links["movieId"].isin([6003, 144606])]` shows the IMDb and TMDB IDs for the two Confessions of a Dangerous Mind rows. Look up the others the same way. Which pairs do you think are really one movie?
- **Movies by decade.** Using `dated` from Q6, `(dated["year"] // 10) * 10` gives each movie's decade. Which decade has the most movies here?
- **Better tags.** Remove "in netflix queue" from `tags` and find the 10 most common real descriptions.
""")
    return nb.nb


def build_page():
    zip_mb = (DOWNLOADS / f"{STARTER_NAME}.zip").stat().st_size / 1e6
    render_lesson_page(
        HERE / "index.html",
        key="pandas-movies",
        lang="python",
        page_title="Cleaning Messy Movies",
        crumbs=[("data analytics", "../../data-analytics/index.html"), ("cleaning movies", None)],
        badges=[("Beginner", "level-beginner"), ("Python · pandas", ""), ("Lesson 1.2", "")],
        heading_html='Cleaning messy data: <span class="gradient-text">movies</span>',
        lede_html="9,742 movies, 100,836 ratings and 3,683 tags that look tidy and aren't. Find hidden missing values, invisible spaces, "
                  "suspicious duplicates and two facts crammed into one column, then fix them and answer a fair question: "
                  "what's the best-rated movie?",
        stats=[(len(QUESTIONS), "questions"), (len(TABLES), "tables"), ("100,836", "ratings"), ("100%", "real mess")],
        downloads=[
            dict(href=f"downloads/{STARTER_NAME}.zip", title="Starter notebook", primary=True,
                 desc=f"Blank notebook + the {len(TABLES)} MovieLens tables", meta=f".zip · {zip_mb:.1f} MB"),
            dict(href=f"downloads/{SOLUTIONS_NAME}.ipynb", title="Solutions notebook",
                 desc="Every answer, already run, with results", meta=".ipynb"),
        ],
        intro_html='''
    <p class="check"><span class="label">Before you start</span> Finish <a href="../nyc-311/index.html">Lesson 1.1</a> first:
      this lesson assumes you can load a file, filter rows and use <code>value_counts()</code>. Section 6 of the
      <a href="../../data-analytics/module-1/index.html#messy">Module 1 notes</a> covers every idea used here.</p>
''',
        steps=[
            "Download and unzip the starter. Keep the notebook next to its <code>data/</code> folder.",
            "Install once: <code>pip install pandas jupyter</code>",
            "Run the setup cell. It loads all four tables.",
            "Answer the questions <strong>in order</strong>: each fix builds on the one before.",
            "Finish with a short cleaning log: one line for every change you made.",
        ],
        tables=TABLE_GUIDE,
        tables_note_html=f'Data: <a href="https://grouplens.org/datasets/movielens/">MovieLens</a> "latest-small" (GroupLens Research, '
                         f'University of Minnesota), used under its license, which is included in the download. '
                         f'{CITATION} <a href="{DOI}">doi:10.1145/2827872</a>. GroupLens does not endorse this site.',
        questions=QUESTIONS,
    )


if __name__ == "__main__":
    verify_checks()
    DOWNLOADS.mkdir(exist_ok=True)
    write_starter_zip(DOWNLOADS / f"{STARTER_NAME}.zip", STARTER_NAME, build_notebook(), TABLES, DATASET, EXTRAS)
    nbf.write(execute(build_notebook(solutions=True), TABLES, DATASET), DOWNLOADS / f"{SOLUTIONS_NAME}.ipynb")
    build_page()
    print("Built downloads/ and index.html")

# Data Analytics · Module 1: Working with Data — lesson plan

Working doc for building Module 1. Not part of the site.

## Who it's for

Students who have used a spreadsheet but have never written code. By the end of Module 1 they should be able to:

1. Explain what a data analyst does: turn a question into an answer backed by data.
2. Describe a dataset: what one row is, what each column holds and its type.
3. Load a CSV into pandas and answer basic questions with it (count, filter, sort, group).
4. Find and fix common problems in messy data, and justify each fix.
5. Write SQL queries that filter, group and join tables.

## How the module runs

| Step | What | Where | Time |
|---|---|---|---|
| 0 | **Module notes**: read first, come back to as a reference | `topics/data-analytics/module-1/index.html` (built) | 25–30 min |
| 1.1 | Spreadsheet to pandas: what do New Yorkers complain about? | `topics/pandas/nyc-311/` (built) | 60–90 min |
| 1.2 | Cleaning messy data: movies | `topics/pandas/movies-cleaning/` (built) | 60–90 min |
| 1.3 | Moneyball: are teams buying wins? (SQL) | `topics/sql/moneyball/` (built) | 90–120 min |

Every lesson uses the same format as Moneyball: starter zip (blank notebook + CSVs), ~10 questions, each with a **new idea**, a task, a **check** (what the right answer looks like), a hint, and a solution. One new idea per question is the main teaching rule: students should never have to learn two things at once.

Tutor habits that carry over:
- **Check, then hint, then solution.** The "check" line lets students know they're right without seeing the answer.
- **Predict first.** Ask "what do you think the answer is?" before the code. A wrong guess makes the real answer stick.
- **Every answer ends in a sentence.** A number alone isn't an insight. Each lesson's last question asks for a 2–3 sentence write-up.

---

## Module notes (built)

Covers what all three lessons rely on, so the lessons can stay focused on doing:

- What a data analyst does: the question → data → clean → explore → share loop
- What data is: tables, rows, columns, and the grain ("one row per ___")
- Data types: numbers, text, categories, true/false, dates; pandas and SQL names for each; the zip-code trap
- Tools: CSV files, spreadsheets vs pandas vs SQL, how a notebook works
- Spreadsheet → pandas cheat sheet (prepares 1.1)
- Messy data and missing values: kinds of mess, drop / fill / flag / leave (prepares 1.2)
- SQL basics: queries, clause order, keys, joins, GROUP BY (prepares 1.3)
- Fact vs insight
- Check-yourself questions and a glossary

---

## 1.1 Spreadsheet to pandas: what do New Yorkers complain about?

**Dataset:** NYC 311 Service Requests (NYC Open Data). The full dataset is tens of millions of rows, so ship a fixed sample: one month (e.g. January 2024) with ~10 useful columns, saved as `data/nyc311/requests_2024_01.csv`. Keep it under ~25 MB so the zip stays small.

Suggested columns: `unique_key, created_date, closed_date, agency, complaint_type, descriptor, borough, incident_zip, status, location_type`.

**New ideas, in order (one per question):**

| Q | Question | New idea |
|---|---|---|
| 1 | Load the file. How many complaints are there? | `import pandas as pd`, `pd.read_csv`, `.shape` |
| 2 | What does the data look like? | `.head()`, `.columns`, picking one column `df["col"]` |
| 3 | What type is each column? Which ones look wrong? | `.dtypes`, `object` = text; dates load as text |
| 4 | What are the 10 most common complaints? | `.value_counts()` |
| 5 | Which borough complains the most? | `value_counts(normalize=True)` for percentages |
| 6 | Only noise complaints: how many? | filtering with a condition `df[df["col"] == x]` |
| 7 | Noise complaints in Brooklyn | combining conditions with `&` and parentheses |
| 8 | Top complaint in each borough | `groupby` + `size` / `value_counts` |
| 9 | What hour of the day do complaints come in? | `pd.to_datetime`, `.dt.hour` |
| 10 | Write it up | 3 sentences: what's most common, where, when |

Stretch: how long do complaints take to close? (`closed_date - created_date`). This previews 1.2: some closed dates are missing or earlier than the created date.

**To do:**
- [ ] Download the month, trim columns, check row count and file size
- [ ] Add `data/nyc311/` and generalize `lessonkit.data_files()` (it currently hard-codes `data/lahman/`)
- [ ] Write `topics/pandas/nyc-311/build.py` from the Moneyball build
- [ ] Fill in the "check" values from the executed solutions

---

## 1.2 Cleaning messy data: movies (built)

**Dataset:** MovieLens "latest-small" (`movies`, `ratings`, `tags`, `links`), shipped unchanged with its license README. See `data/movielens/SOURCE.md` for the license terms.

**Change from the original plan:** no made-up messy file. Once I dug in, the real data had more mess than expected, enough to cover the notes without inventing values about real movies:
- 0 blanks in `movies`, yet: 34 `(no genres listed)` (a hidden missing value), 11 titles with trailing spaces, year stuck inside the title (13 with no year), genres packed with `|`
- 5 titles listed twice under different IDs. Some really are different films (two *Emma*s in 1996), so it's a "duplicates need investigating" lesson rather than just `drop_duplicates()`
- user-typed tags: "Atmospheric" vs "atmospheric" (1,589 → 1,475 unique after lowercasing), plus "In Netflix queue" as the top "tag"
- Unix-second timestamps; 296 movies averaging a perfect 5.0 from tiny samples

Not covered: text-to-number with `$` and commas (`pd.to_numeric(errors="coerce")`). It could fit in Module 2 or 3 with a dataset that has it naturally.

| Q | Question | New idea |
|---|---|---|
| 1 | The first check-up | `.info()`, `.isna().sum()` |
| 2 | Missing values in disguise | `.replace(..., pd.NA)`, `na_values=` |
| 3 | Invisible spaces | `.str.strip()` |
| 4 | The same movie twice? | `.duplicated()` |
| 5 | Pull the year out of the title | `.str.extract()`, `pd.to_numeric()` |
| 6 | Drop, fill or flag? | flag column, `dropna`, why not `fillna(median)` |
| 7 | One column, many genres | `.str.split()` + `.explode()`, grain change |
| 8 | Tags typed by humans | `.str.lower()` |
| 9 | Timestamps into dates | `pd.to_datetime(unit="s")` |
| 10 | The best-rated movie | `.merge()`, minimum sample size |

Ends with a "cleaning log" write-up and four stretch questions.

---

## 1.3 Intro to SQL: Moneyball (built)

You're right that the Lahman data is solid: no cleaning needed beyond one "priming" step. `Teams` goes back to 1871 but `Salaries` only covers 1985–2016, so any payroll question has to stick to 1985–2016. Q4–Q5 already teach this through the join.

**Decided (2026-11-06):** keep it as is, labeled *Intermediate SQL*. No warm-ups for now. Q6–Q10 could still move to Module 3 (Statistics & Inference) when that's built.

---

## End-of-module quiz (built)

`topics/data-analytics/module-1/quiz.html`: 15 multiple-choice questions covering the notes and all three lessons. Students answer everything, then check; each question shows why the answer is right. The best score is saved in the browser (`aos-quiz:da-module-1`). It doesn't count toward course progress.

---

## Open questions for Grayson

- Should the module notes have a "Done" checkbox and count toward progress? Right now progress only counts lessons.
- 1.1 and 1.2 currently sit under `topics/pandas/…` in this plan. Fine, or keep everything under `topics/data-analytics/`?

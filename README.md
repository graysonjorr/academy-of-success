# Academy of Success

Hands-on lessons for data skills. Plain HTML/CSS/JS with no build step for the site itself: open `index.html` in a browser.

```
index.html              home page: mission, progress ring, "My Courses" panels
courses.html            all courses, with "Add to my courses" buttons
about.html              mission + about page
css/style.css           shared styles
js/progress.js          course catalog (COURSES), "my courses", progress (all saved in the browser)
topics/<topic>/<lesson>/
```

## Lessons

| Lesson | Level | Folder |
|---|---|---|
| Spreadsheet to pandas: what do New Yorkers complain about? (1.1) | Beginner pandas | `topics/pandas/nyc-311/` |
| Cleaning messy data: movies (1.2) | Beginner pandas | `topics/pandas/movies-cleaning/` |
| Moneyball: are teams buying wins? | Intermediate SQL | `topics/sql/moneyball/` |
| Moneyball Charts: show, don't tell | Intermediate data viz (Python) | `topics/data-viz/moneyball-charts/` |
| AP Stats 1.1: Graphing and describing data (on-page practice, no notebook) | AP Statistics | `topics/ap-statistics/unit-1/lesson-1/` |

Shared pieces:
- `data/lahman/`: the CSVs every Moneyball lesson zips into its starter download
- `data/nyc311/`: one week of NYC 311 complaints for Lesson 1.1 (`SOURCE.md` says how it was pulled)
- `data/movielens/`: MovieLens latest-small for Lesson 1.2. Its `README.txt` is the license and must ship in the zip (see `SOURCE.md`)
- `planning/`: lesson plans (not part of the site)
- `topics/data-analytics/module-N/`: hand-written module notes (and the Module 1 quiz). Module 2's figures are drawn by `make_figures.py` there
- `topics/ap-statistics/unit-N/`: hand-written AP Statistics unit notes. Unit 1's figures are drawn by `make_figures.py` there, which also asserts every number quoted in the notes
- `topics/maisa-statistics/`: Maisa Statistics (chapters 1–8 and 10, 32 sections). `build_index.py` writes the course page from the outline and its `BUILT` list. Chapters 1 (1.1–1.4), 2 (2.1–2.3), 3 (3.1–3.4), 4 (4.1–4.5), 5 (5.1–5.3), 6 (6.1–6.3), 7 (7.1–7.4), 8 (8.1–8.4) and 10 (10.1–10.2) are built, each with a quiz: each section's `build.py` writes notes + practice, `build_quiz.py` writes the quiz (pages shared in `sectionkit.py` and `quizkit.py`), `chapter-1/ch1.py` holds the 2019 teams used as Chapter 1's sampling population, `chapter-2/ch2.py` the frequency-distribution builders and histogram/polygon/ogive drawers, `chapter-3/ch3.py` the descriptive statistics (TI-84 quartile method) and boxplot drawer, `chapter-4/ch4.py` the bats × throws contingency tables, counting functions and tree/Venn drawers, `chapter-5/ch5.py` the distribution and binomial functions (and the lefties-per-group real-data check), `chapter-6/ch6.py` Table E (via ch8's area()), the shaded-normal-curve drawer and Pearson's index, `chapter-7/ch7.py` the interval and sample-size functions (critical values from ch8), and `practice-test/build.py` a 50-question cumulative test (quizkit's write_test adds a per-chapter score table), `chapter-8/ch8.py` holds the shared z/t math (Table F is computed, not typed) and figure style, and `chapter-10/ch10.py` adds r, Table I (computed from Table F) and the regression line
- `tools/lessonkit.py`: notebook, zip, and lesson-page helpers that each `build.py` uses

### Editing a lesson

Don't edit a lesson's `index.html`, `downloads/` or `img/` by hand. They're generated. Edit the lesson's `build.py` (the SQL lesson keeps its answers in `solutions.sql`), then rebuild:

```bash
pip install pandas matplotlib nbformat nbconvert ipykernel
python topics/pandas/nyc-311/build.py
python topics/pandas/movies-cleaning/build.py
python topics/sql/moneyball/build.py
python topics/data-viz/moneyball-charts/build.py
python topics/ap-statistics/unit-1/lesson-1/build.py
for n in 1 2 3 4; do python3 topics/maisa-statistics/chapter-1/section-$n/build.py; done
python3 topics/maisa-statistics/chapter-1/build_quiz.py
for n in 1 2 3; do python3 topics/maisa-statistics/chapter-2/section-$n/build.py; done
python3 topics/maisa-statistics/chapter-2/build_quiz.py
for n in 1 2 3 4; do python3 topics/maisa-statistics/chapter-3/section-$n/build.py; done
python3 topics/maisa-statistics/chapter-3/build_quiz.py
for n in 1 2 3 4 5; do python3 topics/maisa-statistics/chapter-4/section-$n/build.py; done
python3 topics/maisa-statistics/chapter-4/build_quiz.py
for n in 1 2 3; do python3 topics/maisa-statistics/chapter-5/section-$n/build.py; done
python3 topics/maisa-statistics/chapter-5/build_quiz.py
for n in 1 2 3; do python3 topics/maisa-statistics/chapter-6/section-$n/build.py; done
python3 topics/maisa-statistics/chapter-6/build_quiz.py
for n in 1 2 3 4; do python3 topics/maisa-statistics/chapter-7/section-$n/build.py; done
python3 topics/maisa-statistics/chapter-7/build_quiz.py
python3 topics/maisa-statistics/practice-test/build.py
for n in 1 2 3 4; do python3 topics/maisa-statistics/chapter-8/section-$n/build.py; done
python3 topics/maisa-statistics/chapter-8/build_quiz.py
for n in 1 2; do python3 topics/maisa-statistics/chapter-10/section-$n/build.py; done
python3 topics/maisa-statistics/chapter-10/build_quiz.py
python3 topics/maisa-statistics/build_index.py
```

Each build regenerates the starter zip (blank notebook + its CSVs), the executed solutions notebook, and the lesson page. The data viz build also exports each solution chart to `img/` as the "target" shown on the page. The AP Statistics builds have no notebook: they draw the graphs students read into `img/` and write the page, using `render_practice_page` in `tools/lessonkit.py`. Every number in a check or model answer is asserted against the data, so a wrong number fails the build.

"""Builds Maisa Statistics 2.1, Organizing Data: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: birth countries, heights and batting sides of the
261 players who debuted in 2019, and wins and home runs of the 30 teams of 2019. Every number on the page
is computed here and asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-2/section-1/build.py
"""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch2 import (DEBUT19, HR19, WINS19, ans, categorical, categorical_html, grouped, grouped_html, pct,  # noqa: E402
                 render_section, values_html, width_for)

COUNTRY_NAMES = {"D.R.": "Dominican Republic", "CAN": "Canada", "P.R.": "Puerto Rico"}
COUNTRIES = [(COUNTRY_NAMES.get(k, k), f) for k, f in categorical(DEBUT19.birthCountry, other_below=5)]
HEIGHTS = Counter(int(h) for h in DEBUT19.height)
BATS = categorical(DEBUT19.bats, order=["R", "L", "B"])
WIN_ROWS = grouped(WINS19, 47, 9, 7)
HR_W = width_for(HR19, 7)
HR_ROWS = grouped(HR19, 146, HR_W, 7)
SIBLINGS = [1, 2, 0, 1, 3, 1, 2, 2, 0, 1, 4, 1, 2, 1, 0, 3, 1, 2, 1, 1]


def numbers():
    n = len(DEBUT19)
    assert n == 261
    assert COUNTRIES == [("USA", 196), ("Dominican Republic", 21), ("Venezuela", 15), ("Cuba", 7), ("Canada", 5), ("Other", 17)]
    pcts = [pct(f, n) for _, f in COUNTRIES]
    assert pcts == [75.1, 8.0, 5.7, 2.7, 1.9, 6.5] and round(sum(pcts), 1) == 99.9
    assert sum(1 for k, f in Counter(DEBUT19.birthCountry).items() if f < 5) == 10
    assert min(HEIGHTS) == 68 and max(HEIGHTS) == 80 and HEIGHTS[74] == 63 and sum(HEIGHTS.values()) == 261
    assert sum(f for h, f in HEIGHTS.items() if h >= 76) == 42 and round(100 * 42 / 261, 1) == 16.1
    # notes grouped example: wins
    assert WINS19[0] == 47 and WINS19[-1] == 107 and round(60 / 7, 2) == 8.57 and width_for(WINS19, 7) == 9
    assert [r["f"] for r in WIN_ROWS] == [2, 2, 7, 4, 6, 5, 4] and [r["cf"] for r in WIN_ROWS] == [2, 4, 11, 15, 21, 26, 30]
    assert WIN_ROWS[0]["mid"] == 51 and WIN_ROWS[3]["mid"] == 78
    # Q1 bats
    assert BATS == [("R", 175), ("L", 73), ("B", 13)] and [pct(f, n) for _, f in BATS] == [67.0, 28.0, 5.0]
    # Q3 widths
    assert width_for([12, 87], 8) == 10 and width_for([20, 90], 7) == 11 and width_for([3.0, 41.0], 6) == 7
    # Q4 real home runs
    assert HR19[0] == 146 and HR19[-1] == 307 and (307 - 146) / 7 == 23 and HR_W == 24
    assert [r["f"] for r in HR_ROWS] == [5, 1, 4, 9, 7, 2, 2], [r["f"] for r in HR_ROWS]
    assert (HR_ROWS[3]["lo"], HR_ROWS[3]["hi"], HR_ROWS[4]["lo"], HR_ROWS[4]["hi"]) == (218, 241, 242, 265)
    assert [(r["lo"], r["hi"]) for r in HR_ROWS][-1] == (290, 313) and 146 + 7 * 23 - 1 == 306
    # Q6 siblings
    s = Counter(SIBLINGS)
    assert len(SIBLINGS) == 20 and [s[k] for k in range(5)] == [3, 9, 5, 2, 1]
    # Q7 reading the wins table
    assert WIN_ROWS[3]["cf"] == 15 and 30 - WIN_ROWS[4]["cf"] == 9 and WIN_ROWS[3]["f"] + WIN_ROWS[4]["f"] == 10
    assert sum(1 for w in WINS19 if w >= 92) == 9 and round(100 * 10 / 30, 1) == 33.3
    # Q8
    assert 261 - 196 == 65 and round(100 * 65 / 261, 1) == 24.9


HEIGHT_TABLE = ('<div class="table-wrap"><table><thead><tr><th>Height (in)</th>' + "".join(f"<th>{h}</th>" for h in sorted(HEIGHTS))
                + '</tr></thead><tbody><tr><th>Frequency</th>' + "".join(f"<td>{HEIGHTS[h]}</td>" for h in sorted(HEIGHTS))
                + "</tr></tbody></table></div>")

NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#why">Why organize</a><a href="#cat">Categorical</a><a href="#ungrouped">Ungrouped</a><a href="#terms">Class terms</a><a href="#grouped">Grouped: step by step</a><a href="#cf">Cumulative frequency</a>
    </nav>
    <section class="prose">
      <h2 id="why">1. Why organize data?</h2>
      <p>Here are the wins of all 30 MLB teams in 2019, in order:</p>
      {values_html(WINS19)}
      <p>Even sorted, it's hard to see the big picture. Were most teams near .500 (81 wins)? How many were really good or really bad? A <strong>frequency distribution</strong> answers that at a glance: it organizes raw data into a table of <strong>classes</strong> and their <strong>frequencies</strong> (how many data values fall in each class). There are three kinds.</p>

      <h2 id="cat">2. Categorical frequency distributions</h2>
      <p>Use one for <strong>qualitative</strong> data (nominal or ordinal, 1.2). Each category is a class. Add a <strong>percent</strong> column:</p>
      <p class="pull">percent = (f ÷ n) × 100%</p>
      <p><strong>Example (real data).</strong> Birth countries of the 261 players who debuted in the majors in 2019. Ten countries had fewer than 5 players each; they're combined as "Other."</p>
      {categorical_html(COUNTRIES, "Birth country")}
      <p>Three-quarters of the new players were born in the United States, and the Dominican Republic was a distant second. Notice the percents add to 99.9%, not 100%: each one is rounded. That's normal.</p>
      <p class="note"><span class="label">By hand</span> With a small data set, go through the values one at a time and make a tally mark (|) for each in its class, then count the tallies. Software or a spreadsheet does this for large data sets.</p>

      <h2 id="ungrouped">3. Ungrouped frequency distributions</h2>
      <p>For quantitative data with only a few different values, list each value as its own class. Heights (inches) of the same 261 players:</p>
      {HEIGHT_TABLE}
      <p>The most common height was 74 inches (6′2″), and heights trail off evenly on both sides. Since height is continuous and rounded to the nearest inch, the class "74" really has boundaries 73.5–74.5 (1.2).</p>

      <h2 id="terms">4. Grouped frequency distributions: the vocabulary</h2>
      <p>When the data has many different values, as with the wins, group them into classes that each cover a range. Using the class 47–55 as an example:</p>
      <ul>
        <li><strong>Lower and upper class limits:</strong> 47 and 55, the smallest and largest values that can go in the class.</li>
        <li><strong>Class boundaries:</strong> 46.5 and 55.5. They separate the classes with no gaps: subtract half a unit from the lower limit and add half a unit to the upper limit. For whole numbers that's 0.5.</li>
        <li><strong>Class width:</strong> 9, the difference between two consecutive lower limits (56 − 47) or between a class's boundaries (55.5 − 46.5). <em>Not</em> 55 − 47.</li>
        <li><strong>Class midpoint:</strong> (47 + 55) ÷ 2 = 51, the average of the limits (or of the boundaries).</li>
      </ul>
      <p>Rules for good classes:</p>
      <ol>
        <li>Use between <strong>5 and 20</strong> classes.</li>
        <li>Make every class the <strong>same width</strong>. An odd width is handy: the midpoint is then a whole number.</li>
        <li>The classes must not overlap (<strong>mutually exclusive</strong>): every value fits in exactly one.</li>
        <li>They must cover every value (<strong>all-inclusive</strong>) with no gaps (<strong>continuous</strong>), even if some class has a frequency of 0.</li>
      </ol>

      <h2 id="grouped">5. Building a grouped distribution, step by step</h2>
      <p><strong>Example (real data).</strong> The 30 team win totals above, with 7 classes.</p>
      <ol>
        <li><strong>Range</strong> = highest − lowest = 107 − 47 = 60.</li>
        <li><strong>Choose the number of classes:</strong> 7.</li>
        <li><strong>Width</strong> = range ÷ number of classes = 60 ÷ 7 = 8.57. Always <strong>round up</strong> to the next whole number: 9. (Rounding down would leave the largest values outside the last class. And if the division comes out exact, add 1 for the same reason.)</li>
        <li><strong>Lower limits:</strong> start at the lowest value (or a convenient number just below it) and keep adding the width: 47, 56, 65, 74, 83, 92, 101.</li>
        <li><strong>Upper limits:</strong> one less than the next lower limit: 55, 64, 73, 82, 91, 100, 109.</li>
        <li><strong>Boundaries:</strong> subtract 0.5 from each lower limit and add 0.5 to each upper limit.</li>
        <li><strong>Tally</strong> the data and write the frequencies. Check that they add up to <em>n</em> = 30.</li>
      </ol>
      {grouped_html(WIN_ROWS, ("limits", "boundaries", "mid", "f", "cf"))}
      <p>Now the shape is visible: the most common class is 65–73 wins, but teams spread out all the way from 47 to 107. 2019 had an unusual number of very good and very bad teams.</p>

      <h2 id="cf">6. Cumulative frequency</h2>
      <p>The <strong>cumulative frequency</strong> of a class is its frequency plus the frequencies of all the classes before it. It answers "how many values are <em>at or below</em> this class?"</p>
      <ul>
        <li>15 teams won 82 games or fewer (cumulative frequency of the 74–82 class).</li>
        <li>30 − 21 = 9 teams won 92 or more.</li>
        <li>The last cumulative frequency always equals <em>n</em>. That's a built-in check.</li>
      </ul>
      <p>2.2 turns these tables into pictures: histograms, frequency polygons and ogives.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Real data: a categorical distribution",
        "concept": "For qualitative data: one class per category, with frequency and percent = f ÷ n × 100%.",
        "data": "<p class=\"muted\">How the 261 players who debuted in 2019 bat, from the Lahman Baseball Database: R (right-handed) 175, L (left-handed) 73, B (both, a switch-hitter) 13.</p>",
        "task": "<p>Construct a categorical frequency distribution with a percent column. What percent of the new players do <em>not</em> bat right-handed?</p>",
        "check": "The percents add to 100.0%.",
        "hint": "175 ÷ 261 = 0.6705…",
        "solution": ans(
            "R: 175, 67.0%. &nbsp; L: 73, 28.0%. &nbsp; B: 13, 5.0%. &nbsp; Total: 261.",
            "Not right-handed: 28.0% + 5.0% = <strong>33.0%</strong>, about one in three. (In the general population only about 10% of people are left-handed: baseball favors lefty hitters.)"),
    },
    {
        "title": "Class vocabulary",
        "concept": "Limits, boundaries, width and midpoint each mean something different.",
        "task": "<p>A grouped distribution has classes 20–34, 35–49, 50–64, 65–79. For the class 35–49, find (a) the lower and upper limits, (b) the boundaries, (c) the width, (d) the midpoint.</p>",
        "check": "The width isn't 14.",
        "hint": "Width = difference between consecutive lower limits.",
        "solution": ans(
            "(a) Limits: 35 and 49. (b) Boundaries: 34.5 and 49.5.",
            "(c) Width: 50 − 35 = <strong>15</strong> (or 49.5 − 34.5). 49 − 35 = 14 is the classic mistake.",
            "(d) Midpoint: (35 + 49) ÷ 2 = <strong>42</strong>."),
    },
    {
        "title": "Find the class width",
        "concept": "Width = range ÷ number of classes, rounded up; if it divides exactly, add 1.",
        "task": """<ol type="a">
            <li>Data from 12 to 87, with 8 classes</li>
            <li>Data from 20 to 90, with 7 classes</li>
            <li>Data from 3 to 41, with 6 classes</li>
          </ol>""",
        "check": "One of the three needs the \"add 1\" rule.",
        "hint": "Ranges: 75, 70, 38.",
        "solution": ans(
            "(a) 75 ÷ 8 = 9.375 → <strong>10</strong>.",
            "(b) 70 ÷ 7 = 10 exactly → <strong>11</strong>. With width 10 starting at 20, the classes would end at 89, and 90 wouldn't fit.",
            "(c) 38 ÷ 6 = 6.33 → <strong>7</strong>."),
    },
    {
        "title": "Real data: group the home runs",
        "concept": "Follow the steps: range, width, lower limits, upper limits, tally.",
        "data": "<p class=\"muted\">Home runs hit by each of the 30 MLB teams in 2019, sorted (Lahman Baseball Database):</p>\n          " + values_html(HR19),
        "task": "<p>Construct a grouped frequency distribution with 7 classes, starting at 146. Include class limits, boundaries, and frequencies. Which class has the most teams?</p>",
        "check": "The frequencies add to 30, and one class has 9 teams.",
        "hint": "Range = 307 − 146 = 161, and 161 ÷ 7 = 23 exactly.",
        "solution": ans(
            "161 ÷ 7 = 23 exactly, so the width is <strong>24</strong>. (With 23, the last class would be 284–306, and the Twins' 307 home runs wouldn't fit.)",
            grouped_html(HR_ROWS, ("limits", "boundaries", "f")),
            "The 218–241 class has the most teams (9), followed closely by 242–265 (7)."),
    },
    {
        "title": "What's wrong with these classes?",
        "concept": "Classes must be equal width, non-overlapping, gap-free and cover every value.",
        "task": """<p>Each set of classes breaks a rule. Name it.</p>
          <ol type="a">
            <li>10–20, 20–30, 30–40, 40–50</li>
            <li>1–5, 6–10, 16–20, 21–25 (data from 1 to 25)</li>
            <li>0–9, 10–19, 20–39, 40–49</li>
            <li>5–9, 10–14, 15–19 (data from 5 to 24)</li>
          </ol>""",
        "check": "Each set breaks a different rule.",
        "hint": "Where would 20 go in (a)? Where would 12 go in (b)?",
        "solution": ans(
            "(a) Overlapping limits: 20, 30 and 40 each fit in two classes. Use 10–19, 20–29, …",
            "(b) A gap: 11–15 is missing. Include it even if its frequency is 0.",
            "(c) Unequal widths: 20–39 is twice as wide as the others.",
            "(d) Not all-inclusive: values from 20 to 24 have no class. Add 20–24."),
    },
    {
        "title": "An ungrouped distribution",
        "concept": "When there are only a few different values, give each value its own class.",
        "data": "<p class=\"muted\">Number of siblings reported by 20 students:</p>\n          " + values_html(SIBLINGS),
        "task": "<p>Construct an ungrouped frequency distribution with a cumulative frequency column. How many students have at most 1 sibling?</p>",
        "check": "The most common value has a frequency of 9.",
        "hint": "Classes are 0, 1, 2, 3, 4.",
        "solution": ans(
            "0: 3 (cumulative 3) &nbsp; 1: 9 (12) &nbsp; 2: 5 (17) &nbsp; 3: 2 (19) &nbsp; 4: 1 (20).",
            "At most 1 sibling: the cumulative frequency at 1, <strong>12 students</strong>."),
    },
    {
        "title": "Read a cumulative frequency table",
        "concept": "Cumulative frequency counts values at or below a class.",
        "task": "<p>Use the 2019 wins table in the notes (§5). (a) How many teams won fewer than 83 games? (b) How many won 92 or more? (c) What percent won between 74 and 91, inclusive?</p>",
        "check": "The answers to (a) and (b), plus the teams from 83 to 91, add to 30.",
        "hint": "\"Fewer than 83\" means the class 74–82 and below.",
        "solution": ans(
            "(a) Cumulative frequency of 74–82: <strong>15</strong>.",
            "(b) 30 − 21 = <strong>9</strong> (the 92–100 and 101–109 classes: 5 + 4).",
            "(c) 4 + 6 = 10 teams; 10 ÷ 30 = <strong>33.3%</strong>."),
    },
    {
        "title": "Real data: the \"Other\" class",
        "concept": "Combining rare categories keeps a table readable, but it hides detail.",
        "task": "<p>In the notes' birth-country table, 10 countries with fewer than 5 players each were combined as \"Other\" (17 players). (a) What percent of the 2019 debut players were born outside the USA? (b) Give one advantage and one disadvantage of the \"Other\" class. (c) Why do the percents in that table add to 99.9% instead of 100%?</p>",
        "check": "About a quarter of the players were born outside the USA.",
        "hint": "261 − 196.",
        "solution": ans(
            "(a) 261 − 196 = 65 players; 65 ÷ 261 = <strong>24.9%</strong>.",
            "(b) Advantage: 6 rows instead of 15, so the main pattern is easy to see. Disadvantage: detail is lost: you can't tell from the table that Colombia, Mexico and Puerto Rico each had 3 players, or that Japan had 1.",
            "(c) Each percent was rounded to one decimal place, and the rounding errors don't cancel exactly. A total of 99.9% or 100.1% is fine."),
    },
]

LEDE = ("Turn raw data into frequency distributions: categorical, ungrouped and grouped. Covers class limits, boundaries, width "
        "and midpoints, the step-by-step method, and cumulative frequency, all with real 2019 MLB data.")


def main():
    numbers()
    render_section(HERE, 1, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="45–55")


if __name__ == "__main__":
    main()

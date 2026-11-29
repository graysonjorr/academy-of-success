"""Builds Maisa Statistics 1.2, Variables and Types of Data: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: a random sample (fixed seed) of 4 players who
debuted in 2019 (People.csv), and 4 rows of 2019 team records (Teams.csv). Values shown are asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-1/section-2/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch1 import DEBUT_10S, TEAMS19, ans, render_section  # noqa: E402

_d19 = DEBUT_10S[DEBUT_10S.debut_year == 2019].dropna(subset=["height", "weight", "bats", "birthCountry", "birthYear"])
PLAYERS = _d19.sample(4, random_state=28)
TEAM_ROWS = TEAMS19.loc[[11, 14, 19, 20]]


def numbers():
    assert [f"{p.nameFirst} {p.nameLast}" for p in PLAYERS.itertuples()] == ["Jose Suarez", "Zach Green", "Lewis Thorpe", "Matt Wotherspoon"]
    assert list(PLAYERS.birthCountry) == ["Venezuela", "USA", "Australia", "USA"] and list(PLAYERS.bats) == ["L", "R", "R", "R"]
    assert list(PLAYERS.height) == [70, 74, 73, 74] and list(PLAYERS.weight) == [225, 224, 218, 215]
    assert list(PLAYERS.birthYear) == [1998, 1994, 1995, 1991]
    assert list(TEAM_ROWS.name) == ["Houston Astros", "Los Angeles Dodgers", "New York Yankees", "Oakland Athletics"]
    assert list(TEAM_ROWS.Rank) == [1, 1, 1, 2] and list(TEAM_ROWS.W) == [107, 106, 103, 97]
    assert round((30 - 32) * 5 / 9, 1) == -1.1 and round((60 - 32) * 5 / 9, 1) == 15.6 and round(3974309 / 1662211, 1) == 2.4
    assert list(TEAM_ROWS.ERA) == [3.66, 3.37, 4.31, 3.97] and list(TEAM_ROWS.attendance) == [2857367, 3974309, 3304404, 1662211]


PLAYER_TABLE = ('<div class="table-wrap"><table><thead><tr><th>Player</th><th>Birth country</th><th>Bats</th>'
                '<th>Height (in)</th><th>Weight (lb)</th><th>Birth year</th></tr></thead><tbody>'
                + "".join(f"<tr><td>{p.nameFirst} {p.nameLast}</td><td>{p.birthCountry}</td><td>{p.bats}</td>"
                          f"<td>{int(p.height)}</td><td>{int(p.weight)}</td><td>{int(p.birthYear)}</td></tr>" for p in PLAYERS.itertuples())
                + "</tbody></table></div>")
TEAM_TABLE = ('<div class="table-wrap"><table><thead><tr><th>Team</th><th>Division</th><th>Finish in division</th>'
              '<th>Wins</th><th>Team ERA</th><th>Home attendance</th></tr></thead><tbody>'
              + "".join(f"<tr><td>{t.name}</td><td>{t.lgID} {'East' if t.divID == 'E' else 'West'}</td><td>{t.Rank}</td>"
                        f"<td>{t.W}</td><td>{t.ERA:.2f}</td><td>{int(t.attendance):,}</td></tr>" for t in TEAM_ROWS.itertuples())
              + "</tbody></table></div>")

NOTES = """
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#qual">Qualitative or quantitative</a><a href="#disc">Discrete or continuous</a><a href="#bound">Boundaries</a><a href="#levels">Levels of measurement</a><a href="#steps">Putting it together</a>
    </nav>
    <section class="prose">
      <h2 id="qual">1. Qualitative or quantitative?</h2>
      <p>The first question to ask about any variable: is it a category or a number?</p>
      <ul>
        <li><strong>Qualitative</strong> (categorical) variables place each individual into a category: eye color, major, state of birth, which hand a batter hits with.</li>
        <li><strong>Quantitative</strong> variables are numerical and can be ordered or ranked: age, height, number of siblings, salary.</li>
      </ul>
      <p class="note"><span class="label">Watch out</span> Being written with digits doesn't make a variable quantitative. Zip codes, jersey numbers and phone numbers are labels. Ask: <strong>does arithmetic make sense?</strong> The "average zip code" of a class means nothing, so zip code is qualitative.</p>

      <h2 id="disc">2. Discrete or continuous?</h2>
      <p>Quantitative variables split again:</p>
      <ul>
        <li><strong>Discrete</strong> variables have values you can <strong>count</strong>: there are gaps between possible values. Number of children, number of wins, number of cars in a lot. You can have 2 or 3 children, but not 2.4.</li>
        <li><strong>Continuous</strong> variables can take any value in an interval, including fractions and decimals. You get them by <strong>measuring</strong>: height, weight, time, temperature.</li>
      </ul>
      <p>A quick test: counting → discrete; measuring → continuous. Money is a special case. It's counted in cents, so it's technically discrete, but amounts like salaries have so many possible values that they're usually treated as continuous.</p>

      <h2 id="bound">3. Boundaries of continuous data</h2>
      <p>Continuous data can never be measured exactly; it's always <strong>rounded</strong>. A height recorded as 73 inches really means "somewhere between 72.5 and 73.5 inches." Those are the value's <strong>boundaries</strong>: go half a unit of the last recorded digit each way.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Recorded value</th><th>Rounded to the nearest…</th><th>Boundaries</th></tr></thead>
          <tbody>
            <tr><td>73 inches</td><td>inch</td><td>72.5–73.5 in</td></tr>
            <tr><td>5.2 kg</td><td>tenth</td><td>5.15–5.25 kg</td></tr>
            <tr><td>18.35 seconds</td><td>hundredth</td><td>18.345–18.355 s</td></tr>
          </tbody>
        </table>
      </div>
      <p>Boundaries come back in Chapter 2 when you build frequency tables.</p>

      <h2 id="levels">4. Levels of measurement</h2>
      <p>Variables are also classified by what you can meaningfully do with their values. There are four levels, each adding one property to the one before:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Level</th><th>What it adds</th><th>Examples</th></tr></thead>
          <tbody>
            <tr><td><strong>Nominal</strong></td><td>Names or categories only; no order</td><td>Eye color, major, birth country, jersey number</td></tr>
            <tr><td><strong>Ordinal</strong></td><td>Categories with a meaningful <strong>order</strong>, but differences aren't equal or measurable</td><td>Class rank, letter grades, T-shirt size (S, M, L), finish in a race, survey ratings (poor/fair/good)</td></tr>
            <tr><td><strong>Interval</strong></td><td>Order <strong>and equal differences</strong>, but no true zero</td><td>Temperature in °F or °C, calendar year, IQ score</td></tr>
            <tr><td><strong>Ratio</strong></td><td>Everything above <strong>plus a true zero</strong> (zero means "none"), so ratios make sense</td><td>Height, weight, time, age, salary, number of wins</td></tr>
          </tbody>
        </table>
      </div>
      <p><strong>Interval or ratio?</strong> Ask whether zero means "none of it." 0°F doesn't mean "no temperature" (it gets colder), so 80°F is <em>not</em> twice as hot as 40°F: temperature is interval. But 0 pounds really is no weight, so 200 pounds is twice 100 pounds: weight is ratio.</p>
      <p><strong>Nominal or ordinal?</strong> Ask whether the categories have a natural order. Freshman, sophomore, junior, senior does (ordinal); Biology, History, Music doesn't (nominal).</p>

      <h2 id="steps">5. Putting it together: real data</h2>
      <p>Here are four players who debuted in Major League Baseball in 2019, from the Lahman Baseball Database:</p>
      """ + PLAYER_TABLE + """
      <ul>
        <li><strong>Birth country:</strong> qualitative, nominal.</li>
        <li><strong>Bats</strong> (L = left, R = right): qualitative, nominal.</li>
        <li><strong>Height:</strong> quantitative, continuous (measured, recorded to the nearest inch, so 74 means 73.5–74.5), ratio.</li>
        <li><strong>Weight:</strong> quantitative, continuous, ratio.</li>
        <li><strong>Birth year:</strong> quantitative, interval. Year 0 isn't "the start of time," and a player born in 1998 isn't "1.002 times" one born in 1994. Differences, though, are meaningful: they were born 4 years apart. (Age, on the other hand, <em>is</em> ratio.)</li>
      </ul>
      <p>Classifying the variables first tells you what you can do with them. You can average heights, but you can only count or find percents for birth countries.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Qualitative or quantitative?",
        "concept": "Category → qualitative. Number where arithmetic makes sense → quantitative.",
        "task": """<ol type="a">
            <li>Number of pets in a household</li><li>Favorite pizza topping</li><li>Time to run a mile</li>
            <li>Student ID number</li><li>Blood type</li><li>Monthly phone bill</li>
          </ol>""",
        "check": "Three are qualitative.",
        "hint": "Would the average make sense?",
        "solution": ans(
            "Quantitative: (a) number of pets, (c) mile time, (f) phone bill.",
            "Qualitative: (b) topping, (e) blood type, and (d) student ID: it's a label, and the average ID number means nothing."),
    },
    {
        "title": "Discrete or continuous?",
        "concept": "Counting → discrete. Measuring → continuous.",
        "task": """<ol type="a">
            <li>Number of text messages sent today</li><li>Amount of water in a bottle</li><li>Number of students absent</li>
            <li>A newborn's weight</li><li>Number of free throws made in a game</li><li>Distance a car travels on one tank of gas</li>
          </ol>""",
        "check": "Half of them are continuous.",
        "hint": "Could the value be 3.27? Then it's continuous.",
        "solution": ans(
            "Discrete: (a) texts, (c) students absent, (e) free throws: all counts.",
            "Continuous: (b) water, (d) weight, (f) distance: all measurements."),
    },
    {
        "title": "Name the level of measurement",
        "concept": "Nominal → ordinal → interval → ratio: each adds order, then equal differences, then a true zero.",
        "task": """<ol type="a">
            <li>Finishing place in a marathon (1st, 2nd, 3rd, …)</li><li>Time to finish the marathon</li>
            <li>Brand of running shoe</li><li>Temperature at the start, in °F</li>
            <li>Pain level reported as none, mild, moderate or severe</li><li>Number of marathons a runner has completed</li>
          </ol>""",
        "check": "Every level is used; ordinal and ratio are each used twice.",
        "hint": "Does zero mean \"none\"? Are the gaps between values equal?",
        "solution": ans(
            "(a) <strong>Ordinal</strong>: order matters, but 1st and 2nd might be 1 second apart and 2nd and 3rd 10 minutes apart.",
            "(b) <strong>Ratio</strong>: 0 hours is no time, and 4 hours is twice 2 hours.",
            "(c) <strong>Nominal</strong>: categories with no order.",
            "(d) <strong>Interval</strong>: equal degrees, but 0°F isn't \"no temperature.\"",
            "(e) <strong>Ordinal</strong>: ordered, but the gap from mild to moderate isn't measurable.",
            "(f) <strong>Ratio</strong>: 0 means none, and 10 is twice 5."),
    },
    {
        "title": "Find the boundaries",
        "concept": "Boundaries are half a unit of the last recorded digit on each side.",
        "task": """<p>Give the boundaries of each recorded value.</p>
          <ol type="a"><li>120 pounds (nearest pound)</li><li>3.4 seconds</li><li>14.27 centimeters</li><li>68 inches</li></ol>""",
        "check": "Every interval is exactly one unit of the last digit wide.",
        "hint": "For a value recorded to tenths, go 0.05 each way.",
        "solution": ans(
            "(a) 119.5–120.5 lb. (b) 3.35–3.45 s. (c) 14.265–14.275 cm. (d) 67.5–68.5 in."),
    },
    {
        "title": "Real data: classify every column",
        "concept": "Classifying variables first tells you what analysis makes sense.",
        "data": "<p class=\"muted\">Four 2019 teams from the Lahman Baseball Database:</p>\n          " + TEAM_TABLE,
        "task": "<p>For each column (Team, Division, Finish in division, Wins, Team ERA, Home attendance), say whether it's qualitative or quantitative; if quantitative, discrete or continuous; and give the level of measurement.</p>",
        "check": "Exactly one column is ordinal.",
        "hint": "ERA is earned runs allowed per 9 innings: a computed rate. \"Finish in division\" is a place: 1st, 2nd, …",
        "solution": ans(
            "<strong>Team:</strong> qualitative, nominal.",
            "<strong>Division:</strong> qualitative, nominal.",
            "<strong>Finish in division:</strong> <strong>ordinal</strong>. It's written as a number, but it's a place. Finishing 1st by 1 game and 1st by 20 games both give \"1,\" so differences aren't equal.",
            "<strong>Wins:</strong> quantitative, discrete (a count), ratio.",
            "<strong>Team ERA:</strong> quantitative, continuous (a rate that can take any decimal value), ratio: an ERA of 0 means no earned runs, and 4.00 is twice 2.00.",
            "<strong>Home attendance:</strong> quantitative, discrete (people counted), ratio."),
    },
    {
        "title": "Does \"twice as much\" make sense?",
        "concept": "Ratios (\"twice as\") only make sense at the ratio level, where zero means none.",
        "task": """<p>Is each statement meaningful? Explain using the level of measurement.</p>
          <ol type="a">
            <li>\"It was 30°F on Monday and 60°F on Friday, so Friday was twice as warm.\"</li>
            <li>\"The Dodgers drew 3,974,309 fans and the Athletics 1,662,211, so the Dodgers drew more than twice as many.\"</li>
            <li>\"A student with an IQ of 140 is twice as intelligent as one with 70.\"</li>
            <li>\"A player born in 1998 is 4 years younger than one born in 1994.\"</li>
          </ol>""",
        "check": "Two statements are meaningful.",
        "hint": "Ratios need a true zero; differences only need equal intervals.",
        "solution": ans(
            "(a) Not meaningful: °F is interval. In °C those days are −1.1° and 15.6°, and the \"twice\" disappears.",
            "(b) Meaningful: attendance is ratio (0 fans means none). 3,974,309 ÷ 1,662,211 ≈ 2.4.",
            "(c) Not meaningful: IQ is interval; 0 isn't \"no intelligence.\"",
            "(d) Meaningful: birth year is interval, and <em>differences</em> are meaningful at the interval level. It's only ratios that aren't."),
    },
    {
        "title": "Numbers that aren't quantities",
        "concept": "A variable written in digits can still be nominal.",
        "task": "<p>A coach computes the average jersey number of the starting lineup and gets 23.4. A classmate records the area code of every student and makes a histogram. What's the problem in each case, and what should they do instead?</p>",
        "check": "Both variables are nominal.",
        "hint": "Do the digits measure an amount of anything?",
        "solution": ans(
            "Jersey numbers and area codes are labels: nominal variables. The digits don't measure an amount, so averages and histograms (which treat values as quantities on a number line) are meaningless.",
            "Instead, count how often each category appears and present it as a frequency table, a bar graph, or percents (Chapter 2). For example: \"40% of students have area code 614.\""),
    },
    {
        "title": "Same idea, different levels",
        "concept": "How you record a variable decides its level, and recording at a lower level throws information away.",
        "task": "<p>A survey can record a person's age three ways: (i) age in years, (ii) age group: under 18, 18–34, 35–54, 55 and over, (iii) \"minor\" or \"adult.\" Give the level of measurement of each, and explain why a researcher would usually prefer (i).</p>",
        "check": "The three versions have three different levels.",
        "hint": "Groups with a natural order are ordinal.",
        "solution": ans(
            "(i) Ratio: age 0 is a true zero, and 40 is twice 20.",
            "(ii) Ordinal: the groups are in order, but they aren't equal widths and you can't compute exact differences.",
            "(iii) Nominal (two categories). You could argue it's ordinal, but with only two groups the order adds little.",
            "Recording exact age keeps the most information: you can always group ages later, but you can't recover exact ages from groups. It also allows means and standard deviations (Chapter 3)."),
    },
]

LEDE = ("Classify any variable: qualitative or quantitative, discrete or continuous, and nominal, ordinal, interval or ratio. "
        "Includes the boundaries of rounded data and real MLB player and team records to classify.")


def main():
    numbers()
    render_section(HERE, 2, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="35–45")


if __name__ == "__main__":
    main()

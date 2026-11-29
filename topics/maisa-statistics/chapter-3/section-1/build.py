"""Builds Maisa Statistics 3.1, Measures of Central Tendency: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: 2019 team wins and home runs, 2016 salaries,
and heights of the players who debuted in 2019. Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-3/section-1/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch3 import (AL, BLUE, GRAY, HEIGHTS19, HR19, NL, ORANGE, SALARIES, TEAMS19, WINS19, ans, figure,  # noqa: E402
                 grouped, grouped_html, grouped_stats, mean, median, midrange, modes, plt, render_section, save,
                 style, values_html)

IMG = HERE / "img"
WIN_ROWS = grouped(WINS19, 47, 9, 7)
HR_ROWS = grouped(HR19, 146, 24, 7)
QUIZ = [72, 85, 90, 68, 85, 77, 94, 85, 81]
COMMUTE = [12, 25, 18, 30, 12, 22, 30, 15]
STAFF = [38, 42, 45, 47, 50, 52]


def numbers():
    # notes: wins
    assert sum(WINS19) == 2429 and round(mean(WINS19), 2) == 80.97 and round(mean(WINS19), 1) == 81.0
    assert TEAMS19.L.sum() == 2429 and (TEAMS19.W + TEAMS19.L).sum() == 4858
    short = TEAMS19[(TEAMS19.W + TEAMS19.L) < 162]
    assert sorted(short.name) == ["Chicago White Sox", "Detroit Tigers"]
    assert WINS19[14] == 81 and WINS19[15] == 84 and median(WINS19) == 82.5
    assert modes(WINS19) == [72, 84, 93, 97] and midrange(WINS19) == 77.0
    gm, _, sfx, _ = grouped_stats([r["mid"] for r in WIN_ROWS], [r["f"] for r in WIN_ROWS])
    assert sfx == 2439 and round(gm, 1) == 81.3
    assert round(35 / 11, 2) == 3.18
    # salaries and heights (shape)
    assert len(SALARIES) == 853 and round(mean(SALARIES), 2) == 4.40 and median(SALARIES) == 1.5
    assert modes(SALARIES) == [0.5075] and SALARIES.count(0.5075) == 33
    assert round(mean(HEIGHTS19), 1) == 73.6 and median(HEIGHTS19) == 74 and modes(HEIGHTS19) == [74]
    # Q1
    assert round(mean(QUIZ), 1) == 81.9 and median(QUIZ) == 85 and modes(QUIZ) == [85] and midrange(QUIZ) == 81
    # Q2
    assert sum(COMMUTE) == 164 and mean(COMMUTE) == 20.5 and median(COMMUTE) == 20 and modes(COMMUTE) == [12, 30]
    # Q3 grouped home runs
    gm, _, sfx, _ = grouped_stats([r["mid"] for r in HR_ROWS], [r["f"] for r in HR_ROWS])
    assert sfx == 6789 and round(gm, 1) == 226.3 and round(mean(HR19), 1) == 225.9
    # Q4 weighted
    assert round(.5 * 84 + .2 * 95 + .3 * 78, 1) == 84.4
    # Q6 outlier
    assert round(mean(STAFF), 1) == 45.7 and median(STAFF) == 46
    assert round(mean(STAFF + [400]), 1) == 96.3 and median(STAFF + [400]) == 47
    # Q8 leagues
    assert round(mean(AL), 1) == 79.9 and round(mean(NL), 1) == 82.1 and sum(AL) + sum(NL) == 2429
    assert sum(AL) == 1198 and sum(NL) == 1231
    nl = TEAMS19[TEAMS19.lgID == "NL"]
    assert nl.W.sum() > nl.L.sum()                      # NL won more than it lost, so it won interleague play
    assert sum(QUIZ) == 737 and round((84 + 95 + 78) / 3, 1) == 85.7 and (4 + 3 + 2 + 4) / 4 == 3.25


def fig_salaries():
    import numpy as np
    edges = np.arange(0, 37.5, 2.5)
    counts = np.histogram(SALARIES, bins=edges)[0]
    fig, ax = plt.subplots(figsize=(6.6, 2.8))
    ax.bar(edges[:-1], counts, width=2.5, align="edge", color=GRAY, edgecolor="white")
    for x, label, c, yy in [(0.5075, "mode $0.51M", "#52514e", 540), (1.5, "median $1.50M", ORANGE, 460), (4.396, "mean $4.40M", BLUE, 380)]:
        ax.axvline(x, color=c, lw=1.8)
        ax.annotate(label, (x, yy), xytext=(9, yy), color=c, fontsize=8.6, va="center",
                    arrowprops=dict(arrowstyle="-", color=c, lw=.8))
    ax.set_ylim(0, 580)
    style(ax, "2016 salary (millions of $)", "Players")
    save(fig, IMG / "salaries.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#mean">Mean</a><a href="#grouped">Grouped mean</a><a href="#median">Median</a><a href="#mode">Mode</a><a href="#midrange">Midrange</a><a href="#weighted">Weighted mean</a><a href="#shape">Shape</a>
    </nav>
    <section class="prose">
      <p>A <strong>measure of central tendency</strong> is one number that represents the center of a data set: an "average." There are several, and they don't always agree. The running example is the 30 team win totals of 2019 (from 2.1):</p>
      {values_html(WINS19)}
      <p class="note"><span class="label">Rounding rule</span> Round the mean (and the other measures in this chapter) to <strong>one more decimal place</strong> than the original data. Wins are whole numbers, so give averages to one decimal. Don't round until the final answer.</p>

      <h2 id="mean">1. The mean</h2>
      <p>The <strong>mean</strong> is the sum of the values divided by how many there are.</p>
      <p class="pull">sample: x̄ = Σx ÷ n &nbsp;&nbsp;&nbsp; population: μ = Σx ÷ N</p>
      <p>The formulas are the same; only the symbols differ. x̄ ("x-bar") is a statistic, μ ("mu") a parameter (1.1).</p>
      <p><strong>Example.</strong> Σx = 2,429, so the mean is 2,429 ÷ 30 = 80.97 ≈ <strong>81.0 wins</strong>.</p>
      <p class="note"><span class="label">Why not exactly 81?</span> Every game has one winner and one loser, so if all 30 teams played 162 games, total wins would be 30 × 81 = 2,430. But one 2019 game between the White Sox and Tigers was rained out and never made up, so there were only 2,429 wins.</p>
      <p>The mean uses every value, which is a strength (no information is wasted) and a weakness: it's pulled toward extreme values.</p>

      <h2 id="grouped">2. The mean of grouped data</h2>
      <p>If you only have a grouped frequency distribution, treat every value in a class as if it were the class midpoint X<sub>m</sub>:</p>
      <p class="pull">x̄ = Σ(f · X<sub>m</sub>) ÷ n</p>
      {grouped_html(WIN_ROWS, ("limits", "mid", "f"))}
      <p>Σ(f · X<sub>m</sub>) = 2(51) + 2(60) + 7(69) + 4(78) + 6(87) + 5(96) + 4(105) = 2,439, so x̄ = 2,439 ÷ 30 = <strong>81.3</strong>. It's an estimate: the actual mean is 81.0.</p>

      <h2 id="median">3. The median</h2>
      <p>The <strong>median</strong> (MD) is the middle value when the data are <strong>in order</strong>.</p>
      <ul>
        <li>If <em>n</em> is odd, it's the middle value.</li>
        <li>If <em>n</em> is even, it's the mean of the two middle values.</li>
      </ul>
      <p><strong>Example.</strong> <em>n</em> = 30, so the middle values are the 15th and 16th: 81 and 84. MD = (81 + 84) ÷ 2 = <strong>82.5 wins</strong>. Half the teams won 82.5 or fewer, half won more.</p>
      <p>The median isn't affected by how extreme the extremes are, only by the order. If the Astros had won 130 games instead of 107, the median wouldn't change at all.</p>

      <h2 id="mode">4. The mode</h2>
      <p>The <strong>mode</strong> is the value that occurs most often. A data set can have one mode, more than one (bimodal, multimodal), or none (if every value occurs once).</p>
      <ul>
        <li>The 2019 wins have <strong>four</strong> modes: 72, 84, 93 and 97 each occur twice. Here the mode isn't very useful.</li>
        <li>For grouped data, the <strong>modal class</strong> is the class with the highest frequency: 65–73.</li>
        <li>The mode is the <strong>only</strong> average for nominal data: the modal birth country of 2019's new players is the USA (2.1).</li>
      </ul>

      <h2 id="midrange">5. The midrange</h2>
      <p class="pull">MR = (lowest + highest) ÷ 2</p>
      <p>For the wins: (47 + 107) ÷ 2 = <strong>77.0</strong>. It's quick but crude: it uses only the two most extreme values, so a single unusual team moves it a lot.</p>

      <h2 id="weighted">6. The weighted mean</h2>
      <p>When some values count more than others, multiply each by its weight <em>w</em>:</p>
      <p class="pull">x̄ = Σ(w · x) ÷ Σw</p>
      <p><strong>Example: GPA.</strong> A student earns an A (4 points) in a 4-credit course, a B (3) in a 3-credit course, a C (2) in a 3-credit course and an A (4) in a 1-credit course. GPA = (4·4 + 3·3 + 2·3 + 4·1) ÷ (4 + 3 + 3 + 1) = 35 ÷ 11 = <strong>3.18</strong>. The plain mean of the four grades, 3.25, would overweight the 1-credit course.</p>

      <h2 id="shape">7. Shape and the averages</h2>
      {figure("salaries.png", "Histogram of 2016 MLB salaries with three vertical lines: the mode at 0.51 million dollars, the median at 1.50 million and the mean at 4.40 million, increasingly far to the right.", "2016 salaries listed in the Lahman Baseball Database (853 players). The mode is the league minimum, $507,500, earned by 33 players.")}
      <p>Where the mean, median and mode fall tells you about the shape:</p>
      <ul>
        <li><strong>Symmetric</strong> (bell-shaped): mean ≈ median ≈ mode. Heights of 2019's new players: mean 73.6, median 74, mode 74 inches.</li>
        <li><strong>Right-skewed:</strong> the long right tail pulls the mean up, so <strong>mean &gt; median</strong> (&gt; mode). Salaries: mode $0.51M &lt; median $1.50M &lt; mean $4.40M.</li>
        <li><strong>Left-skewed:</strong> the long left tail pulls the mean down, so <strong>mean &lt; median</strong>.</li>
      </ul>
      <p>That's why incomes and home prices are usually reported with the <strong>median</strong>: a few huge values make the mean unrepresentative. A "typical" player in 2016 earned about $1.5 million, not $4.4 million.</p>
      <p class="note"><span class="label">TI-84</span> Enter the data in L1, then <code>STAT</code> → <code>CALC</code> → <code>1:1-Var Stats</code>. It shows x̄, Σx, <em>n</em> and (scroll down) Med. For grouped data, put midpoints in L1, frequencies in L2 and use <code>1-Var Stats L1,L2</code>.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Four averages",
        "concept": "Mean = sum ÷ n; median = middle of the ordered data; mode = most frequent; midrange = (low + high) ÷ 2.",
        "data": "<p class=\"muted\">Quiz scores of 9 students:</p>\n          " + values_html(QUIZ),
        "task": "<p>Find the mean, median, mode and midrange.</p>",
        "check": "The median and the mode are the same.",
        "hint": "Order them first: 68, 72, 77, 81, 85, 85, 85, 90, 94.",
        "solution": ans(
            "Mean: 737 ÷ 9 = 81.89 ≈ <strong>81.9</strong>.",
            "Median: the 5th of 9 ordered values, <strong>85</strong>.",
            "Mode: <strong>85</strong> (three times). Midrange: (68 + 94) ÷ 2 = <strong>81</strong>."),
    },
    {
        "title": "Even n, two modes",
        "concept": "With an even number of values, the median is the mean of the two middle values.",
        "data": "<p class=\"muted\">Commute times (minutes) of 8 employees:</p>\n          " + values_html(COMMUTE),
        "task": "<p>Find the mean, median and mode.</p>",
        "check": "The mean and the median differ by half a minute.",
        "hint": "Ordered: 12, 12, 15, 18, 22, 25, 30, 30.",
        "solution": ans(
            "Mean: 164 ÷ 8 = <strong>20.5</strong> minutes.",
            "Median: (18 + 22) ÷ 2 = <strong>20</strong> minutes.",
            "Mode: <strong>12 and 30</strong> (bimodal)."),
    },
    {
        "title": "Real data: the mean of grouped data",
        "concept": "x̄ = Σ(f · Xm) ÷ n, using the class midpoints.",
        "data": "<p class=\"muted\">2019 team home runs, grouped (from 2.1 Q4):</p>\n          " + grouped_html(HR_ROWS, ("limits", "mid", "f")),
        "task": "<p>Estimate the mean number of home runs from the table. The actual mean of the 30 values is 225.9. How close is the estimate?</p>",
        "check": "The estimate is within 1 home run of the actual mean.",
        "hint": "Σ(f · Xm) = 5(157.5) + 1(181.5) + …",
        "solution": ans(
            "Σ(f · X<sub>m</sub>) = 787.5 + 181.5 + 822 + 2,065.5 + 1,774.5 + 555 + 603 = 6,789.",
            "x̄ = 6,789 ÷ 30 = <strong>226.3</strong>, just 0.4 above the actual 225.9. Using midpoints loses a little accuracy, but not much."),
    },
    {
        "title": "Weighted mean: a course grade",
        "concept": "x̄ = Σ(w · x) ÷ Σw. Percent weights add to 100%, so just multiply and add.",
        "task": "<p>A course grade is 50% tests, 20% homework and 30% final exam. A student averages 84 on tests, 95 on homework and 78 on the final. Find the course grade. Why isn't it (84 + 95 + 78) ÷ 3?</p>",
        "check": "The grade is a little above 84.",
        "hint": "0.50(84) + 0.20(95) + 0.30(78).",
        "solution": ans(
            "0.50(84) + 0.20(95) + 0.30(78) = 42 + 19 + 23.4 = <strong>84.4</strong>.",
            "The plain mean, 85.7, treats homework as if it counted as much as tests. The weighted mean gives each part its real importance."),
    },
    {
        "title": "Real data: which average for salaries?",
        "concept": "In right-skewed data, the mean is pulled toward the tail; the median isn't.",
        "task": "<p>The 853 MLB salaries of 2016 have mean $4.40 million, median $1.50 million and mode $0.51 million. (a) What does the order of these three tell you about the shape? (b) A player's agent says \"the average player makes $4.4 million.\" A team owner says \"the average player makes $1.5 million.\" Who's right? (c) Which should a news story report, and why?</p>",
        "check": "Both of them are telling the truth.",
        "hint": "\"Average\" can mean the mean or the median (an ambiguous average, 1.4).",
        "solution": ans(
            "(a) Mode &lt; median &lt; mean: right-skewed. A few huge salaries pull the mean up.",
            "(b) Both: the agent uses the mean, the owner the median. Each picked the one that suits their side.",
            "(c) The median, $1.5 million. Half the players earn less and half earn more, so it describes a typical player. The mean is inflated by a few stars earning up to $33 million."),
    },
    {
        "title": "One extreme value",
        "concept": "The mean is sensitive to extreme values; the median is resistant.",
        "task": "<p>A small company's six employees earn (in thousands of dollars) 38, 42, 45, 47, 50 and 52. (a) Find the mean and median. (b) Now include the owner's salary of 400. Find the mean and median again. (c) Which changed more, and which better describes a typical salary at the company?</p>",
        "check": "One of the two measures more than doubles.",
        "hint": "Without the owner: Σ = 274. With: Σ = 674, n = 7.",
        "solution": ans(
            "(a) Mean: 274 ÷ 6 = 45.7. Median: (45 + 47) ÷ 2 = 46.",
            "(b) Mean: 674 ÷ 7 = 96.3. Median: the 4th of 7 values, 47.",
            "(c) The mean more than doubled, from 45.7 to 96.3; the median barely moved (46 to 47). Six of the seven people earn less than $53,000, so the median, $47,000, is far more typical."),
    },
    {
        "title": "Choose the average",
        "concept": "Mean for roughly symmetric quantitative data; median when skewed or with outliers; mode for categories.",
        "task": """<p>Which average best describes each? Explain briefly.</p>
          <ol type="a">
            <li>Favorite sport of students in a school</li>
            <li>Prices of homes sold in a city last year</li>
            <li>Heights of adult women</li>
            <li>T-shirt sizes ordered (S, M, L, XL) for the team's warehouse</li>
          </ol>""",
        "check": "The mode is the answer twice.",
        "hint": "Can you add sports or shirt sizes? Are home prices skewed?",
        "solution": ans(
            "(a) Mode: the most popular sport. Nominal data has no mean or median.",
            "(b) Median: home prices are right-skewed by a few mansions.",
            "(c) Mean: heights are bell-shaped, so the mean uses all the data and matches the median.",
            "(d) Mode: the warehouse needs to know the most-ordered size. (Sizes are ordinal, so a median is possible, but the mode answers the practical question.)"),
    },
    {
        "title": "Real data: why don't both leagues average 81?",
        "concept": "Thinking about how data are produced can explain a mean.",
        "task": "<p>In 2019 the 15 AL teams won 1,198 games and the 15 NL teams won 1,231. (a) Find each league's mean. (b) Games within a league produce one AL win and one AL loss (or one NL win and loss). So what must explain the difference between the leagues? (c) The overall mean of the 30 teams is 80.97. Why is that so close to 81?</p>",
        "check": "The NL mean is above 81.",
        "hint": "Teams also play some games against the other league (interleague games).",
        "solution": ans(
            "(a) AL: 1,198 ÷ 15 = <strong>79.9</strong>. NL: 1,231 ÷ 15 = <strong>82.1</strong>.",
            "(b) Within-league games balance out: every win is matched by a loss in the same league. The only way a league can average more than 81 is to win more than half of its <em>interleague</em> games. In 2019 the NL beat the AL in interleague play.",
            "(c) Across all 30 teams, every game produces exactly one win and one loss, so the mean has to be half the games each team plays: 81, minus the one White Sox–Tigers game that was never played."),
    },
]

LEDE = ("The mean, median, mode, midrange and weighted mean: how to find them, including from grouped data, and how the "
        "shape of a distribution decides which one to trust. With real 2019 MLB wins and 2016 salaries.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_salaries()
    render_section(HERE, 1, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

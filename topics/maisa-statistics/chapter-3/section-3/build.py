"""Builds Maisa Statistics 3.3, Measures of Position: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: team home runs in 1968 and 2019, 2019 team wins,
2016 salaries, and heights of players who debuted in 1950–1959. Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-3/section-3/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch3 import (HEIGHTS50S, HR19, HR68, SALARIES, WINS19, ans, fences, five, mean, percentile_rank,  # noqa: E402
                 percentile_value, quartiles, render_section, sd_p, values_html, z)

SCORES = [55, 62, 68, 70, 74, 75, 78, 81, 84, 88, 91, 96]
ODD = [12, 15, 17, 20, 22, 25, 28, 30, 33, 37, 45]
OUT = [3, 5, 6, 6, 7, 8, 9, 10, 25]
H68 = [int(h) for h in HR68.HR]


def numbers():
    # z-scores across eras (each season's teams = the population, so σ)
    assert len(H68) == 20 and max(H68) == 185 and HR68.loc[HR68.HR.idxmax(), "name"] == "Detroit Tigers"
    assert (round(mean(H68), 1), round(sd_p(H68), 1)) == (99.8, 28.8)
    assert (round(mean(HR19), 1), round(sd_p(HR19), 1)) == (225.9, 41.0) and max(HR19) == 307
    assert z(185, 99.8, 28.8) == 2.96 and z(307, 225.9, 41.0) == 1.98
    assert z(185, mean(H68), sd_p(H68)) == 2.96 and z(307, mean(HR19), sd_p(HR19)) == 1.98
    # percentiles of wins
    assert percentile_rank(WINS19, 84) == 52 and sum(1 for w in WINS19 if w < 84) == 15
    assert percentile_rank(WINS19, 107) == 98 and round(29.5 / 30 * 100, 1) == 98.3
    assert percentile_value(WINS19, 25) == 70 and 30 * 25 / 100 == 7.5 and WINS19[7] == 70
    assert percentile_value(WINS19, 90) == 102 and WINS19[26:28] == [101, 103]
    assert percentile_value(WINS19, 10) == 58 and percentile_value(WINS19, 75) == 93
    # quartiles and fences of wins
    assert quartiles(WINS19) == (70, 82.5, 93) and fences(WINS19) == (35.5, 127.5)
    # Q1 classic z
    assert z(85, 76, 6) == 1.5 and z(78, 70, 4) == 2.0
    # Q2 real z
    assert (round(mean(WINS19), 1), round(sd_p(WINS19), 1)) == (81.0, 15.6)
    assert z(107, 81.0, 15.6) == 1.67 and z(47, 81.0, 15.6) == -2.18
    # Q3–Q4
    assert percentile_rank(SCORES, 84) == 71 and round(8.5 / 12 * 100, 1) == 70.8
    assert percentile_rank(SCORES, 68) == 21 and round(2.5 / 12 * 100, 1) == 20.8
    assert percentile_value(SCORES, 30) == 70 and percentile_value(SCORES, 75) == 86
    # Q5
    assert quartiles(ODD) == (17, 25, 33)
    # Q6
    assert quartiles(OUT) == (5.5, 7, 9.5) and fences(OUT) == (-0.5, 15.5)
    # Q7 salaries
    assert five(SALARIES)[1:4] == (0.52, 1.5, 6.0) and round(fences(SALARIES)[1], 2) == 14.22
    assert sum(1 for v in SALARIES if v > 14.22) == 70 and round(100 * 70 / 853, 1) == 8.2
    # Q8 Gaedel
    assert z(66, 72.47, 2.36) == -2.74 and z(63, 72.47, 2.36) == -4.01 and sorted(v for v in HEIGHTS50S if v < 66.5)[1] == 63
    assert len(HEIGHTS50S) == 1070 and min(HEIGHTS50S) == 43
    assert (round(mean(HEIGHTS50S), 2), round(sd_p(HEIGHTS50S), 2)) == (72.47, 2.36) and z(43, 72.47, 2.36) == -12.49
    assert quartiles(HEIGHTS50S) == (71, 72, 74) and fences(HEIGHTS50S) == (66.5, 78.5)
    assert sum(1 for v in HEIGHTS50S if v < 66.5) == 11 and sum(1 for v in HEIGHTS50S if v > 78.5) == 4


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#z">z-scores</a><a href="#pct">Percentiles</a><a href="#quart">Quartiles and deciles</a><a href="#out">Outliers</a>
    </nav>
    <section class="prose">
      <p>A <strong>measure of position</strong> tells you where one value stands relative to the rest of the data: is a score near the top, the middle, or the bottom?</p>

      <h2 id="z">1. Standard scores (z-scores)</h2>
      <p>A <strong>z-score</strong> tells you how many standard deviations a value is above or below the mean:</p>
      <p class="pull">z = (value − mean) ÷ standard deviation</p>
      <p>Use z = (X − x̄) ÷ s for a sample and z = (X − μ) ÷ σ for a population. A positive z is above the mean, a negative z below; z = 0 is exactly at the mean. Round z to two decimal places.</p>
      <p>z-scores let you compare values from <strong>different</strong> distributions.</p>
      <p><strong>Example (real data).</strong> Which was the more extraordinary home-run team: the 1968 Detroit Tigers with 185, or the 2019 Minnesota Twins with 307, a major-league record? 307 is far bigger, but home runs were much rarer in 1968. Take each season's teams as the population:</p>
      <ul>
        <li>1968 (20 teams): μ = 99.8, σ = 28.8. Tigers: z = (185 − 99.8) ÷ 28.8 = <strong>2.96</strong>.</li>
        <li>2019 (30 teams): μ = 225.9, σ = 41.0. Twins: z = (307 − 225.9) ÷ 41.0 = <strong>1.98</strong>.</li>
      </ul>
      <p>Compared with their own era, the 1968 Tigers stood out much more: almost 3 standard deviations above the mean, against 2 for the Twins.</p>

      <h2 id="pct">2. Percentiles</h2>
      <p>Percentiles divide the ordered data into 100 equal parts. A value at the 90th percentile is higher than about 90% of the data. (A percentile is about <em>position</em>, not a percent score: being in the 90th percentile on a test doesn't mean you got 90% right.)</p>
      <p><strong>Percentile rank of a value X:</strong></p>
      <p class="pull">percentile = [(number of values below X) + 0.5] ÷ n × 100%</p>
      <p>rounded to a whole number. In 2019, the Cubs won 84 games, and 15 of the 30 teams won fewer. Percentile = (15 + 0.5) ÷ 30 × 100 = 51.7, the <strong>52nd percentile</strong>. The Astros (107 wins, 29 teams below): (29.5 ÷ 30) × 100 = 98.3, the <strong>98th percentile</strong>.</p>
      <p><strong>Value at the pth percentile:</strong> order the data and compute</p>
      <p class="pull">c = n · p ÷ 100</p>
      <ul>
        <li>If <em>c</em> is <strong>not</strong> a whole number, round it <strong>up</strong> and take that value. 25th percentile: c = 30(25) ÷ 100 = 7.5 → 8th value = <strong>70</strong> wins.</li>
        <li>If <em>c</em> <strong>is</strong> a whole number, average the <em>c</em>th and (<em>c</em> + 1)th values. 90th percentile: c = 27 → (27th + 28th) ÷ 2 = (101 + 103) ÷ 2 = <strong>102</strong> wins.</li>
      </ul>

      <h2 id="quart">3. Quartiles and deciles</h2>
      <p><strong>Quartiles</strong> split the ordered data into four equal parts: Q₁ (25th percentile), Q₂ (the median, 50th) and Q₃ (75th). To find them:</p>
      <ol>
        <li>Order the data and find the median: that's Q₂.</li>
        <li>Q₁ is the median of the values <strong>below</strong> Q₂; Q₃ is the median of the values <strong>above</strong> Q₂. (If <em>n</em> is odd, leave the median itself out of both halves. The TI-84 does the same.)</li>
      </ol>
      <p><strong>Example.</strong> 2019 wins (<em>n</em> = 30): Q₂ = 82.5. The lower 15 values have median (their 8th value) Q₁ = <strong>70</strong>; the upper 15 have median Q₃ = <strong>93</strong>.</p>
      <p>The <strong>interquartile range</strong> IQR = Q₃ − Q₁ = 93 − 70 = <strong>23</strong> is the spread of the middle half of the data. Unlike the range, it isn't affected by extreme values.</p>
      <p><strong>Deciles</strong> split the data into tenths: D₁ = P₁₀, D₂ = P₂₀, …, D₅ = Q₂ = the median. For the wins, D₁ = P₁₀: c = 3, so (57 + 59) ÷ 2 = 58.</p>

      <h2 id="out">4. Outliers</h2>
      <p>An <strong>outlier</strong> is an extremely high or low value compared with the rest of the data. A common test uses <strong>fences</strong> 1.5 IQRs beyond the quartiles:</p>
      <p class="pull">lower fence = Q₁ − 1.5(IQR) &nbsp;&nbsp; upper fence = Q₃ + 1.5(IQR)</p>
      <p>Any value outside the fences is a possible outlier. For the wins: 70 − 1.5(23) = 35.5 and 93 + 1.5(23) = 127.5. Every team is between them, so there are no outliers, even the 47-win Tigers.</p>
      <p>When you find an outlier, check why it's there:</p>
      <ul>
        <li>A <strong>data error</strong> (a typo, a wrong unit): fix or remove it.</li>
        <li>A <strong>different population</strong>: maybe it doesn't belong in this data set.</li>
        <li>A <strong>genuine extreme</strong> (a superstar's salary): keep it, and prefer resistant measures like the median and IQR.</li>
      </ul>
      <p class="note"><span class="label">TI-84</span> <code>1-Var Stats</code> lists minX, Q1, Med, Q3 and maxX at the bottom (scroll down). For z-scores, use σx or Sx from the same screen.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Which test went better?",
        "concept": "z-scores put values from different distributions on the same scale.",
        "task": "<p>A student scored 85 on an English test (class mean 76, standard deviation 6) and 78 on a math test (mean 70, standard deviation 4). Relative to the class, which test did the student do better on?</p>",
        "check": "The lower raw score is the better performance.",
        "hint": "z = (85 − 76) ÷ 6 and (78 − 70) ÷ 4.",
        "solution": ans(
            "English: z = 9 ÷ 6 = <strong>1.50</strong>. Math: z = 8 ÷ 4 = <strong>2.00</strong>.",
            "Math: the student was 2 standard deviations above the class mean, compared with 1.5 in English."),
    },
    {
        "title": "Real data: the best and worst teams of 2019",
        "concept": "z = (X − μ) ÷ σ. The sign says above or below the mean.",
        "task": "<p>The 30 teams of 2019 averaged μ = 81.0 wins with σ = 15.6. Find the z-scores of the Astros (107 wins) and the Tigers (47 wins). Which team was more unusual?</p>",
        "check": "One z-score is positive, one negative, and the negative one is larger in size.",
        "hint": "(107 − 81.0) ÷ 15.6.",
        "solution": ans(
            "Astros: z = 26 ÷ 15.6 = <strong>1.67</strong>. Tigers: z = −34 ÷ 15.6 = <strong>−2.18</strong>.",
            "The Tigers were more unusual: 2.18 standard deviations below the mean, compared with the Astros' 1.67 above."),
    },
    {
        "title": "Percentile rank",
        "concept": "Percentile = (values below + 0.5) ÷ n × 100, rounded.",
        "data": "<p class=\"muted\">Test scores of 12 students, in order:</p>\n          " + values_html(SCORES, per_row=12),
        "task": "<p>Find the percentile rank of a score of (a) 84 and (b) 68.</p>",
        "check": "The two ranks are about 50 percentiles apart.",
        "hint": "8 scores are below 84; 2 scores are below 68.",
        "solution": ans(
            "(a) (8 + 0.5) ÷ 12 × 100 = 70.8, the <strong>71st percentile</strong>.",
            "(b) (2 + 0.5) ÷ 12 × 100 = 20.8, the <strong>21st percentile</strong>."),
    },
    {
        "title": "Value at a percentile",
        "concept": "c = n · p ÷ 100. Not whole → round up; whole → average the cth and (c + 1)th values.",
        "task": "<p>Use the 12 test scores from Q3. Find the score at (a) the 30th percentile and (b) the 75th percentile.</p>",
        "check": "One answer is a score in the list; the other isn't.",
        "hint": "c = 12(30) ÷ 100 = 3.6; c = 12(75) ÷ 100 = 9.",
        "solution": ans(
            "(a) c = 3.6 → round up to 4. The 4th score: <strong>70</strong>.",
            "(b) c = 9, a whole number. Average the 9th and 10th: (84 + 88) ÷ 2 = <strong>86</strong>."),
    },
    {
        "title": "Quartiles with odd n",
        "concept": "Leave the median out of both halves when n is odd.",
        "data": "<p class=\"muted\">Eleven values, in order:</p>\n          " + values_html(ODD, per_row=11),
        "task": "<p>Find Q₁, Q₂, Q₃ and the IQR.</p>",
        "check": "The IQR is 16.",
        "hint": "Q₂ is the 6th value. The lower half is the first 5 values.",
        "solution": ans(
            "Q₂ = <strong>25</strong> (6th value). Lower half: 12, 15, 17, 20, 22, so Q₁ = <strong>17</strong>. Upper half: 28, 30, 33, 37, 45, so Q₃ = <strong>33</strong>.",
            "IQR = 33 − 17 = <strong>16</strong>."),
    },
    {
        "title": "Check for outliers",
        "concept": "Outliers fall below Q₁ − 1.5(IQR) or above Q₃ + 1.5(IQR).",
        "data": "<p class=\"muted\">Nine values, in order:</p>\n          " + values_html(OUT, per_row=9),
        "task": "<p>Find the quartiles, the IQR and the fences. Are there any outliers?</p>",
        "check": "Exactly one outlier.",
        "hint": "Median = 7 (5th value). Lower half: 3, 5, 6, 6.",
        "solution": ans(
            "Q₁ = (5 + 6) ÷ 2 = 5.5, Q₂ = 7, Q₃ = (9 + 10) ÷ 2 = 9.5. IQR = 4.",
            "Fences: 5.5 − 6 = −0.5 and 9.5 + 6 = 15.5.",
            "<strong>25</strong> is above 15.5, so it's an outlier. Check whether it's an error before deciding what to do with it."),
    },
    {
        "title": "Real data: salary outliers",
        "concept": "Skewed data often has many outliers on the long side.",
        "task": "<p>For the 853 salaries of 2016, Q₁ = $0.52 million, the median is $1.5 million and Q₃ = $6.0 million. (a) Find the IQR and the upper fence. (b) 70 players earned more than the upper fence. What percent is that? (c) Is the lower fence useful here?</p>",
        "check": "The upper fence is between $14 and $15 million.",
        "hint": "IQR = 6.0 − 0.52.",
        "solution": ans(
            "(a) IQR = 6.0 − 0.52 = 5.48. Upper fence = 6.0 + 1.5(5.48) = <strong>$14.22 million</strong>.",
            "(b) 70 ÷ 853 = <strong>8.2%</strong> of players are high outliers.",
            "(c) No: 0.52 − 1.5(5.48) = −7.70, a negative salary. Nobody can be below it. In strongly right-skewed data, all the outliers are on the high side. These aren't errors, they're stars, so keep them and describe the data with the median and IQR."),
    },
    {
        "title": "Real data: the shortest player ever",
        "concept": "An extreme z-score flags a value that comes from somewhere else entirely.",
        "task": "<p>The 1,070 players who debuted in 1950–1959 have mean height 72.47 inches and σ = 2.36 inches, with Q₁ = 71 and Q₃ = 74. One of them, Eddie Gaedel, was 43 inches tall. (a) Find his z-score. (b) Find the fences. Is he an outlier? (c) Ten other players are also below the lower fence (63 to 66 inches). Why is Gaedel different from them?</p>",
        "check": "His z-score is below −12.",
        "hint": "(43 − 72.47) ÷ 2.36.",
        "solution": ans(
            "(a) z = (43 − 72.47) ÷ 2.36 = <strong>−12.49</strong>. For bell-shaped data, almost everything is within 3 standard deviations.",
            "(b) IQR = 3. Fences: 71 − 4.5 = 66.5 and 74 + 4.5 = 78.5. 43 is far below 66.5, so yes.",
            "(c) The other short players were genuine ballplayers who happened to be small: their z-scores run from −2.74 (66 inches) to −4.01 (63 inches). Gaedel was a 1951 publicity stunt: he batted once, walked, and was replaced by a pinch runner. He isn't an extreme member of the population of ballplayers; he isn't really part of it. That's the \"different population\" kind of outlier."),
    },
]

LEDE = ("Where does a value stand? z-scores, percentile ranks and percentile values, quartiles, deciles and the IQR, and the "
        "fence test for outliers. With real data: the 1968 Tigers vs the 2019 Twins, salary outliers, and the shortest player ever.")


def main():
    numbers()
    render_section(HERE, 3, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="45–55")


if __name__ == "__main__":
    main()

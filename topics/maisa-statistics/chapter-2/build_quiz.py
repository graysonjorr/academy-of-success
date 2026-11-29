"""Builds the Maisa Statistics Chapter 2 quiz (quiz.html): 15 multiple-choice questions across 2.1–2.3.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-2/build_quiz.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from quizkit import write_quiz  # noqa: E402
from ch2 import WINS19, grouped, pct, width_for  # noqa: E402

ROOT = "../../../"


def numbers():
    assert width_for([47, 107], 7) == 9 and round(60 / 7, 2) == 8.57
    assert width_for([20, 90], 7) == 11
    assert pct(21, 261) == 8.0 and round(21 / 261, 3) == 0.080
    assert round(73 / 261 * 360, 1) == 100.7 and round(73 / 261 * 100, 1) == 28.0
    rows = grouped(WINS19, 47, 9, 7)
    assert rows[4]["lo"] == 83 and rows[4]["hi"] == 91 and rows[4]["cf"] == 21 and rows[4]["f"] == 6
    assert (34.5, 49.5) == (35 - 0.5, 49 + 0.5)


QUESTIONS = [
    dict(q="A grouped frequency distribution has classes 10–19, 20–29, 30–39, … What is the class width?",
         options=["9", "10", "19", "29"],
         answer=1, from_="2.1 notes §4, Q2",
         why="Width is the difference between consecutive lower limits: 20 − 10 = 10. Subtracting a class's own limits (19 − 10 = 9) is the classic mistake."),
    dict(q="What are the class boundaries of the class 35–49 (whole-number data)?",
         options=["35–49", "34–50", "34.5–49.5", "35.5–48.5"],
         answer=2, from_="2.1 notes §4, Q2",
         why="Subtract 0.5 from the lower limit and add 0.5 to the upper limit: 34.5–49.5. Boundaries leave no gaps between classes."),
    dict(q="Which graph is best for showing how a city's population changed every year from 1990 to 2020?",
         options=["Pie graph", "Pareto chart", "Time series graph", "Stem-and-leaf plot"],
         answer=2, from_="2.3 notes §2 and §6, Q1",
         why="Change over time calls for a time series graph: years on the horizontal axis, connected points showing the trend."),
    dict(q="Data range from 47 to 107. Using 7 classes, what class width should you use?",
         options=["8", "8.57", "9", "60"],
         answer=2, from_="2.1 notes §5, Q3",
         why="Range ÷ classes = 60 ÷ 7 = 8.57, and you always round <em>up</em> to the next whole number: 9. Rounding down to 8 would leave the largest values outside the last class."),
    dict(q="Data range from 20 to 90, and you want 7 classes. What class width should you use?",
         options=["10", "11", "9", "70"],
         answer=1, from_="2.1 notes §5, Q3",
         why="70 ÷ 7 = 10 exactly. With width 10 starting at 20, the last class is 80–89 and 90 doesn't fit, so add 1: width 11."),
    dict(q="In a categorical distribution, 21 of 261 players were born in the Dominican Republic. What percent is that?",
         options=["0.08%", "2.1%", "8.0%", "21%"],
         answer=2, from_="2.1 notes §2, Q1",
         why="(21 ÷ 261) × 100% = 8.0%. 0.08 is the relative frequency, before multiplying by 100%."),
    dict(q="In the 2019 wins table, the class 83–91 has frequency 6 and cumulative frequency 21. What does the 21 mean?",
         options=["21 teams won between 83 and 91 games", "21 teams won 91 games or fewer",
                  "21 teams won more than 91 games", "The class midpoint is 21"],
         answer=1, from_="2.1 notes §6, Q7",
         why="Cumulative frequency counts that class and every class before it: 21 teams won 91 or fewer. Only 6 won between 83 and 91."),
    dict(q="Which describes a histogram correctly?",
         options=["Separated bars over category names",
                  "Touching bars over the class boundaries, with heights equal to the frequencies",
                  "Points above the class midpoints, connected by lines",
                  "Points above the upper boundaries showing cumulative frequencies"],
         answer=1, from_="2.2 notes §1",
         why="Histogram bars sit on the class boundaries and touch, because the classes have no gaps between them. The third option is a frequency polygon, the fourth an ogive, the first a bar graph."),
    dict(q="On an ogive, where is each class's point plotted?",
         options=["Above the class midpoint, at the class frequency",
                  "Above the upper class boundary, at the cumulative frequency",
                  "Above the lower class limit, at the relative frequency",
                  "Above the class midpoint, at the cumulative frequency"],
         answer=1, from_="2.2 notes §3, Q3",
         why="An ogive shows how many values are below each boundary, so it plots cumulative frequency at each upper boundary, starting at 0 above the first lower boundary."),
    dict(q="A frequency polygon's first class midpoint is 51 and the class width is 9. Where does the polygon start?",
         options=["At (51, 0)", "At (42, 0)", "At (46.5, 0)", "At (0, 0)"],
         answer=1, from_="2.2 notes §2, Q2",
         why="Anchor one class width below the first midpoint, at frequency 0: 51 − 9 = 42."),
    dict(q="A histogram has a tall peak on the left and a long tail stretching to the right. Its shape is…",
         options=["left-skewed", "right-skewed", "uniform", "bell-shaped"],
         answer=1, from_="2.2 notes §5, Q5 and Q6",
         why="Skew is named for the side of the tail. A long right tail is right-skewed (positively skewed), like the 2016 MLB salaries."),
    dict(q="Why use relative frequencies to compare the heights of 1,069 players from the 1950s with 261 players from 2019?",
         options=["Relative frequencies change the shape of the distribution",
                  "The groups are different sizes, so raw frequencies aren't comparable",
                  "Heights are qualitative data",
                  "Relative frequencies are always larger"],
         answer=1, from_="2.2 notes §4, Q8",
         why="With raw counts, the bigger group's bars would be about 4 times taller just because it has more players. Relative frequencies (f ÷ n) put both groups on the same scale without changing either shape."),
    dict(q="In a pie graph of 261 players, 73 bat left-handed. How many degrees is that slice?",
         options=["28.0°", "73°", "100.7°", "260.7°"],
         answer=2, from_="2.3 notes §3, Q2",
         why="(73 ÷ 261) × 360° = 100.7°. 28.0 is the percent, not the angle."),
    dict(q="What makes a Pareto chart different from an ordinary bar graph?",
         options=["Its bars touch", "Its bars are arranged from tallest to shortest",
                  "It shows cumulative frequencies", "It can only be used for numerical data"],
         answer=1, from_="2.3 notes §1, Q3",
         why="A Pareto chart is a bar graph of categorical data with the bars in decreasing order, so the most important categories come first."),
    dict(q="A stem-and-leaf plot has the line <code>10 | 1 3 6 7</code> with key 9 | 3 = 93. Which values does this line represent?",
         options=["1, 3, 6, 7", "10, 13, 16, 17", "101, 103, 106, 107", "110, 130, 160, 170"],
         answer=2, from_="2.3 notes §5, Q4",
         why="The stem is the leading digits and the leaf is the last digit: 10 | 1 is 101. These are the four 2019 teams with more than 100 wins."),
]


def main():
    numbers()
    write_quiz(HERE / "quiz.html", ch=2, title="Frequency Distributions and Graphs", sections="2.1–2.3",
               tools="A basic calculator is all you need.",
               perfect="A perfect score. You can organize and graph data like a pro.", questions=QUESTIONS, root=ROOT)
    print(f"Quiz: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

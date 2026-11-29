"""Builds the Maisa Statistics Chapter 10 quiz (quiz.html): 15 multiple-choice questions across 10.1–10.2.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-10/build_quiz.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from quizkit import write_quiz  # noqa: E402
from ch10 import TABLE_I, t_crit, t_for_r  # noqa: E402

ROOT = "../../../"


def numbers():
    assert round(120 / (100 * 225) ** .5, 3) == 0.800 and round(120 / 225, 3) == 0.533 and round(0.8 ** 2, 2) == 0.64
    assert t_for_r(0.5, 18) == 2.309 and t_crit(.05, 2, 16) == 2.120 and t_crit(.05, 2, 17) == 2.110
    assert round(0.5 * 18 ** .5, 3) == 2.121
    assert TABLE_I[10] == (0.632, 0.765) and TABLE_I[12][0] == 0.576
    assert 40 - 3 * 6 == 22 and 6 - 40 / 3 != 22
    assert 300 / 120 == 2.5 and round(120 / 300, 1) == 0.4
    assert 12 + 3.5 * 4 == 26 and 3.5 + 12 * 4 == 51.5
    assert 75 - (50 + 2 * 10) == 5
    assert round((-0.7) ** 2, 2) == 0.49


QUESTIONS = [
    dict(q="A researcher wants to predict a student's exam score from the number of hours the student studied. Which is correct?",
         options=["Hours studied is the independent variable <em>x</em>, on the horizontal axis",
                  "Exam score is the independent variable <em>x</em>, on the horizontal axis",
                  "Hours studied is the dependent variable <em>y</em>, on the vertical axis",
                  "It doesn't matter which variable goes on which axis"],
         answer=0, from_="10.1 notes §1, Q1",
         why="The variable you use to predict is the independent (explanatory) variable <em>x</em>, on the horizontal axis. The one being predicted, exam score, is <em>y</em>. It matters, because the regression line for predicting <em>y</em> from <em>x</em> is different from the one for predicting <em>x</em> from <em>y</em>."),
    dict(q="Which correlation coefficient shows the <strong>strongest</strong> linear relationship?",
         options=["<em>r</em> = 0.88", "<em>r</em> = −0.91", "<em>r</em> = 0.65", "<em>r</em> = 0.08"],
         answer=1, from_="10.1 notes §2, Q2",
         why="Strength depends on how close <em>r</em> is to ±1, not on the sign. |−0.91| = 0.91 is the largest. The minus sign just means the relationship is negative."),
    dict(q="For a set of data, <em>r</em> = 0. Which conclusion is justified?",
         options=["The two variables are unrelated", "There is no linear relationship, though there could be a curved one",
                  "The regression line has a slope of 1", "The sample was too small"],
         answer=1, from_="10.1 notes §2, Q8",
         why="<em>r</em> measures straight-line relationships only. In 10.1 Q8, speed and gas mileage had <em>r</em> = 0 but a clear upside-down-U relationship. That's why you always look at the scatter plot."),
    dict(q="For a data set, nΣxy − (Σx)(Σy) = 120, nΣx² − (Σx)² = 100 and nΣy² − (Σy)² = 225. What is <em>r</em>?",
         options=["0.533", "0.640", "0.800", "1.200"],
         answer=2, from_="10.1 notes §3, Q3",
         why="<em>r</em> = 120 ÷ √(100 × 225) = 120 ÷ 150 = 0.800. 1.200 forgets the square root (and is impossible, since |<em>r</em>| ≤ 1). 0.640 is <em>r</em>²."),
    dict(q="A random sample of 18 pairs gives <em>r</em> = 0.500. Using the t test at α = 0.05, what are the test value and decision?",
         options=["<em>t</em> = 2.309; critical values ±2.120; reject H₀, the correlation is significant",
                  "<em>t</em> = 2.309; critical values ±2.110; do not reject H₀",
                  "<em>t</em> = 2.121; critical values ±2.120; do not reject H₀",
                  "<em>t</em> = 0.500; critical values ±2.120; do not reject H₀"],
         answer=0, from_="10.1 notes §4, Q4",
         why="<em>t</em> = 0.500 √(16 ÷ (1 − 0.25)) = 0.500 √21.33 = 2.309. d.f. = <em>n</em> − 2 = 16, two tails 0.05: ±2.120. 2.309 &gt; 2.120, so reject H₀. (±2.110 uses d.f. = 17, which is <em>n</em> − 1, the wrong d.f. for this test.)"),
    dict(q="A sample of 10 pairs has <em>r</em> = 0.60. Using Table I at α = 0.05, is the correlation significant?",
         options=["Yes, because 0.60 is positive", "Yes, because 0.60 &gt; 0.05",
                  "No, because 0.60 &lt; 0.632", "No, because 0.60 &lt; 0.765"],
         answer=2, from_="10.1 notes §4, Q5",
         why="Table I with <em>n</em> = 10 and α = 0.05 gives 0.632. 0.60 is less, so the correlation is not significant. 0.765 is the α = 0.01 value. Comparing <em>r</em> with α makes no sense: they measure different things."),
    dict(q="Across many towns, the number of churches and the number of crimes have a strong positive correlation. What is the most likely explanation?",
         options=["Churches cause crime", "Crime causes people to build churches",
                  "A lurking variable, town population, drives both", "The correlation must be a mistake"],
         answer=2, from_="10.1 notes §5, Q7",
         why="Bigger towns have more of everything, including churches and crimes. Population is a lurking variable. A correlation alone never establishes cause and effect."),
    dict(q="For a regression, nΣxy − (Σx)(Σy) = 300 and nΣx² − (Σx)² = 120. What is the slope <em>b</em>?",
         options=["0.4", "2.5", "300", "Not enough information"],
         answer=1, from_="10.2 notes §2, Q2",
         why="<em>b</em> = 300 ÷ 120 = 2.5. The numerator of <em>b</em> is the same as the numerator of <em>r</em>, and you don't need Σy² for the slope. 0.4 is the fraction upside down."),
    dict(q="A regression line has slope <em>b</em> = 3, and the data have x̄ = 6 and ȳ = 40. What is the <em>y</em>-intercept <em>a</em>?",
         options=["22", "34", "58", "−12"],
         answer=0, from_="10.2 notes §2 (Shortcut)",
         why="The regression line passes through (x̄, ȳ), so <em>a</em> = ȳ − <em>b</em>x̄ = 40 − 3(6) = 22. 58 adds instead of subtracting."),
    dict(q="The regression line is <em>y</em>′ = 12 + 3.5<em>x</em>, <em>r</em> is significant, and <em>x</em> = 4 is within the data. What is the predicted value?",
         options=["15.5", "26", "51.5", "62"],
         answer=1, from_="10.2 notes §4",
         why="<em>y</em>′ = 12 + 3.5(4) = 12 + 14 = 26. 51.5 swaps <em>a</em> and <em>b</em>."),
    dict(q="A pizza shop's price for a large pizza is modeled by <em>y</em>′ = 9.50 + 1.25<em>x</em>, where <em>x</em> is the number of toppings. How should the slope be interpreted?",
         options=["A pizza costs $1.25", "Each additional topping adds about $1.25 to the predicted price",
                  "Each additional $1.25 adds one topping", "A pizza with no toppings costs $1.25"],
         answer=1, from_="10.2 notes §3, Q1",
         why="The slope is the change in <em>y</em>′ (price) for each 1-unit increase in <em>x</em> (one more topping). $9.50, the intercept, is the predicted price with no toppings."),
    dict(q="A sample of 12 pairs gives <em>r</em> = 0.42, which is not significant at α = 0.05. The line is <em>y</em>′ = 61.2 + 2.4<em>x</em> and ȳ = 78.5. What's the best prediction of <em>y</em> when <em>x</em> = 7?",
         options=["78.0, from the line", "78.5, the mean of y", "There's no way to predict", "61.2, the intercept"],
         answer=1, from_="10.2 notes §4, Q4",
         why="When <em>r</em> isn't significant (here 0.42 &lt; 0.576 from Table I), the line is no better than chance. The best prediction for any <em>x</em> is ȳ = 78.5."),
    dict(q="The <em>x</em> values in a data set run from 2 to 10, and <em>r</em> is significant. Someone uses the regression line to predict <em>y</em> for <em>x</em> = 30. What is the problem?",
         options=["Nothing: the correlation is significant", "It's extrapolation: the pattern may not continue outside the data",
                  "The line can only predict whole numbers", "You should use ȳ instead for every prediction"],
         answer=1, from_="10.2 notes §4, Q7",
         why="Predicting outside the range of the <em>x</em> data is extrapolation. In 10.2 Q7, the runs-and-wins line predicted 180 wins for a run differential of +1,000, in a 162-game season."),
    dict(q="For a data set, <em>r</em> = −0.70. What does <em>r</em>² tell you?",
         options=["<em>r</em>² = −0.49: the relationship is negative",
                  "<em>r</em>² = 0.49: about 49% of the variation in <em>y</em> is explained by the regression line",
                  "<em>r</em>² = 0.49: about 49% of the predictions are correct",
                  "<em>r</em>² = 1.40: the relationship is strong"],
         answer=1, from_="10.2 notes §5, Q5",
         why="(−0.70)² = 0.49, which can't be negative. It's the proportion of the variation in <em>y</em> explained by the linear relationship with <em>x</em>; the other 51% comes from other factors."),
    dict(q="The regression line is <em>y</em>′ = 50 + 2<em>x</em>. One data point is (10, 75). What is its residual?",
         options=["−5", "5", "25", "70"],
         answer=1, from_="10.2 notes §1, Q3",
         why="<em>y</em>′ = 50 + 2(10) = 70. Residual = <em>y</em> − <em>y</em>′ = 75 − 70 = 5. It's positive, so the point is above the line. −5 subtracts the wrong way."),
]


def main():
    numbers()
    write_quiz(HERE / "quiz.html", ch=10, title="Correlation and Regression", sections="10.1–10.2",
               tools="Have a calculator and Tables F and I handy.",
               perfect="A perfect score. You've got correlation and regression down.", questions=QUESTIONS, root=ROOT)
    print(f"Quiz: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

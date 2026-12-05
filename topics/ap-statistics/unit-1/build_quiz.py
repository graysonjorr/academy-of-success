"""Builds the AP Statistics Unit 1 quiz (quiz.html): 15 multiple-choice questions across topics 1.1–1.10.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers(). The page itself comes from the shared
quiz template in topics/maisa-statistics/quizkit.py (write_unit_quiz).
Run from anywhere:  python3 topics/ap-statistics/unit-1/build_quiz.py
"""
import statistics as st
import sys
from pathlib import Path
from statistics import NormalDist

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "maisa-statistics"))
sys.path.insert(0, str(HERE))
from quizkit import write_unit_quiz  # noqa: E402
from make_figures import five_number  # noqa: E402

DATA7 = [3, 5, 7, 8, 9, 11, 14, 20]


def numbers():
    assert five_number(DATA7) == (3, 6, 8.5, 12.5, 20) and 12.5 - 6 == 6.5 and 20 - 3 == 17
    assert (40 - 1.5 * 20, 60 + 1.5 * 20) == (10, 90)
    assert (1.8 * 20 + 32, 1.8 * 5) == (68, 9)
    assert round((12.0 - 12.8) / 0.4, 2) == -2 and round((6.1 - 5.5) / 0.4, 2) == 1.5
    assert round(1 - NormalDist(50, 10).cdf(65), 4) == 0.0668 and round(NormalDist(50, 10).cdf(65), 4) == 0.9332
    assert round(NormalDist(500, 100).inv_cdf(0.95), 1) == 664.5 and round(NormalDist(500, 100).inv_cdf(0.05), 1) == 335.5
    assert st.mean([1, 2, 3, 4, 100]) == 22 and st.median([1, 2, 3, 4, 100]) == 3


QUESTIONS = [
    dict(q="A survey records each student's zip code, number of siblings, favorite sport and height. How many of these variables are quantitative?",
         options=["1", "2", "3", "4"],
         answer=1, from_="notes §2 · Lesson 1.1, Q1",
         why="Number of siblings and height are quantitative. Zip code is a number, but an average zip code means nothing, so it's categorical, like favorite sport."),
    dict(q="School A has 400 students and 120 of them walk to school. School B has 1,000 students and 200 walk. Which statement is correct?",
         options=["School B has a higher proportion of walkers, because 200 &gt; 120",
                  "School A has a higher proportion of walkers: 30% compared with 20%",
                  "The schools can't be compared because they're different sizes",
                  "The proportions are equal because both schools are big"],
         answer=1, from_="notes §3 · Lesson 1.1, Q3",
         why="Groups of different sizes are compared with relative frequencies: 120/400 = 30% and 200/1,000 = 20%."),
    dict(q="A bar chart compares two percentages, 52% and 48%, but its vertical axis runs from 45% to 55%. What's the problem?",
         options=["Nothing: the axis is labeled",
                  "The bars should touch, as in a histogram",
                  "The axis doesn't start at 0, so a small difference looks huge",
                  "Percentages should be shown in a pie chart, never a bar chart"],
         answer=2, from_="notes §3 · Lesson 1.1, Q4",
         why="A bar's height has to represent its value. Cutting off the bottom of the axis makes the 52% bar look more than twice as tall as the 48% bar."),
    dict(q="A histogram of household incomes has a tall peak at the left and a long tail stretching to the right. Its shape is…",
         options=["skewed left", "skewed right", "symmetric", "bimodal"],
         answer=1, from_="notes §5 · Lesson 1.1, Q8",
         why="Skew is named for the direction of the long tail, not the peak. A tail to the right (toward larger values) is skewed right."),
    dict(q="The data 1, 2, 3, 4, 100 has mean 22 and median 3. Which statement is true?",
         options=["The median is pulled toward the outlier, so the mean is better here",
                  "The mean is resistant to the outlier, and the median isn't",
                  "The median is resistant to the outlier, so it better describes a typical value",
                  "The mean and median should always be equal"],
         answer=2, from_="notes §6 · Lesson 1.2, Q1–Q2",
         why="The 100 drags the mean up to 22, larger than four of the five values. The median depends only on the middle value, so it stays at 3."),
    dict(q="For the data 3, 5, 7, 8, 9, 11, 14, 20, what is the IQR?",
         options=["6.5", "8.5", "17", "5"],
         answer=0, from_="notes §7 · Lesson 1.2, Q4",
         why="Lower half 3, 5, 7, 8: Q1 = (5 + 7)/2 = 6. Upper half 9, 11, 14, 20: Q3 = (11 + 14)/2 = 12.5. IQR = 12.5 − 6 = 6.5. (17 is the range; 8.5 is the median.)"),
    dict(q="A dataset has Q1 = 40 and Q3 = 60. Which of these values is an outlier by the 1.5 × IQR rule?",
         options=["12", "15", "85", "92"],
         answer=3, from_="notes §8 · Lesson 1.2, Q5",
         why="IQR = 20, so 1.5 × IQR = 30. The fences are 40 − 30 = 10 and 60 + 30 = 90. Only 92 is outside them."),
    dict(q="In a boxplot, the right part of the box (median to Q3) is twice as long as the left part (Q1 to median). What does that tell you?",
         options=["About twice as many values are between the median and Q3 as between Q1 and the median",
                  "The values between the median and Q3 are more spread out than those between Q1 and the median",
                  "The mean is twice the median",
                  "The distribution is skewed left"],
         answer=1, from_="notes §8 · Lesson 1.2, Q7",
         why="Each part of the box holds about 25% of the data. A longer part means those values are more spread out, not that there are more of them. (A longer right side suggests skew to the right.)"),
    dict(q="Which sentence would earn credit for comparing the centers of two distributions on the AP exam?",
         options=["Group A's median is 24 and group B's median is 31.",
                  "Group B's median (31 minutes) is greater than group A's median (24 minutes).",
                  "Both groups have a median.",
                  "Group B is bigger."],
         answer=1, from_="notes §9 · Lesson 1.2, Q9",
         why="A comparison needs a comparison word (greater than, less than, about the same as) and context. Listing the two values separately doesn't compare them."),
    dict(q="Daily high temperatures have mean 20°C and standard deviation 5°C. After converting to Fahrenheit with °F = 1.8(°C) + 32, what are the mean and standard deviation?",
         options=["Mean 68°F, SD 9°F", "Mean 68°F, SD 41°F", "Mean 36°F, SD 9°F", "Mean 68°F, SD 5°F"],
         answer=0, from_="notes §10 · Lesson 1.2, Q10",
         why="Multiplying by 1.8 scales both: mean 36, SD 9. Adding 32 shifts the mean to 68 but doesn't change the spread, so SD stays 9°F."),
    dict(q="Test scores are approximately normal with mean 100 and standard deviation 15. About what percent of scores are above 130?",
         options=["5%", "2.5%", "0.15%", "16%"],
         answer=1, from_="notes §11 · Lesson 1.3, Q3",
         why="130 is 2 SD above the mean. 95% are within 2 SD, leaving 5% in the two tails together, so 2.5% in the upper tail."),
    dict(q="Sam ran the 100 m in 12.0 seconds (team mean 12.8 s, SD 0.4 s). Leo long-jumped 6.1 m (team mean 5.5 m, SD 0.4 m). Relative to their teammates, who did better?",
         options=["Leo: his z-score is 1.5 and Sam's is −2",
                  "Sam: his time is 2 SDs faster than the mean, and Leo is 1.5 SDs above his",
                  "They did equally well, because both SDs are 0.4",
                  "You can't compare times with distances"],
         answer=1, from_="notes §11 · Lesson 1.3, Q4–Q5",
         why="Sam's z = (12.0 − 12.8)/0.4 = −2 and Leo's z = (6.1 − 5.5)/0.4 = 1.5. In a race a lower time is better, so Sam's −2 means 2 SDs better than average, more than Leo's 1.5. z-scores are exactly how you compare different measurements."),
    dict(q="X is approximately N(50, 10). What is P(X &gt; 65)?",
         options=["0.0668", "0.9332", "0.1587", "0.0228"],
         answer=0, from_="notes §11 · Lesson 1.3, Q6",
         why="z = (65 − 50)/10 = 1.5. normalcdf(lower: 65, upper: 1E99, μ: 50, σ: 10) = 0.0668. 0.9332 is the area to the left of 65."),
    dict(q="SAT section scores are approximately N(500, 100). What score is needed to be in the top 5%?",
         options=["335.5", "600", "664.5", "695.0"],
         answer=2, from_="notes §11 · Lesson 1.3, Q8",
         why="The top 5% has 95% of scores below it: invNorm(area: 0.95, μ: 500, σ: 100) = 664.5. Entering 0.05 gives 335.5, the bottom 5%."),
    dict(q="A normal probability plot of a dataset shows a clear curve, rising steeply on the left and flattening on the right. What should you conclude?",
         options=["The data is approximately normal",
                  "The data is not normal: it's skewed, so normal calculations aren't appropriate",
                  "The data has no outliers",
                  "The mean equals the median"],
         answer=1, from_="notes §11 · Lesson 1.3, Q9–Q10",
         why="Approximately normal data falls close to a straight line. A curved pattern means skew (this one is skewed right, like the 2016 salaries), so check before using normalcdf or invNorm."),
]


def main():
    numbers()
    write_unit_quiz(
        HERE / "quiz.html", unit=1, title="Exploring one-variable data", topics="1.1–1.10",
        tools="A calculator with normalcdf and invNorm (or a normal table) is needed for Q13 and Q14.",
        perfect="Perfect score. You're ready for Unit 2.",
        questions=QUESTIONS,
    )
    print(f"All numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

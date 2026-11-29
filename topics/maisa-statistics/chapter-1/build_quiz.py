"""Builds the Maisa Statistics Chapter 1 quiz (quiz.html): 15 multiple-choice questions across 1.1–1.4.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Run from anywhere:  python3 topics/maisa-statistics/chapter-1/build_quiz.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from quizkit import write_quiz  # noqa: E402

ROOT = "../../../"


def numbers():
    assert 2000 / 50 == 40                                                                        # systematic k
    assert round(4.2 - 0.05, 2) == 4.15 and round(4.2 + 0.05, 2) == 4.25                          # boundaries


QUESTIONS = [
    dict(q="A pollster surveys 1,200 randomly selected likely voters in a state. What is the population?",
         options=["The 1,200 voters surveyed", "All likely voters in the state", "Everyone who lives in the state", "The voters who said yes"],
         answer=1, from_="1.1 notes §2, Q1",
         why="The population is everyone the conclusion is about: all likely voters in the state. The 1,200 people surveyed are the sample."),
    dict(q="\"Of the 1,200 voters surveyed, 54% support the measure.\" The 54% is…",
         options=["a parameter", "a statistic", "a population", "a variable"],
         answer=1, from_="1.1 notes §2, Q2",
         why="It describes the sample, so it's a statistic. The percent of <em>all</em> likely voters who support the measure is the parameter, and it's unknown."),
    dict(q="Which statement uses <strong>inferential</strong> statistics?",
         options=["The 30 MLB teams averaged 225.9 home runs in 2019.",
                  "Our 25 employees took an average of 6 sick days last year.",
                  "Based on a sample of 400 households, about 31% of the city's households own a dog.",
                  "The Astros won 107 games in 2019."],
         answer=2, from_="1.1 notes §5, Q3",
         why="It generalizes from 400 households to the whole city. The other three describe data that was fully collected."),
    dict(q="A random sample of 6 teams averages 218.5 home runs, while all 30 teams averaged 225.9. The difference is best described as…",
         options=["a mistake in the sample", "sampling error", "nonsampling error", "bias"],
         answer=1, from_="1.1 notes §4, Q6",
         why="Random samples naturally differ from the population. That's sampling error, and it's expected. Nothing went wrong."),
    dict(q="Which variable is <strong>qualitative</strong>?",
         options=["Number of siblings", "Zip code", "Weight", "Commute time"],
         answer=1, from_="1.2 notes §1, Q7",
         why="Zip codes are written with digits, but they're labels: an \"average zip code\" means nothing. The other three are quantities."),
    dict(q="Which variable is <strong>continuous</strong>?",
         options=["Number of cars in a parking lot", "Number of goals scored", "Time to finish a crossword", "Number of students absent"],
         answer=2, from_="1.2 notes §2, Q2",
         why="Time is measured and can take any value in an interval. The others are counts, so they're discrete."),
    dict(q="A weight is recorded as 4.2 kg. What are its boundaries?",
         options=["4.1–4.3 kg", "4.15–4.25 kg", "4.0–4.4 kg", "4.195–4.205 kg"],
         answer=1, from_="1.2 notes §3, Q4",
         why="It's recorded to tenths, so go half a tenth (0.05) each way: 4.15 to 4.25 kg."),
    dict(q="Temperature in degrees Fahrenheit is measured at which level?",
         options=["Nominal", "Ordinal", "Interval", "Ratio"],
         answer=2, from_="1.2 notes §4, Q6",
         why="Differences are meaningful (10° is 10° anywhere on the scale), but 0°F isn't \"no temperature,\" so ratios like \"twice as hot\" aren't. That's interval."),
    dict(q="T-shirt sizes (S, M, L, XL) are measured at which level?",
         options=["Nominal", "Ordinal", "Interval", "Ratio"],
         answer=1, from_="1.2 notes §4, Q3",
         why="The sizes have a natural order, but the differences between them aren't defined numbers. That's ordinal."),
    dict(q="A school picks 3 of its 30 bus routes at random and surveys every student on those routes. What kind of sample is this?",
         options=["Stratified", "Systematic", "Cluster", "Convenience"],
         answer=2, from_="1.3 notes §5, Q1",
         why="The routes are clusters: some are chosen at random and <em>everyone</em> in them is surveyed. A stratified sample would take some students from <em>every</em> route."),
    dict(q="You want a systematic sample of 50 from a list of 2,000 customers. Which plan is correct?",
         options=["Choose a random start from 1 to 40, then take every 40th customer",
                  "Choose a random start from 1 to 50, then take every 50th customer",
                  "Take the first 50 customers on the list",
                  "Take every 40th customer starting with customer 40, then add 10 more at random"],
         answer=0, from_="1.3 notes §3, Q2",
         why="<em>k</em> = 2,000 ÷ 50 = 40. Start at random among the first 40, then take every 40th. Starting with 1 to 50 and every 50th would only give 40 customers."),
    dict(q="A TV show asks viewers to call in and vote on whether a celebrity should be fired. The results are most likely biased because the sample is…",
         options=["too small", "a cluster sample", "a voluntary response sample", "stratified by region"],
         answer=2, from_="1.3 notes §6, Q4",
         why="People choose whether to call, and those with strong opinions are the most likely to. Even thousands of calls don't fix it."),
    dict(q="Researchers compare heart health in people who already choose to run with people who don't. Why can't this study show that running <em>causes</em> better heart health?",
         options=["The sample isn't big enough",
                  "It's an observational study, so confounding variables like diet may explain the difference",
                  "Running can't be measured",
                  "There's no outcome variable"],
         answer=1, from_="1.4 notes §1 and §3, Q3",
         why="People chose whether to run, so runners may also eat better, smoke less, and so on. Only random assignment (an experiment) separates running from these confounding variables."),
    dict(q="In a drug trial, neither the patients nor the doctors measuring their symptoms know who got the real drug. This is…",
         options=["a placebo", "a single-blind study", "a double-blind study", "the Hawthorne effect"],
         answer=2, from_="1.4 notes §4, Q6",
         why="Two parties are blinded: the subjects and the people measuring the outcome. That's double-blind."),
    dict(q="Each of 20 cyclists rides a course once on bike A and once on bike B, with a coin flip deciding which bike comes first. Which design is this?",
         options=["Completely randomized", "Randomized block", "Matched pairs", "Observational study"],
         answer=2, from_="1.4 notes §5, Q5",
         why="Each cyclist gets both treatments, in random order: a matched-pairs design. Comparing each rider with themselves removes differences in fitness."),
]


def main():
    numbers()
    write_quiz(HERE / "quiz.html", ch=1, title="The Nature of Probability and Statistics", sections="1.1–1.4",
               tools="No tables needed.",
               perfect="A perfect score. You've got the foundations of statistics down.", questions=QUESTIONS, root=ROOT)
    print(f"Quiz: wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

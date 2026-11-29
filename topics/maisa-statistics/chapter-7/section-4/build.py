"""Builds Maisa Statistics 7.4, Confidence Intervals and Sample Size for Proportions: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: batting hands of the 2,394 players who debuted in
2010–2019 (the population), with random samples of 200 (fixed seeds). Every number is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-7/section-4/build.py
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch7 import PLAYERS, P_LEFT, ans, n_prop, p_interval, render_section  # noqa: E402

S0 = PLAYERS.sample(200, random_state=0)
S2 = PLAYERS.sample(200, random_state=2)
P_SWITCH = float((PLAYERS.bats == "B").mean())


def r3(x):
    return round(float(x), 3)


def numbers():
    assert len(PLAYERS) == 2394 and r3(P_LEFT) == 0.288 and r3(P_SWITCH) == 0.057
    # notes example
    x = int((S0.bats == "L").sum())
    lo, hi, e, ph = p_interval(x, 200, 95)
    assert x == 58 and ph == 0.29 and r3(math.sqrt(.29 * .71 / 200)) == 0.032 and r3(e) == 0.063
    assert (r3(lo), r3(hi)) == (0.227, 0.353) and lo < P_LEFT < hi
    # sample sizes
    assert n_prop(.03, 95) == 1068 and round(.25 * (1.96 / .03) ** 2, 1) == 1067.1
    assert n_prop(.03, 95, .29) == 879 and round(.29 * .71 * (1.96 / .03) ** 2, 1) == 878.9
    # Q1
    lo, hi, e, ph = p_interval(120, 300, 95)
    assert ph == .4 and r3(e) == 0.055 and (r3(lo), r3(hi)) == (0.345, 0.455)
    # Q3, Q4
    assert n_prop(.04, 95, .2) == 385 and round(.16 * (1.96 / .04) ** 2, 2) == 384.16
    assert n_prop(.05, 99) == 666 and round(.25 * (2.58 / .05) ** 2, 2) == 665.64
    # Q5: a sample that misses
    x = int((S2.bats == "L").sum())
    lo, hi, e, ph = p_interval(x, 200, 95)
    assert x == 71 and ph == 0.355 and (r3(lo), r3(hi)) == (0.289, 0.421) and not lo < P_LEFT < hi
    assert round(P_LEFT, 4) == 0.2878 and round(lo, 4) == 0.2887
    # Q6 poll
    lo, hi, e, ph = p_interval(520, 1000, 95)
    assert r3(e) == 0.031 and (r3(lo), r3(hi)) == (0.489, 0.551)
    # Q7 switch-hitters
    b = int((S0.bats == "B").sum())
    lo, hi, e, ph = p_interval(b, 200, 95)
    assert b == 14 and ph == 0.07 and (r3(lo), r3(hi)) == (0.035, 0.105) and lo < P_SWITCH < hi
    assert 200 - 14 == 186
    # Q8
    assert n_prop(.015, 95) == 4269 and round(4269 / 1068, 1) == 4.0 and round(.25 * (1.96 / .015) ** 2, 1) == 4268.4
    assert round(math.sqrt(.52 * .48 / 1000), 4) == 0.0158 and round(math.sqrt(.4 * .6 / 300), 4) == 0.0283


NOTES = """
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#phat">Sample proportions</a><a href="#ci">The interval</a><a href="#example">Real-data example</a><a href="#size">Sample size</a><a href="#polls">Polls</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="phat">1. Estimating a proportion</h2>
      <p>Many questions ask \"what fraction?\": the share of voters who support a measure, of parts that are defective, of players who bat left. The population proportion is <em>p</em>. From a sample of <em>n</em> with <em>X</em> successes:</p>
      <p class="pull">p̂ = X ÷ n &nbsp;&nbsp;&nbsp; q̂ = 1 − p̂</p>
      <p>p̂ (\"p-hat\") is the point estimate of <em>p</em>.</p>

      <h2 id="ci">2. The confidence interval</h2>
      <p class="pull">p̂ − z<sub>α/2</sub>√(p̂q̂ ÷ n) &nbsp;&lt;&nbsp; p &nbsp;&lt;&nbsp; p̂ + z<sub>α/2</sub>√(p̂q̂ ÷ n)</p>
      <p><strong>Conditions:</strong> a random sample, and np̂ ≥ 5 and nq̂ ≥ 5 (enough successes and failures for the normal approximation). Round the interval to three decimal places.</p>

      <h2 id="example">3. Real-data example</h2>
      <p>28.8% of the 2,394 players who debuted in 2010–2019 batted left-handed (4.1). Pretend we didn't know that, and estimate it from a random sample of 200 of them, in which 58 batted left.</p>
      <ol>
        <li>p̂ = 58 ÷ 200 = 0.290, q̂ = 0.710. Check: np̂ = 58 and nq̂ = 142, both ≥ 5.</li>
        <li>Standard error: √(0.290 × 0.710 ÷ 200) = 0.032.</li>
        <li>E = 1.96 × 0.032 = 0.063.</li>
        <li><strong>0.227 &lt; p &lt; 0.353.</strong></li>
      </ol>
      <p>We're 95% confident that between 22.7% and 35.3% of these players bat left. The true value, 28.8%, is inside.</p>

      <h2 id="size">4. Sample size for a proportion</h2>
      <p>Solve E = z√(p̂q̂ ÷ n) for n:</p>
      <p class="pull">n = p̂q̂ (z<sub>α/2</sub> ÷ E)²</p>
      <ul>
        <li>If you have a prior estimate of p̂ (from an earlier study), use it. To estimate the lefty share within ±3% at 95% confidence using p̂ = 0.29: n = 0.29 × 0.71 × (1.96 ÷ 0.03)² = 878.9 → <strong>879</strong>.</li>
        <li>With no prior estimate, use p̂ = q̂ = 0.5, which makes p̂q̂ = 0.25 as large as possible, so the sample is guaranteed to be big enough: n = 0.25 × (1.96 ÷ 0.03)² = 1,067.1 → <strong>1,068</strong>.</li>
      </ul>
      <p>As always, round <strong>up</strong>.</p>

      <h2 id="polls">5. Margins of error in polls</h2>
      <p>That 1,068 is why national polls so often survey about 1,000 people: it gives a margin of error of about ±3 percentage points at 95% confidence, whatever the population's size. When a poll reports \"52% ± 3%\", it's giving the interval 49% to 55%.</p>
      <p class="note"><span class="label">Watch out</span> The margin of error covers only <strong>sampling error</strong>. It says nothing about bias from a poor sample or loaded questions (nonsampling error, 1.3).</p>

      <h2 id="calc">6. On the TI-84</h2>
      <p><code>STAT</code> → <code>TESTS</code> → <code>A:1-PropZInt…</code>. Enter x (the number of successes, a whole number), n and C-Level, then Calculate. For the example: x = 58, n = 200 gives (0.227, 0.353).</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "A confidence interval for p",
        "concept": "p̂ ± z√(p̂q̂ ÷ n).",
        "task": "<p>In a random sample of 300 students, 120 said they work part-time. Find the 95% confidence interval for the proportion of all students who work part-time.</p>",
        "check": "p̂ = 0.400.",
        "hint": "√(0.4 × 0.6 ÷ 300) = 0.0283.",
        "solution": ans("p̂ = 0.400. E = 1.96 × 0.0283 = 0.055. Interval: <strong>0.345 &lt; p &lt; 0.455</strong>."),
    },
    {
        "title": "Check the conditions",
        "concept": "Need np̂ ≥ 5 and nq̂ ≥ 5.",
        "task": "<p>Can you build a z interval for p? (a) n = 40, X = 3. (b) n = 80, X = 6. (c) n = 25, X = 22.</p>",
        "check": "One yes.",
        "hint": "np̂ = X and nq̂ = n − X.",
        "solution": ans("(a) X = 3 &lt; 5: <strong>no</strong>. (b) 6 and 74: <strong>yes</strong>. (c) n − X = 3 &lt; 5: <strong>no</strong>."),
    },
    {
        "title": "Sample size with a prior estimate",
        "concept": "n = p̂q̂(z ÷ E)², rounded up.",
        "task": "<p>A previous study found 20% of drivers text while driving. How many drivers should be surveyed to estimate the proportion within 4 percentage points at 95% confidence?</p>",
        "check": "The calculation gives 384.16.",
        "hint": "p̂q̂ = 0.2 × 0.8 = 0.16.",
        "solution": ans("n = 0.16 × (1.96 ÷ 0.04)² = 384.16 → <strong>385</strong>."),
    },
    {
        "title": "Sample size with no prior estimate",
        "concept": "Use p̂ = q̂ = 0.5 when nothing is known.",
        "task": "<p>A city wants to estimate the proportion of residents who favor a new park within 5 percentage points with 99% confidence. No earlier estimate exists. How many residents should it survey?</p>",
        "check": "The answer is a few hundred.",
        "hint": "0.25 × (2.58 ÷ 0.05)².",
        "solution": ans("n = 0.25 × (2.58 ÷ 0.05)² = 665.64 → <strong>666</strong>."),
    },
    {
        "title": "Real data: an interval that misses",
        "concept": "About 5% of 95% intervals miss the parameter.",
        "task": "<p>A different random sample of 200 players from 2010–2019 had 71 who batted left. (a) Find the 95% confidence interval for p. (b) The true proportion is 0.2878. Does the interval contain it? (c) Did someone make a mistake?</p>",
        "check": "The interval just misses.",
        "hint": "p̂ = 0.355.",
        "solution": ans(
            "(a) E = 1.96√(0.355 × 0.645 ÷ 200) = 0.066. Interval: <strong>0.289 &lt; p &lt; 0.421</strong> (unrounded, the lower end is 0.2887).",
            "(b) <strong>No</strong>: 0.2878 is just below 0.2887.",
            "(c) No. This sample happened to include an unusually high share of lefties (35.5%). About 1 in 20 random samples gives a 95% interval that misses; that's what 95% confidence means (7.1). In real life you'd never know this interval was one of them."),
    },
    {
        "title": "A poll's margin of error",
        "concept": "E = z√(p̂q̂ ÷ n); \"within the margin of error\" means the interval includes 50%.",
        "task": "<p>A poll of 1,000 likely voters finds 52% support a ballot measure. (a) Find the margin of error at 95% confidence and the interval. (b) A headline says, \"Majority supports measure.\" Is that justified?</p>",
        "check": "The margin of error is about 3 points.",
        "hint": "√(0.52 × 0.48 ÷ 1,000).",
        "solution": ans(
            "(a) E = 1.96 × 0.0158 = <strong>0.031</strong>. Interval: <strong>0.489 &lt; p &lt; 0.551</strong>.",
            "(b) No. The interval includes values below 0.5, so the poll can't rule out that a majority opposes it. It's \"too close to call.\""),
    },
    {
        "title": "Real data: switch-hitters",
        "concept": "Check np̂ ≥ 5 before using the interval.",
        "task": "<p>In the notes' sample of 200 players, 14 were switch-hitters. (a) Check the conditions. (b) Find the 95% confidence interval for the proportion of switch-hitters. (c) The true proportion is 0.057. Is it in the interval?</p>",
        "check": "p̂ = 0.070.",
        "hint": "np̂ = 14, nq̂ = 186.",
        "solution": ans(
            "(a) np̂ = 14 ≥ 5 and nq̂ = 186 ≥ 5: OK.",
            "(b) E = 1.96√(0.07 × 0.93 ÷ 200) = 0.035. Interval: <strong>0.035 &lt; p &lt; 0.105</strong>.",
            "(c) Yes, 0.057 is inside."),
    },
    {
        "title": "Precision costs",
        "concept": "Halving E quadruples n.",
        "task": "<p>A pollster with no prior estimate needs ±3% at 95% confidence (n = 1,068). How many people would be needed for ±1.5%? Why don't most polls aim for that?</p>",
        "check": "About four times as many.",
        "hint": "0.25 × (1.96 ÷ 0.015)².",
        "solution": ans(
            "n = 0.25 × (1.96 ÷ 0.015)² = 4,268.4 → <strong>4,269</strong>, four times as many.",
            "Each extra respondent costs time and money, and halving an already small margin of error rarely changes the conclusion. Bias from who answers is often a bigger risk than sampling error anyway."),
    },
]

LEDE = ("Confidence intervals for a population proportion, their conditions, and how big a sample to take, with or without "
        "a prior estimate. Why polls survey about 1,000 people, tested on real samples of MLB players' batting hands.")


def main():
    numbers()
    render_section(HERE, 4, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

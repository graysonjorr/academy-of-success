"""Builds Maisa Statistics 8.4, z Test for a Proportion: notes + 8 practice questions.

Q5 uses real data: a random sample (fixed seed) of 150 players who debuted in MLB in 2010–2019, from the
Lahman database in data/lahman/. Every number on the page is computed here and asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-8/section-4/build.py
"""
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch8 import DATA, area, curve, figure, p_exact, p_from_table, plt, render_section, save, z_crit, z_prop  # noqa: E402

IMG = HERE / "img"

people = pd.read_csv(DATA / "lahman" / "People.csv")
people["debut_year"] = pd.to_datetime(people["debut"], errors="coerce").dt.year
debut_10s = people[people["debut_year"].between(2010, 2019)]
SAMPLE = debut_10s.sample(150, random_state=1)
LEFTIES = int((SAMPLE["bats"] == "L").sum())


def check_p(x, n, p, tail, *, phat, se, z, a, p_table, p_calc):
    zz, ph, sse = z_prop(x, n, p)
    raw = (ph - p) / sse
    assert round(ph, 4) == phat and round(sse, 4) == se and zz == z and area(zz) == a, (round(ph, 4), round(sse, 4), zz, area(zz))
    assert p_from_table(zz, tail) == p_table and round(p_exact(raw, tail), 4) == p_calc, (p_from_table(zz, tail), p_exact(raw, tail))
    assert n * p >= 5 and n * (1 - p) >= 5


def numbers():
    # Example: breakfast, two-tailed, alpha 0.05
    check_p(81, 120, 0.75, "two", phat=0.675, se=0.0395, z=-1.90, a=0.0287, p_table=0.0574, p_calc=0.0578)
    assert round((0.675 - 0.75) / (0.75 * 0.25 / 120) ** 0.5, 3) == -1.897
    assert (120 * 0.75, 120 * 0.25) == (90, 30) and -1.90 > -z_crit(0.05, 2)
    # Q1 conditions
    assert 100 * 0.04 == 4 and round(250 * 0.98, 6) == 245 and round(250 * 0.02, 6) == 5 and 60 * 0.5 == 30
    # Q2
    check_p(46, 80, 0.5, "two", phat=0.575, se=0.0559, z=1.34, a=0.9099, p_table=0.1802, p_calc=0.1797)
    # Q3 bikes, right, 0.05
    check_p(63, 250, 0.20, "right", phat=0.252, se=0.0253, z=2.06, a=0.9803, p_table=0.0197, p_calc=0.0199)
    assert 2.06 > z_crit(0.05, 1)
    # Q4 satisfaction, left, 0.01
    check_p(160, 200, 0.85, "left", phat=0.80, se=0.0252, z=-1.98, a=0.0239, p_table=0.0239, p_calc=0.0238)
    assert -1.98 > -z_crit(0.01, 1)
    # Q5 real data: left-handed batters
    assert len(debut_10s) == 2394 and LEFTIES == 47
    check_p(47, 150, 0.20, "two", phat=0.3133, se=0.0327, z=3.47, a=0.9997, p_table=0.0006, p_calc=0.0005)
    assert 3.47 > z_crit(0.01, 2)
    assert round((debut_10s["bats"] == "L").mean(), 3) == 0.288
    # Q6 poll, right, 0.05
    assert round(0.54 * 400) == 216
    check_p(216, 400, 0.5, "right", phat=0.54, se=0.025, z=1.60, a=0.9452, p_table=0.0548, p_calc=0.0548)
    # Q7: using phat in the SE instead of p (the mistake)
    wrong_se = (0.675 * 0.325 / 120) ** 0.5
    assert round(wrong_se, 4) == 0.0428 and round((0.675 - 0.75) / wrong_se, 2) == -1.75


def fig_example():
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    curve(ax, crit=[-1.96, 1.96], stat=-1.90, pval_tail="two", stat_side="right",
          title="Example: two-tailed, α = 0.05, test value −1.90")
    save(fig, IMG / "example.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#when">When to use it</a><a href="#formula">The formula</a><a href="#ex">Example</a><a href="#percent">Percents</a><a href="#calc">TI-84</a><a href="#which">Which test?</a>
    </nav>
    <section class="prose">
      <h2 id="when">1. Claims about a proportion</h2>
      <p>Many claims aren't about an average but about a <strong>percentage</strong>: "40% of teens have a part-time job," "more than half of voters support the measure." These are claims about a <strong>population proportion</strong> <em>p</em>. Here's the notation:</p>
      <ul>
        <li><em>p</em>: the population proportion in H₀ (the claimed value). <em>q</em> = 1 − <em>p</em>.</li>
        <li><em>X</em>: the number of "successes" in the sample. <em>n</em>: the sample size.</li>
        <li>p̂ = <em>X</em> / <em>n</em> ("p-hat"): the sample proportion.</li>
      </ul>
      <p>Use the <strong>z test for a proportion</strong> when:</p>
      <ol>
        <li>The sample is a <strong>random sample</strong>.</li>
        <li>The conditions for a binomial experiment hold: each individual is a success or not, independently.</li>
        <li><strong><em>np</em> ≥ 5 and <em>nq</em> ≥ 5</strong>, using <em>p</em> from H₀. Then the normal curve is a good approximation to the binomial (Section 6.2).</li>
      </ol>

      <h2 id="formula">2. The test value</h2>
      <p class="pull">z = (p̂ − p) ÷ √(pq / n)</p>
      <p>Same idea as before: how many standard errors the sample result is from the claimed value. The standard error of p̂ is √(<em>pq</em>/<em>n</em>). It uses <em>p</em> from H₀, <strong>not</strong> p̂, because the whole test works out what would happen <em>if H₀ were true</em>.</p>
      <p>Everything after that works exactly like the z test for a mean: the same critical values from Table E, the same P-value rules, and the same five steps.</p>

      <h2 id="ex">3. Example</h2>
      <p>A school says <strong>75%</strong> of its students eat breakfast on school days. A random sample of <strong>120</strong> students finds that <strong>81</strong> do. At α = 0.05, is there enough evidence to reject the school's claim?</p>
      <ol>
        <li><strong>Hypotheses.</strong> H₀: <em>p</em> = 0.75 (claim), H₁: <em>p</em> ≠ 0.75. Two-tailed.<br>Check the conditions: <em>np</em> = 120(0.75) = 90 ≥ 5 and <em>nq</em> = 120(0.25) = 30 ≥ 5. ✓</li>
        <li><strong>Critical values.</strong> ±1.96.</li>
        <li><strong>Test value.</strong> p̂ = 81 / 120 = 0.675. Standard error = √(0.75 × 0.25 / 120) = 0.0395.<br><em>z</em> = (0.675 − 0.75) / 0.0395 = −1.90.</li>
        <li><strong>Decision.</strong> −1.90 is not past −1.96. Do not reject H₀.</li>
        <li><strong>Summary.</strong> There is not enough evidence to reject the claim that 75% of students eat breakfast on school days.</li>
      </ol>
      <p><strong>P-value method:</strong> the table area for −1.90 is 0.0287, so P = 2 × 0.0287 = 0.0574 &gt; 0.05. Do not reject H₀. Same decision.</p>
      {figure("example.png", "Standard normal curve with critical regions beyond ±1.96 shaded red. The test value −1.90 is marked just inside the noncritical region; the P-value area beyond ±1.90 is shaded blue.", "Close, but −1.90 doesn't quite reach −1.96.")}

      <h2 id="percent">4. When you're given a percent</h2>
      <p>Problems often give the sample result as a percent instead of a count: "In a poll of 400 adults, 54% said yes." Then p̂ = 0.54 directly. If you need the count for the calculator, <em>X</em> = p̂ × <em>n</em> = 0.54 × 400 = 216. Round <em>X</em> to a whole number, since it's a count of people.</p>

      <h2 id="calc">5. On the TI-84</h2>
      <p><code>STAT</code> → <code>TESTS</code> → <code>5:1-PropZTest…</code></p>
      <ol>
        <li>p₀: the value in H₀. <em>x</em>: the count of successes (a whole number). <em>n</em>: the sample size.</li>
        <li>Choose the H₁ sign, then <strong>Calculate</strong>.</li>
      </ol>
      <p>It shows <em>z</em>, <em>p</em> and p̂. For the breakfast example: <em>z</em> = −1.897, <em>p</em> = 0.0578.</p>

      <h2 id="which">6. Chapter 8 summary: which test?</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Claim about</th><th>What you know</th><th>Test</th><th>Test value</th></tr></thead>
          <tbody>
            <tr><td>a mean μ</td><td>σ known; <em>n</em> ≥ 30 or normal population</td><td>z test (8.2)</td><td><em>z</em> = (x̄ − μ) / (σ/√<em>n</em>)</td></tr>
            <tr><td>a mean μ</td><td>σ unknown (have <em>s</em>); <em>n</em> ≥ 30 or normal population</td><td>t test (8.3), d.f. = <em>n</em> − 1</td><td><em>t</em> = (x̄ − μ) / (<em>s</em>/√<em>n</em>)</td></tr>
            <tr><td>a proportion <em>p</em></td><td><em>np</em> ≥ 5 and <em>nq</em> ≥ 5</td><td>z test (8.4)</td><td><em>z</em> = (p̂ − <em>p</em>) / √(<em>pq</em>/<em>n</em>)</td></tr>
          </tbody>
        </table>
      </div>
    </section>
"""


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


QUESTIONS = [
    {
        "title": "Check the conditions",
        "concept": "The normal approximation needs np ≥ 5 and nq ≥ 5, using p from H₀.",
        "task": """<p>For each test, check whether the z test for a proportion can be used.</p>
          <ol type="a">
            <li>H₀: <em>p</em> = 0.04, random sample of <em>n</em> = 100</li>
            <li>H₀: <em>p</em> = 0.98, random sample of <em>n</em> = 250</li>
            <li>H₀: <em>p</em> = 0.50, random sample of <em>n</em> = 60</li>
          </ol>""",
        "check": "One fails, one passes exactly at the boundary, and one passes easily.",
        "hint": "Compute both np and nq every time. A large p makes nq small.",
        "solution": ans(
            "(a) <em>np</em> = 100(0.04) = 4 &lt; 5. <strong>Can't use it.</strong>",
            "(b) <em>np</em> = 245 and <em>nq</em> = 250(0.02) = 5 ≥ 5. <strong>OK</strong>, just barely.",
            "(c) <em>np</em> = <em>nq</em> = 30. <strong>OK.</strong>"),
    },
    {
        "title": "Compute p̂ and the test value",
        "concept": "z = (p̂ − p) ÷ √(pq/n), with p from H₀ in the standard error.",
        "task": "<p>H₀: <em>p</em> = 0.5, H₁: <em>p</em> ≠ 0.5. In a random sample of 80, there are 46 successes. Find p̂, the standard error, <em>z</em>, and the P-value.</p>",
        "check": "p̂ is a little over half; z is about 1.3.",
        "hint": "p̂ = 46/80. Standard error = √(0.5 × 0.5 / 80).",
        "solution": ans(
            "p̂ = 46 / 80 = 0.575. Standard error = √(0.25 / 80) = 0.0559.",
            "<em>z</em> = (0.575 − 0.5) / 0.0559 = 1.34.",
            "Table area for 1.34 is 0.9099. P = 2 × (1 − 0.9099) = 0.1802. Do not reject H₀ at any usual α."),
    },
    {
        "title": "Right-tailed test, traditional method",
        "concept": "Same five steps; the claim's wording sets the tail.",
        "task": "<p>A city says <strong>more than 20%</strong> of its residents bike to work at least once a week. A random survey of 250 residents finds 63 who do. Test the claim at α = 0.05.</p>",
        "check": "p̂ is just over 25%, and the decision supports the city.",
        "hint": "\"More than\" puts the claim in H₁. Check np and nq with p = 0.20.",
        "solution": ans(
            "1. H₀: <em>p</em> ≤ 0.20, H₁: <em>p</em> &gt; 0.20 (claim). <em>np</em> = 50, <em>nq</em> = 200, both ≥ 5.",
            "2. Critical value: +1.65.",
            "3. p̂ = 63 / 250 = 0.252. Standard error = √(0.20 × 0.80 / 250) = 0.0253. <em>z</em> = (0.252 − 0.20) / 0.0253 = 2.06.",
            "4. 2.06 &gt; 1.65. Reject H₀.",
            "5. There is enough evidence to support the claim that more than 20% of residents bike to work at least once a week."),
    },
    {
        "title": "Left-tailed test, P-value method",
        "concept": "Left-tailed P-value: read the area straight from Table E.",
        "task": "<p>A company claims <strong>at least 85%</strong> of its customers are satisfied. In a random sample of 200 customers, 160 say they're satisfied. Test the claim at α = 0.01 using the P-value method.</p>",
        "check": "P is between 0.01 and 0.05, so the decision depends on the strict α.",
        "hint": "\"At least\" is ≥, so the claim is H₀. Left-tailed.",
        "solution": ans(
            "1. H₀: <em>p</em> ≥ 0.85 (claim), H₁: <em>p</em> &lt; 0.85. <em>np</em> = 170, <em>nq</em> = 30.",
            "2. p̂ = 160 / 200 = 0.80. Standard error = √(0.85 × 0.15 / 200) = 0.0252. <em>z</em> = (0.80 − 0.85) / 0.0252 = −1.98.",
            "3. P = table area for −1.98 = 0.0239.",
            "4. 0.0239 &gt; 0.01. Do not reject H₀.",
            "5. There is not enough evidence to reject the claim that at least 85% of customers are satisfied. (At α = 0.05 you <em>would</em> reject it.)"),
    },
    {
        "title": "Real data: how many MLB hitters bat left-handed?",
        "concept": "A test on real data, where you can check the answer against the whole population afterward.",
        "data": f"<p class=\"muted\">A random sample of 150 players who debuted in Major League Baseball from 2010 to 2019 (Lahman Baseball Database). <strong>{LEFTIES}</strong> of the 150 bat left-handed. (Switch hitters are not counted as left-handed.)</p>",
        "task": "<p>A broadcaster says that only <strong>1 in 5</strong> major league players bats left-handed. Test the claim at α = 0.01.</p>",
        "check": "The test value is over 3, beyond almost all of Table E.",
        "hint": "1 in 5 is p = 0.20. \"Only 1 in 5\" claims equality, so it's H₀ and the test is two-tailed.",
        "solution": ans(
            "1. H₀: <em>p</em> = 0.20 (claim), H₁: <em>p</em> ≠ 0.20. <em>np</em> = 30, <em>nq</em> = 120.",
            "2. Critical values (α = 0.01, two-tailed): ±2.58.",
            f"3. p̂ = {LEFTIES} / 150 = 0.3133. Standard error = √(0.20 × 0.80 / 150) = 0.0327. <em>z</em> = (0.3133 − 0.20) / 0.0327 = 3.47.",
            "4. 3.47 &gt; 2.58. Reject H₀. (P = 2 × (1 − 0.9997) = 0.0006.)",
            "5. There is enough evidence to reject the claim that only 1 in 5 major leaguers bats left-handed.",
            "Check: among all 2,394 players who debuted in 2010–2019, 28.8% bat left-handed, well above 20%. The test was right."),
    },
    {
        "title": "Given a percent",
        "concept": "If the result is a percent, it's p̂. For the calculator, X = p̂ × n.",
        "task": "<p>A campaign claims <strong>a majority</strong> (more than half) of voters in a district support a new park. In a random poll of 400 voters, 54% support it. Test the claim at α = 0.05 using the P-value method. What count <em>x</em> would you enter in 1-PropZTest?</p>",
        "check": "The P-value is just above 0.05.",
        "hint": "\"Majority\" means p > 0.5, so the claim is H₁. Standard error = √(0.5 × 0.5 / 400).",
        "solution": ans(
            "H₀: <em>p</em> ≤ 0.5, H₁: <em>p</em> &gt; 0.5 (claim). p̂ = 0.54, and <em>x</em> = 0.54 × 400 = 216.",
            "Standard error = √(0.25 / 400) = 0.025. <em>z</em> = (0.54 − 0.5) / 0.025 = 1.60.",
            "P = 1 − 0.9452 = 0.0548 &gt; 0.05. Do not reject H₀.",
            "There is not enough evidence to support the claim that a majority supports the park. 54% looks like a majority, but with 400 people it's within the range chance could produce if support were really 50%."),
    },
    {
        "title": "Spot the mistake",
        "concept": "The standard error uses p from H₀, not p̂.",
        "task": "<p>For the breakfast example in the notes (81 of 120, H₀: <em>p</em> = 0.75), a student computed the standard error as √(0.675 × 0.325 / 120) and got <em>z</em> = −1.75. What did they do wrong? What's the correct test value?</p>",
        "check": "The correct z is the one from the notes.",
        "hint": "Where did 0.675 come from?",
        "solution": ans(
            "They used p̂ = 0.675 in the standard error instead of <em>p</em> = 0.75 from H₀. That gives 0.0428 instead of 0.0395, and a test value of −1.75.",
            "A hypothesis test asks what samples would look like <em>if H₀ were true</em>, so the standard error must be built from <em>p</em> = 0.75. The correct test value is <em>z</em> = (0.675 − 0.75) / √(0.75 × 0.25 / 120) = −1.90.",
            "(Using p̂ in the standard error is right for a <em>confidence interval</em> in Chapter 7, where there's no claimed value. That's why the mix-up is so common.)"),
    },
    {
        "title": "Which test? (Chapter 8 review)",
        "concept": "Match the claim and what you know to the test: z for μ, t for μ, or z for p.",
        "task": """<p>For each claim, name the test and write H₀ and H₁. Don't compute anything.</p>
          <ol type="a">
            <li>A bakery says its loaves weigh 1.5 pounds on average. You weigh 10 loaves and find <em>s</em> = 0.08 lb. Weights are normal.</li>
            <li>A survey firm says fewer than 30% of adults read a printed newspaper weekly. You survey 500 adults.</li>
            <li>A manufacturer says its bolts average at least 50 mm, with σ = 0.4 mm from long-run records. You measure 36 bolts.</li>
            <li>An airline says no more than 8% of flights are delayed. You check 300 random flights.</li>
          </ol>""",
        "check": "There are two proportion tests, one t test and one z test for a mean.",
        "hint": "Is the claim about an average or a percent? If it's an average, do you know σ?",
        "solution": ans(
            "(a) <strong>t test</strong> (σ unknown, normal population). H₀: μ = 1.5 (claim), H₁: μ ≠ 1.5.",
            "(b) <strong>z test for a proportion</strong>. H₀: <em>p</em> ≥ 0.30, H₁: <em>p</em> &lt; 0.30 (claim).",
            "(c) <strong>z test for a mean</strong> (σ known, <em>n</em> = 36 ≥ 30). H₀: μ ≥ 50 (claim), H₁: μ &lt; 50.",
            "(d) <strong>z test for a proportion</strong>. H₀: <em>p</em> ≤ 0.08 (claim), H₁: <em>p</em> &gt; 0.08. Check: <em>np</em> = 24, <em>nq</em> = 276."),
    },
]

LEDE = ("Test a claim about a population proportion: conditions, the test value, both methods, percents versus counts, and the TI-84 "
        "1-PropZTest. Ends with a summary of all three Chapter 8 tests. Includes a test on real MLB batting data.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_example()
    render_section(HERE, 4, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="45–60")


if __name__ == "__main__":
    main()

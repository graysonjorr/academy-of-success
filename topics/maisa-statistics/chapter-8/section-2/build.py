"""Builds Maisa Statistics 8.2, z Test for a Mean: notes + 8 practice questions.

Every test value and P-value on the page is computed here and asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-8/section-2/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch8 import area, curve, figure, p_exact, p_from_table, plt, render_section, save, z_crit, z_mean  # noqa: E402

IMG = HERE / "img"


def check_z(xbar, mu, sigma, n, tail, *, se, z, a, p_table, p_calc):
    """Assert one z test: standard error (4 dp), test value, table area, table P-value, calculator P-value."""
    zz, sse = z_mean(xbar, mu, sigma, n)
    raw = (xbar - mu) / sse
    assert round(sse, 4) == se and zz == z and area(zz) == a, (round(sse, 4), zz, area(zz))
    assert p_from_table(zz, tail) == p_table and round(p_exact(raw, tail), 4) == p_calc, (p_from_table(zz, tail), p_exact(raw, tail))


def numbers():
    # Example 1: iced coffee, two-tailed, alpha 0.05
    check_z(23.6, 24, 1.1, 40, "two", se=0.1739, z=-2.30, a=0.0107, p_table=0.0214, p_calc=0.0215)
    assert z_crit(0.05, 2) == 1.96 and -2.30 < -1.96
    # Example 2: gym, right-tailed, alpha 0.01, P-value method
    check_z(4.9, 4.5, 1.3, 50, "right", se=0.1838, z=2.18, a=0.9854, p_table=0.0146, p_calc=0.0148)
    assert z_crit(0.01, 1) == 2.33 and 0.0146 > 0.01
    # Q2
    check_z(52.3, 50, 8, 45, "two", se=1.1926, z=1.93, a=0.9732, p_table=0.0536, p_calc=0.0538)
    # Q3 streaming, right, 0.05
    check_z(26.8, 25, 6.2, 50, "right", se=0.8768, z=2.05, a=0.9798, p_table=0.0202, p_calc=0.0200)
    assert 2.05 > z_crit(0.05, 1)
    # Q4 batteries, left, 0.01
    check_z(29.4, 30, 2.1, 36, "left", se=0.3500, z=-1.71, a=0.0436, p_table=0.0436, p_calc=0.0432)
    assert -1.71 > -z_crit(0.01, 1)
    # Q5 table look-ups
    assert [p_from_table(2.05, "right"), p_from_table(-1.71, "left"), p_from_table(-2.30, "two"), p_from_table(1.12, "two")] \
        == [0.0202, 0.0436, 0.0214, 0.2628]
    assert area(1.12) == 0.8686
    # Q6 newborns, two, 0.05
    check_z(7.31, 7.5, 1.2, 60, "two", se=0.1549, z=-1.23, a=0.1093, p_table=0.2186, p_calc=0.2200)
    # Q8 huge sample
    check_z(100.3, 100, 15, 10000, "two", se=0.1500, z=2.00, a=0.9772, p_table=0.0456, p_calc=0.0455)


def fig_example1():
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    curve(ax, crit=[-1.96, 1.96], stat=-2.30, pval_tail="two", stat_side="left",
          title="Example 1: two-tailed, α = 0.05, test value −2.30")
    save(fig, IMG / "example1.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#when">When to use it</a><a href="#formula">The formula</a><a href="#ex1">Example 1</a><a href="#pvalues">Finding P-values</a><a href="#ex2">Example 2</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="when">1. When to use the z test for a mean</h2>
      <p>Use this test for a claim about a population mean μ when <strong>all three</strong> of these are true:</p>
      <ol>
        <li>The sample is a <strong>random sample</strong>.</li>
        <li>The population standard deviation <strong>σ is known</strong>.</li>
        <li>Either <strong><em>n</em> ≥ 30</strong>, or the population is <strong>normally distributed</strong>.</li>
      </ol>
      <p>Condition 3 comes from the central limit theorem (Section 6.3): with <em>n</em> ≥ 30, the sample mean x̄ is approximately normal even if the population isn't. Knowing σ is the unusual part. In real life you rarely know σ, and you use the t test in Section 8.3 instead.</p>

      <h2 id="formula">2. The test value</h2>
      <p class="pull">z = (x̄ − μ) ÷ (σ / √n)</p>
      <ul>
        <li>x̄ is the sample mean and <em>n</em> is the sample size.</li>
        <li>μ is the value in H₀ (the claimed mean).</li>
        <li>σ / √<em>n</em> is the <strong>standard error</strong>: the standard deviation of sample means.</li>
      </ul>
      <p>So <em>z</em> counts how many standard errors the sample mean is from the claimed mean. This is the same idea as a <em>z</em> score in Chapter 6, applied to x̄ instead of a single value. Round <em>z</em> to two decimal places so you can look it up in Table E.</p>

      <h2 id="ex1">3. Example 1: the traditional method</h2>
      <p>A coffee chain says its large iced coffee holds <strong>24 ounces</strong> on average. A consumer group measures a random sample of <strong>40</strong> drinks and gets a mean of <strong>23.6 ounces</strong>. Assume σ = 1.1 ounces. At α = 0.05, is there enough evidence to reject the chain's claim?</p>
      <ol>
        <li><strong>Hypotheses.</strong> H₀: μ = 24 (claim), H₁: μ ≠ 24. Two-tailed.</li>
        <li><strong>Critical values.</strong> α = 0.05, two-tailed: ±1.96.</li>
        <li><strong>Test value.</strong> Standard error = 1.1 / √40 = 0.1739. Then <em>z</em> = (23.6 − 24) / 0.1739 = −2.30.</li>
        <li><strong>Decision.</strong> −2.30 is past −1.96, in the critical region. Reject H₀.</li>
        <li><strong>Summary.</strong> There is enough evidence to reject the claim that the average large iced coffee holds 24 ounces.</li>
      </ol>
      {figure("example1.png", "Standard normal curve with critical regions below −1.96 and above +1.96 shaded red. The test value −2.30 is marked in the left critical region, and both tails beyond ±2.30 are shaded blue for the P-value.", "The test value lands in the critical region. The blue areas, the P-value, add up to 0.0214.")}

      <h2 id="pvalues">4. Finding P-values from Table E</h2>
      <p>The P-value is the area beyond the test value, in the direction(s) of H₁:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Test</th><th>P-value</th><th>Example</th></tr></thead>
          <tbody>
            <tr><td>Left-tailed</td><td>area to the <strong>left</strong> of <em>z</em> (read it straight from the table)</td><td><em>z</em> = −1.71: P = 0.0436</td></tr>
            <tr><td>Right-tailed</td><td>area to the <strong>right</strong> of <em>z</em> = 1 − table area</td><td><em>z</em> = 2.05: P = 1 − 0.9798 = 0.0202</td></tr>
            <tr><td>Two-tailed</td><td><strong>2 ×</strong> the area in the tail beyond <em>z</em></td><td><em>z</em> = −2.30: P = 2 × 0.0107 = 0.0214</td></tr>
          </tbody>
        </table>
      </div>
      <p>The doubling in a two-tailed test is the step people forget most. H₁: μ ≠ 24 counts a sample that's too high as just as much evidence as one that's too low, so both tails count.</p>
      <h3>The P-value method, step by step</h3>
      <ol>
        <li>State the hypotheses and identify the claim.</li>
        <li>Compute the test value.</li>
        <li>Find the P-value.</li>
        <li>Make the decision: reject H₀ if P ≤ α.</li>
        <li>Summarize the results.</li>
      </ol>
      <p>In Example 1, P = 0.0214 ≤ 0.05, so reject H₀: the same decision as the traditional method.</p>

      <h2 id="ex2">5. Example 2: the P-value method</h2>
      <p>A gym says its members work out <strong>more than 4.5 hours</strong> a week on average. A random sample of <strong>50</strong> members averages <strong>4.9 hours</strong>, and σ = 1.3 hours. Test the claim at α = 0.01.</p>
      <ol>
        <li>H₀: μ ≤ 4.5, H₁: μ &gt; 4.5 (claim). Right-tailed.</li>
        <li>Standard error = 1.3 / √50 = 0.1838. <em>z</em> = (4.9 − 4.5) / 0.1838 = 2.18.</li>
        <li>Table area for 2.18 is 0.9854, so P = 1 − 0.9854 = 0.0146.</li>
        <li>0.0146 &gt; 0.01, so do not reject H₀.</li>
        <li>There is not enough evidence to support the claim that members work out more than 4.5 hours a week on average.</li>
      </ol>
      <p>Notice that at α = 0.05 the same data <em>would</em> support the claim. A P-value of 0.0146 is fairly strong evidence, just not strong enough for the strict standard of α = 0.01.</p>
      <p class="note"><span class="label">Rough guide</span> P ≤ 0.01: very strong evidence against H₀. 0.01 &lt; P ≤ 0.05: strong. 0.05 &lt; P ≤ 0.10: some evidence. P &gt; 0.10: little or none.</p>

      <h2 id="calc">6. On the TI-84</h2>
      <p><code>STAT</code> → <code>TESTS</code> → <code>1:Z-Test…</code></p>
      <ol>
        <li>Choose <strong>Stats</strong> if you have x̄ and <em>n</em>, or <strong>Data</strong> if the values are in a list.</li>
        <li>Enter μ₀ (the value in H₀), σ, x̄ and <em>n</em>.</li>
        <li>Choose the H₁ sign: ≠μ₀, &lt;μ₀ or &gt;μ₀.</li>
        <li>Choose <strong>Calculate</strong>. It shows <em>z</em> and <em>p</em>.</li>
      </ol>
      <p>The calculator doesn't round <em>z</em> first, so its P-value can differ from the table's in the last digit. Example 1 gives <em>p</em> = 0.0215 on the calculator and 0.0214 from the table. Both are right. On a test, show the formula and your work even if you check it on the calculator.</p>
    </section>
"""


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


QUESTIONS = [
    {
        "title": "Can you use a z test?",
        "concept": "z test for a mean: random sample, σ known, and n ≥ 30 or a normal population.",
        "task": """<p>For each situation, say whether the z test for a mean is appropriate. If not, say which condition fails.</p>
          <ol type="a">
            <li>A random sample of 45 light bulbs; the lifetimes of all bulbs of this type have σ = 120 hours.</li>
            <li>A random sample of 12 bags of chips; bag weights are normally distributed with σ = 0.3 ounces.</li>
            <li>A random sample of 15 commute times; σ is known, but the times are strongly right-skewed.</li>
            <li>A random sample of 60 students; the sample standard deviation is <em>s</em> = 4.2, and σ is unknown.</li>
          </ol>""",
        "check": "Two are appropriate and two aren't.",
        "hint": "A small sample is fine only if the population is normal. And the z test needs σ, not s.",
        "solution": ans(
            "(a) Yes: random, σ known, <em>n</em> = 45 ≥ 30.",
            "(b) Yes: <em>n</em> is only 12, but the population is normal and σ is known.",
            "(c) No: <em>n</em> = 15 &lt; 30 and the population is strongly skewed, so x̄ may not be close to normal.",
            "(d) No: σ is unknown. Use the t test (Section 8.3)."),
    },
    {
        "title": "Compute a test value",
        "concept": "z = (x̄ − μ) ÷ (σ/√n): how many standard errors x̄ is from the claimed mean.",
        "task": "<p>H₀: μ = 50, H₁: μ ≠ 50. A random sample of <em>n</em> = 45 has x̄ = 52.3, and σ = 8. Find the standard error, the test value and the P-value.</p>",
        "check": "The test value is between 1.9 and 2.0. The P-value is a little above 0.05.",
        "hint": "Standard error = 8 / √45. It's two-tailed, so double the tail area.",
        "solution": ans(
            "Standard error = 8 / √45 = 1.1926. <em>z</em> = (52.3 − 50) / 1.1926 = 1.93.",
            "Table area for 1.93 is 0.9732, so the right tail is 1 − 0.9732 = 0.0268. Two-tailed: P = 2 × 0.0268 = 0.0536.",
            "At α = 0.05 this just misses: 0.0536 &gt; 0.05, so do not reject H₀."),
    },
    {
        "title": "Right-tailed test, traditional method",
        "concept": "Five steps: hypotheses, critical value, test value, decision, summary.",
        "task": "<p>A streaming service claims its subscribers watch <strong>more than 25 hours</strong> a month on average. A random sample of 50 subscribers averages 26.8 hours. Assume σ = 6.2 hours. Test the claim at α = 0.05 using the traditional method.</p>",
        "check": "The test value is a little over 2. The summary uses the word *support*.",
        "hint": "\"More than\" puts the claim in H₁, so it's right-tailed with critical value 1.65.",
        "solution": ans(
            "1. H₀: μ ≤ 25, H₁: μ &gt; 25 (claim).",
            "2. Critical value: +1.65.",
            "3. Standard error = 6.2 / √50 = 0.8768. <em>z</em> = (26.8 − 25) / 0.8768 = 2.05.",
            "4. 2.05 &gt; 1.65, in the critical region. Reject H₀.",
            "5. There is enough evidence to support the claim that subscribers watch more than 25 hours a month on average."),
    },
    {
        "title": "Left-tailed test, traditional method",
        "concept": "When the claim is H₀, the summary is about rejecting it, not supporting it.",
        "task": "<p>A battery maker says its AA batteries last <strong>at least 30 hours</strong> in a test device. A random sample of 36 batteries averages 29.4 hours, and σ = 2.1 hours. Test the claim at α = 0.01.</p>",
        "check": "The standard error comes out to a nice round number. You should not reject H₀.",
        "hint": "\"At least\" is ≥, so the claim is H₀ and the test is left-tailed. Critical value −2.33.",
        "solution": ans(
            "1. H₀: μ ≥ 30 (claim), H₁: μ &lt; 30.",
            "2. Critical value: −2.33.",
            "3. Standard error = 2.1 / √36 = 2.1 / 6 = 0.35. <em>z</em> = (29.4 − 30) / 0.35 = −1.71.",
            "4. −1.71 is not past −2.33. Do not reject H₀.",
            "5. There is not enough evidence to reject the claim that the batteries last at least 30 hours.",
            "The sample mean is below 30, but not by enough at this strict α to rule out chance."),
    },
    {
        "title": "Find P-values from Table E",
        "concept": "Left: table area. Right: 1 − table area. Two-tailed: double the tail beyond z.",
        "task": """<p>Find the P-value for each.</p>
          <ol type="a">
            <li><em>z</em> = 2.05, right-tailed</li>
            <li><em>z</em> = −1.71, left-tailed</li>
            <li><em>z</em> = −2.30, two-tailed</li>
            <li><em>z</em> = 1.12, two-tailed</li>
          </ol>
          <p>Which of them lead to rejecting H₀ at α = 0.05?</p>""",
        "check": "Three are below 0.05 and one is far above it.",
        "hint": "For (d), the area to the right of 1.12 is 1 − 0.8686. Then double it.",
        "solution": ans(
            "(a) 1 − 0.9798 = <strong>0.0202</strong>. (b) <strong>0.0436</strong>, read straight from the table. (c) 2 × 0.0107 = <strong>0.0214</strong>. (d) 2 × (1 − 0.8686) = 2 × 0.1314 = <strong>0.2628</strong>.",
            "At α = 0.05, reject H₀ in (a), (b) and (c). Don't reject in (d)."),
    },
    {
        "title": "Two-tailed test, P-value method",
        "concept": "P-value method: reject H₀ when P ≤ α.",
        "task": "<p>A pediatrician says newborns at her hospital weigh <strong>7.5 pounds</strong> on average. Hospital records for a random sample of 60 newborns show a mean of 7.31 pounds, and σ = 1.2 pounds. Test the claim at α = 0.05 using the P-value method.</p>",
        "check": "The P-value is about 0.22.",
        "hint": "Standard error = 1.2 / √60. The test value is negative; double the left-tail area.",
        "solution": ans(
            "1. H₀: μ = 7.5 (claim), H₁: μ ≠ 7.5.",
            "2. Standard error = 1.2 / √60 = 0.1549. <em>z</em> = (7.31 − 7.5) / 0.1549 = −1.23.",
            "3. Table area for −1.23 is 0.1093. P = 2 × 0.1093 = 0.2186. (Calculator: 0.2200.)",
            "4. 0.2186 &gt; 0.05. Do not reject H₀.",
            "5. There is not enough evidence to reject the claim that newborns at the hospital weigh 7.5 pounds on average."),
    },
    {
        "title": "What does the P-value say?",
        "concept": "A P-value lets you decide at any α, and it measures how strong the evidence is.",
        "task": """<p>Go back to the streaming service in Q3 (right-tailed, <em>z</em> = 2.05).</p>
          <ol type="a">
            <li>Find the P-value.</li>
            <li>Would you reject H₀ at α = 0.10? At α = 0.01?</li>
            <li>Write one sentence explaining the P-value in context.</li>
          </ol>""",
        "check": "The P-value is about 0.02, so the decisions in (b) differ.",
        "hint": "Right-tailed: P = 1 − (table area for 2.05).",
        "solution": ans(
            "(a) P = 1 − 0.9798 = 0.0202. (The calculator, which doesn't round <em>z</em>, gives 0.0200.)",
            "(b) α = 0.10: 0.0202 ≤ 0.10, reject H₀. α = 0.01: 0.0202 &gt; 0.01, do not reject H₀.",
            "(c) If subscribers really averaged 25 hours a month (or less), there would only be about a 2% chance of a random sample of 50 averaging 26.8 hours or more."),
    },
    {
        "title": "Significant, but does it matter?",
        "concept": "With a huge sample, even a tiny difference can be statistically significant.",
        "task": "<p>A test-prep company tests the claim that the mean score on a test is 100 (σ = 15). A random sample of <strong>10,000</strong> students has x̄ = 100.3. Do the test at α = 0.05 using either method. Then comment: does the result matter in practice?</p>",
        "check": "The test value comes out to exactly 2.00.",
        "hint": "Standard error = 15 / √10,000 = 15 / 100.",
        "solution": ans(
            "H₀: μ = 100 (claim), H₁: μ ≠ 100. Standard error = 15 / 100 = 0.15. <em>z</em> = 0.3 / 0.15 = 2.00.",
            "Traditional: 2.00 &gt; 1.96, reject H₀. P-value: 2 × (1 − 0.9772) = 0.0456 ≤ 0.05, reject H₀. There is enough evidence to reject the claim that the mean is 100.",
            "But the difference is 0.3 points on a test where scores spread out by 15. That's statistically significant but practically meaningless. The huge sample made the standard error so small that a trivial difference became detectable."),
    },
]

LEDE = ("Test a claim about a population mean when σ is known. Covers the test value, the traditional and P-value methods, "
        "reading P-values from Table E, and the TI-84 Z-Test. Notes first, then 8 practice questions.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_example1()
    render_section(HERE, 2, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="45–60")


if __name__ == "__main__":
    main()

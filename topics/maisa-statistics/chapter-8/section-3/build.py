"""Builds Maisa Statistics 8.3, t Test for a Mean: notes + 8 practice questions.

Q6 uses real data: a random sample (fixed seed) of 12 players who debuted in MLB in 2010–2019, from the
Lahman database in data/lahman/. Every number on the page is computed here and asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-8/section-3/build.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch8 import (DATA, TABLE_F, Z, curve, figure, plt, render_section, save, t_crit, t_mean,  # noqa: E402
                 t_p_exact, t_p_range, t_pdf_vec, table_f_html)

IMG = HERE / "img"

# ---------------------------------------------------------------- real data for Q6
people = pd.read_csv(DATA / "lahman" / "People.csv")
people["debut_year"] = pd.to_datetime(people["debut"], errors="coerce").dt.year
debut_10s = people[people["debut_year"].between(2010, 2019)]
SAMPLE = debut_10s.sample(12, random_state=3)
HEIGHTS = [int(h) for h in SAMPLE["height"]]


def check_t(xbar, mu, s, n, tail, alpha, *, se, t, crit, p_range, p_calc):
    tt, sse = t_mean(xbar, mu, s, n)
    tails = 2 if tail == "two" else 1
    assert round(sse, 4) == se and tt == t, (round(sse, 4), tt)
    assert t_crit(alpha, tails, n - 1) == crit, t_crit(alpha, tails, n - 1)
    assert t_p_range(tt, n - 1, tails) == p_range, t_p_range(tt, n - 1, tails)
    assert round(t_p_exact((xbar - mu) / sse, n - 1, tail), 4) == p_calc, t_p_exact((xbar - mu) / sse, n - 1, tail)


def numbers():
    # Example: fitness app, right-tailed, alpha 0.05, n = 14
    check_t(31.6, 30, 2.8, 14, "right", 0.05, se=0.7483, t=2.14, crit=1.771, p_range=(0.025, 0.05), p_calc=0.0260)
    assert TABLE_F[13][1] == 1.771 and TABLE_F[13][2] == 2.160
    # Q2 critical values
    assert [t_crit(.05, 1, 9), t_crit(.01, 2, 14), t_crit(.10, 1, 22), t_crit(.025, 1, 26)] == [1.833, 2.977, 1.321, 2.056]
    # Q3
    check_t(14.2, 15, 1.8, 12, "two", 0.05, se=0.5196, t=-1.54, crit=2.201, p_range=(0.10, 0.20), p_calc=0.1519)
    # Q4 coffee wait, left, alpha 0.05
    check_t(4.4, 5, 1.1, 16, "left", 0.05, se=0.2750, t=-2.18, crit=1.753, p_range=(0.01, 0.025), p_calc=0.0227)
    assert TABLE_F[15][2] == 2.131 and TABLE_F[15][3] == 2.602
    # Q5 P-value ranges
    assert t_p_range(3.40, 8, 1) == (None, 0.005) and TABLE_F[8][4] == 3.355
    assert t_p_range(0.95, 20, 2) == (0.20, None) and TABLE_F[20][0] == 1.325
    assert TABLE_F[11][0] == 1.363 and TABLE_F[11][1] == 1.796
    # Q6 real heights
    assert HEIGHTS == [72, 72, 73, 75, 76, 72, 70, 73, 75, 76, 72, 75], HEIGHTS
    assert sum(HEIGHTS) == 881 and round(np.mean(HEIGHTS), 2) == 73.42 and round(np.std(HEIGHTS, ddof=1), 2) == 1.93
    check_t(73.42, 72, 1.93, 12, "two", 0.05, se=0.5571, t=2.55, crit=2.201, p_range=(0.02, 0.05), p_calc=0.0271)
    exact_t, _ = t_mean(np.mean(HEIGHTS), 72, np.std(HEIGHTS, ddof=1), 12)
    assert exact_t == 2.54 and round(t_p_exact(exact_t, 11, "two"), 3) == 0.027
    assert TABLE_F[11][2] == 2.201 and TABLE_F[11][3] == 2.718
    assert len(debut_10s) == 2394 and round(debut_10s["height"].mean(), 1) == 73.7
    # Q7 textbooks: a close call
    check_t(163.40, 150, 28.50, 20, "two", 0.05, se=6.3728, t=2.10, crit=2.093, p_range=(0.02, 0.05), p_calc=0.0491)
    assert TABLE_F[19][3] == 2.539


def fig_t_vs_z():
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    xs = np.linspace(-4, 4, 801)
    ax.plot(xs, [Z.pdf(x) for x in xs], color="#52514e", lw=1.6, label="standard normal (z)")
    ax.plot(xs, t_pdf_vec(xs, 14), color="#2a78d6", lw=1.6, label="t, d.f. = 14")
    ax.plot(xs, t_pdf_vec(xs, 3), color="#d9822b", lw=1.6, label="t, d.f. = 3")
    ax.set_yticks([])
    ax.set_xlim(-4, 4)
    ax.set_ylim(0, 0.46)
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")
    ax.set_title("Fewer degrees of freedom → lower peak, thicker tails")
    save(fig, IMG / "t-vs-z.png")


def fig_example():
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    curve(ax, crit=[1.771], stat=2.14, df=13, xlabel="t (d.f. = 13)", title="Example: right-tailed, α = 0.05, d.f. = 13")
    save(fig, IMG / "example.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#when">When to use it</a><a href="#tdist">The t distribution</a><a href="#table">Table F</a><a href="#ex">Example</a><a href="#pvalues">P-values</a><a href="#calc">TI-84</a>
    </nav>
    <section class="prose">
      <h2 id="when">1. When σ is unknown</h2>
      <p>The z test in 8.2 needs the population standard deviation σ. In practice you almost never know it. Instead, you use the sample standard deviation <em>s</em>. Swapping σ for <em>s</em> adds extra uncertainty, so the test value no longer follows the standard normal distribution. It follows a <strong>t distribution</strong>.</p>
      <p>Use the <strong>t test for a mean</strong> when:</p>
      <ol>
        <li>The sample is a <strong>random sample</strong>.</li>
        <li><strong>σ is unknown</strong> (you have <em>s</em>).</li>
        <li>Either <strong><em>n</em> ≥ 30</strong>, or the population is <strong>approximately normal</strong>. For small samples, check a dotplot or boxplot for strong skew or outliers.</li>
      </ol>
      <p class="pull">t = (x̄ − μ) ÷ (s / √n), &nbsp;with d.f. = n − 1</p>
      <p>The only change from the z formula is <em>s</em> in place of σ. <strong>Degrees of freedom</strong> (d.f.) tell you which t distribution to use. For one sample, d.f. = <em>n</em> − 1.</p>

      <h2 id="tdist">2. The t distribution</h2>
      {figure("t-vs-z.png", "Three bell curves centered at 0: the standard normal, a t curve with 14 degrees of freedom almost on top of it, and a t curve with 3 degrees of freedom that is lower in the middle and higher in the tails.", "t curves look like the normal curve, but with more area in the tails.")}
      <ul>
        <li>Like <em>z</em>: bell-shaped, symmetric, centered at 0.</li>
        <li>Unlike <em>z</em>: the spread is bigger, with more area in the tails. Small samples give less information, so extreme test values happen more often by chance.</li>
        <li>It's a family of curves, one for each d.f. As d.f. grows, the t curve gets closer to the standard normal.</li>
      </ul>
      <p>Thicker tails mean <strong>larger critical values</strong>. For a right-tailed test at α = 0.05, the critical value is 1.833 with d.f. = 9 but 1.65 for <em>z</em>. You need stronger evidence to reject H₀ with a small sample.</p>

      <h2 id="table">3. Critical values from Table F</h2>
      <p>Table F gives t values for a few α levels. Find the row for your d.f. and the column for your α. Use the <strong>"one tail"</strong> heading for left- or right-tailed tests, and the <strong>"two tails"</strong> heading for two-tailed tests.</p>
      <ul>
        <li>Right-tailed: the value is positive. Left-tailed: put a minus sign on it. Two-tailed: use ±.</li>
        <li>If your d.f. isn't in the table, use the <strong>next smaller</strong> d.f. that is. That's the cautious choice, since it gives a slightly larger critical value.</li>
      </ul>
      <details>
        <summary>Table F excerpt (d.f. 1–30)</summary>
        {table_f_html(range(1, 31))}
      </details>
      <p><strong>Example.</strong> <em>n</em> = 16, α = 0.05, two-tailed. d.f. = 15, "two tails 0.05" column: ±2.131.</p>

      <h2 id="ex">4. Example: the traditional method</h2>
      <p>A fitness app says its users walk <strong>more than 30 minutes</strong> a day on average. A random sample of <strong>14</strong> users averages <strong>31.6 minutes</strong> with <em>s</em> = 2.8 minutes. Walking times are approximately normal. Test the claim at α = 0.05.</p>
      <ol>
        <li><strong>Hypotheses.</strong> H₀: μ ≤ 30, H₁: μ &gt; 30 (claim). Right-tailed.</li>
        <li><strong>Critical value.</strong> d.f. = 13, one tail, α = 0.05: +1.771.</li>
        <li><strong>Test value.</strong> Standard error = 2.8 / √14 = 0.7483. <em>t</em> = (31.6 − 30) / 0.7483 = 2.14.</li>
        <li><strong>Decision.</strong> 2.14 &gt; 1.771. Reject H₀.</li>
        <li><strong>Summary.</strong> There is enough evidence to support the claim that users walk more than 30 minutes a day on average.</li>
      </ol>
      {figure("example.png", "t curve with 13 degrees of freedom. The critical region above +1.771 is shaded red, and the test value 2.14 is marked inside it.", "")}

      <h2 id="pvalues">5. P-values with Table F</h2>
      <p>Table F only has a few columns, so you can't get an exact P-value from it. You get a <strong>range</strong>: find where your test value falls between two entries in its d.f. row, and read the α's at the top of those two columns.</p>
      <p>In the example, d.f. = 13 and <em>t</em> = 2.14. In row 13, 2.14 falls between 1.771 (one tail 0.05) and 2.160 (one tail 0.025). So <strong>0.025 &lt; P &lt; 0.05</strong>. Since the whole range is below α = 0.05, reject H₀.</p>
      <ul>
        <li>If <em>t</em> is beyond the last column, P is less than that column's α.</li>
        <li>If <em>t</em> is smaller than the first column, P is greater than that column's α.</li>
        <li>For a two-tailed test, read the "two tails" heading. Don't double anything yourself: the heading has already done it.</li>
      </ul>
      <p>If α falls <em>inside</em> your range (for example, 0.02 &lt; P &lt; 0.10 with α = 0.05), the table can't decide it. Use the traditional method, or get the exact P-value from the calculator.</p>

      <h2 id="calc">6. On the TI-84</h2>
      <p><code>STAT</code> → <code>TESTS</code> → <code>2:T-Test…</code></p>
      <ol>
        <li><strong>Stats</strong>: enter μ₀, x̄, Sx (that's <em>s</em>) and <em>n</em>. <strong>Data</strong>: point it to the list, for example L1.</li>
        <li>Choose the H₁ sign, then <strong>Calculate</strong>.</li>
      </ol>
      <p>It shows <em>t</em>, the exact <em>p</em>, and the d.f. For the example, <em>p</em> = 0.0260, which sits inside the range 0.025 to 0.05 from the table.</p>
      <p class="note"><span class="label">Tip</span> If you have raw data, the calculator can find x̄ and <em>s</em> for you: enter the values in L1, then <code>STAT</code> → <code>CALC</code> → <code>1:1-Var Stats</code>. Use Sx, not σx.</p>
    </section>
"""


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


HEIGHT_TABLE = "<div class=\"table-wrap\"><table><thead><tr>" + "".join(f"<th>{i}</th>" for i in range(1, 13)) + \
    "</tr></thead><tbody><tr>" + "".join(f"<td>{h}</td>" for h in HEIGHTS) + "</tr></tbody></table></div>"

QUESTIONS = [
    {
        "title": "z test or t test?",
        "concept": "Use z when σ is known, and t when you only have s.",
        "task": """<p>For each situation, choose z test, t test, or neither.</p>
          <ol type="a">
            <li>A random sample of 20 apples; weights are normally distributed; <em>s</em> = 0.8 oz.</li>
            <li>A random sample of 50 receipts; σ = $12.40 from years of store records.</li>
            <li>A random sample of 40 runners; <em>s</em> = 3.1 minutes; σ unknown.</li>
            <li>A sample of 8 rent prices, including one $9,000 penthouse and seven between $1,100 and $1,600; σ unknown.</li>
          </ol>""",
        "check": "Each answer is used at least once.",
        "hint": "In (d), think about the normal-population condition when the sample is small and has an outlier.",
        "solution": ans(
            "(a) t test: σ unknown, and the population is normal, so the small sample is fine.",
            "(b) z test: σ known, and <em>n</em> ≥ 30.",
            "(c) t test: σ unknown, and <em>n</em> = 40 ≥ 30.",
            "(d) Neither: <em>n</em> = 8 is small and the data has an extreme outlier, so the population clearly isn't normal. A t test here would be unreliable."),
    },
    {
        "title": "Critical values from Table F",
        "concept": "d.f. = n − 1. Use the one-tail heading for one-tailed tests and the two-tails heading for two-tailed tests.",
        "task": """<p>Find the critical value(s).</p>
          <ol type="a">
            <li><em>n</em> = 10, α = 0.05, right-tailed</li>
            <li><em>n</em> = 15, α = 0.01, two-tailed</li>
            <li><em>n</em> = 23, α = 0.10, left-tailed</li>
            <li><em>n</em> = 27, α = 0.025, right-tailed</li>
          </ol>""",
        "check": "Every answer is bigger (in absolute value) than the z critical value for the same α and tail.",
        "hint": "First subtract 1 from each n: d.f. = 9, 14, 22, 26.",
        "solution": ans(
            "(a) d.f. = 9, one tail 0.05: <strong>+1.833</strong>.",
            "(b) d.f. = 14, two tails 0.01: <strong>±2.977</strong>.",
            "(c) d.f. = 22, one tail 0.10: <strong>−1.321</strong>.",
            "(d) d.f. = 26, one tail 0.025: <strong>+2.056</strong>.",
            "Compare with <em>z</em>: 1.65, 2.58, 1.28, 1.96. The t values are bigger because of the thicker tails."),
    },
    {
        "title": "Compute a t test value",
        "concept": "t = (x̄ − μ) ÷ (s/√n).",
        "task": "<p>H₀: μ = 15, H₁: μ ≠ 15. A random sample of 12 from a normal population has x̄ = 14.2 and <em>s</em> = 1.8. Find the test value and decide at α = 0.05.</p>",
        "check": "The test value is negative and smaller in size than the critical value.",
        "hint": "Standard error = 1.8 / √12. d.f. = 11, two tails, α = 0.05.",
        "solution": ans(
            "Standard error = 1.8 / √12 = 0.5196. <em>t</em> = (14.2 − 15) / 0.5196 = −1.54.",
            "Critical values (d.f. = 11, two tails 0.05): ±2.201. −1.54 is not past −2.201, so do not reject H₀.",
            "P-value range: in row 11, 1.54 is between 1.363 (two tails 0.20) and 1.796 (two tails 0.10), so 0.10 &lt; P &lt; 0.20. (Calculator: 0.1519.)"),
    },
    {
        "title": "Left-tailed t test, traditional method",
        "concept": "The five steps are the same as for z; only the table and d.f. change.",
        "task": "<p>A coffee shop owner claims the average wait for an order is <strong>less than 5 minutes</strong>. A random sample of 16 orders has x̄ = 4.4 minutes and <em>s</em> = 1.1 minutes. Wait times are approximately normal. Test the claim at α = 0.05.</p>",
        "check": "The test value is about −2.2, and the decision supports the owner.",
        "hint": "\"Less than\" puts the claim in H₁: left-tailed, d.f. = 15.",
        "solution": ans(
            "1. H₀: μ ≥ 5, H₁: μ &lt; 5 (claim).",
            "2. d.f. = 15, one tail 0.05: critical value −1.753.",
            "3. Standard error = 1.1 / √16 = 0.275. <em>t</em> = (4.4 − 5) / 0.275 = −2.18.",
            "4. −2.18 is past −1.753. Reject H₀.",
            "5. There is enough evidence to support the claim that the average wait is less than 5 minutes."),
    },
    {
        "title": "P-value ranges from Table F",
        "concept": "Table F gives a range for P: the α's of the two columns your test value falls between.",
        "task": """<p>Use Table F to give a range for each P-value.</p>
          <ol type="a">
            <li><em>t</em> = −2.18, d.f. = 15, left-tailed (Q4)</li>
            <li><em>t</em> = 1.54, d.f. = 11, two-tailed</li>
            <li><em>t</em> = 3.40, d.f. = 8, right-tailed</li>
            <li><em>t</em> = 0.95, d.f. = 20, two-tailed</li>
          </ol>""",
        "check": "One answer is \"P < something\" and one is \"P > something\".",
        "hint": "For a left-tailed test, look up the absolute value: 2.18. In (c), 3.40 is past the last column of row 8.",
        "solution": ans(
            "(a) Row 15: 2.131 &lt; 2.18 &lt; 2.602, one tail. <strong>0.01 &lt; P &lt; 0.025</strong>.",
            "(b) Row 11: 1.363 &lt; 1.54 &lt; 1.796, two tails. <strong>0.10 &lt; P &lt; 0.20</strong>.",
            "(c) Row 8: 3.40 is past 3.355, the one-tail 0.005 column. <strong>P &lt; 0.005</strong>.",
            "(d) Row 20: 0.95 is below 1.325, the first column, which is two tails 0.20. <strong>P &gt; 0.20</strong>."),
    },
    {
        "title": "Real data: are MLB players taller than 6 feet?",
        "concept": "With raw data, find x̄ and s first, then run the test.",
        "data": "<p class=\"muted\">Heights (inches) of a random sample of 12 players who debuted in Major League Baseball from 2010 to 2019, from the Lahman Baseball Database:</p>\n          " + HEIGHT_TABLE,
        "task": "<p>A broadcaster says that the average major leaguer is <strong>6 feet (72 inches)</strong> tall. Heights are approximately normal. Using this sample, test the claim at α = 0.05.</p>",
        "check": "x̄ is about 73.4 inches, and you should reject the claim.",
        "hint": "The heights add up to 881. Use 1-Var Stats for s (Sx). Two-tailed, d.f. = 11.",
        "solution": ans(
            "x̄ = 881 / 12 = 73.42 and <em>s</em> = 1.93.",
            "1. H₀: μ = 72 (claim), H₁: μ ≠ 72.",
            "2. d.f. = 11, two tails 0.05: ±2.201.",
            "3. Standard error = 1.93 / √12 = 0.5571. <em>t</em> = (73.42 − 72) / 0.5571 = 2.55. (The calculator's T-Test with the raw data gives 2.54, because it doesn't round x̄ and <em>s</em> first. Either is fine.)",
            "4. 2.55 &gt; 2.201. Reject H₀. (P-value: row 11, between 2.201 and 2.718, so 0.02 &lt; P &lt; 0.05. Calculator: 0.027.)",
            "5. There is enough evidence to reject the claim that the average major leaguer is 72 inches tall.",
            "Check against the whole population: all 2,394 players who debuted in 2010–2019 average 73.7 inches. The test got it right, even with only 12 players."),
    },
    {
        "title": "A close call",
        "concept": "When the test value is close to the critical value, look carefully, and let the P-value say how close it is.",
        "task": "<p>A student group claims the average required textbook at their college costs <strong>$150</strong>. A random sample of 20 textbooks has x̄ = $163.40 and <em>s</em> = $28.50. Prices are approximately normal. Test the claim at α = 0.05 with both methods.</p>",
        "check": "The test value and the critical value differ by less than 0.01.",
        "hint": "Two-tailed, d.f. = 19. Standard error = 28.50 / √20.",
        "solution": ans(
            "H₀: μ = 150 (claim), H₁: μ ≠ 150.",
            "Traditional: standard error = 28.50 / √20 = 6.3728. <em>t</em> = (163.40 − 150) / 6.3728 = 2.10. Critical values: ±2.093. 2.10 &gt; 2.093, so reject H₀, just barely.",
            "P-value: in row 19, 2.10 falls between 2.093 (two tails 0.05) and 2.539 (two tails 0.02). So 0.02 &lt; P &lt; 0.05, and P &lt; α: reject H₀. The calculator gives P = 0.0491.",
            "There is enough evidence to reject the claim that the average textbook costs $150. A result this close is fragile, though: a slightly different sample could easily go the other way."),
    },
    {
        "title": "Why not just use z?",
        "concept": "Using z instead of t with a small sample makes it too easy to reject H₀.",
        "task": "<p>For the fitness-app example in the notes (<em>n</em> = 14, right-tailed, α = 0.05), a student used <em>s</em> in the z formula and compared with the z critical value 1.65 instead of 1.771. Suppose a different sample had given a test value of 1.70. What would each method decide? Which is right, and why?</p>",
        "check": "The two methods disagree.",
        "hint": "Compare 1.70 with 1.65 and with 1.771.",
        "solution": ans(
            "Using z: 1.70 &gt; 1.65, reject H₀. Using t: 1.70 &lt; 1.771, do not reject H₀.",
            "The t test is right. Using <em>s</em> instead of σ adds uncertainty, and a small sample makes it worse. The t distribution accounts for that with thicker tails and a larger critical value. The z version rejects too easily, so its real Type I error rate is higher than the stated α of 0.05."),
    },
]

LEDE = ("Test a claim about a population mean when σ is unknown, which is the usual case. Covers the t distribution, "
        "degrees of freedom, Table F critical values and P-value ranges, and the TI-84 T-Test. Includes a test on real MLB player heights.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_t_vs_z()
    fig_example()
    render_section(HERE, 3, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="50–60")


if __name__ == "__main__":
    main()

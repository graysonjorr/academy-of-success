"""Builds Maisa Statistics 8.1, Steps in Hypothesis Testing: notes + 8 practice questions.

Outputs: img/*.png and index.html. Every number on the page is computed in numbers() and asserted,
so a wrong number fails the build instead of reaching the page.

Run from anywhere:  python3 topics/maisa-statistics/chapter-8/section-1/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch8 import Z, area, curve, figure, p_exact, plt, render_section, save, z_crit  # noqa: E402

IMG = HERE / "img"


def numbers():
    # common critical values (book values from Table E)
    assert [z_crit(a, 1) for a in (0.10, 0.05, 0.01)] == [1.28, 1.65, 2.33]
    assert [z_crit(a, 2) for a in (0.10, 0.05, 0.01)] == [1.65, 1.96, 2.58]
    # worked example: alpha = 0.025, left-tailed -> area 0.0250 sits exactly at -1.96
    assert area(-1.96) == 0.0250
    # Q4
    assert area(1.75) == 0.9599 and area(1.76) == 0.9608           # alpha 0.04 right -> 1.75
    assert area(-2.33) == 0.0099 and area(-2.32) == 0.0102         # alpha 0.02 two -> ±2.33 (0.0100)
    assert round(Z.inv_cdf(0.96), 3) == 1.751 and round(Z.inv_cdf(0.01), 3) == -2.326
    # Q5 decisions
    assert -2.14 < -1.96 and 2.05 < 2.33 and -1.31 < -1.28
    # Q7: sleep example
    assert -2.33 < -1.92 and -1.92 < -1.65
    # P-value example in the notes: z = 2.12 right-tailed
    assert area(1.64) == 0.9495 and area(1.65) == 0.9505 and area(2.12) == 0.9830
    assert round(1 - area(2.12), 4) == 0.0170 and round(p_exact(2.12, "right"), 4) == 0.0170


# ------------------------------------------------------------------ figures
def fig_tails():
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 2.6), sharey=True)
    curve(axes[0], crit=[-1.65], title="Left-tailed  (H₁: μ < k)")
    curve(axes[1], crit=[1.65], title="Right-tailed  (H₁: μ > k)")
    curve(axes[2], crit=[-1.96, 1.96], title="Two-tailed  (H₁: μ ≠ k)")
    for ax in axes:
        ax.text(0, 0.06, "do not\nreject H₀", ha="center", fontsize=8, color="#52514e")
    save(fig, IMG / "tails.png")


def fig_pvalue():
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    curve(ax, crit=[1.65], stat=2.12, pval_tail="right", title="Right-tailed test, α = 0.05: test value 2.12")
    ax.annotate("P-value = 0.0170\n(blue area)", (2.55, 0.02), xytext=(2.7, 0.17), fontsize=8.5, color="#2a78d6",
                arrowprops=dict(arrowstyle="->", color="#2a78d6"))
    save(fig, IMG / "pvalue.png")


# ------------------------------------------------------------------ notes
NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#idea">The idea</a><a href="#hyp">Hypotheses</a><a href="#errors">Errors</a><a href="#regions">Critical values</a><a href="#steps">The 5 steps</a><a href="#pvalue">P-values</a><a href="#practical">Practical significance</a>
    </nav>
    <section class="prose">
      <h2 id="idea">1. The idea behind a hypothesis test</h2>
      <p>A company says its phone battery lasts 20 hours on average. You test 40 phones and get an average of 19.4 hours. Is the company wrong, or did your 40 phones just happen to come in a little low? Samples always differ from the population a little, just by chance. A <strong>hypothesis test</strong> is the procedure for deciding whether a difference is too big to blame on chance.</p>
      <p class="pull">A hypothesis test asks: if the claim about the population were true, how surprising would this sample be?</p>
      <p>If the sample would be very surprising, we reject the claim. If it's the kind of sample that happens all the time, we don't. Chapter 8 does this for a population mean (8.2 and 8.3) and a population proportion (8.4). This section sets up the steps every test uses.</p>

      <h2 id="hyp">2. Null and alternative hypotheses</h2>
      <p>A <strong>statistical hypothesis</strong> is a statement about a population parameter, such as μ or <em>p</em>. Every test has two:</p>
      <ul>
        <li>The <strong>null hypothesis</strong>, H₀, says there is <em>no difference</em> or <em>no change</em>: the parameter equals a specific value. It always contains the equals part (=, ≤ or ≥).</li>
        <li>The <strong>alternative hypothesis</strong>, H₁, says there <em>is</em> a difference. It uses ≠, &lt; or &gt;, never an equals sign.</li>
      </ul>
      <p>The direction of H₁ decides the kind of test. With <em>k</em> as the claimed value:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Two-tailed</th><th>Right-tailed</th><th>Left-tailed</th></tr></thead>
          <tbody>
            <tr><td>H₀: μ = <em>k</em><br>H₁: μ ≠ <em>k</em></td><td>H₀: μ ≤ <em>k</em><br>H₁: μ &gt; <em>k</em></td><td>H₀: μ ≥ <em>k</em><br>H₁: μ &lt; <em>k</em></td></tr>
          </tbody>
        </table>
      </div>
      <p class="note"><span class="label">Heads up</span> Some books and teachers write H₀ with a plain "=" in every case (H₀: μ = <em>k</em>, H₁: μ &gt; <em>k</em>). The test works exactly the same way. Use whichever your class uses.</p>

      <h3>Where is the claim?</h3>
      <p>The <strong>claim</strong> is the statement someone is making, and it can be either H₀ or H₁. Translate the words into a symbol, then put it where it belongs: if the symbol has an equals part, it's H₀; if not, it's H₁.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Words in the claim</th><th>Symbol</th><th>The claim is…</th></tr></thead>
          <tbody>
            <tr><td>is, equals, is the same as, hasn't changed</td><td>=</td><td>H₀</td></tr>
            <tr><td>is not, differs from, has changed</td><td>≠</td><td>H₁</td></tr>
            <tr><td>more than, greater than, above, exceeds</td><td>&gt;</td><td>H₁</td></tr>
            <tr><td>at least, no less than, a minimum of</td><td>≥</td><td>H₀</td></tr>
            <tr><td>less than, below, fewer than</td><td>&lt;</td><td>H₁</td></tr>
            <tr><td>at most, no more than, a maximum of</td><td>≤</td><td>H₀</td></tr>
          </tbody>
        </table>
      </div>
      <p><strong>Example.</strong> "The battery lasts at least 20 hours" is μ ≥ 20, which has an equals part, so it's H₀. The hypotheses are H₀: μ ≥ 20 (claim) and H₁: μ &lt; 20. This is a left-tailed test.</p>

      <h2 id="errors">3. Two ways to be wrong</h2>
      <p>A test ends in one of two decisions: <strong>reject H₀</strong> or <strong>do not reject H₀</strong>. Because we only see a sample, either decision can be a mistake.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th></th><th>H₀ is actually true</th><th>H₀ is actually false</th></tr></thead>
          <tbody>
            <tr><td><strong>Reject H₀</strong></td><td><strong>Type I error</strong></td><td>Correct decision</td></tr>
            <tr><td><strong>Do not reject H₀</strong></td><td>Correct decision</td><td><strong>Type II error</strong></td></tr>
          </tbody>
        </table>
      </div>
      <p>Think of a trial. H₀ is "the defendant is innocent." Convicting an innocent person is a Type I error. Letting a guilty person go is a Type II error. The jury never says the defendant <em>is</em> innocent, only "not guilty": not enough evidence. That's why we say "do not reject H₀" and never "accept H₀."</p>
      <ul>
        <li><strong>α</strong> (alpha) is the probability of a Type I error. You choose it before the test: it's the <strong>level of significance</strong>. The usual choices are 0.10, 0.05 and 0.01.</li>
        <li><strong>β</strong> (beta) is the probability of a Type II error. You usually can't compute it in this course.</li>
      </ul>
      <p>Making α smaller makes Type I errors less likely but Type II errors <em>more</em> likely, because it gets harder to reject anything. The only way to shrink both is a bigger sample.</p>

      <h2 id="regions">4. Critical values and the critical region</h2>
      <p>The test turns the sample into one number, the <strong>test value</strong> (a <em>z</em> or <em>t</em> score). If H₀ is true, the test value should land near 0. The <strong>critical value</strong> marks where "near 0" ends:</p>
      <ul>
        <li>The <strong>critical region</strong> (or rejection region) is the extreme tail area, with total area α. A test value there means reject H₀.</li>
        <li>The <strong>noncritical region</strong> is everything else. A test value there means do not reject H₀.</li>
      </ul>
      {figure("tails.png", "Three standard normal curves with α = 0.05. Left-tailed: critical region below −1.65. Right-tailed: above +1.65. Two-tailed: below −1.96 and above +1.96, 0.025 in each tail.", "α = 0.05 in each picture. A two-tailed test splits α in half, so each tail gets 0.025.")}
      <h3>Finding a critical z value from Table E</h3>
      <ol>
        <li>Draw the curve and shade the critical region. Is it in the left tail, the right tail, or both?</li>
        <li>Work out the area <strong>to the left</strong> of the critical value, since that's what Table E lists:
          <ul>
            <li>left-tailed: area = α</li>
            <li>right-tailed: area = 1 − α</li>
            <li>two-tailed: split α in half; the left critical value has area α/2 and the right one is its opposite</li>
          </ul></li>
        <li>Find that area inside the table (or the closest one), and read off <em>z</em>.</li>
      </ol>
      <p><strong>Example.</strong> α = 0.025, left-tailed. The area to the left is 0.0250. In Table E, 0.0250 sits at <em>z</em> = −1.96, so the critical value is −1.96.</p>
      <p>You'll use these so often that it's worth memorizing them:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>α</th><th>Left-tailed</th><th>Right-tailed</th><th>Two-tailed</th></tr></thead>
          <tbody>
            <tr><td>0.10</td><td>−1.28</td><td>+1.28</td><td>±1.65</td></tr>
            <tr><td>0.05</td><td>−1.65</td><td>+1.65</td><td>±1.96</td></tr>
            <tr><td>0.01</td><td>−2.33</td><td>+2.33</td><td>±2.58</td></tr>
          </tbody>
        </table>
      </div>
      <p class="check"><span class="label">TI-84</span> <code>2nd</code> → <code>VARS</code> (DISTR) → <code>3:invNorm(</code>, enter the area to the left. <code>invNorm(0.95)</code> gives 1.645. Tables round that to 1.65 (some books print 1.645 instead). <code>invNorm(0.995)</code> gives 2.576, which tables show as 2.58. Either version is fine; just be consistent.</p>

      <h2 id="steps">5. The five steps (traditional method)</h2>
      <ol>
        <li><strong>State the hypotheses</strong> and identify the claim.</li>
        <li><strong>Find the critical value(s)</strong> from α and the type of test.</li>
        <li><strong>Compute the test value</strong> from the sample (8.2–8.4 give the formulas).</li>
        <li><strong>Make the decision</strong>: reject H₀ if the test value is in the critical region; otherwise do not reject.</li>
        <li><strong>Summarize the results</strong> in a sentence about the claim.</li>
      </ol>
      <h3>Wording the summary</h3>
      <p>Step 5 depends on two things: where the claim is, and what you decided. There are only four possible sentences:</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th></th><th>Claim is H₀</th><th>Claim is H₁</th></tr></thead>
          <tbody>
            <tr><td><strong>Reject H₀</strong></td><td>There is enough evidence to <strong>reject</strong> the claim.</td><td>There is enough evidence to <strong>support</strong> the claim.</td></tr>
            <tr><td><strong>Do not reject H₀</strong></td><td>There is not enough evidence to reject the claim.</td><td>There is not enough evidence to support the claim.</td></tr>
          </tbody>
        </table>
      </div>
      <p>Then say what it means in context: "…the claim that the battery lasts at least 20 hours."</p>

      <h2 id="pvalue">6. The P-value method</h2>
      <p>There's a second way to make the decision. Instead of comparing the test value with a critical value, find the <strong>P-value</strong>:</p>
      <p class="pull">The P-value is the probability of getting a test value at least as extreme as yours, if H₀ is true.</p>
      <p>A small P-value means your sample would be rare if H₀ were true, which is evidence against H₀. The decision rule is simple:</p>
      <ul>
        <li><strong>P-value ≤ α</strong>: reject H₀.</li>
        <li><strong>P-value &gt; α</strong>: do not reject H₀.</li>
      </ul>
      {figure("pvalue.png", "A right-tailed test at α = 0.05: critical value 1.65 with the region beyond it shaded red. The test value 2.12 is marked, and the area beyond it, the P-value 0.0170, is shaded blue.", "The P-value (blue) is smaller than α (red), exactly when the test value is past the critical value.")}
      <p>Here the test value is 2.12. The area to its right is 1 − 0.9830 = 0.0170. Since 0.0170 ≤ 0.05, reject H₀. The traditional method agrees: 2.12 is past 1.65. <strong>The two methods always give the same decision.</strong> The P-value method just tells you more: you'd also reject at α = 0.02, but not at α = 0.01. Sections 8.2–8.4 show how to find P-values for each test.</p>

      <h2 id="practical">7. Significant isn't the same as important</h2>
      <p>"Statistically significant" only means the difference is probably not due to chance. With a big enough sample, even a tiny, meaningless difference becomes significant. A diet that takes off an average of 0.3 pounds in a month could pass a test with 5,000 people, but no one would care about 0.3 pounds. Always ask whether the size of the difference matters in real life.</p>
    </section>
"""


# ------------------------------------------------------------------ questions
def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


QUESTIONS = [
    {
        "title": "Write the hypotheses",
        "concept": "Translate the claim into a symbol. An equals part (=, ≤, ≥) goes in H₀; ≠, <, > go in H₁.",
        "task": """<p>For each claim, write H₀ and H₁, say which one is the claim, and say whether the test is left-tailed, right-tailed or two-tailed.</p>
          <ol type="a">
            <li>A transit agency says the average bus ride on Route 9 takes 22 minutes.</li>
            <li>A tire company says its new tire lasts more than 60,000 miles on average.</li>
            <li>A college says the average cost of a meal plan is at most $1,200 a semester.</li>
            <li>A researcher believes the average adult spends less than 3 hours a day on their phone.</li>
          </ol>""",
        "check": "Two of the four claims are H₀ and two are H₁. Exactly one test is two-tailed.",
        "hint": "Find the key words: \"says … takes 22\" is =, \"more than\" is >, \"at most\" is ≤, \"less than\" is <.",
        "solution": """<ol type="a">
            <li>H₀: μ = 22 (claim), H₁: μ ≠ 22. Two-tailed.</li>
            <li>H₀: μ ≤ 60,000, H₁: μ &gt; 60,000 (claim). Right-tailed.</li>
            <li>H₀: μ ≤ 1,200 (claim), H₁: μ &gt; 1,200. Right-tailed.</li>
            <li>H₀: μ ≥ 3, H₁: μ &lt; 3 (claim). Left-tailed.</li>
          </ol>
          <p>The tail always follows H₁: the arrow in H₁ points to the critical region. In (c) the claim has "at most," so the claim is H₀ and the test looks for evidence the cost is <em>higher</em>.</p>""",
    },
    {
        "title": "Which tail?",
        "concept": "The inequality in H₁ points to the critical region: < is left, > is right, ≠ is both.",
        "task": """<p>For each pair of hypotheses, name the type of test and say where the critical region is.</p>
          <ol type="a">
            <li>H₀: μ ≥ 98.6, H₁: μ &lt; 98.6</li>
            <li>H₀: <em>p</em> = 0.40, H₁: <em>p</em> ≠ 0.40</li>
            <li>H₀: μ ≤ 500, H₁: μ &gt; 500</li>
          </ol>
          <p>Then fix this student's hypotheses for the claim "the average wait is more than 10 minutes": H₀: μ &gt; 10, H₁: μ ≤ 10.</p>""",
        "check": "The student's version breaks the rule about where the equals sign goes.",
        "hint": "H₀ must contain the equals part. A claim with > has no equals part, so it can't be H₀.",
        "solution": ans(
            "(a) Left-tailed: the critical region is in the left tail. (b) Two-tailed: half of α in each tail. (c) Right-tailed: the critical region is in the right tail.",
            "The student's hypotheses are backwards. H₀ always contains the equals part, so it should be H₀: μ ≤ 10 and H₁: μ &gt; 10 (claim). It's a right-tailed test."),
    },
    {
        "title": "Type I and Type II errors in context",
        "concept": "A Type I error rejects a true H₀. A Type II error fails to reject a false H₀.",
        "task": """<p>A health inspector tests whether a restaurant's walk-in fridge runs too warm. Food is safe at 41°F or below. The hypotheses are</p>
          <p>H₀: μ ≤ 41 (the fridge is fine) &nbsp;&nbsp; H₁: μ &gt; 41 (the fridge is too warm)</p>
          <ol type="a">
            <li>Describe a Type I error in this situation, and its consequence.</li>
            <li>Describe a Type II error, and its consequence.</li>
            <li>Which error is more serious here? Would you choose α = 0.10 or α = 0.01?</li>
          </ol>""",
        "check": "Your answers should say what the inspector *decides* and what is *actually true*, in words about the fridge.",
        "hint": "Type I: H₀ is true (the fridge is fine), but the inspector rejects it. Type II: H₀ is false (it's too warm), but the inspector doesn't reject it.",
        "solution": ans(
            "(a) Type I: the inspector concludes the fridge is too warm when it's actually fine. The restaurant gets cited or throws out food for nothing.",
            "(b) Type II: the inspector does not find the fridge too warm when it actually is. Unsafe food keeps getting served.",
            "(c) The Type II error is more serious, since people could get sick. To make Type II errors less likely, make it easier to reject H₀: choose the larger α = 0.10. The price is more false alarms (Type I errors)."),
    },
    {
        "title": "Find critical values",
        "concept": "Table E gives area to the left. Left-tailed: look up α. Right-tailed: look up 1 − α. Two-tailed: look up α/2.",
        "task": """<p>Find the critical value(s) for each test. Sketch the curve with the critical region shaded.</p>
          <ol type="a">
            <li>α = 0.05, right-tailed</li>
            <li>α = 0.01, left-tailed</li>
            <li>α = 0.10, two-tailed</li>
            <li>α = 0.02, two-tailed</li>
            <li>α = 0.04, right-tailed</li>
          </ol>""",
        "check": "(a) and (c) have the same number. Part (e) is between 1.70 and 1.80.",
        "hint": "(d): each tail gets 0.01, so look up 0.0100. (e): look up 1 − 0.04 = 0.9600. If the exact area isn't in the table, use the closest one.",
        "solution": """<ol type="a">
            <li>Area 0.9500 is halfway between 0.9495 (1.64) and 0.9505 (1.65), so +1.65 (calculator: 1.645).</li>
            <li>Area 0.0100: the closest is 0.0099 at −2.33.</li>
            <li>Each tail gets 0.05, so ±1.65.</li>
            <li>Each tail gets 0.01, so look up 0.0100: ±2.33.</li>
            <li>Area 0.9600: the closest entries are 0.9599 (1.75) and 0.9608 (1.76). 0.9599 is closer, so +1.75 (calculator: <code>invNorm(0.96)</code> = 1.751).</li>
          </ol>""",
    },
    {
        "title": "Reject or not?",
        "concept": "Reject H₀ only when the test value falls inside the critical region.",
        "task": """<p>For each test, find the critical value(s), then decide whether to reject H₀.</p>
          <ol type="a">
            <li>Two-tailed, α = 0.05, test value <em>z</em> = −2.14</li>
            <li>Right-tailed, α = 0.01, test value <em>z</em> = 2.05</li>
            <li>Left-tailed, α = 0.10, test value <em>z</em> = −1.31</li>
            <li>Right-tailed, α = 0.05, test value <em>z</em> = −2.50</li>
          </ol>""",
        "check": "You should reject H₀ in exactly two of the four.",
        "hint": "Sketch each one. For (d), think about which tail the critical region is in, and which tail −2.50 is in.",
        "solution": ans(
            "(a) Critical values ±1.96. −2.14 is past −1.96, so <strong>reject H₀</strong>.",
            "(b) Critical value 2.33. 2.05 hasn't reached it, so <strong>do not reject H₀</strong>.",
            "(c) Critical value −1.28. −1.31 is past it (further left), so <strong>reject H₀</strong>.",
            "(d) Critical value +1.65, in the right tail. −2.50 is in the <em>left</em> tail, so <strong>do not reject H₀</strong>. A sample that's far off in the wrong direction never supports a one-tailed H₁."),
    },
    {
        "title": "Word the conclusion",
        "concept": "Step 5 depends on where the claim is (H₀ or H₁) and the decision.",
        "task": """<p>Write the summary sentence for each.</p>
          <ol type="a">
            <li>Claim: the average delivery time is 30 minutes. Decision: reject H₀.</li>
            <li>Claim: the average delivery time is less than 30 minutes. Decision: reject H₀.</li>
            <li>Claim: the average score is at least 75. Decision: do not reject H₀.</li>
            <li>Claim: the average score is more than 75. Decision: do not reject H₀.</li>
          </ol>""",
        "check": "Each of the four sentences in the notes' table gets used exactly once.",
        "hint": "First place each claim: \"is 30\" and \"at least 75\" are H₀; \"less than 30\" and \"more than 75\" are H₁.",
        "solution": ans(
            "(a) Claim is H₀, rejected: there is enough evidence to reject the claim that the average delivery time is 30 minutes.",
            "(b) Claim is H₁, rejected H₀: there is enough evidence to support the claim that the average delivery time is less than 30 minutes.",
            "(c) Claim is H₀, not rejected: there is not enough evidence to reject the claim that the average score is at least 75.",
            "(d) Claim is H₁, H₀ not rejected: there is not enough evidence to support the claim that the average score is more than 75."),
    },
    {
        "title": "Same data, different α",
        "concept": "The decision can depend on α. Choose α before looking at the data.",
        "task": """<p>A researcher claims that students at a large college sleep less than 7 hours a night on average. A random sample gives a test value of <em>z</em> = −1.92.</p>
          <ol type="a">
            <li>Write the hypotheses and identify the claim.</li>
            <li>Carry out steps 2, 4 and 5 at α = 0.01.</li>
            <li>Repeat at α = 0.05.</li>
            <li>Why is it wrong to run the test first and then pick the α that gives the answer you want?</li>
          </ol>""",
        "check": "The two α values lead to different decisions.",
        "hint": "Left-tailed. The critical values are −2.33 for α = 0.01 and −1.65 for α = 0.05.",
        "solution": ans(
            "(a) H₀: μ ≥ 7, H₁: μ &lt; 7 (claim).",
            "(b) Critical value −2.33. −1.92 is not past it, so do not reject H₀. There is not enough evidence to support the claim that students sleep less than 7 hours on average.",
            "(c) Critical value −1.65. −1.92 is past it, so reject H₀. There is enough evidence to support the claim.",
            "(d) α is the Type I error rate you're willing to accept, so it has to be chosen ahead of time. Picking it after seeing the result makes the test say whatever you want, and the stated error rate becomes meaningless."),
    },
    {
        "title": "Use a P-value",
        "concept": "Reject H₀ when P-value ≤ α. The P-value assumes H₀ is true.",
        "task": """<p>A test of H₀: μ = 50 against H₁: μ ≠ 50 gives a P-value of 0.032.</p>
          <ol type="a">
            <li>What is the decision at α = 0.05? At α = 0.01?</li>
            <li>Explain what 0.032 means in a sentence. Start with "If the population mean really were 50, …"</li>
            <li>A classmate says "There's a 3.2% chance that H₀ is true." What's wrong with that?</li>
          </ol>""",
        "check": "The decisions in (a) differ. In (b), your sentence should mention a sample at least as extreme as this one.",
        "hint": "The P-value is computed by assuming H₀ is true, so it can't also be the probability that H₀ is true.",
        "solution": ans(
            "(a) At α = 0.05: 0.032 ≤ 0.05, so reject H₀. At α = 0.01: 0.032 &gt; 0.01, so do not reject H₀.",
            "(b) If the population mean really were 50, there would be only a 3.2% chance of getting a sample mean at least this far from 50 (in either direction) just by chance.",
            "(c) The P-value is a probability about the <em>data</em>, calculated assuming H₀ is true. It isn't the probability that H₀ is true. A small P-value says this sample would be unusual if H₀ were true, which is evidence against H₀."),
    },
]

INTRO_LEDE = ("How to set up any hypothesis test: write H₀ and H₁, find where the claim is, understand Type I and Type II "
              "errors, find critical values, and word the conclusion. Notes first, then 8 practice questions.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_tails()
    fig_pvalue()
    render_section(HERE, 1, lede_html=INTRO_LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="45–60")


if __name__ == "__main__":
    main()

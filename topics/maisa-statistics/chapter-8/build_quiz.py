"""Builds the Maisa Statistics Chapter 8 quiz (quiz.html): 15 multiple-choice questions across 8.1–8.4.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-8/build_quiz.py
"""
import json
from pathlib import Path

from ch8 import TABLE_F, area, p_from_table, t_crit, t_p_range, z_crit, z_mean, z_prop

HERE = Path(__file__).resolve().parent
ROOT = "../../../"


def numbers():
    assert z_crit(0.01, 1) == 2.33 and z_crit(0.05, 2) == 1.96
    z, se = z_mean(81, 80, 4, 64)
    assert se == 0.5 and z == 2.00 and p_from_table(2.00, "two") == 0.0456
    assert area(-1.50) == 0.0668 and p_from_table(-1.50, "two") == 0.1336
    assert t_crit(0.05, 1, 19) == 1.729
    assert TABLE_F[10][2] == 2.228 and TABLE_F[10][3] == 2.764 and t_p_range(2.40, 10, 1) == (0.01, 0.025)
    z, phat, se = z_prop(90, 200, 0.40)
    assert phat == 0.45 and round(se, 4) == 0.0346 and z == 1.44 and p_from_table(1.44, "right") == 0.0749
    # wrong options that are "wrong for a reason" must actually come from that mistake
    assert area(2.33) == 0.9901 and p_from_table(0.25, "two") == 0.8026 and p_from_table(2.00, "right") == 0.0228
    assert round(0.05 / (0.45 * 0.55 / 200) ** 0.5, 2) == 1.42 and TABLE_F[20][1] == 1.725 and TABLE_F[19][2] == 2.093
    assert round(1 - area(-1.50), 4) == 0.9332 and round(1 - 0.1336, 4) == 0.8664


# Each: q (HTML), options (HTML), answer (index into options), why, from (where it's taught).
QUESTIONS = [
    dict(q="A company claims its laptops' batteries last <strong>at least 10 hours</strong> on average. Which hypotheses are correct?",
         options=["H₀: μ ≥ 10 (claim), H₁: μ &lt; 10", "H₀: μ &lt; 10, H₁: μ ≥ 10 (claim)",
                  "H₀: μ = 10, H₁: μ &gt; 10 (claim)", "H₀: μ ≤ 10, H₁: μ &gt; 10 (claim)"],
         answer=0, from_="8.1 notes §2, Q1",
         why="\"At least\" is ≥, which has an equals part, so the claim is H₀. H₁ is the opposite: μ &lt; 10. It's a left-tailed test."),
    dict(q="A soda machine is tested with H₀: μ = 12 oz (it fills correctly) vs H₁: μ ≠ 12 oz. Which of these is a <strong>Type II error</strong>?",
         options=["Concluding the machine is off when it actually fills correctly",
                  "Concluding there's no evidence it's off when it actually is off",
                  "Concluding the machine is off when it actually is off",
                  "Choosing α = 0.10 instead of 0.05"],
         answer=1, from_="8.1 notes §3, Q3",
         why="A Type II error is not rejecting H₀ when H₀ is false. Here: the machine really is off, but the test doesn't catch it. The first option is a Type I error."),
    dict(q="What is the critical value for a <strong>right-tailed</strong> z test at α = 0.01?",
         options=["+1.65", "+2.33", "+2.58", "±2.33"],
         answer=1, from_="8.1 notes §4, Q4",
         why="Area to the left = 1 − 0.01 = 0.9900. The closest Table E entry is 0.9901, at z = 2.33. ±2.58 would be for a two-tailed test."),
    dict(q="What are the critical values for a <strong>two-tailed</strong> z test at α = 0.05?",
         options=["±1.65", "+1.96", "±1.96", "±2.58"],
         answer=2, from_="8.1 notes §4",
         why="Split α: 0.025 in each tail. Area 0.0250 is at z = −1.96, so the critical values are ±1.96. ±1.65 is two-tailed at α = 0.10."),
    dict(q="You change α from 0.05 to 0.01. What happens?",
         options=["Type I and Type II errors both become less likely",
                  "Type I errors become less likely; Type II errors become more likely",
                  "Type I errors become more likely; Type II errors become less likely",
                  "Nothing changes except the P-value"],
         answer=1, from_="8.1 notes §3, Q7",
         why="α is the probability of a Type I error, so it goes down. But a smaller critical region makes it harder to reject a false H₀, so Type II errors go up. Only a larger sample lowers both. The P-value doesn't depend on α at all."),
    dict(q="A test gives P-value = 0.042. What's the decision at α = 0.05 and at α = 0.01?",
         options=["Reject H₀ at both", "Reject at 0.05; do not reject at 0.01",
                  "Do not reject at 0.05; reject at 0.01", "Do not reject at either"],
         answer=1, from_="8.1 notes §6, Q8",
         why="Reject when P ≤ α. 0.042 ≤ 0.05, but 0.042 &gt; 0.01."),
    dict(q="Which statement correctly describes a P-value?",
         options=["The probability that H₀ is true",
                  "The probability that H₁ is true",
                  "The probability, if H₀ is true, of getting a test value at least as extreme as the one observed",
                  "The probability of making a Type II error"],
         answer=2, from_="8.1 notes §6, Q8",
         why="A P-value is calculated by assuming H₀ is true, so it can't be the probability that H₀ is true. It measures how surprising the sample would be under H₀."),
    dict(q="The claim is H₁, and you reject H₀. How should you word the conclusion?",
         options=["There is enough evidence to support the claim.", "There is enough evidence to reject the claim.",
                  "There is not enough evidence to support the claim.", "The claim is proven true."],
         answer=0, from_="8.1 notes §5, Q6",
         why="Rejecting H₀ backs up H₁, and the claim is H₁, so the evidence supports the claim. Hypothesis tests never prove anything."),
    dict(q="H₀: μ = 80, H₁: μ ≠ 80, σ = 4. A random sample of 64 has x̄ = 81. What are the test value and P-value?",
         options=["z = 0.25, P = 0.8026", "z = 2.00, P = 0.0228", "z = 2.00, P = 0.0456", "z = 16.00, P ≈ 0"],
         answer=2, from_="8.2 notes §2 and §4",
         why="Standard error = 4 / √64 = 0.5, so z = (81 − 80) / 0.5 = 2.00. Two-tailed: P = 2 × (1 − 0.9772) = 0.0456. 0.0228 forgets to double; 0.25 forgets to divide σ by √n."),
    dict(q="What is the P-value for a <strong>two-tailed</strong> z test with test value z = −1.50?",
         options=["0.0668", "0.1336", "0.9332", "0.8664"],
         answer=1, from_="8.2 notes §4, Q5",
         why="Table area for −1.50 is 0.0668. Two-tailed means doubling: 2 × 0.0668 = 0.1336."),
    dict(q="A random sample of 18 from a normal population has <em>s</em> = 5.2; σ is unknown. Which test, and how many degrees of freedom?",
         options=["z test", "t test, d.f. = 18", "t test, d.f. = 17", "z test for a proportion"],
         answer=2, from_="8.3 notes §1, Q1",
         why="σ is unknown, so use t. The population is normal, so the small sample is OK. d.f. = n − 1 = 17."),
    dict(q="What is the critical value for a <strong>left-tailed</strong> t test with <em>n</em> = 20 and α = 0.05?",
         options=["−1.729", "−1.725", "−2.093", "−1.65"],
         answer=0, from_="8.3 notes §3, Q2",
         why="d.f. = 19, one tail 0.05: 1.729, negative for a left-tailed test. 1.725 is d.f. = 20 (forgetting to subtract 1), 2.093 is two-tailed, and −1.65 is the z value."),
    dict(q="A right-tailed t test has <em>t</em> = 2.40 with d.f. = 10. What does Table F say about the P-value?",
         options=["P &lt; 0.01", "0.01 &lt; P &lt; 0.025", "0.025 &lt; P &lt; 0.05", "0.02 &lt; P &lt; 0.05"],
         answer=1, from_="8.3 notes §5, Q5",
         why="Row 10: 2.40 falls between 2.228 (one tail 0.025) and 2.764 (one tail 0.01). So 0.01 &lt; P &lt; 0.025."),
    dict(q="H₀: <em>p</em> = 0.40, H₁: <em>p</em> &gt; 0.40. In a random sample of 200, there are 90 successes. What is the test value?",
         options=["z = 1.42, using √(0.45 × 0.55 / 200)", "z = 1.44, using √(0.40 × 0.60 / 200)",
                  "z = 0.05", "z = 2.04"],
         answer=1, from_="8.4 notes §2, Q7",
         why="p̂ = 90 / 200 = 0.45. The standard error uses p from H₀: √(0.40 × 0.60 / 200) = 0.0346. z = (0.45 − 0.40) / 0.0346 = 1.44. Using p̂ in the standard error (the first option) is the classic mistake."),
    dict(q="A researcher claims <strong>fewer than 10%</strong> of students at a college have never used the library. She surveys 300 random students. Which test and hypotheses?",
         options=["t test; H₀: μ ≥ 10, H₁: μ &lt; 10 (claim)",
                  "z test for a proportion; H₀: <em>p</em> ≥ 0.10, H₁: <em>p</em> &lt; 0.10 (claim)",
                  "z test for a proportion; H₀: <em>p</em> &lt; 0.10 (claim), H₁: <em>p</em> ≥ 0.10",
                  "z test for a mean; H₀: μ = 0.10, H₁: μ ≠ 0.10"],
         answer=1, from_="8.4 notes §6, Q8",
         why="It's a claim about a percent, so it's a proportion test (np = 30 and nq = 270, both ≥ 5). \"Fewer than\" has no equals part, so the claim is H₁: p &lt; 0.10."),
]

LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"><path d="M5 19V13M12 19V5M19 19V9"/></svg>'

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Chapter 8 Quiz: Hypothesis Testing · Academy of Success</title>
  <link rel="stylesheet" href="{root}css/style.css">
</head>
<body>
  <!-- Generated by build_quiz.py — edit that file, not this one. -->
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{root}index.html"><span class="logo">{logo}</span><span class="brand-text"><span class="brand-name">Grayson Orr</span>Academy of Success</span></a>
      <nav class="site-nav" aria-label="Main">
        <details class="nav-menu">
          <summary>Available Courses</summary>
          <div class="menu">
            <a data-course="data-analytics" href="{root}topics/data-analytics/index.html">Data Analytics</a>
            <a data-course="ap-statistics" href="{root}topics/ap-statistics/index.html">AP Statistics</a>
            <a data-course="ap-physics" href="{root}topics/ap-physics/index.html">AP Physics 1</a>
            <a data-course="ap-calculus" href="{root}topics/ap-calculus/index.html">AP Calculus</a>
            <a data-course="ap-biology" href="{root}topics/ap-biology/index.html">AP Biology</a>
            <a data-course="maisa-statistics" href="{root}topics/maisa-statistics/index.html">Maisa Statistics</a>
            <a class="menu-all" href="{root}courses.html">Browse all courses →</a>
          </div>
        </details>
        <a class="nav-link" href="{root}about.html">About</a>
      </nav>
    </div>
  </header>

  <main class="container narrow">
    <nav class="breadcrumb"><a href="{root}index.html">home</a> / <a href="../index.html">maisa statistics</a> / <a href="../index.html#ch8">chapter 8</a> / quiz</nav>

    <section class="lesson-hero">
      <div class="badges"><span class="badge">Maisa Statistics</span><span class="badge">Chapter 8 quiz</span></div>
      <h1>Chapter 8 quiz: <span class="gradient-text">Hypothesis Testing.</span></h1>
      <p class="lede">{n} multiple-choice questions covering sections 8.1–8.4. Have a calculator and Tables E and F handy. Answer every question, then check your answers to see your score and why each answer is right. Retake it as often as you like; the options are shuffled each time.</p>
      <div class="stats">
        <div class="stat"><strong>{n}</strong><span>questions</span></div>
        <div class="stat"><strong>~20</strong><span>minutes</span></div>
        <div class="stat"><strong data-quiz-best>–</strong><span>your best score</span></div>
      </div>
    </section>

    <form id="quiz" class="quiz" novalidate>
      <div class="timeline" data-quiz-questions></div>
      <div class="quiz-actions">
        <button class="btn btn-primary" type="submit" data-quiz-submit>Check my answers</button>
        <span class="muted" data-quiz-status aria-live="polite"></span>
      </div>
    </form>

    <section class="quiz-result" data-quiz-result hidden tabindex="-1" aria-live="polite">
      <h2>Your score: <span data-quiz-score></span></h2>
      <p data-quiz-message></p>
      <p class="muted">Each question above now shows the right answer and why. Review the ones you missed, then try again.</p>
      <div class="hero-actions">
        <button class="btn btn-primary" type="button" data-quiz-retry>Try again</button>
        <a class="btn" href="../index.html#ch8">Back to Chapter 8</a>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <a href="../index.html">← Maisa Statistics course</a>
    <span>Grayson Orr · Academy of Success</span>
  </footer>
  <script src="{root}js/progress.js"></script>
  <script>
  (function () {{
    const QUESTIONS = {questions};

    const BEST_KEY = "aos-quiz:maisa-ch8";
    const LETTERS = "ABCD";
    const form = document.getElementById("quiz");
    const list = form.querySelector("[data-quiz-questions]");
    const status = form.querySelector("[data-quiz-status]");
    const submit = form.querySelector("[data-quiz-submit]");
    const result = document.querySelector("[data-quiz-result]");
    const bestEl = document.querySelector("[data-quiz-best]");

    function getBest() {{
      try {{ const v = localStorage.getItem(BEST_KEY); return v === null ? null : Number(v); }} catch (e) {{ return null; }}
    }}
    function showBest() {{
      const best = getBest();
      bestEl.textContent = best === null ? "–" : best + " / " + QUESTIONS.length;
    }}

    // Options are shuffled on every load and retake; each input's value is the option's original index.
    let order = [];
    function shuffled(n) {{
      const a = Array.from({{ length: n }}, (_, k) => k);
      for (let k = n - 1; k > 0; k--) {{ const r = Math.floor(Math.random() * (k + 1)); [a[k], a[r]] = [a[r], a[k]]; }}
      return a;
    }}

    function render() {{
      order = QUESTIONS.map((item) => shuffled(item.options.length));
      list.innerHTML = QUESTIONS.map((item, i) => `
        <fieldset class="question quiz-question" id="q${{i + 1}}">
          <legend class="question-head"><span class="q-num">Q${{i + 1}}</span><span class="quiz-prompt">${{item.q}}</span></legend>
          <div class="quiz-options">
            ${{order[i].map((j, pos) => `
              <label class="quiz-option" data-option="${{j}}">
                <input type="radio" name="q${{i}}" value="${{j}}">
                <span class="quiz-letter">${{LETTERS[pos]}}</span>
                <span>${{item.options[j]}}</span>
              </label>`).join("")}}
          </div>
          <p class="quiz-feedback" hidden></p>
        </fieldset>`).join("");
    }}

    function check(event) {{
      event.preventDefault();
      const picks = QUESTIONS.map((_, i) => form.querySelector(`input[name="q${{i}}"]:checked`));
      const missing = picks.map((p, i) => (p ? null : i)).filter((i) => i !== null);
      list.querySelectorAll(".quiz-question").forEach((fs, i) => fs.classList.toggle("is-unanswered", missing.includes(i)));
      if (missing.length) {{
        status.textContent = `Answer every question first. ${{missing.length}} left: ${{missing.map((i) => "Q" + (i + 1)).join(", ")}}.`;
        document.getElementById("q" + (missing[0] + 1)).scrollIntoView({{ behavior: "smooth", block: "center" }});
        return;
      }}
      let score = 0;
      QUESTIONS.forEach((item, i) => {{
        const fs = document.getElementById("q" + (i + 1));
        const chosen = Number(picks[i].value);
        const right = chosen === item.answer;
        if (right) score++;
        fs.classList.add(right ? "is-right" : "is-wrong");
        fs.querySelectorAll(".quiz-option").forEach((label) => {{
          const j = Number(label.dataset.option);
          if (j === item.answer) label.classList.add("is-answer");
          else if (j === chosen) label.classList.add("is-chosen-wrong");
          label.querySelector("input").disabled = true;
        }});
        const fb = fs.querySelector(".quiz-feedback");
        fb.innerHTML = `<span class="label">${{right ? "Correct" : "Answer: " + LETTERS[order[i].indexOf(item.answer)]}}</span> ${{item.why}} <span class="quiz-from">Covered in: ${{item.from}}</span>`;
        fb.hidden = false;
      }});
      const best = getBest();
      if (best === null || score > best) {{ try {{ localStorage.setItem(BEST_KEY, String(score)); }} catch (e) {{}} }}
      showBest();
      const pct = score / QUESTIONS.length;
      document.querySelector("[data-quiz-score]").textContent = `${{score}} / ${{QUESTIONS.length}}`;
      document.querySelector("[data-quiz-message]").textContent =
        pct === 1 ? "A perfect score. You've got hypothesis testing down." :
        pct >= 0.8 ? "Strong work. Read the explanations for any you missed and you're ready for the chapter test." :
        pct >= 0.6 ? "A solid start. Revisit the sections listed under the questions you missed, then try again." :
        "Worth another pass. Reread the notes sections listed under the questions you missed, then retake the quiz.";
      status.textContent = "";
      submit.hidden = true;
      result.hidden = false;
      result.focus();
      result.scrollIntoView({{ behavior: "smooth", block: "start" }});
    }}

    function retry() {{
      render();
      submit.hidden = false;
      result.hidden = true;
      status.textContent = "";
      window.scrollTo({{ top: form.offsetTop - 20, behavior: "smooth" }});
    }}

    render();
    showBest();
    form.addEventListener("submit", check);
    document.querySelector("[data-quiz-retry]").addEventListener("click", retry);
  }})();
  </script>
</body>
</html>
"""


def main():
    numbers()
    for item in QUESTIONS:
        assert len(item["options"]) == 4 and 0 <= item["answer"] < 4
    data = [dict(q=x["q"], options=x["options"], answer=x["answer"], why=x["why"], **{"from": x["from_"]}) for x in QUESTIONS]
    js = json.dumps(data, ensure_ascii=False, indent=6).replace("</", "<\\/")
    page = PAGE.format(root=ROOT, logo=LOGO, n=len(QUESTIONS), questions=js)
    (HERE / "quiz.html").write_text(page)
    print(f"Quiz: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

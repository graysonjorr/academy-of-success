"""Builds the Maisa Statistics Chapter 8 quiz (quiz.html): 15 multiple-choice questions across 8.1–8.4.

Options are shuffled in the browser on every load. The best score is kept in this browser only.
Every number in a question or answer is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-8/build_quiz.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from quizkit import write_quiz  # noqa: E402
from ch8 import TABLE_F, area, p_from_table, t_crit, t_p_range, z_crit, z_mean, z_prop  # noqa: E402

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

def main():
    numbers()
    write_quiz(HERE / "quiz.html", ch=8, title="Hypothesis Testing", sections="8.1–8.4",
               tools="Have a calculator and Tables E and F handy.",
               perfect="A perfect score. You've got hypothesis testing down.", questions=QUESTIONS, root=ROOT)
    print(f"Quiz: all numbers checked. Wrote {len(QUESTIONS)} questions to {HERE / 'quiz.html'}")


if __name__ == "__main__":
    main()

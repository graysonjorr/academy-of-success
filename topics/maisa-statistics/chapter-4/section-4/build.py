"""Builds Maisa Statistics 4.4, Counting Rules: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: the 2019 league sizes and playoff teams.
Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-4/section-4/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch4 import TEAMS19, ans, fact, nCr, nPr, render_section  # noqa: E402

PLAYOFF = TEAMS19[(TEAMS19.DivWin == "Y") | (TEAMS19.WCWin == "Y")]


def numbers():
    assert len(TEAMS19) == 30 and (TEAMS19.lgID == "AL").sum() == 15 and (TEAMS19.lgID == "NL").sum() == 15
    assert len(PLAYOFF) == 10 and (PLAYOFF.lgID == "AL").sum() == 5
    assert 26 ** 3 * 10 ** 3 == 17_576_000 and 26 * 25 * 24 * 10 * 9 * 8 == 11_232_000
    assert fact(9) == 362_880 and fact(0) == 1 and fact(5) == 120
    assert nPr(26, 9) == 1_133_836_704_000
    assert fact(8) // (fact(2) ** 3) == 5040
    assert nCr(13, 5) == 1287 and nPr(13, 5) == 154_440 and nPr(13, 5) // fact(5) == 1287
    assert nCr(30, 2) == 435 and 15 * 15 == 225
    # questions
    assert 4 * 3 * 2 == 24 and 8 * 10 * 10 == 800
    assert 26 ** 3 * 10 ** 4 == 175_760_000 and 26 * 25 * 24 * 10 * 9 * 8 * 7 == 78_624_000
    assert fact(6) == 720 and fact(10) // fact(8) == 90
    assert nPr(12, 3) == 1320 and nCr(12, 5) == 792 and nCr(10, 3) == 120 and nPr(10, 3) == 720
    assert fact(10) // (fact(3) * fact(3) * fact(2)) == 50_400
    assert nCr(15, 5) == 3003 and 3003 ** 2 == 9_018_009
    assert nCr(20, 4) == 4845 and nPr(20, 4) == 116_280


NOTES = """
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#fcr">Counting rule</a><a href="#fact">Factorials</a><a href="#perm">Permutations</a><a href="#repeat">Repeated objects</a><a href="#comb">Combinations</a><a href="#which">Which one?</a>
    </nav>
    <section class="prose">
      <p>Classical probability needs n(E) and n(S): counts of outcomes. When there are too many to list, use counting rules.</p>

      <h2 id="fcr">1. The fundamental counting rule</h2>
      <p>If a sequence of <em>n</em> events can happen in k₁ ways, then k₂ ways, …, then k<sub>n</sub> ways, the total number of possibilities is</p>
      <p class="pull">k₁ · k₂ · k₃ ⋯ k<sub>n</sub></p>
      <ul>
        <li>A license plate with 3 letters then 3 digits, repeats allowed: 26 · 26 · 26 · 10 · 10 · 10 = <strong>17,576,000</strong>.</li>
        <li>No repeats: 26 · 25 · 24 · 10 · 9 · 8 = <strong>11,232,000</strong>. Each choice uses up an option.</li>
      </ul>

      <h2 id="fact">2. Factorials</h2>
      <p>n! (\"n factorial\") is the product of all whole numbers from n down to 1: 5! = 5 · 4 · 3 · 2 · 1 = 120. By definition, <strong>0! = 1</strong>.</p>
      <p>n! counts the ways to arrange n different objects in order. A manager can arrange 9 starting players into a batting order in 9! = <strong>362,880</strong> ways.</p>

      <h2 id="perm">3. Permutations: order matters</h2>
      <p>A <strong>permutation</strong> is an arrangement of objects <strong>in a specific order</strong>. The number of ways to arrange <em>r</em> objects chosen from <em>n</em> different objects is</p>
      <p class="pull">ₙPᵣ = n! ÷ (n − r)!</p>
      <p>From a 26-man roster, the number of possible batting orders (choose 9, in order) is ₂₆P₉ = 26! ÷ 17! = <strong>1,133,836,704,000</strong>, over a trillion.</p>

      <h2 id="repeat">4. Permutations with repeated objects</h2>
      <p>If some of the n objects are identical (n₁ of one kind, n₂ of another, …), swapping identical objects doesn't create a new arrangement. Divide out those swaps:</p>
      <p class="pull">n! ÷ (n₁! · n₂! ⋯ n<sub>k</sub>!)</p>
      <p>Arrangements of the letters in BASEBALL (B, A and L twice each; S and E once): 8! ÷ (2! · 2! · 2!) = 40,320 ÷ 8 = <strong>5,040</strong>.</p>

      <h2 id="comb">5. Combinations: order doesn't matter</h2>
      <p>A <strong>combination</strong> is a selection where <strong>order doesn't matter</strong>. The number of ways to choose r objects from n is</p>
      <p class="pull">ₙCᵣ = n! ÷ [(n − r)! · r!]</p>
      <ul>
        <li>Choosing 5 starting pitchers from a staff of 13 (no order): ₁₃C₅ = <strong>1,287</strong> ways.</li>
        <li>If order matters (1st starter, 2nd starter, …): ₁₃P₅ = 154,440. Each group of 5 can be ordered 5! = 120 ways, and 154,440 ÷ 120 = 1,287.</li>
        <li><strong>Real data.</strong> In 2019 there were 30 teams, so there were ₃₀C₂ = <strong>435</strong> possible pairs of opponents.</li>
      </ul>

      <h2 id="which">6. Which rule?</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Situation</th><th>Use</th></tr></thead>
          <tbody>
            <tr><td>A sequence of separate choices</td><td>Fundamental counting rule</td></tr>
            <tr><td>Arranging all n objects</td><td>n!</td></tr>
            <tr><td>Choosing r of n, order matters (ranks, positions, schedules)</td><td>ₙPᵣ</td></tr>
            <tr><td>Arranging objects with repeats (letters of a word)</td><td>n! ÷ (n₁! n₂! ⋯)</td></tr>
            <tr><td>Choosing r of n, order doesn't matter (committees, hands, groups)</td><td>ₙCᵣ</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note"><span class="label">TI-84</span> <code>MATH</code> → <code>PRB</code>: <code>2:nPr</code>, <code>3:nCr</code>, <code>4:!</code>. Type n first: <code>13</code> <code>nCr</code> <code>5</code> <code>ENTER</code> gives 1287.</p>
    </section>
"""



QUESTIONS = [
    {
        "title": "The fundamental counting rule",
        "concept": "Multiply the number of choices at each step.",
        "task": "<p>(a) You have 4 shirts, 3 pairs of pants and 2 pairs of shoes. How many outfits? (b) A three-digit code can't start with 0 or 1. How many codes are possible?</p>",
        "check": "(b) is 800.",
        "hint": "(b): 8 choices for the first digit, 10 for each of the others.",
        "solution": ans("(a) 4 · 3 · 2 = <strong>24</strong>. (b) 8 · 10 · 10 = <strong>800</strong>."),
    },
    {
        "title": "License plates",
        "concept": "Without repeats, the number of choices drops at each step.",
        "task": "<p>A plate has 3 letters followed by 4 digits. How many plates are possible (a) with repeats allowed, (b) with no letter or digit repeated?</p>",
        "check": "(b) is less than half of (a).",
        "hint": "(b): 26 · 25 · 24 · 10 · 9 · 8 · 7.",
        "solution": ans("(a) 26³ · 10⁴ = <strong>175,760,000</strong>. (b) 26 · 25 · 24 · 10 · 9 · 8 · 7 = <strong>78,624,000</strong>."),
    },
    {
        "title": "Factorials",
        "concept": "n! = n(n − 1)⋯1, and 0! = 1.",
        "task": "<p>Evaluate (a) 6!, (b) 10! ÷ 8!, (c) 0!. (d) How many ways can 5 books be arranged on a shelf?</p>",
        "check": "(b) is 90.",
        "hint": "10! ÷ 8! = 10 · 9: everything else cancels.",
        "solution": ans("(a) <strong>720</strong>. (b) 10 · 9 = <strong>90</strong>. (c) <strong>1</strong>. (d) 5! = <strong>120</strong>."),
    },
    {
        "title": "Permutations",
        "concept": "ₙPᵣ = n! ÷ (n − r)! when order matters.",
        "task": "<p>(a) A club of 12 members elects a president, vice president and treasurer. How many ways? (b) In how many ways can 10 runners finish 1st, 2nd and 3rd?</p>",
        "check": "(a) is more than 1,000.",
        "hint": "Different offices, so order matters.",
        "solution": ans("(a) ₁₂P₃ = 12 · 11 · 10 = <strong>1,320</strong>. (b) ₁₀P₃ = 10 · 9 · 8 = <strong>720</strong>."),
    },
    {
        "title": "Combinations",
        "concept": "ₙCᵣ = n! ÷ [(n − r)! r!] when order doesn't matter.",
        "task": "<p>(a) A coach chooses 5 starters from a 12-player basketball team. How many ways? (b) A student chooses 3 of 10 books to read over the summer. How many ways?</p>",
        "check": "(a) is 792.",
        "hint": "A group of starters has no order.",
        "solution": ans("(a) ₁₂C₅ = <strong>792</strong>. (b) ₁₀C₃ = <strong>120</strong>."),
    },
    {
        "title": "Permutation or combination?",
        "concept": "Ask: does rearranging the chosen items give a different result?",
        "task": """<ol type="a">
            <li>Choosing 4 people from 20 to be on a committee</li>
            <li>Assigning 4 of 20 people to be chair, secretary, treasurer and historian</li>
            <li>Choosing 6 lottery numbers from 1 to 49</li>
            <li>Picking the first-, second- and third-place winners of a science fair</li>
          </ol>""",
        "check": "Two of each.",
        "hint": "Committee members are interchangeable; officers aren't.",
        "solution": ans(
            "(a) Combination: ₂₀C₄ = 4,845. (b) Permutation: ₂₀P₄ = 116,280.",
            "(c) Combination: the order the numbers are drawn doesn't matter. (d) Permutation: places are ordered."),
    },
    {
        "title": "Repeated letters",
        "concept": "Divide n! by the factorial of each repeat count.",
        "task": "<p>How many different arrangements are there of the letters in (a) BASEBALL, (b) STATISTICS?</p>",
        "check": "(b) is about ten times (a).",
        "hint": "STATISTICS: S ×3, T ×3, I ×2, A ×1, C ×1.",
        "solution": ans(
            "(a) 8! ÷ (2! 2! 2!) = <strong>5,040</strong>.",
            "(b) 10! ÷ (3! 3! 2!) = 3,628,800 ÷ 72 = <strong>50,400</strong>."),
    },
    {
        "title": "Real data: playoff fields",
        "concept": "Counting rules combine: count each part, then multiply.",
        "task": "<p>In 2019, each league had 15 teams and 5 of them made the playoffs. (a) How many different sets of 5 playoff teams could one league have? (b) How many different 10-team playoff fields (5 from each league)? (c) How many possible World Series matchups (one AL team vs one NL team)?</p>",
        "check": "(b) is over 9 million.",
        "hint": "(b): multiply the answer to (a) by itself.",
        "solution": ans(
            "(a) ₁₅C₅ = <strong>3,003</strong>: the playoff teams are a group, not an order.",
            "(b) 3,003 × 3,003 = <strong>9,018,009</strong>, by the fundamental counting rule.",
            "(c) 15 × 15 = <strong>225</strong>."),
    },
]

LEDE = ("Count outcomes without listing them: the fundamental counting rule, factorials, permutations (with and without "
        "repeated objects) and combinations, and how to tell which to use. With baseball examples from batting orders to playoff fields.")


def main():
    numbers()
    render_section(HERE, 4, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="35–45")


if __name__ == "__main__":
    main()

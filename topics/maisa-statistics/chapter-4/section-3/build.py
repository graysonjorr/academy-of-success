"""Builds Maisa Statistics 4.3, The Multiplication Rules and Conditional Probability: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: batting × throwing hand and birth country × batting hand
for the players who debuted in 2010–2019, and the 2019 Astros' record. Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-4/section-3/build.py
"""
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch4 import BT, OB, TEAMS19, ans, d3, figure, frac, plt, render_section, save, table_html, tree  # noqa: E402

IMG = HERE / "img"
ASTROS = TEAMS19.set_index("name").loc["Houston Astros"]
PW = F(int(ASTROS.W), int(ASTROS.W + ASTROS.L))


def numbers():
    assert (int(ASTROS.W), int(ASTROS.L)) == (107, 55) and d3(PW) == "0.660" and d3(1 - PW) == "0.340"
    assert d3(1 - (1 - PW) ** 3) == "0.961" and d3((1 - PW) ** 3) == "0.039" and d3(PW ** 3) == "0.288"
    assert F(4, 52) * F(3, 51) == F(1, 221) and f"{float(F(1, 221)):.4f}" == "0.0045"
    assert F(4, 52) * F(4, 52) == F(1, 169)
    # conditional, real
    assert d3(F(416, 505)) == "0.824" and d3(F(688, 2393)) == "0.288" and d3(F(416, 688)) == "0.605"
    assert d3(F(416, 2393)) == "0.174" and d3(F(505, 2393)) == "0.211"
    assert d3(F(1487, 1888)) == "0.788" and d3(F(1569, 2393)) == "0.656"
    assert d3(F(546, 1719)) == "0.318" and d3(F(143, 675)) == "0.212" and d3(F(689, 2394)) == "0.288"
    assert d3(F(70, 675)) == "0.104" and d3(F(66, 1719)) == "0.038"
    # Q2
    assert F(1, 2) ** 3 == F(1, 8) and F(1, 6) ** 3 == F(1, 216) and f"{1 / 216:.4f}" == "0.0046"
    # Q3
    assert F(5, 8) * F(4, 7) == F(5, 14) and d3(F(5, 14)) == "0.357" and d3(F(25, 64)) == "0.391"
    assert 2 * F(5, 8) * F(3, 7) == F(15, 28) and d3(F(15, 28)) == "0.536"
    # Q6
    assert 1 - F(1, 2) ** 4 == F(15, 16) and round(1 - .98 ** 10, 3) == 0.183 and round(.98 ** 10, 3) == 0.817
    # Q7
    assert round(.1 / .4, 2) == .25 and round(.5 * .3, 2) == .15
    # Q8 Bayes
    pos = .01 * .95 + .99 * .10
    assert round(pos, 4) == .1085 and round(.0095 / pos, 3) == 0.088 and round(.99 * .10, 3) == .099


def fig_astros():
    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    tree(ax, 3, labels=("W", "L"), probs=[("0.66", "0.34")] * 3,
         leaf_text=lambda p: f"{p}   {float(PW ** p.count('W') * (1 - PW) ** p.count('L')):.3f}")
    save(fig, IMG / "astros.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#indep">Independent events</a><a href="#rule1">Multiplication rule 1</a><a href="#rule2">Multiplication rule 2</a><a href="#cond">Conditional probability</a><a href="#test">Testing independence</a><a href="#atleast">At least one</a>
    </nav>
    <section class="prose">
      <p>This section answers questions about <strong>"A and B"</strong>: the probability that both events happen.</p>

      <h2 id="indep">1. Independent and dependent events</h2>
      <p>Two events are <strong>independent</strong> if one happening doesn't change the probability of the other. Otherwise they're <strong>dependent</strong>.</p>
      <ul>
        <li>Flipping a coin and rolling a die: independent.</li>
        <li>Drawing two cards <strong>with replacement</strong> (put the first back and reshuffle): independent. <strong>Without replacement</strong>: dependent, because the deck has changed.</li>
        <li>Being tall and playing basketball: dependent.</li>
      </ul>

      <h2 id="rule1">2. Multiplication rule 1: independent events</h2>
      <p class="pull">If A and B are independent: P(A and B) = P(A) · P(B)</p>
      <p>P(heads and a 6) = 1/2 · 1/6 = 1/12. Two cards with replacement, both aces: 4/52 · 4/52 = 1/169.</p>
      <p><strong>Example (real data).</strong> The 2019 Astros won 107 of 162 games, so P(win) = 0.660. <em>If</em> games are independent (a reasonable approximation), P(winning 3 in a row) = 0.660³ = <strong>0.288</strong>. A tree diagram shows every outcome of three games; multiply along the branches:</p>
      {figure("astros.png", "Tree diagram of three games with branches W at 0.66 and L at 0.34, ending in eight outcomes from WWW, probability 0.288, to LLL, probability 0.039.", "Probabilities from the Astros' 2019 record (107–55), assuming independent games.")}

      <h2 id="rule2">3. Multiplication rule 2: dependent events</h2>
      <p>When the first event changes the probabilities for the second, use the probability of B <em>given that A has happened</em>, written <strong>P(B | A)</strong>:</p>
      <p class="pull">P(A and B) = P(A) · P(B | A)</p>
      <p>Two cards <strong>without</strong> replacement, both aces: P(first ace) = 4/52; given that, 3 aces remain among 51 cards, so P(second ace | first ace) = 3/51. P(both aces) = 4/52 · 3/51 = <strong>1/221</strong> ≈ 0.0045.</p>

      <h2 id="cond">4. Conditional probability</h2>
      <p>Rearranging rule 2 gives the formula for a conditional probability:</p>
      <p class="pull">P(B | A) = P(A and B) ÷ P(A)</p>
      <p>With a contingency table it's even simpler: <strong>restrict to the row or column of the condition</strong>, then divide.</p>
      {table_html(BT, "Bats", "Throws")}
      <p><strong>Example (real data).</strong> P(bats left | throws left): look only at the 505 players who throw left. 416 of them bat left, so P = 416 ÷ 505 = <strong>0.824</strong>. By the formula: (416/2,393) ÷ (505/2,393) = 0.174 ÷ 0.211 = 0.824.</p>
      <p class="note"><span class="label">Watch out</span> P(B | A) and P(A | B) are different. P(throws left | bats left) = 416 ÷ 688 = 0.605: a lefty hitter is less likely to be a lefty thrower than the other way round.</p>

      <h2 id="test">5. Testing for independence</h2>
      <p>A and B are independent exactly when <strong>P(B | A) = P(B)</strong>: knowing A happened doesn't change B's probability.</p>
      <p>For a random player: P(bats left) = 688 ÷ 2,393 = 0.288, but P(bats left | throws left) = 0.824. Knowing a player throws left nearly triples the chance he bats left, so batting hand and throwing hand are strongly <strong>dependent</strong>. (In real data, \"exactly equal\" won't happen; look for a clear difference.)</p>

      <h2 id="atleast">6. \"At least one\"</h2>
      <p>The complement of \"at least one\" is \"none\", which is usually much easier to find:</p>
      <p class="pull">P(at least one) = 1 − P(none)</p>
      <p>P(the Astros win at least one of 3 games) = 1 − P(lose all 3) = 1 − 0.340³ = 1 − 0.039 = <strong>0.961</strong>.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Independent or dependent?",
        "concept": "Independent: one event doesn't change the other's probability.",
        "task": """<ol type="a">
            <li>Rolling a 5 on a die, then rolling a 5 again</li>
            <li>Drawing a red marble, then (without putting it back) drawing another red marble</li>
            <li>It rains in your town; you carry an umbrella</li>
            <li>Your birthday is in March; your neighbor's birthday is in March</li>
          </ol>""",
        "check": "Two are independent.",
        "hint": "Does the first event change the chances of the second?",
        "solution": ans(
            "(a) Independent. (b) Dependent: one fewer red marble remains.",
            "(c) Dependent: rain makes an umbrella more likely. (d) Independent (for unrelated people)."),
    },
    {
        "title": "Multiplication rule 1",
        "concept": "For independent events, multiply.",
        "task": "<p>Find (a) P(3 heads in 3 coin tosses), (b) P(three 6s in three rolls of a die), (c) P(a head, then a 4) on one coin toss and one die roll.</p>",
        "check": "(b) is less than 0.005.",
        "hint": "(1/2)³.",
        "solution": ans(
            "(a) (1/2)³ = <strong>1/8</strong>. (b) (1/6)³ = <strong>1/216</strong> ≈ 0.0046. (c) 1/2 · 1/6 = <strong>1/12</strong>."),
    },
    {
        "title": "With and without replacement",
        "concept": "Without replacement, the second probability depends on what happened first.",
        "task": "<p>A bag has 5 red and 3 blue marbles. Two are drawn. Find P(both red) (a) with replacement and (b) without. (c) Without replacement, find P(one of each color).</p>",
        "check": "(b) is smaller than (a).",
        "hint": "Without replacement, the second draw is from 7 marbles.",
        "solution": ans(
            "(a) 5/8 · 5/8 = 25/64 ≈ <strong>0.391</strong>.",
            "(b) 5/8 · 4/7 = 20/56 = 5/14 ≈ <strong>0.357</strong>.",
            "(c) Red then blue or blue then red: 5/8 · 3/7 + 3/8 · 5/7 = 30/56 = 15/28 ≈ <strong>0.536</strong>."),
    },
    {
        "title": "Real data: conditional probability from a table",
        "concept": "P(B | A): restrict to the A row or column, then divide.",
        "task": "<p>Use the bats × throws table in the notes. Find (a) P(throws left | bats left), (b) P(bats right | throws right), (c) P(bats right). (d) Compare (b) and (c).</p>",
        "check": "(b) is bigger than (c).",
        "hint": "(a): 416 out of the 688 left-handed batters.",
        "solution": ans(
            "(a) 416 ÷ 688 = <strong>0.605</strong>.",
            "(b) 1,487 ÷ 1,888 = <strong>0.788</strong>. (c) 1,569 ÷ 2,393 = <strong>0.656</strong>.",
            "(d) Knowing a player throws right raises the chance he bats right from 0.656 to 0.788: dependent events."),
    },
    {
        "title": "Real data: are birthplace and batting hand independent?",
        "concept": "Independent if P(B | A) = P(B).",
        "data": "<p class=\"muted\">Birth country × batting hand, 2,394 players who debuted in 2010–2019:</p>\n          " + table_html(OB, "Born in", "Bats"),
        "task": "<p>Find P(bats left), P(bats left | born in the USA) and P(bats left | born elsewhere). Are birthplace and batting left independent? Then compare P(switch-hitter | born elsewhere) with P(switch-hitter | USA).</p>",
        "check": "US-born players bat left more often than players born elsewhere.",
        "hint": "546 of the 1,719 US-born players bat left.",
        "solution": ans(
            "P(L) = 689 ÷ 2,394 = 0.288. P(L | USA) = 546 ÷ 1,719 = <strong>0.318</strong>. P(L | elsewhere) = 143 ÷ 675 = <strong>0.212</strong>.",
            "The conditional probabilities clearly differ from each other and from 0.288, so the events are <strong>dependent</strong>.",
            "Switch-hitters: 70 ÷ 675 = <strong>0.104</strong> for players born elsewhere vs 66 ÷ 1,719 = <strong>0.038</strong> for US-born players, nearly three times as likely."),
    },
    {
        "title": "At least one",
        "concept": "P(at least one) = 1 − P(none).",
        "task": "<p>(a) Four coins are tossed. Find P(at least one head). (b) A factory's parts are defective 2% of the time, independently. Ten parts are chosen. Find P(at least one defective).</p>",
        "check": "(b) is under 0.2.",
        "hint": "P(no defective in 10) = 0.98¹⁰.",
        "solution": ans(
            "(a) 1 − (1/2)⁴ = 1 − 1/16 = <strong>15/16</strong>.",
            "(b) 1 − 0.98¹⁰ = 1 − 0.817 = <strong>0.183</strong>."),
    },
    {
        "title": "Use the formulas",
        "concept": "P(B | A) = P(A and B) ÷ P(A) and P(A and B) = P(A) · P(B | A).",
        "task": "<p>(a) P(A) = 0.4 and P(A and B) = 0.1. Find P(B | A). (b) 50% of a school's students take Spanish, and 30% of the Spanish students are in the band. Find P(a random student takes Spanish and is in the band).</p>",
        "check": "Both answers are under 0.3.",
        "hint": "(b): P(Spanish) · P(band | Spanish).",
        "solution": ans(
            "(a) 0.1 ÷ 0.4 = <strong>0.25</strong>.",
            "(b) 0.50 × 0.30 = <strong>0.15</strong>."),
    },
    {
        "title": "A medical test",
        "concept": "P(disease | positive test) can be surprisingly small when the disease is rare.",
        "task": "<p>1% of people have a disease. A test is positive for 95% of people who have it, and (falsely) for 10% of people who don't. A person tests positive. (a) Find P(positive). (b) Find P(has the disease | positive).</p>",
        "check": "(b) is below 0.1.",
        "hint": "P(positive) = P(disease and positive) + P(no disease and positive) = 0.01(0.95) + 0.99(0.10).",
        "solution": ans(
            "(a) 0.0095 + 0.099 = <strong>0.1085</strong>.",
            "(b) P(D | +) = P(D and +) ÷ P(+) = 0.0095 ÷ 0.1085 = <strong>0.088</strong>.",
            "Fewer than 1 in 11 people who test positive have the disease. The disease is so rare that false positives (from the 99% who are healthy) far outnumber true positives. This kind of reasoning is called <strong>Bayes' theorem</strong>."),
    },
]

LEDE = ("\"A and B\": independent and dependent events, the two multiplication rules, conditional probability, testing for "
        "independence and \"at least one.\" With real data: does throwing left-handed make a player more likely to bat left?")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_astros()
    render_section(HERE, 3, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="45–55")


if __name__ == "__main__":
    main()

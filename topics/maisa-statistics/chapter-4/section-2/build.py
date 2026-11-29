"""Builds Maisa Statistics 4.2, The Addition Rules for Probability: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: batting hand × throwing hand, and birth country ×
batting hand, for the players who debuted in 2010–2019. Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-4/section-2/build.py
"""
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch4 import BT, OB, SWITCH_PITCHERS, ans, d3, figure, plt, render_section, save, table_html, venn  # noqa: E402

IMG = HERE / "img"
N_BT = sum(sum(r.values()) for r in BT.values())
N_OB = sum(sum(r.values()) for r in OB.values())
BATS_L = sum(BT["L"].values())
THROWS_L = sum(BT[r]["L"] for r in BT)


def numbers():
    assert BT == {"R": {"R": 1487, "L": 82}, "L": {"R": 272, "L": 416}, "B": {"R": 129, "L": 7}}
    assert N_BT == 2393 and BATS_L == 688 and THROWS_L == 505
    sp = SWITCH_PITCHERS.iloc[0]
    assert len(SWITCH_PITCHERS) == 1 and (sp.nameFirst, sp.nameLast, sp.bats, int(sp.debut_year)) == ("Pat", "Venditte", "L", 2015)
    assert 688 + 505 - 416 == 777 and d3(F(777, 2393)) == "0.325" and 2393 - 777 == 1616
    assert 272 == BT["L"]["R"] and 82 + 7 == 89
    assert 136 + 505 - 7 == 634 and d3(F(634, 2393)) == "0.265"
    assert 1569 + 688 == 2257 and d3(F(2257, 2393)) == "0.943"
    assert OB == {"USA": {"R": 1107, "L": 546, "B": 66}, "Other": {"R": 462, "L": 143, "B": 70}} and N_OB == 2394
    assert 1719 + 689 - 546 == 1862 and d3(F(1862, 2394)) == "0.778"
    assert 675 + 136 - 70 == 741 and d3(F(741, 2394)) == "0.310"
    assert d3(F(546, 2394)) == "0.228"
    assert 1569 + 1888 - 1487 == 1970 and d3(F(1970, 2393)) == "0.823"
    assert [d3(F(k, 2393)) for k in (688, 505, 416, 1569, 1888)] == ["0.288", "0.211", "0.174", "0.656", "0.789"]
    assert round(0.656 + 0.789, 3) == 1.445
    # Q2–Q3
    assert F(1 + 3, 6) == F(2, 3) and F(3 + 3 - 1, 6) == F(5, 6)
    assert F(4 + 13 - 1, 52) == F(4, 13) and F(26 + 12 - 6, 52) == F(8, 13) and d3(F(8, 13)) == "0.615"
    # Q6 survey
    assert 120 + 80 - 45 == 155 and F(155, 200) == F(31, 40) and 200 - 155 == 45 and 120 - 45 == 75 and 80 - 45 == 35
    # Q7 blood types
    assert round(.40 + .11, 2) == .51 and round(1 - .45, 2) == .55


def fig_venn_real():
    fig, ax = plt.subplots(figsize=(8, 3.0))
    venn(ax, 272, 416, 89, "Bats left (688)", "Throws left (505)", outside="1,616")
    save(fig, IMG / "venn.png")


def fig_venn_survey():
    fig, ax = plt.subplots(figsize=(8, 3.0))
    venn(ax, 75, 45, 35, "Plays a sport (120)", "Plays an instrument (80)", outside="45")
    save(fig, IMG / "survey.png")


NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#me">Mutually exclusive</a><a href="#rule1">Addition rule 1</a><a href="#rule2">Addition rule 2</a><a href="#table">Contingency tables</a>
    </nav>
    <section class="prose">
      <p>This section answers questions about <strong>"A or B"</strong>: the probability that at least one of two events happens.</p>

      <h2 id="me">1. Mutually exclusive events</h2>
      <p>Two events are <strong>mutually exclusive</strong> (disjoint) if they <strong>can't happen at the same time</strong>: they have no outcomes in common.</p>
      <ul>
        <li>Rolling a 2 and rolling a 5 on one die: mutually exclusive.</li>
        <li>Rolling an even number and rolling a number less than 4: <em>not</em> mutually exclusive; 2 is both.</li>
        <li>Drawing a king and drawing a heart: not mutually exclusive; the king of hearts is both.</li>
      </ul>

      <h2 id="rule1">2. Addition rule 1: mutually exclusive events</h2>
      <p class="pull">If A and B are mutually exclusive: P(A or B) = P(A) + P(B)</p>
      <p>P(rolling a 2 or a 5) = 1/6 + 1/6 = <strong>1/3</strong>. The rule extends to any number of mutually exclusive events: just add.</p>

      <h2 id="rule2">3. Addition rule 2: any two events</h2>
      <p>If A and B can happen together, adding P(A) + P(B) counts the outcomes in both <strong>twice</strong>. Subtract them once:</p>
      <p class="pull">P(A or B) = P(A) + P(B) − P(A and B)</p>
      <p>P(king or heart) = 4/52 + 13/52 − 1/52 = 16/52 = <strong>4/13</strong>. (The king of hearts was in both counts.)</p>
      <p>Rule 2 always works: for mutually exclusive events P(A and B) = 0 and it turns into rule 1.</p>
      <p>A <strong>Venn diagram</strong> makes the overlap visible: each event is a circle, and outcomes in both go in the overlap.</p>

      <h2 id="table">4. Contingency tables (real data)</h2>
      <p>Batting hand and throwing hand for 2,393 players who debuted in the majors from 2010 to 2019 (Lahman Baseball Database):</p>
      {table_html(BT, "Bats", "Throws")}
      <p class="muted">One more player debuted in that decade: Pat Venditte (2015), who could pitch with either hand. With no column for him, he's left out of this table.</p>
      {figure("venn.png", "Venn diagram: 272 players bat left only, 416 bat and throw left, 89 throw left only, and 1,616 do neither.", "The same data as a Venn diagram.")}
      <p>A player is picked at random. Find P(bats left <strong>or</strong> throws left).</p>
      <ul>
        <li>P(bats left) = 688/2,393, P(throws left) = 505/2,393, P(both) = 416/2,393.</li>
        <li>P(bats L or throws L) = (688 + 505 − 416) ÷ 2,393 = 777 ÷ 2,393 = <strong>0.325</strong>.</li>
      </ul>
      <p>Adding 688 + 505 without subtracting would count the 416 lefty-lefty players twice. Check with the Venn diagram: 272 + 416 + 89 = 777.</p>
      <p>Batting right, left and both are mutually exclusive (rows of the table), so P(bats right or bats left) = (1,569 + 688) ÷ 2,393 = <strong>0.943</strong> by rule 1.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Mutually exclusive or not?",
        "concept": "Mutually exclusive events can't happen together.",
        "task": """<ol type="a">
            <li>Drawing a queen; drawing a club (one card)</li>
            <li>A student is a sophomore; the same student is a junior</li>
            <li>Rolling an odd number; rolling a 6</li>
            <li>A driver is over 65; the driver has a speeding ticket</li>
          </ol>""",
        "check": "Two pairs are mutually exclusive.",
        "hint": "Can both happen to the same card, student, roll or driver?",
        "solution": ans(
            "(a) Not: the queen of clubs. (b) <strong>Mutually exclusive</strong>: one class at a time.",
            "(c) <strong>Mutually exclusive</strong>: 6 isn't odd. (d) Not: an older driver can have a ticket."),
    },
    {
        "title": "One die",
        "concept": "Rule 1 if the events can't overlap; rule 2 if they can.",
        "task": "<p>A die is rolled. Find (a) P(2 or an odd number), (b) P(even or less than 4).</p>",
        "check": "One answer uses subtraction.",
        "hint": "In (b), 2 is both even and less than 4.",
        "solution": ans(
            "(a) Mutually exclusive: 1/6 + 3/6 = <strong>2/3</strong>.",
            "(b) Not mutually exclusive: 3/6 + 3/6 − 1/6 = <strong>5/6</strong>. (Check: {1, 2, 3, 4, 6} is 5 outcomes.)"),
    },
    {
        "title": "Cards",
        "concept": "P(A or B) = P(A) + P(B) − P(A and B).",
        "task": "<p>One card is drawn. Find (a) P(king or heart), (b) P(red card or face card).</p>",
        "check": "(b) is just over 0.6.",
        "hint": "There are 6 red face cards.",
        "solution": ans(
            "(a) 4/52 + 13/52 − 1/52 = 16/52 = <strong>4/13</strong>.",
            "(b) 26/52 + 12/52 − 6/52 = 32/52 = <strong>8/13</strong> ≈ 0.615."),
    },
    {
        "title": "Real data: switch-hitters and lefty throwers",
        "concept": "Read the counts from the contingency table, then apply the rule.",
        "task": "<p>Use the bats × throws table in the notes. A player is chosen at random. Find (a) P(switch-hitter or throws left), (b) P(bats right or throws right). (c) Are \"bats right\" and \"throws left\" mutually exclusive?</p>",
        "check": "(a) is about 0.27.",
        "hint": "Switch-hitters: 136. Throw left: 505. Both: 7.",
        "solution": ans(
            "(a) (136 + 505 − 7) ÷ 2,393 = 634 ÷ 2,393 = <strong>0.265</strong>.",
            "(b) (1,569 + 1,888 − 1,487) ÷ 2,393 = 1,970 ÷ 2,393 = <strong>0.823</strong>.",
            "(c) No: 82 players bat right and throw left."),
    },
    {
        "title": "Real data: country and batting hand",
        "concept": "Same rules, a different table.",
        "data": "<p class=\"muted\">Birth country × batting hand for all 2,394 players who debuted in 2010–2019:</p>\n          " + table_html(OB, "Born in", "Bats"),
        "task": "<p>A player is chosen at random. Find (a) P(born in the USA and bats left), (b) P(born in the USA or bats left), (c) P(born outside the USA or a switch-hitter).</p>",
        "check": "(b) is about 0.78.",
        "hint": "USA: 1,719. Bats left: 689. Both: 546.",
        "solution": ans(
            "(a) 546 ÷ 2,394 = <strong>0.228</strong>.",
            "(b) (1,719 + 689 − 546) ÷ 2,394 = 1,862 ÷ 2,394 = <strong>0.778</strong>.",
            "(c) (675 + 136 − 70) ÷ 2,394 = 741 ÷ 2,394 = <strong>0.310</strong>."),
    },
    {
        "title": "A survey Venn diagram",
        "concept": "Fill in the overlap first, then the rest of each circle.",
        "task": "<p>Of 200 students, 120 play a sport, 80 play an instrument, and 45 do both. Draw a Venn diagram. A student is chosen at random. Find P(sport or instrument) and P(neither).</p>",
        "check": "The two answers add to 1.",
        "hint": "Sport only: 120 − 45.",
        "solution": ans(
            figure("survey.png", "Venn diagram: 75 sport only, 45 both, 35 instrument only, 45 neither.", ""),
            "P(sport or instrument) = (120 + 80 − 45) ÷ 200 = 155 ÷ 200 = <strong>0.775</strong>.",
            "P(neither) = 1 − 0.775 = <strong>0.225</strong> (45 students)."),
    },
    {
        "title": "Three or more mutually exclusive events",
        "concept": "For mutually exclusive events, just add.",
        "task": "<p>At a blood drive, donors' types were O: 45%, A: 40%, B: 11%, AB: 4%. A donor is picked at random. Find (a) P(type A or B), (b) P(not type O), (c) P(O, A, B or AB).</p>",
        "check": "One answer is 1.",
        "hint": "Each donor has exactly one blood type.",
        "solution": ans(
            "(a) 0.40 + 0.11 = <strong>0.51</strong>. (b) 1 − 0.45 = <strong>0.55</strong> (or 0.40 + 0.11 + 0.04).",
            "(c) <strong>1</strong>: every donor has one of the four types."),
    },
    {
        "title": "Spot the mistake",
        "concept": "Adding probabilities of events that overlap double-counts the overlap.",
        "task": "<p>A student says: \"P(bats left) = 0.288 and P(throws left) = 0.211, so P(bats left or throws left) = 0.499.\" (Use the 2,393-player table.) What did the student do wrong? What's the right answer? Could this mistake ever give a probability above 1?</p>",
        "check": "The right answer is smaller than the student's.",
        "hint": "416 players are in both groups.",
        "solution": ans(
            "The events aren't mutually exclusive, so rule 1 doesn't apply. The 416 players who bat and throw left were counted twice.",
            "Correct: 0.288 + 0.211 − 0.174 = <strong>0.325</strong> (777 ÷ 2,393).",
            "Yes: for two big overlapping events, like P(bats right) = 0.656 and P(throws right) = 0.789, wrongly adding gives 1.445, an impossible probability."),
    },
]

LEDE = ("\"A or B\": mutually exclusive events, the two addition rules, Venn diagrams and contingency tables. "
        "With real data on how a decade of new MLB players bat and throw.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_venn_real()
    fig_venn_survey()
    render_section(HERE, 2, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="35–45")


if __name__ == "__main__":
    main()

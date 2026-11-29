"""Builds Maisa Statistics 1.3, Data Collection and Sampling Techniques: notes + 8 practice questions.

The population for every sampling example is the 30 MLB teams of 2019 (Lahman Baseball Database,
data/lahman/Teams.csv), numbered 1–30 alphabetically. Random choices use fixed seeds; every selection and
number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-1/section-3/build.py
"""
import random
import sys
from pathlib import Path

from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch1 import (BLUE, DIV_NAME, DIVISIONS, GRAY, INK, MUTED, SURFACE, TEAMS19, ans, figure, plt,  # noqa: E402
                 render_section, save, short, team_list_html)

IMG = HERE / "img"
T = TEAMS19

SIMPLE = list(T.sample(6, random_state=1).index)                     # same 6 teams as 1.1 Q6
SYSTEMATIC = list(range(4, 31, 6))                                    # k = 30/5 = 6, random start 4
STRAT_AL = list(T[T.lgID == "AL"].sample(3, random_state=0).index)
STRAT_NL = list(T[T.lgID == "NL"].sample(3, random_state=0).index)
CLUSTER_DIV = random.Random(5).choice(DIVISIONS)
CLUSTER = list(T[(T.lgID == CLUSTER_DIV[0]) & (T.divID == CLUSTER_DIV[1])].index)
Q2 = list(range(3, 31, 5))                                            # k = 30/6 = 5, start 3
DIGITS = "73 18 05 41 18 92 27 30 64 09"                              # Q8 random-number line


def names(ks):
    return [short(T.loc[k, "name"]) for k in ks]


def from_digits(line, n, top=30):
    picked = []
    for tok in line.split():
        k = int(tok)
        if 1 <= k <= top and k not in picked:
            picked.append(k)
        if len(picked) == n:
            break
    return picked


DIV_MEANS = {DIV_NAME[d]: T[(T.lgID == d[0]) & (T.divID == d[1])].W.mean() for d in DIVISIONS}


def numbers():
    assert SIMPLE == [18, 22, 11, 20, 15, 21] and names(SIMPLE) == ["Mets", "Pirates", "Astros", "Athletics", "Marlins", "Phillies"]
    assert names(SYSTEMATIC) == ["Red Sox", "Tigers", "Brewers", "Pirates", "Rangers"]
    assert names(STRAT_AL) == ["Red Sox", "Royals", "Twins"] and names(STRAT_NL) == ["Braves", "Marlins", "Mets"]
    assert DIV_NAME[CLUSTER_DIV] == "NL Central" and names(CLUSTER) == ["Cubs", "Reds", "Brewers", "Pirates", "Cardinals"]
    assert round(T.loc[CLUSTER].W.mean(), 1) == 81.6 and round(T.W.mean(), 1) == 81.0
    assert (T.lgID == "AL").sum() == 15
    # Q2
    assert Q2 == [3, 8, 13, 18, 23, 28] and names(Q2) == ["Orioles", "Indians", "Angels", "Mets", "Padres", "Rangers"]
    assert list(T.loc[Q2].W) == [54, 93, 72, 86, 70, 78] and T.loc[Q2].W.sum() == 453 and T.loc[Q2].W.mean() == 75.5
    # Q6
    assert {k: round(v, 1) for k, v in DIV_MEANS.items()} == {"AL East": 80.8, "AL Central": 74.4, "AL West": 84.4,
                                                              "NL East": 82.8, "NL Central": 81.6, "NL West": 81.8}
    assert list(T[(T.lgID == "AL") & (T.divID == "C")].sort_values("W", ascending=False).W) == [101, 93, 72, 59, 47]
    # Q8
    assert from_digits(DIGITS, 5) == [18, 5, 27, 30, 9] and names([18, 5, 27, 30, 9]) == ["Mets", "Cubs", "Rays", "Nationals", "Rockies"]


# ---------------------------------------------------------------- figure
def fig_methods():
    panels = [("Simple random: any 6 teams", SIMPLE), ("Systematic: every 6th on the list, from #4", SYSTEMATIC),
              ("Stratified: 3 at random from each league", STRAT_AL + STRAT_NL),
              (f"Cluster: one division at random, all of it", CLUSTER)]
    fig, axes = plt.subplots(2, 2, figsize=(9.6, 5.6))
    for ax, (title, picks) in zip(axes.flat, panels):
        for r, d in enumerate(DIVISIONS):
            g = T[(T.lgID == d[0]) & (T.divID == d[1])]
            y = 5 - r - (0.25 if r >= 3 else 0)
            ax.text(-0.15, y + .4, DIV_NAME[d], ha="right", va="center", fontsize=7.5, color=MUTED)
            for c, (k, row) in enumerate(g.iterrows()):
                on = k in picks
                ax.add_patch(Rectangle((c * 1.05, y), 1, .8, fc=BLUE if on else "#ecebe6", ec="white", lw=1))
                label = "D-backs" if row["name"] == "Arizona Diamondbacks" else short(row["name"])
                ax.text(c * 1.05 + .5, y + .4, f"{k} {label}", ha="center", va="center", fontsize=6.0,
                        color="white" if on else INK, fontweight="bold" if on else "normal")
        if "Stratified" in title:
            ax.axhline(2.9, xmin=.02, xmax=.98, color=INK, lw=1, ls="--")
        ax.set_xlim(-2.1, 5.3)
        ax.set_ylim(-0.4, 6)
        ax.axis("off")
        ax.set_title(title, fontsize=9.5)
    save(fig, IMG / "methods.png")


# ---------------------------------------------------------------- page
NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#collect">Collecting data</a><a href="#random">Random</a><a href="#sys">Systematic</a><a href="#strat">Stratified</a><a href="#cluster">Cluster</a><a href="#bad">Biased samples</a><a href="#questions">Survey questions</a>
    </nav>
    <section class="prose">
      <h2 id="collect">1. Ways to collect data</h2>
      <p>Inferential statistics is only as good as the data behind it. The most common way to collect data is a <strong>survey</strong>:</p>
      <ul>
        <li><strong>Telephone surveys</strong> are cheaper than interviews, but many people don't answer unknown numbers.</li>
        <li><strong>Mailed or online questionnaires</strong> reach many people cheaply, but response rates are often low, and the people who reply may differ from those who don't.</li>
        <li><strong>Personal interviews</strong> get detailed, complete answers, but they're expensive, and the interviewer can influence the answers.</li>
      </ul>
      <p>Data also comes from <strong>records</strong> (sports statistics, hospital records, census data), <strong>direct observation</strong> (counting cars at an intersection), and <strong>experiments</strong> (1.4).</p>
      <p>Whatever the method, the sample has to <strong>represent the population</strong>. The rest of this section is about choosing samples that do. Each example uses the same population: the 30 MLB teams of 2019, numbered 1 to 30 alphabetically.</p>
      {team_list_html()}
      {figure("methods.png", "Four grids of the 30 teams, arranged by division. Simple random: six scattered teams highlighted. Systematic: five teams highlighted at regular steps through the alphabetical list. Stratified: three American League and three National League teams. Cluster: all five NL Central teams.", "The four sampling methods, applied to the same 30 teams. Each row is a division; numbers are positions on the alphabetical list.")}

      <h2 id="random">2. Random sampling</h2>
      <p>In a <strong>random sample</strong> (simple random sample), every member of the population has an equal chance of being selected, and so does every possible group of <em>n</em> members. It's the foundation of everything in inferential statistics.</p>
      <p><strong>How:</strong> number the population, then use random numbers to pick: a random-number table, software, or the TI-84. Skip numbers that are out of range or already chosen.</p>
      <p><strong>Example.</strong> Choosing 6 of the 30 teams with random numbers gave teams 18, 22, 11, 20, 15 and 21: {", ".join(names(SIMPLE))}. (These are the 6 teams from 1.1 Q6.)</p>
      <p class="note"><span class="label">TI-84</span> <code>MATH</code> → <code>PROB</code> → <code>5:randInt(</code>. <code>randInt(1,30,6)</code> gives six whole numbers from 1 to 30; ignore repeats and draw more if needed. Newer models also have <code>randIntNoRep(</code>, which never repeats.</p>
      <p>"Random" doesn't mean "haphazard." Picking teams that \"come to mind\" isn't random: you'll favor famous teams.</p>

      <h2 id="sys">3. Systematic sampling</h2>
      <p>In a <strong>systematic sample</strong>, you number the population, pick a random starting point among the first <em>k</em>, then take every <em>k</em>th member, where <em>k</em> = (population size) ÷ (sample size).</p>
      <p><strong>Example.</strong> For 5 of the 30 teams, <em>k</em> = 30 ÷ 5 = 6. A random start between 1 and 6 gave 4, so the sample is teams 4, 10, 16, 22, 28: {", ".join(names(SYSTEMATIC))}.</p>
      <p>It's quick and spreads the sample evenly through the list. The danger: if the list has a repeating pattern that lines up with <em>k</em>, the sample can be badly biased. (Imagine sampling every 7th day of the year: you'd get the same weekday every time.)</p>

      <h2 id="strat">4. Stratified sampling</h2>
      <p>In a <strong>stratified sample</strong>, you divide the population into groups called <strong>strata</strong> according to some characteristic that matters to the study, then take a random sample from <strong>each</strong> stratum.</p>
      <p><strong>Example.</strong> Split the teams by league (15 AL, 15 NL) and pick 3 at random from each: AL: {", ".join(names(STRAT_AL))}; NL: {", ".join(names(STRAT_NL))}.</p>
      <p>Stratifying guarantees every group is represented. Common strata: grade level, gender, age group, region. If a population is 60% one group and 40% another, a <em>proportional</em> stratified sample keeps those percents.</p>

      <h2 id="cluster">5. Cluster sampling</h2>
      <p>In a <strong>cluster sample</strong>, the population is already divided into groups called <strong>clusters</strong>. You select some clusters at random and use <strong>every member</strong> of the chosen clusters.</p>
      <p><strong>Example.</strong> Treat the 6 divisions as clusters and choose one at random: {DIV_NAME[CLUSTER_DIV]}. The sample is all 5 of its teams: {", ".join(names(CLUSTER))}.</p>
      <p>Cluster sampling is cheap when the population is spread out: survey every household on 20 random city blocks instead of 400 households scattered across the city. It works best when each cluster looks like a small version of the whole population.</p>
      <div class="table-wrap">
        <table>
          <thead><tr><th></th><th>Stratified</th><th>Cluster</th></tr></thead>
          <tbody>
            <tr><td>Groups chosen</td><td><strong>All</strong> strata</td><td><strong>Some</strong> clusters, at random</td></tr>
            <tr><td>Members within each chosen group</td><td><strong>Some</strong>, at random</td><td><strong>All</strong></td></tr>
            <tr><td>Groups are ideally</td><td>Different from each other, similar inside</td><td>Similar to each other, each a mini-population</td></tr>
          </tbody>
        </table>
      </div>

      <h2 id="bad">6. Biased samples and sampling error</h2>
      <p>A sample is <strong>biased</strong> if the way it's chosen systematically favors some outcomes. Two common culprits:</p>
      <ul>
        <li><strong>Convenience sample:</strong> whoever is easy to reach. Asking people in the school cafeteria about the cafeteria's food reaches only people who eat there.</li>
        <li><strong>Voluntary response (self-selected) sample:</strong> people choose to respond, as with online polls and call-in shows. People with strong opinions, usually negative ones, respond most.</li>
      </ul>
      <p>Even a perfect random sample won't exactly match the population. That's <strong>sampling error</strong> (1.1), and it's expected. <strong>Nonsampling error</strong> is different: it comes from mistakes in collecting or recording data, such as a biased sampling method, poorly worded questions, people refusing to answer, or typos. A bigger sample shrinks sampling error, but it can't fix nonsampling error.</p>

      <h2 id="questions">7. Writing good survey questions</h2>
      <p>The wording of a question can change the answers. Watch for:</p>
      <ul>
        <li><strong>Leading questions:</strong> "Don't you agree that the library should stay open later?" pushes toward yes. Better: "Should the library's hours be extended, kept the same, or shortened?"</li>
        <li><strong>Loaded words:</strong> "wasteful spending" vs "investment" for the same budget item.</li>
        <li><strong>Double-barreled questions:</strong> "Are the teachers friendly and helpful?" asks two things at once.</li>
        <li><strong>Double negatives and confusing wording:</strong> "Do you oppose not allowing phones in class?"</li>
        <li><strong>Sensitive topics:</strong> people under-report things like cheating or drinking when asked face to face. Anonymous surveys help.</li>
      </ul>
    </section>
"""

DIGIT_LINE = f"<pre><code>{DIGITS}</code></pre>"

QUESTIONS = [
    {
        "title": "Name the sampling method",
        "concept": "Random, systematic, stratified, cluster, convenience or voluntary response: look at how the individuals were chosen.",
        "task": """<ol type="a">
            <li>A principal randomly picks 5 of the school's 40 homerooms and surveys every student in them.</li>
            <li>A store manager gives a survey to every 20th customer through the door, starting with the 7th.</li>
            <li>A college splits its students into freshmen, sophomores, juniors and seniors and randomly selects 50 from each class.</li>
            <li>A radio host asks listeners to text YES or NO on a new city law.</li>
            <li>A researcher uses software to randomly select 200 names from the list of all registered voters.</li>
            <li>A reporter interviews the first 30 people she meets outside a coffee shop.</li>
          </ol>""",
        "check": "Each of the six methods from the notes appears once.",
        "hint": "Stratified samples from every group; cluster takes everyone in some groups.",
        "solution": ans(
            "(a) Cluster. (b) Systematic (<em>k</em> = 20, start at 7). (c) Stratified.",
            "(d) Voluntary response. (e) Simple random. (f) Convenience."),
    },
    {
        "title": "Real data: draw a systematic sample",
        "concept": "k = population size ÷ sample size; start at random among the first k, then add k each time.",
        "data": "<p class=\"muted\">Use the alphabetical list of 30 teams in the notes (it's in the dropdown above the figure).</p>",
        "task": "<p>(a) Draw a systematic sample of 6 teams with a random start of 3. (b) The teams' 2019 wins are Orioles 54, Indians 93, Angels 72, Mets 86, Padres 70, Rangers 78. Find the sample mean and compare it with the population mean of 81.0 wins.</p>",
        "check": "The sample mean is a few wins below 81.",
        "hint": "k = 30 ÷ 6 = 5, so the teams are numbers 3, 8, 13, …",
        "solution": ans(
            "(a) <em>k</em> = 5: teams 3, 8, 13, 18, 23, 28 = Orioles, Indians, Angels, Mets, Padres, Rangers.",
            "(b) (54 + 93 + 72 + 86 + 70 + 78) ÷ 6 = 453 ÷ 6 = <strong>75.5</strong> wins, 5.5 below the population mean. That's sampling error: this sample happened to include the 108-loss Orioles and several losing teams."),
    },
    {
        "title": "Design it four ways",
        "concept": "Each method needs a different plan: what to number, what groups to use, and what to randomize.",
        "task": "<p>A high school has 1,600 students in grades 9–12 (400 per grade), in 64 homerooms of 25. The principal wants a sample of 100 students to ask about a new schedule. Describe how to take (a) a simple random sample, (b) a systematic sample, (c) a stratified sample, (d) a cluster sample.</p>",
        "check": "The cluster sample uses 4 homerooms.",
        "hint": "For systematic, k = 1,600 ÷ 100. For cluster, 100 ÷ 25 homerooms.",
        "solution": ans(
            "(a) Number the students 1–1,600 and use random numbers to choose 100 different ones.",
            "(b) <em>k</em> = 1,600 ÷ 100 = 16. Pick a random start from 1 to 16, then take every 16th student on the list.",
            "(c) Use grade as the strata. Randomly select 25 students from each grade.",
            "(d) Use homerooms as clusters. Randomly select 4 of the 64 homerooms and survey all 25 students in each."),
    },
    {
        "title": "Spot the bias",
        "concept": "A biased method favors certain answers, and a bigger sample doesn't fix it.",
        "task": """<p>Explain why each sample is likely to be biased, and which way.</p>
          <ol type="a">
            <li>A news website's poll: \"Is the city council doing a good job?\" 4,800 readers respond.</li>
            <li>To estimate how much students study, a researcher surveys students in the library on a Sunday afternoon.</li>
            <li>A gym asks its current members whether its prices are fair.</li>
          </ol>""",
        "check": "The largest sample isn't the most trustworthy.",
        "hint": "Who is most likely to be in each sample, and how do they differ from the population?",
        "solution": ans(
            "(a) Voluntary response: people angry with the council are most motivated to respond, so the result probably runs negative. 4,800 responses don't fix that.",
            "(b) Convenience: students in the library on a Sunday study more than average, so the estimate will be too high.",
            "(c) People who thought the prices were unfair probably never joined or have already quit. Current members will tend to say the prices are fair."),
    },
    {
        "title": "Fix the question",
        "concept": "Neutral, single-topic, plainly worded questions give honest answers.",
        "task": """<p>Name the problem with each question and rewrite it.</p>
          <ol type="a">
            <li>\"Wouldn't you agree that our city needs a new, modern stadium?\"</li>
            <li>\"How satisfied are you with the price and quality of the cafeteria food?\"</li>
            <li>\"Do you not support the ban on not wearing helmets?\"</li>
          </ol>""",
        "check": "Each question has a different problem.",
        "hint": "Leading, double-barreled, double negative.",
        "solution": ans(
            "(a) Leading (and loaded: \"modern\"). Better: \"Should the city build a new stadium? Yes / No / Not sure.\"",
            "(b) Double-barreled: price and quality could get different answers. Ask two questions: one about price, one about quality.",
            "(c) Double negatives make it nearly impossible to understand. Better: \"Should bicycle riders be required to wear helmets?\""),
    },
    {
        "title": "Real data: is one cluster enough?",
        "concept": "A cluster sample works well only if each cluster looks like the whole population.",
        "data": "<p class=\"muted\">Mean wins of each 2019 division (5 teams each), from the Lahman Baseball Database:</p>\n          "
                + '<div class="table-wrap"><table><thead><tr>' + "".join(f"<th>{k}</th>" for k in DIV_MEANS)
                + "</tr></thead><tbody><tr>" + "".join(f"<td>{v:.1f}</td>" for v in DIV_MEANS.values()) + "</tr></tbody></table></div>",
        "task": "<p>The mean of all 30 teams is 81.0 wins. (a) If you take a cluster sample of one random division, what's the best and worst sampling error you could get? (b) The AL Central's wins were 101, 93, 72, 59 and 47. Why might a division be a poor cluster? (c) How could you improve the sample while still using divisions?</p>",
        "check": "The worst error is more than 6 wins.",
        "hint": "Compare each division's mean with 81.0.",
        "solution": ans(
            "(a) Best: NL Central, 81.6 (0.6 above). Worst: AL Central, 74.4 (6.6 below). AL West, 84.4, is also 3.4 off.",
            "(b) Teams in a division play each other often, so one division's wins and losses partly cancel. But a division can still be lopsided: the AL Central had two of the worst teams in baseball (Tigers 47, Royals 59). One cluster gives only 5 teams from a single corner of the league.",
            "(c) Choose more clusters (say 3 divisions, 15 teams), or switch to a stratified sample: a few random teams from <em>every</em> division."),
    },
    {
        "title": "Sampling error or nonsampling error?",
        "concept": "Sampling error is the natural difference between random samples; nonsampling error comes from mistakes in collecting data.",
        "task": """<ol type="a">
            <li>A random sample of 6 teams averages 218.5 home runs, while all 30 averaged 225.9.</li>
            <li>A clerk types a survey answer of 45 as 54.</li>
            <li>Many people selected for a phone survey hang up before answering.</li>
            <li>Two random samples of 100 voters from the same city give support of 52% and 48%.</li>
          </ol>""",
        "check": "Two of each.",
        "hint": "Would the problem still happen if the sampling and recording were done perfectly?",
        "solution": ans(
            "(a) Sampling error (1.1 Q6). (d) Sampling error: random samples differ.",
            "(b) Nonsampling error (a recording mistake). (c) Nonsampling error (nonresponse: the people who hang up may differ from those who answer)."),
    },
    {
        "title": "Use a random-number line",
        "concept": "With random numbers, skip values that are out of range or already chosen.",
        "data": "<p class=\"muted\">A line of two-digit random numbers:</p>\n          " + DIGIT_LINE,
        "task": "<p>Use the numbers, in order, to choose a simple random sample of 5 of the 30 teams from the notes' alphabetical list. Name the teams.</p>",
        "check": "You need all 10 numbers to get 5 teams.",
        "hint": "Skip 73, 41, 92 and 64 (out of range) and the second 18 (a repeat).",
        "solution": ans(
            "Read in order: 73 (skip), 18 ✓, 05 ✓, 41 (skip), 18 (repeat, skip), 92 (skip), 27 ✓, 30 ✓, 64 (skip), 09 ✓.",
            "Teams 18, 5, 27, 30, 9: <strong>Mets, Cubs, Rays, Nationals, Rockies</strong>."),
    },
]

LEDE = ("How good data is collected: surveys and other sources; random, systematic, stratified and cluster sampling; "
        "biased samples; and how question wording changes answers. Every method is tried out on the 30 real MLB teams of 2019.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_methods()
    render_section(HERE, 3, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

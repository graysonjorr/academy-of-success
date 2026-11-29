"""Builds Maisa Statistics 1.4, Experimental Design: notes + 8 practice questions.

The misleading-graph example uses real 2019 home attendance from the Lahman Baseball Database
(data/lahman/Teams.csv). Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-1/section-4/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch1 import BLUE, GRAY, INK, MUTED, ORANGE, SURFACE, TEAMS19, ans, figure, plt, render_section, save  # noqa: E402

IMG = HERE / "img"
ATT = TEAMS19.set_index("name")["attendance"]
DOD, STL = int(ATT["Los Angeles Dodgers"]), int(ATT["St. Louis Cardinals"])
BASE = 3_400_000                      # where the misleading graph's axis starts


def numbers():
    assert DOD == 3974309 and STL == 3480393
    assert round(DOD / STL, 2) == 1.14 and round(DOD - STL) == 493916
    assert round((DOD - BASE) / (STL - BASE), 1) == 7.1
    assert ATT.idxmax() == "Los Angeles Dodgers" and ATT.sort_values().index[-2] == "St. Louis Cardinals"


# ---------------------------------------------------------------- figures
def box(ax, x, y, text, fc="#ecebe6", color=INK, w=None):
    ax.text(x, y, text, ha="center", va="center", fontsize=8.6, color=color,
            bbox=dict(boxstyle="round,pad=0.55", fc=fc, ec="none"))


def arrow(ax, a, b):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.2))


def fig_design():
    fig, ax = plt.subplots(figsize=(8.6, 2.7))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis("off")
    box(ax, 1.0, 2, "40 volunteers\nwith allergies")
    box(ax, 3.2, 2, "Random\nassignment", fc=BLUE, color="white")
    box(ax, 5.8, 3.1, "Group 1: 20 subjects\nTreatment: new medicine")
    box(ax, 5.8, 0.9, "Group 2: 20 subjects\nControl: placebo")
    box(ax, 8.7, 2, "Compare\nsymptom relief", fc=ORANGE, color="white")
    arrow(ax, (1.85, 2), (2.45, 2))
    arrow(ax, (3.95, 2.25), (4.45, 2.95))
    arrow(ax, (3.95, 1.75), (4.45, 1.05))
    arrow(ax, (7.15, 3.0), (7.95, 2.25))
    arrow(ax, (7.15, 1.0), (7.95, 1.75))
    ax.text(5.8, 2.0, "double-blind: neither subjects nor\nthe doctors rating them know who got what",
            ha="center", va="center", fontsize=7.6, color=MUTED, style="italic")
    save(fig, IMG / "design.png")


def fig_misleading():
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 2.9))
    labels, vals = ["Dodgers", "Cardinals"], [DOD / 1e6, STL / 1e6]
    for ax, base, title in [(axes[0], BASE / 1e6, "Axis starts at 3.4 million"), (axes[1], 0, "Axis starts at 0")]:
        ax.bar(labels, vals, color=[BLUE, GRAY], width=.55)
        ax.set_ylim(base, 4.2)
        ax.spines["left"].set_visible(True)
        ax.set_ylabel("Home attendance (millions)")
        ax.set_title(title)
        for i, v in enumerate(vals):
            ax.text(i, v + (4.2 - base) * .02, f"{v:.2f}M", ha="center", fontsize=8.5, color=INK)
    save(fig, IMG / "misleading.png")


# ---------------------------------------------------------------- page
NOTES = f"""
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#obs">Observational vs experimental</a><a href="#vocab">Vocabulary</a><a href="#confound">Confounding</a><a href="#principles">Good experiments</a><a href="#designs">Designs</a><a href="#misuse">Misuses</a>
    </nav>
    <section class="prose">
      <h2 id="obs">1. Observational and experimental studies</h2>
      <ul>
        <li>In an <strong>observational study</strong>, the researcher observes what is happening or what has happened and draws conclusions, without trying to change anything. Surveys and studies of existing records are observational.</li>
        <li>In an <strong>experimental study</strong>, the researcher <strong>manipulates</strong> one of the variables (assigns a treatment) and watches how another variable responds.</li>
      </ul>
      <p>Example: to study whether a new reading program raises test scores, you could compare schools that already chose to use it with schools that didn't (observational), or randomly assign some classes to the program and others to the usual lessons (experimental).</p>
      <p><strong>Why the difference matters:</strong> only an experiment can establish <strong>cause and effect</strong>. Observational studies are still valuable. They can be done in natural settings, and they're the only ethical option for some questions: you can't assign people to smoke to see whether it causes cancer. But they can only show that variables are related (recall 10.1: correlation isn't causation).</p>
      <p>A <strong>quasi-experimental study</strong> uses groups that already exist, like two intact classrooms, instead of random assignment. It's in between: easier to run, but weaker evidence.</p>

      <h2 id="vocab">2. The vocabulary of experiments</h2>
      <ul>
        <li>The <strong>explanatory variable</strong> (independent variable) is the one the researcher manipulates: the <strong>treatment</strong>.</li>
        <li>The <strong>outcome variable</strong> (dependent variable) is the response that's measured.</li>
        <li>The <strong>treatment group</strong> receives the treatment; the <strong>control group</strong> doesn't (it gets no treatment, the usual treatment, or a placebo), so there's something to compare with.</li>
        <li>The people (or animals, plants, objects) in an experiment are the <strong>subjects</strong>.</li>
      </ul>

      <h2 id="confound">3. Confounding variables</h2>
      <p>A <strong>confounding variable</strong> is one that influences the outcome but isn't separated from the explanatory variable, so you can't tell which one caused the effect.</p>
      <p>Example: an observational study finds that students who eat breakfast earn higher grades. But families that make sure their children eat breakfast may also check homework, enforce bedtimes and so on. Family routine is confounded with breakfast: you can't tell which made the difference.</p>
      <p>Random assignment is the cure. When chance decides who gets the treatment, confounding variables (even ones nobody thought of) tend to be spread evenly across the groups.</p>

      <h2 id="principles">4. What makes a good experiment</h2>
      <ol>
        <li><strong>Control.</strong> Compare a treatment group with a control group, and keep everything else the same for both.</li>
        <li><strong>Randomization.</strong> Use chance (random numbers, 1.3) to assign subjects to groups.</li>
        <li><strong>Replication.</strong> Use enough subjects that chance differences between groups average out. A difference between two groups of 3 people tells you little; with 300 per group it's convincing. (Replication also means other researchers repeating the study.)</li>
      </ol>
      <p>Three human effects to guard against:</p>
      <ul>
        <li>The <strong>placebo effect:</strong> subjects improve just because they believe they're being treated. A <strong>placebo</strong> is a fake treatment, like a sugar pill, given to the control group so both groups believe they're treated.</li>
        <li><strong>Blinding:</strong> in a <strong>single-blind</strong> study the subjects don't know which group they're in. In a <strong>double-blind</strong> study, neither the subjects nor the people measuring the outcome know, so the researchers' expectations can't color the results.</li>
        <li>The <strong>Hawthorne effect:</strong> people behave differently simply because they know they're being studied. A control group that's also studied helps balance it out.</li>
      </ul>

      <h2 id="designs">5. Experimental designs</h2>
      <p><strong>Completely randomized design.</strong> Subjects are assigned to treatments completely at random.</p>
      {figure("design.png", "Flowchart: 40 volunteers go to random assignment, which splits them into Group 1 of 20 receiving the new medicine and Group 2 of 20 receiving a placebo. Both groups then lead to a comparison of symptom relief.", "A completely randomized, double-blind, placebo-controlled experiment.")}
      <p><strong>Randomized block design.</strong> First divide subjects into <strong>blocks</strong> of similar subjects (by age, sex, severity of the condition…), then randomly assign treatments <em>within</em> each block. It's the experimental version of stratified sampling (1.3): it removes the block variable as a source of difference. Example: test the allergy medicine separately within a mild-allergy block and a severe-allergy block.</p>
      <p><strong>Matched-pairs design.</strong> Subjects are paired up as closely as possible (twins, same age and fitness…), and one in each pair is randomly assigned to each treatment. Or each subject receives <strong>both</strong> treatments, in random order. Example: each runner times a mile in the old shoe and in the new shoe, with a coin flip deciding which comes first.</p>

      <h2 id="misuse">6. Uses and misuses of statistics</h2>
      <p>Statistics can be misused, on purpose or by accident. Be suspicious of:</p>
      <ul>
        <li><strong>Suspect samples:</strong> tiny samples, convenience or voluntary-response samples (1.3). \"4 out of 5 dentists recommend…\" Which 5?</li>
        <li><strong>Ambiguous averages:</strong> \"average\" could be the mean, median or mode, and they can be very different (Chapter 3).</li>
        <li><strong>Changing the subject:</strong> the same change described two ways. \"Taxes rise only 3%\" and \"taxes rise by $6 million\" may be the same fact.</li>
        <li><strong>Detached statistics:</strong> a comparison with nothing to compare to. \"40% more cavity protection.\" More than what?</li>
        <li><strong>Implied connections:</strong> wording that suggests cause without saying it. \"Eating fish <em>may</em> help you live longer.\"</li>
        <li><strong>Misleading graphs:</strong> especially a vertical axis that doesn't start at zero.</li>
        <li><strong>Faulty survey questions:</strong> leading or confusing wording (1.3).</li>
      </ul>
      <p><strong>Real data.</strong> In 2019 the Dodgers drew {DOD:,} fans at home and the Cardinals {STL:,}: the top two in baseball.</p>
      {figure("misleading.png", "Two bar charts of the same data. On the left the axis starts at 3.4 million and the Dodgers' bar looks about seven times taller than the Cardinals'. On the right the axis starts at zero and the bars look nearly equal.", "Same numbers, two pictures. Source: Lahman Baseball Database.")}
      <p>On the left, the Dodgers' bar looks about 7 times taller. In fact the Dodgers drew only 1.14 times as many fans, as the honest graph on the right shows. Always check where the axis starts.</p>
    </section>
"""

QUESTIONS = [
    {
        "title": "Observational or experimental?",
        "concept": "If the researcher assigns the treatment, it's an experiment. If they only observe, it's observational.",
        "task": """<ol type="a">
            <li>A researcher randomly assigns 60 tomato plants to receive either a new fertilizer or the usual one, then measures each plant's yield.</li>
            <li>A study compares the GPAs of students who work part-time with those who don't.</li>
            <li>Hospital records of 5,000 patients are used to see whether people who take vitamin D have fewer colds.</li>
            <li>Volunteers are randomly assigned to sleep 5 or 8 hours, then take a memory test.</li>
          </ol>""",
        "check": "Two of each.",
        "hint": "Who decided which group each subject was in?",
        "solution": ans(
            "(a) Experimental: the researcher assigns the fertilizer. (d) Experimental: sleep is assigned.",
            "(b) Observational: students chose whether to work. (c) Observational: existing records; patients chose whether to take vitamin D."),
    },
    {
        "title": "Name the parts of an experiment",
        "concept": "Explanatory variable, outcome variable, treatment group, control group.",
        "task": "<p>To see whether background music affects concentration, a psychologist randomly assigns 50 students to solve puzzles while listening to classical music and 50 to solve them in silence. She records how many puzzles each student solves in 20 minutes. Identify (a) the explanatory variable, (b) the outcome variable, (c) the treatment group, (d) the control group, and (e) one variable she should keep the same for both groups.</p>",
        "check": "The outcome is a number she counts.",
        "hint": "What does she change, and what does she measure?",
        "solution": ans(
            "(a) Music: classical music or silence. (b) Number of puzzles solved in 20 minutes.",
            "(c) The 50 students with classical music. (d) The 50 students working in silence.",
            "(e) For example: the same puzzles, the same time of day, the same room, the same instructions."),
    },
    {
        "title": "Find the confounding variable",
        "concept": "A confounding variable travels along with the explanatory variable, so its effect can't be separated.",
        "task": """<p>Each observational study found a relationship. Name a possible confounding variable.</p>
          <ol type="a">
            <li>Children who take music lessons score higher on math tests.</li>
            <li>People who drink a glass of red wine a day have fewer heart attacks.</li>
            <li>Schools with more computers per student have higher graduation rates.</li>
          </ol>""",
        "check": "One variable could explain all three.",
        "hint": "Who can afford lessons, wine, and computers?",
        "solution": ans(
            "(a) Family income or parents' education: these families can afford lessons and may also support schoolwork.",
            "(b) Income, diet or lifestyle: moderate wine drinkers may eat better, exercise more, or have better health care.",
            "(c) School funding or the wealth of the neighborhood, which affects many things besides computers.",
            "Wealth runs through all three. That's why only a randomized experiment can show cause and effect."),
    },
    {
        "title": "Design a drug trial",
        "concept": "Control, randomization, replication, plus a placebo and blinding.",
        "task": "<p>A company has a new pain reliever for headaches. You have 80 volunteers who get frequent headaches. Describe a completely randomized, double-blind experiment to test whether it works. Say how you'd randomize.</p>",
        "check": "Your design includes a placebo.",
        "hint": "Look at the flowchart in the notes.",
        "solution": ans(
            "Number the volunteers 1–80. Use random numbers (randInt or a table) to choose 40 different numbers: those volunteers get the new pain reliever. The other 40 get a placebo pill that looks and tastes identical.",
            "Double-blind: neither the volunteers nor the staff recording their pain know who got which pill. A third party keeps the code.",
            "Outcome: for example, pain rating on a 0–10 scale one hour after taking the pill. Compare the two groups' results. (Chapter 8's methods can then test whether the difference is bigger than chance.)"),
    },
    {
        "title": "Which design?",
        "concept": "Block when subjects differ in a way that matters; use matched pairs when you can compare like with like.",
        "task": """<p>Name the design and say why it's a good choice.</p>
          <ol type="a">
            <li>A gym tests two workout plans on 60 members. It separates members into beginners and experienced, then randomly assigns half of each group to each plan.</li>
            <li>To compare two brands of sunscreen, each of 30 volunteers wears brand A on one arm and brand B on the other, with a coin flip deciding which arm gets which.</li>
            <li>A teacher randomly assigns 24 students to study with flashcards or with practice tests.</li>
          </ol>""",
        "check": "Each design from the notes is used once.",
        "hint": "Blocks are formed before randomizing; pairs compare two treatments on very similar subjects.",
        "solution": ans(
            "(a) Randomized block (blocks: beginners and experienced). Experience strongly affects fitness gains, so blocking keeps it from muddying the comparison.",
            "(b) Matched pairs: each person gets both treatments. Skin type, sun exposure and behavior are identical for both arms, so the comparison is very fair. The coin flip guards against one arm getting more sun.",
            "(c) Completely randomized."),
    },
    {
        "title": "Why blind the doctors too?",
        "concept": "Expectations can bias whoever measures the outcome, not just the subjects.",
        "task": "<p>In a trial of a new arthritis treatment, patients don't know whether they got the treatment or a placebo, but the doctors who rate each patient's joint swelling do know. (a) What kind of blinding is this? (b) Why could the results still be biased? (c) How would you fix it?</p>",
        "check": "The fix doesn't change the patients' experience at all.",
        "hint": "Doctors want new treatments to work.",
        "solution": ans(
            "(a) Single-blind: only the patients are blinded.",
            "(b) Swelling ratings involve judgment. Doctors who know a patient got the new treatment may, without meaning to, rate them as improved more often.",
            "(c) Make it double-blind: have a third party hold the assignment code, so the doctors rating swelling don't know who got what until the study ends."),
    },
    {
        "title": "Real data: a misleading graph",
        "concept": "When an axis doesn't start at zero, bar heights exaggerate differences.",
        "task": f"<p>In 2019 the Dodgers drew {DOD:,} fans at home and the Cardinals {STL:,}. A graph's vertical axis starts at 3,400,000 (the left graph in the notes). (a) How many times as many fans did the Dodgers draw? (b) On the misleading graph, how many times taller is the Dodgers' bar? (c) Give a headline that the misleading graph seems to support, and say why it's wrong.</p>",
        "check": "The answers to (a) and (b) differ by a factor of about 6.",
        "hint": "On the misleading graph, each bar's visible height is its value minus 3,400,000.",
        "solution": ans(
            f"(a) {DOD:,} ÷ {STL:,} ≈ <strong>1.14</strong>. The Dodgers drew about 14% more.",
            f"(b) Visible heights: {DOD - BASE:,} and {STL - BASE:,}. {DOD - BASE:,} ÷ {STL - BASE:,} ≈ <strong>7.1</strong> times taller.",
            "(c) Something like \"Dodgers crush Cardinals at the gate.\" In fact the two teams drew the most and second-most fans in baseball, and the gap was 14%. A bar graph's axis should start at 0."),
    },
    {
        "title": "Name the misuse",
        "concept": "Detached statistics, implied connections, changing the subject, suspect samples, ambiguous averages.",
        "task": """<ol type="a">
            <li>\"Our new formula cleans 50% better!\"</li>
            <li>\"Drinking green tea may help protect against memory loss.\"</li>
            <li>A mayor says the budget grew \"only 2%\"; her opponent says it grew \"by a staggering $40 million.\"</li>
            <li>\"9 out of 10 users love our app!\" (based on reviews posted on the app's own website)</li>
            <li>\"The average home in our town costs $250,000.\"</li>
          </ol>""",
        "check": "Each of the five misuses appears once.",
        "hint": "Ask: better than what? Says who? Which average?",
        "solution": ans(
            "(a) Detached statistic: 50% better than what? The old formula? Water?",
            "(b) Implied connection: \"may help\" suggests a cause without evidence that one exists.",
            "(c) Changing the subject: both may be true (2% of a $2 billion budget is $40 million); each side picked the description that suits it.",
            "(d) Suspect sample: voluntary-response reviews on the company's own site.",
            "(e) Ambiguous average: the mean and the median of home prices can be far apart, since a few mansions pull the mean up."),
    },
]

LEDE = ("How to tell an observational study from an experiment, why random assignment and blinding matter, the three classic "
        "experimental designs, and how to spot statistics being misused. Includes a real misleading graph built from MLB attendance.")


def main():
    numbers()
    IMG.mkdir(exist_ok=True)
    fig_design()
    fig_misleading()
    render_section(HERE, 4, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="40–50")


if __name__ == "__main__":
    main()

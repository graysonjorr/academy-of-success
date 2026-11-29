"""Builds Maisa Statistics 1.1, Descriptive and Inferential Statistics: notes + 8 practice questions.

Real data from the Lahman Baseball Database in data/lahman/: home runs for the 30 MLB teams of 2019, and
heights of the players who debuted in 2010–2019. Every number on the page is asserted in numbers().
Run from anywhere:  python3 topics/maisa-statistics/chapter-1/section-1/build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from ch1 import DEBUT_10S, TEAMS19, ans, render_section, short  # noqa: E402

SAMPLE_A = TEAMS19.sample(6, random_state=1)
SAMPLE_B = TEAMS19.sample(6, random_state=0)


def numbers():
    assert len(TEAMS19) == 30 and TEAMS19.HR.sum() == 6776 and round(TEAMS19.HR.mean(), 1) == 225.9
    assert [short(n) for n in SAMPLE_A.name] == ["Mets", "Pirates", "Astros", "Athletics", "Marlins", "Phillies"]
    assert list(SAMPLE_A.HR) == [242, 163, 288, 257, 146, 215] and SAMPLE_A.HR.sum() == 1311 and SAMPLE_A.HR.mean() == 218.5
    assert [short(n) for n in SAMPLE_B.name] == ["Orioles", "Blue Jays", "Dodgers", "Astros", "Rays", "Mariners"]
    assert SAMPLE_B.HR.sum() == 1483 and round(SAMPLE_B.HR.mean(), 1) == 247.2
    assert round(218.5 - 6776 / 30, 1) == -7.4 and round(1483 / 6 - 6776 / 30, 1) == 21.3
    assert TEAMS19.HR.min() == 146 and TEAMS19.HR.max() == 307 and round(TEAMS19.W.mean(), 1) == 81.0
    assert TEAMS19.set_index("name").loc["Houston Astros", "W"] == 107 and round(80.987 + 0.099 * 100) == 91
    assert len(DEBUT_10S) == 2394 and round(DEBUT_10S.height.mean(), 1) == 73.7


def hr_table(sample):
    head = "".join(f"<th>{short(n)}</th>" for n in sample.name)
    cells = "".join(f"<td>{h}</td>" for h in sample.HR)
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody><tr>{cells}</tr></tbody></table></div>'


NOTES = """
    <nav class="jump" aria-label="Jump to a part of the notes">
      <a href="#what">What statistics is</a><a href="#pop">Populations and samples</a><a href="#desc">Descriptive</a><a href="#inf">Inferential</a><a href="#tell">Telling them apart</a><a href="#map">Course map</a>
    </nav>
    <section class="prose">
      <h2 id="what">1. What is statistics?</h2>
      <p><strong>Statistics</strong> is the science of collecting, organizing, summarizing and analyzing information in order to draw conclusions or answer questions. That information is called <strong>data</strong>.</p>
      <ul>
        <li>A <strong>variable</strong> is a characteristic that can take different values for different people or things: height, eye color, number of siblings. (1.2 is all about variables.)</li>
        <li>A <strong>data value</strong> (or datum) is one value of a variable: "72 inches."</li>
        <li>A <strong>data set</strong> is a collection of data values.</li>
      </ul>
      <p>Statistics shows up wherever decisions rest on numbers: medicine (does a new drug work?), sports (how many wins is a player worth?), business (will customers buy this?), politics (who's ahead in the polls?).</p>

      <h2 id="pop">2. Populations and samples</h2>
      <ul>
        <li>A <strong>population</strong> is <em>all</em> the subjects (people, animals, objects) being studied.</li>
        <li>A <strong>sample</strong> is a group of subjects selected from the population.</li>
      </ul>
      <p>Why not just study the whole population? It's often too big, too expensive, or too slow. Sometimes measuring destroys the item: to test how long a light bulb lasts, you burn it out. Studying a whole population is called a <strong>census</strong>.</p>
      <p>A number that describes a <strong>population</strong> is a <strong>parameter</strong>. A number that describes a <strong>sample</strong> is a <strong>statistic</strong>. (Memory trick: <strong>p</strong>opulation–<strong>p</strong>arameter, <strong>s</strong>ample–<strong>s</strong>tatistic.)</p>
      <p><strong>Example (real data).</strong> All 2,394 players who debuted in Major League Baseball from 2010 to 2019 have an average height of 73.7 inches. If those players are your population, 73.7 is a <em>parameter</em>. In 8.3, a random sample of 12 of them averaged 73.42 inches: a <em>statistic</em>.</p>

      <h2 id="desc">3. Descriptive statistics</h2>
      <p><strong>Descriptive statistics</strong> consists of the collection, organization, summarization and presentation of data. It describes the data you have and goes no further.</p>
      <p>Examples: "The 30 MLB teams hit an average of 225.9 home runs in 2019." "Our class's median quiz score was 84." "A bar graph of last month's sales by store." Chapters 2 and 3 are about descriptive statistics.</p>

      <h2 id="inf">4. Inferential statistics</h2>
      <p><strong>Inferential statistics</strong> consists of generalizing from a sample to a population, estimating, testing claims, finding relationships, and making predictions. It reaches beyond the data in hand.</p>
      <p>Examples: "Based on a poll of 1,000 voters, 52% ± 3% of all voters support the measure." "A sample of drivers suggests the new tire lasts longer than the old one." "Next year's enrollment is predicted to be 4,300."</p>
      <p>Inference always carries some uncertainty, because a sample isn't the whole population. Different samples give different statistics. This natural difference between a sample statistic and the population parameter is called <strong>sampling error</strong>.</p>
      <p><strong>Example (real data).</strong> The 2019 teams averaged 225.9 home runs (a parameter). One random sample of 6 teams averaged 218.5; another averaged 247.2. Neither sample did anything wrong: that's sampling error. Inferential statistics measures how big it is likely to be.</p>
      <p>Inference depends on <strong>probability</strong>, the chance of an event happening. The two look in opposite directions:</p>
      <ul>
        <li><strong>Probability</strong> reasons from a known population to a sample: "A fair coin is tossed 10 times. What's the chance of 8 or more heads?"</li>
        <li><strong>Inferential statistics</strong> reasons from a sample back to the population: "A coin gave 8 heads in 10 tosses. Is it fair?"</li>
      </ul>

      <h2 id="tell">5. Telling them apart</h2>
      <p>Ask one question: <strong>does the conclusion stay with the data that was collected, or does it reach beyond it?</strong></p>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Statement</th><th>Type</th><th>Why</th></tr></thead>
          <tbody>
            <tr><td>"In our survey of 200 students, 34% worked a part-time job."</td><td>Descriptive</td><td>Describes the 200 who were surveyed</td></tr>
            <tr><td>"About 34% of all students at the college work part-time."</td><td>Inferential</td><td>Generalizes from 200 students to all</td></tr>
            <tr><td>"The Astros won 107 games in 2019."</td><td>Descriptive</td><td>A fact about data already recorded</td></tr>
            <tr><td>"Teams that outscore opponents by 100 runs will win about 91 games."</td><td>Inferential</td><td>A prediction about future teams</td></tr>
            <tr><td>"People who exercise daily have a lower risk of heart disease."</td><td>Inferential</td><td>A conclusion about people in general, from studies of some people</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note"><span class="label">Watch out</span> Percents and averages aren't automatically descriptive. "34%" is descriptive when it's about the people surveyed, and inferential when it's applied to people who weren't.</p>

      <h2 id="map">6. Where this course goes</h2>
      <ul>
        <li><strong>Chapter 1:</strong> the vocabulary of statistics and how good data is collected.</li>
        <li><strong>Chapters 2–3:</strong> descriptive statistics: tables, graphs, averages, spread.</li>
        <li><strong>Chapters 4–6:</strong> probability: the bridge from sample to population.</li>
        <li><strong>Chapters 7, 8 and 10:</strong> inferential statistics: confidence intervals, hypothesis tests, correlation and regression.</li>
      </ul>
    </section>
"""

QUESTIONS = [
    {
        "title": "Population or sample?",
        "concept": "The population is everyone the question is about; the sample is the group actually measured.",
        "task": """<p>For each study, identify the population and the sample.</p>
          <ol type="a">
            <li>To estimate the average commute of employees at a company with 3,000 workers, HR asks 150 randomly chosen employees.</li>
            <li>A quality inspector checks 40 cans of soup from a run of 20,000 for the correct weight.</li>
            <li>A teacher records the final grade of every student in her three classes to describe how her students did this year.</li>
          </ol>""",
        "check": "In one of the three, the population and the sample are the same group.",
        "hint": "Ask: who does the conclusion apply to, and who actually gave data?",
        "solution": ans(
            "(a) Population: all 3,000 employees. Sample: the 150 who were asked.",
            "(b) Population: all 20,000 cans in the run. Sample: the 40 cans checked.",
            "(c) Population: all students in her three classes. She records every one of them, so this is a census: the \"sample\" is the whole population."),
    },
    {
        "title": "Parameter or statistic?",
        "concept": "Parameter describes a population; statistic describes a sample.",
        "task": """<ol type="a">
            <li>The 30 MLB teams of 2019 averaged 81.0 wins.</li>
            <li>In a poll of 1,000 adults, 61% said they drink coffee daily.</li>
            <li>The average age of all members of the U.S. Senate on a given date.</li>
            <li>A random sample of 50 light bulbs lasted an average of 1,180 hours.</li>
          </ol>""",
        "check": "Two parameters and two statistics.",
        "hint": "Was every member of the group measured?",
        "solution": ans(
            "(a) Parameter: all 30 teams. (b) Statistic: 1,000 adults out of many millions.",
            "(c) Parameter: every senator. (d) Statistic: a sample of 50 bulbs."),
    },
    {
        "title": "Descriptive or inferential?",
        "concept": "Descriptive stays with the data collected; inferential reaches beyond it.",
        "task": """<p>Classify each statement.</p>
          <ol type="a">
            <li>Of the 25 cars in the faculty lot this morning, 8 were silver.</li>
            <li>Based on a survey of 600 shoppers, the mall estimates that 40% of all its visitors come on weekends.</li>
            <li>The average price of a gallon of gas will reach $4 by next summer.</li>
            <li>The tallest player on the team is 6 feet 9 inches.</li>
            <li>Students who sleep at least 8 hours tend to earn higher grades.</li>
          </ol>""",
        "check": "Three are inferential.",
        "hint": "Predictions and claims about \"all\" or \"people in general\" are inferential.",
        "solution": ans(
            "(a) Descriptive: the 25 cars that were counted.",
            "(b) Inferential: from 600 shoppers to all visitors.",
            "(c) Inferential: a prediction about the future.",
            "(d) Descriptive: a fact about this team.",
            "(e) Inferential: a general conclusion about students, drawn from the ones studied."),
    },
    {
        "title": "Take apart a poll",
        "concept": "Every inference has a population, a sample, a statistic and a parameter.",
        "task": "<p>A news story says: \"In a random telephone survey of 1,250 U.S. adults, 47% said they had read at least one book for fun in the past month. That suggests just under half of Americans read for fun.\" Identify (a) the population, (b) the sample, (c) the statistic, (d) the parameter it estimates, and (e) which sentence is descriptive and which is inferential.</p>",
        "check": "The parameter is a number nobody knows exactly.",
        "hint": "The 47% is about the people who answered.",
        "solution": ans(
            "(a) All U.S. adults. (b) The 1,250 adults surveyed.",
            "(c) 47%, the percent of the sample who read for fun.",
            "(d) The percent of <em>all</em> U.S. adults who read for fun in the past month. It's unknown; 47% is the estimate.",
            "(e) The first sentence is descriptive (it reports what the 1,250 said). The second is inferential (it generalizes to all Americans)."),
    },
    {
        "title": "Why take a sample?",
        "concept": "Samples save time and money, and sometimes measuring destroys the item.",
        "task": """<p>Explain why a sample, not a census, makes sense in each case.</p>
          <ol type="a">
            <li>A tire maker wants to know how many miles its new tire lasts.</li>
            <li>A city wants to know residents' opinions on a new park by next week.</li>
            <li>A wildlife agency wants the average weight of the deer in a state forest.</li>
          </ol>""",
        "check": "One of the three would leave nothing to sell.",
        "hint": "Think about what happens to the item when it's measured, and about time and cost.",
        "solution": ans(
            "(a) Testing destroys the tire: it's driven until it wears out. Testing every tire would leave none to sell.",
            "(b) Time and cost: reaching every resident in a week isn't practical, and a well-chosen sample of a few hundred gives a good estimate.",
            "(c) Practicality: finding, catching and weighing every deer is impossible. A sample is the only option."),
    },
    {
        "title": "Real data: sampling error in action",
        "concept": "Different samples from the same population give different statistics.",
        "data": "<p class=\"muted\">Home runs hit by a random sample of 6 of the 30 MLB teams in 2019, from the Lahman Baseball Database:</p>\n          " + hr_table(SAMPLE_A),
        "task": "<p>All 30 teams together hit 6,776 home runs. (a) Find the population mean. Is it a parameter or a statistic? (b) Find the sample mean. (c) Find the sampling error (sample mean − population mean). (d) A second random sample of 6 teams averaged 247.2 home runs. Did one of the samples do something wrong?</p>",
        "check": "The two sample means are on opposite sides of the population mean.",
        "hint": "The sample adds up to 1,311 home runs.",
        "solution": ans(
            "(a) 6,776 ÷ 30 = <strong>225.9</strong> home runs. It describes all 30 teams, so it's a parameter.",
            "(b) 1,311 ÷ 6 = <strong>218.5</strong> home runs, a statistic.",
            "(c) 218.5 − 225.9 = <strong>−7.4</strong>. This sample came in about 7 home runs low.",
            "(d) No. The second sample is 21.3 too high, the first 7.4 too low. Teams ranged from 146 to 307 home runs, so which 6 you happen to draw matters. That's sampling error, and it's why inferential statistics always comes with a margin of error."),
    },
    {
        "title": "Spot the overreach",
        "concept": "A conclusion can only reach as far as the sample represents.",
        "task": "<p>A gym posts on its website: \"We asked the 85 members working out on Saturday morning, and 92% said they exercise at least 4 days a week. So 92% of adults in our town exercise at least 4 days a week!\" What's wrong with this conclusion?</p>",
        "check": "The 92% itself may be accurate.",
        "hint": "Who was in the sample, and who is the conclusion about?",
        "solution": ans(
            "The 92% is a fine <em>descriptive</em> statistic about those 85 members. The problem is the inference: people at a gym on a Saturday morning are far more active than adults in general, so the sample doesn't represent the town. The conclusion reaches well beyond the population the sample came from. (1.3 covers how to choose samples that do represent a population.)"),
    },
    {
        "title": "Probability or statistics?",
        "concept": "Probability goes from a known population to a sample; inference goes from a sample to an unknown population.",
        "task": """<p>For each question, is it a probability question or an inferential statistics question?</p>
          <ol type="a">
            <li>A die is fair. What is the chance of rolling a 6 three times in a row?</li>
            <li>A die came up 6 on 31 of 100 rolls. Is the die loaded?</li>
            <li>A bag has 5 red and 15 blue marbles. If you draw 2, what is the chance both are red?</li>
            <li>In a taste test, 64 of 100 people preferred the new recipe. Do most customers prefer it?</li>
          </ol>""",
        "check": "Two of each.",
        "hint": "Is the population known at the start (probability), or is the sample all you have (inference)?",
        "solution": ans(
            "(a) Probability: the die is known to be fair. (b) Inference: from 100 rolls to the die's true behavior.",
            "(c) Probability: the bag's contents are known. (d) Inference: from 100 tasters to all customers. (You'll run exactly this kind of test in Chapter 8.)"),
    },
]

LEDE = ("The vocabulary of statistics: data, variables, populations and samples, parameters and statistics, and the two "
        "branches of the subject. Includes real MLB data showing sampling error.")


def main():
    numbers()
    render_section(HERE, 1, lede_html=LEDE, notes_html=NOTES, questions=QUESTIONS, minutes="35–45")


if __name__ == "__main__":
    main()

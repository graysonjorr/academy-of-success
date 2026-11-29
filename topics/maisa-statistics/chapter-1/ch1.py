"""Shared pieces for the Maisa Statistics Chapter 1 (The Nature of Probability and Statistics) builds.

  - the real data used across the chapter: the 30 MLB teams of 2019 (the population for the sampling
    examples) and the players who debuted in 2010–2019, both from the Lahman database in data/lahman/
  - the figure style from Chapter 8
  - render_section(): the section page (notes on top, practice questions below)
"""
import sys
from pathlib import Path

import pandas as pd

CH1 = Path(__file__).resolve().parent
sys.path.insert(0, str(CH1.parent / "chapter-8"))
sys.path.insert(0, str(CH1.parent))
import sectionkit  # noqa: E402
from ch8 import BLUE, DATA, GRAY, INK, MUTED, ORANGE, RED, SURFACE, figure, plt, save  # noqa: E402,F401

# ------------------------------------------------------------------- real data
_teams = pd.read_csv(DATA / "lahman" / "Teams.csv")
TEAMS19 = _teams[_teams.yearID == 2019].sort_values("name").reset_index(drop=True)
TEAMS19.index = TEAMS19.index + 1                 # numbered 1–30 alphabetically, as on the page
DIVISIONS = [("AL", "E"), ("AL", "C"), ("AL", "W"), ("NL", "E"), ("NL", "C"), ("NL", "W")]
DIV_NAME = {("AL", "E"): "AL East", ("AL", "C"): "AL Central", ("AL", "W"): "AL West",
            ("NL", "E"): "NL East", ("NL", "C"): "NL Central", ("NL", "W"): "NL West"}

_people = pd.read_csv(DATA / "lahman" / "People.csv")
_people["debut_year"] = pd.to_datetime(_people["debut"], errors="coerce").dt.year
DEBUT_10S = _people[_people["debut_year"].between(2010, 2019)]


def short(name):
    """Team nickname for compact tables: 'Los Angeles Dodgers' -> 'Dodgers'."""
    special = {"Boston Red Sox": "Red Sox", "Chicago White Sox": "White Sox", "Toronto Blue Jays": "Blue Jays",
               "Los Angeles Angels of Anaheim": "Angels"}
    return special.get(name, name.split()[-1])


def team_list_html(cols=3):
    """The 30 teams of 2019, numbered alphabetically, in `cols` columns."""
    rows = []
    per = -(-30 // cols)
    for r in range(1, per + 1):
        cells = []
        for c in range(cols):
            k = r + c * per
            if k <= 30:
                t = TEAMS19.loc[k]
                cells.append(f"<td><strong>{k}</strong></td><td>{t['name']}</td><td>{t.lgID} {t.divID}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    head = "<th>#</th><th>Team</th><th>Div.</th>" * cols
    return f"""<details>
        <summary>The 30 MLB teams of 2019, numbered alphabetically</summary>
        <div class="table-wrap">
        <table>
          <thead><tr>{head}</tr></thead>
          <tbody>
            {"".join(rows)}
          </tbody>
        </table>
        </div>
      </details>"""


# ------------------------------------------------------------------- page
SECTIONS = {
    1: "Descriptive and Inferential Statistics",
    2: "Variables and Types of Data",
    3: "Data Collection and Sampling Techniques",
    4: "Experimental Design",
}


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


def render_section(here, n, *, lede_html, notes_html, questions, minutes):
    sectionkit.render_section(here, 1, n, chapter_title="The Nature of Probability and Statistics", sections=SECTIONS,
                              quiz_note="15 questions, all four sections", lede_html=lede_html, notes_html=notes_html,
                              questions=questions, minutes=minutes, tools=("basic", "calculator"))

"""Shared pieces for the AP Statistics Unit 1 practice lessons (1.2, 1.3) and the unit quiz.

- the Lahman data the lessons use, loaded once
- five_number(), _boxplot() and _curve() from make_figures.py, so the lessons compute quartiles and draw
  boxplots and normal curves exactly the way the notes do (TI-84 quartiles, modified boxplots)
- small HTML helpers for figures and tables on a practice page

Lesson 1.1 predates this file and keeps its own copies of the helpers.
"""
import sys
from pathlib import Path

import pandas as pd

UNIT = Path(__file__).resolve().parent
sys.path.insert(0, str(UNIT))
sys.path.insert(0, str(UNIT.parents[2] / "tools"))

from make_figures import (  # noqa: E402,F401  (importing also sets the shared matplotlib style)
    BLUE, GRAY, INK, MUTED, ORANGE, SURFACE, _boxplot, _curve, five_number, plt,
)
from lessonkit import DATA  # noqa: E402

LAHMAN = DATA / "lahman"

people = pd.read_csv(LAHMAN / "People.csv")
people["debut_year"] = pd.to_datetime(people["debut"], errors="coerce").dt.year
teams = pd.read_csv(LAHMAN / "Teams.csv")
salaries = pd.read_csv(LAHMAN / "Salaries.csv")

debut_50s = people[people["debut_year"].between(1950, 1959)]
debut_10s = people[people["debut_year"].between(2010, 2019)]
t23 = teams[teams["yearID"] == 2023]
sal16 = salaries.loc[salaries["yearID"] == 2016, "salary"].tolist()
heights = debut_10s["height"].tolist()


def fences(xs):
    """(lower fence, upper fence) from the 1.5 × IQR rule."""
    _, q1, _, q3, _ = five_number(xs)
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr


def fig(src, alt, caption=""):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure class="target"><img src="img/{src}" alt="{alt}" loading="lazy">{cap}</figure>'


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def save(f, path):
    f.tight_layout()
    f.savefig(path, bbox_inches="tight")
    plt.close(f)


def strip_axis(ax):
    """A number line: no y axis, no horizontal grid lines."""
    ax.set_yticks([])
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)

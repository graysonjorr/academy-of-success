"""Shared pieces for the Maisa Statistics Chapter 2 (Frequency Distributions and Graphs) builds.

  - real data from the Lahman database in data/lahman/: the 30 teams of 2019, the 261 players who
    debuted in 2019, 2016 player salaries, and league-wide home runs per game by season
  - frequency-distribution builders (categorical, ungrouped, grouped) done the textbook way, and their tables
  - histogram / frequency polygon / ogive drawers in the Chapter 8 figure style
  - render_section(): the section page (notes on top, practice questions below)
"""
import math
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

CH2 = Path(__file__).resolve().parent
sys.path.insert(0, str(CH2.parent / "chapter-8"))
sys.path.insert(0, str(CH2.parent))
import sectionkit  # noqa: E402
from ch8 import BLUE, DATA, GRAY, INK, MUTED, ORANGE, RED, SURFACE, figure, plt, save  # noqa: E402,F401

# ------------------------------------------------------------------- real data
_teams = pd.read_csv(DATA / "lahman" / "Teams.csv")
TEAMS19 = _teams[_teams.yearID == 2019].sort_values("name").reset_index(drop=True)
WINS19 = sorted(int(w) for w in TEAMS19.W)
HR19 = sorted(int(h) for h in TEAMS19.HR)

_people = pd.read_csv(DATA / "lahman" / "People.csv")
_people["debut_year"] = pd.to_datetime(_people["debut"], errors="coerce").dt.year
DEBUT19 = _people[_people.debut_year == 2019]

SAL16 = pd.read_csv(DATA / "lahman" / "Salaries.csv").query("yearID == 2016").salary / 1e6

_era = _teams[_teams.yearID.between(1950, 2019)].groupby("yearID")[["HR", "G"]].sum()
HR_PER_GAME = (_era.HR / _era.G).round(3)          # per team per game, 1950–2019


# ------------------------------------------------------------------- frequency distributions
def width_for(data, k):
    """Class width the textbook way: range ÷ number of classes, rounded UP to a whole number.
    If the division comes out exact, add 1 so the largest value still fits."""
    r = max(data) - min(data)
    w = r / k
    return int(w) + 1 if w == int(w) else math.ceil(w)


def grouped(data, lower, width, k):
    """Rows of a grouped frequency distribution for whole-number data:
    dict(lo, hi, blo, bhi, mid, f, cf) — limits, boundaries, midpoint, frequency, cumulative frequency."""
    rows, cf = [], 0
    for i in range(k):
        lo = lower + i * width
        hi = lo + width - 1
        f = sum(lo <= v <= hi for v in data)
        cf += f
        rows.append(dict(lo=lo, hi=hi, blo=lo - 0.5, bhi=hi + 0.5, mid=(lo + hi) / 2, f=f, cf=cf))
    assert cf == len(data), "data outside the classes"
    return rows


def categorical(values, order=None, other_below=None):
    """[(category, f)] in order of frequency (or `order`), lumping rare categories into 'Other'."""
    c = Counter(values)
    items = c.most_common() if order is None else [(k, c[k]) for k in order]
    if other_below:
        keep = [(k, f) for k, f in items if f >= other_below]
        rest = sum(f for k, f in items if f < other_below)
        items = keep + ([("Other", rest)] if rest else [])
    return items


def pct(f, n):
    return round(100 * f / n, 1)


# ------------------------------------------------------------------- tables
def num(v):
    s = f"{v:g}" if isinstance(v, float) else f"{v:,}"
    return s.replace("-", "−")


def categorical_html(items, cat_name="Class"):
    n = sum(f for _, f in items)
    rows = "".join(f"<tr><td>{k}</td><td>{f}</td><td>{pct(f, n):.1f}%</td></tr>" for k, f in items)
    return f"""<div class="table-wrap"><table>
          <thead><tr><th>{cat_name}</th><th>Frequency</th><th>Percent</th></tr></thead>
          <tbody>{rows}<tr><td><strong>Total</strong></td><td><strong>{n}</strong></td><td></td></tr></tbody>
        </table></div>"""


def grouped_html(rows, cols=("limits", "boundaries", "f"), unit=""):
    """cols from: limits, boundaries, mid, f, cf, rf (relative frequency)."""
    n = rows[-1]["cf"]
    heads = {"limits": "Class limits", "boundaries": "Class boundaries", "mid": "Midpoint", "f": "Frequency",
             "cf": "Cumulative frequency", "rf": "Relative frequency"}

    def cell(r, c):
        return {"limits": f"{r['lo']}–{r['hi']}", "boundaries": f"{r['blo']:g}–{r['bhi']:g}", "mid": f"{r['mid']:g}",
                "f": f"{r['f']}", "cf": f"{r['cf']}", "rf": f"{r['f'] / n:.2f}"}[c]
    head = "".join(f"<th>{heads[c]}{unit if c in ('limits',) else ''}</th>" for c in cols)
    body = "".join("<tr>" + "".join(f"<td>{cell(r, c)}</td>" for c in cols) + "</tr>" for r in rows)
    return f"""<div class="table-wrap"><table>
          <thead><tr>{head}</tr></thead>
          <tbody>{body}</tbody>
        </table></div>"""


def values_html(values, per_row=10):
    rows = [values[i:i + per_row] for i in range(0, len(values), per_row)]
    body = "".join("<tr>" + "".join(f"<td>{num(v)}</td>" for v in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table><tbody>{body}</tbody></table></div>'


# ------------------------------------------------------------------- figures
def style(ax, xlabel, ylabel):
    ax.spines["left"].set_visible(True)
    ax.grid(axis="y", color="#e8e7e1", lw=.6)
    ax.set_axisbelow(True)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def histogram(ax, rows, xlabel, *, relative=False, color=BLUE):
    n = rows[-1]["cf"]
    for r in rows:
        h = r["f"] / n if relative else r["f"]
        ax.bar(r["blo"], h, width=r["bhi"] - r["blo"], align="edge", color=color, edgecolor="white", lw=1.2)
    ax.set_xticks([rows[0]["blo"]] + [r["bhi"] for r in rows])
    style(ax, xlabel, "Relative frequency" if relative else "Frequency")


def polygon(ax, rows, xlabel, *, color=ORANGE):
    w = rows[0]["hi"] - rows[0]["lo"] + 1
    xs = [rows[0]["mid"] - w] + [r["mid"] for r in rows] + [rows[-1]["mid"] + w]
    ys = [0] + [r["f"] for r in rows] + [0]
    ax.plot(xs, ys, color=color, lw=1.8, marker="o", ms=5, zorder=3)
    ax.set_xticks(xs)
    ax.set_ylim(bottom=0)
    style(ax, xlabel, "Frequency")


def ogive(ax, rows, xlabel, *, color=BLUE):
    xs = [rows[0]["blo"]] + [r["bhi"] for r in rows]
    ys = [0] + [r["cf"] for r in rows]
    ax.plot(xs, ys, color=color, lw=1.8, marker="o", ms=5, zorder=3)
    ax.set_xticks(xs)
    ax.set_ylim(0, ys[-1] * 1.08)
    style(ax, xlabel, "Cumulative frequency")


# ------------------------------------------------------------------- page
SECTIONS = {
    1: "Organizing Data",
    2: "Histograms, Frequency Polygons, and Ogives",
    3: "Other Types of Graphs",
}


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


def render_section(here, n, *, lede_html, notes_html, questions, minutes):
    sectionkit.render_section(here, 2, n, chapter_title="Frequency Distributions and Graphs", sections=SECTIONS,
                              quiz_note="15 questions, all three sections", lede_html=lede_html, notes_html=notes_html,
                              questions=questions, minutes=minutes, tools=("basic", "calculator"))

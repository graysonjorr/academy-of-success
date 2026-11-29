"""Shared pieces for the Maisa Statistics Chapter 6 (The Normal Distribution) builds.

  - Table E (area to the left of z) via Chapter 8's area(): z rounded to 2 decimals, 4-decimal areas
  - real data from the Lahman database in data/lahman/: heights of the players who debuted in 2010–2019,
    team wins 2010–2019, 2016 salaries
  - a normal-curve drawer that shades any area, and a full Table E renderer
  - render_section(): the section page (notes on top, practice questions below)
"""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

CH6 = Path(__file__).resolve().parent
sys.path.insert(0, str(CH6.parent / "chapter-8"))
sys.path.insert(0, str(CH6.parent))
import sectionkit  # noqa: E402
from ch8 import BLUE, DATA, GRAY, INK, MUTED, ORANGE, RED, SURFACE, Z, area, figure, plt, save  # noqa: E402,F401

# ------------------------------------------------------------------- real data
_p = pd.read_csv(DATA / "lahman" / "People.csv")
_p["debut_year"] = pd.to_datetime(_p["debut"], errors="coerce").dt.year
HEIGHTS = _p[_p.debut_year.between(2010, 2019)].height.dropna().astype(int).to_numpy()     # 2,394
WEIGHTS = _p[_p.debut_year.between(2010, 2019)].weight.dropna().astype(int).to_numpy()
_t = pd.read_csv(DATA / "lahman" / "Teams.csv")
WINS = _t[_t.yearID.between(2010, 2019)].W.astype(int).to_numpy()                          # 300 team-seasons
SALARIES = (pd.read_csv(DATA / "lahman" / "Salaries.csv").query("yearID == 2016").salary / 1e6).to_numpy()


def zval(x, mu, sigma):
    """z rounded to 2 decimals, as for Table E."""
    return round((x - mu) / sigma, 2)


def right(z):
    return round(1 - area(z), 4)


def between(z1, z2):
    return round(area(z2) - area(z1), 4)


def pearson(x):
    """Pearson's index of skewness, PI = 3(x̄ − median) ÷ s."""
    return 3 * (np.mean(x) - np.median(x)) / np.std(x, ddof=1)


# ------------------------------------------------------------------- figures
def curve(ax, *, lo=None, hi=None, mu=0, sigma=1, xlabel="z", color=BLUE, marks=(), label_area=True, title=""):
    """A normal curve with the area between lo and hi shaded (None = infinite)."""
    xs = np.linspace(mu - 3.8 * sigma, mu + 3.8 * sigma, 600)
    nd = Z if (mu, sigma) == (0, 1) else type(Z)(mu, sigma)
    ys = np.array([nd.pdf(x) for x in xs])
    ax.plot(xs, ys, color=INK, lw=1.4)
    a = -math.inf if lo is None else lo
    b = math.inf if hi is None else hi
    mask = (xs >= a) & (xs <= b)
    ax.fill_between(xs[mask], ys[mask], color=color, alpha=.4, lw=0)
    for m in marks:
        ax.axvline(m, color=color, lw=1, ls="--")
    ax.set_yticks([])
    ax.set_ylim(0, ys.max() * 1.15)
    ax.set_xlim(xs[0], xs[-1])
    ax.set_xlabel(xlabel)
    if title:
        ax.set_title(title, fontsize=9.5)


def table_e_html():
    """Table E: area to the left of z, for z from −3.49 to 3.49."""
    head = "".join(f"<th>.0{k}</th>" for k in range(10))

    def row(z0, neg):
        cells = []
        for k in range(10):
            z = -(abs(z0) + k / 100) if neg else z0 + k / 100
            cells.append(f"<td>{area(z):.4f}</td>")
        lab = f"−{abs(z0):.1f}" if neg else f"{z0:.1f}"
        return f"<tr><th>{lab}</th>{''.join(cells)}</tr>"
    neg = "".join(row(z0 / 10, True) for z0 in range(34, -1, -1))
    pos = "".join(row(z0 / 10, False) for z0 in range(0, 35))
    return f"""<details>
        <summary>Table E: area to the left of z (z from −3.49 to 3.49)</summary>
        <div class="table-wrap"><table>
          <thead><tr><th>z</th>{head}</tr></thead>
          <tbody>{neg}{pos}</tbody>
        </table></div>
        <p class="muted">Read the row for the first decimal and the column for the second. For z = −1.37: row −1.3, column .07 → 0.0853. Below −3.49 use 0.0001; above 3.49 use 0.9999.</p>
      </details>"""


# ------------------------------------------------------------------- page
SECTIONS = {
    1: "Normal Distributions",
    2: "Applications of the Normal Distribution",
    3: "The Central Limit Theorem",
}


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


def render_section(here, n, *, lede_html, notes_html, questions, minutes):
    sectionkit.render_section(here, 6, n, chapter_title="The Normal Distribution", sections=SECTIONS,
                              quiz_note="15 questions, all three sections", lede_html=lede_html, notes_html=notes_html,
                              questions=questions, minutes=minutes, tools=("calculator", "+ Table E"))

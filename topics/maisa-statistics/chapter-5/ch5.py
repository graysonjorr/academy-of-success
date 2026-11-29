"""Shared pieces for the Maisa Statistics Chapter 5 (Discrete Probability Distributions) builds.

  - real data from the Lahman database in data/lahman/: 100-win teams per season (1961–2019), complete games per
    team (2019), the 2019 league batting average, and batting hands of the players who debuted in 2010–2019
  - mean / variance / standard deviation of a probability distribution, binomial probabilities
  - a probability-table renderer and a probability-histogram drawer in the Chapter 8 figure style
  - render_section(): the section page (notes on top, practice questions below)
"""
import math
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import numpy as np
import pandas as pd

CH5 = Path(__file__).resolve().parent
sys.path.insert(0, str(CH5.parent / "chapter-8"))
sys.path.insert(0, str(CH5.parent))
import sectionkit  # noqa: E402
from ch8 import BLUE, DATA, GRAY, INK, MUTED, ORANGE, SURFACE, figure, plt, save  # noqa: E402,F401

# ------------------------------------------------------------------- real data
_t = pd.read_csv(DATA / "lahman" / "Teams.csv")
_seasons = _t[_t.yearID.between(1961, 2019)]
WINS100 = Counter(int((g.W >= 100).sum()) for _, g in _seasons.groupby("yearID"))   # value -> number of seasons
CG19 = Counter(int(c) for c in _t[_t.yearID == 2019].CG)                             # value -> number of teams
_t19 = _t[_t.yearID == 2019]
LEAGUE_H, LEAGUE_AB = int(_t19.H.sum()), int(_t19.AB.sum())

_p = pd.read_csv(DATA / "lahman" / "People.csv")
_p["debut_year"] = pd.to_datetime(_p["debut"], errors="coerce").dt.year
PLAYERS10S = _p[_p.debut_year.between(2010, 2019)]
P_LEFT = F(int((PLAYERS10S.bats == "L").sum()), len(PLAYERS10S))                      # 689/2394
_shuffled = PLAYERS10S.sample(frac=1, random_state=0)
_groups = (_shuffled.bats.values[:2390] == "L").reshape(239, 10).sum(axis=1)
LEFTY_GROUPS = Counter(int(k) for k in _groups)                                      # lefties per group of 10 -> groups


# ------------------------------------------------------------------- distributions
def dist_from_counts(counts):
    n = sum(counts.values())
    return {x: F(counts[x], n) for x in sorted(counts)}


def mu(d):
    return sum(x * p for x, p in d.items())


def ex2(d):
    return sum(x * x * p for x, p in d.items())


def var(d):
    return ex2(d) - mu(d) ** 2


def sd(d):
    return math.sqrt(var(d))


def binom(n, p, x):
    return math.comb(n, x) * p ** x * (1 - p) ** (n - x)


def binom_cdf(n, p, x):
    return sum(binom(n, p, k) for k in range(x + 1))


def d3(x):
    return f"{float(x):.3f}"


# ------------------------------------------------------------------- tables and figures
def dist_html(d, xname="X", fmt=lambda p: d3(p), extra=None):
    """A horizontal probability table: X row and P(X) row (and an optional extra row)."""
    head = "".join(f"<th>{x}</th>" for x in d)
    row = "".join(f"<td>{fmt(p)}</td>" for p in d.values())
    ex = ""
    if extra:
        label, vals = extra
        ex = f"<tr><th>{label}</th>" + "".join(f"<td>{v}</td>" for v in vals) + "</tr>"
    return f"""<div class="table-wrap"><table>
          <thead><tr><th>{xname}</th>{head}</tr></thead>
          <tbody>{ex}<tr><th>P(X)</th>{row}</tr></tbody>
        </table></div>"""


def prob_hist(ax, d, xlabel, *, color=BLUE, mark_mu=False, ylim=None):
    xs = list(d)
    ax.bar(xs, [float(p) for p in d.values()], width=1, color=color, edgecolor="white", lw=1.2)
    ax.set_xticks(xs)
    ax.spines["left"].set_visible(True)
    ax.grid(axis="y", color="#e8e7e1", lw=.6)
    ax.set_axisbelow(True)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("P(X)")
    if ylim:
        ax.set_ylim(0, ylim)
    if mark_mu:
        m = float(mu(d))
        ax.axvline(m, color=INK, lw=1.6, ls="--", zorder=3)
        top = ax.get_ylim()[1]
        ax.text(m + .08, top * .92, f"μ = {m:.2f}", color=INK, fontsize=8.5, zorder=4)


# ------------------------------------------------------------------- page
SECTIONS = {
    1: "Probability Distributions",
    2: "Mean, Variance, Standard Deviation, and Expectation",
    3: "The Binomial Distribution",
}


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


def render_section(here, n, *, lede_html, notes_html, questions, minutes):
    sectionkit.render_section(here, 5, n, chapter_title="Discrete Probability Distributions", sections=SECTIONS,
                              quiz_note="15 questions, all three sections", lede_html=lede_html, notes_html=notes_html,
                              questions=questions, minutes=minutes, tools=("calculator", "binompdf"))

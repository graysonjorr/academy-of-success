"""Shared pieces for the Maisa Statistics Chapter 4 (Probability and Counting Rules) builds.

  - real data from the Lahman database in data/lahman/: batting and throwing hands, and birth countries, of the
    2,394 players who debuted in 2010–2019 (as contingency tables), and 2019 team records
  - exact probability arithmetic with fractions, counting functions (n!, nPr, nCr)
  - a contingency-table renderer, tree-diagram and Venn-diagram drawers in the Chapter 8 figure style
  - render_section(): the section page (notes on top, practice questions below)
"""
import math
import sys
from fractions import Fraction as F
from pathlib import Path

import pandas as pd

CH4 = Path(__file__).resolve().parent
sys.path.insert(0, str(CH4.parent / "chapter-8"))
sys.path.insert(0, str(CH4.parent))
import sectionkit  # noqa: E402
from ch8 import BLUE, DATA, GRAY, INK, MUTED, ORANGE, SURFACE, figure, plt, save  # noqa: E402,F401

# ------------------------------------------------------------------- real data
_p = pd.read_csv(DATA / "lahman" / "People.csv")
_p["debut_year"] = pd.to_datetime(_p["debut"], errors="coerce").dt.year
PLAYERS = _p[_p.debut_year.between(2010, 2019)].copy()          # 2,394 players
SWITCH_PITCHERS = PLAYERS[PLAYERS.throws == "S"]                 # Pat Venditte
BT_PLAYERS = PLAYERS[PLAYERS.throws.isin(["L", "R"])]             # 2,393: bats × throws table leaves him out
BATS = PLAYERS.bats.value_counts().to_dict()                     # over all 2,394


def crosstab(rows, cols, row_order, col_order):
    t = pd.crosstab(rows, cols)
    return {r: {c: int(t.loc[r, c]) for c in col_order} for r in row_order}


BT = crosstab(BT_PLAYERS.bats, BT_PLAYERS.throws, ["R", "L", "B"], ["R", "L"])
PLAYERS["origin"] = PLAYERS.birthCountry.eq("USA").map({True: "USA", False: "Other"})
OB = crosstab(PLAYERS.origin, PLAYERS.bats, ["USA", "Other"], ["R", "L", "B"])

_t = pd.read_csv(DATA / "lahman" / "Teams.csv")
TEAMS19 = _t[_t.yearID == 2019]


# ------------------------------------------------------------------- arithmetic
def fact(n):
    return math.factorial(n)


def nPr(n, r):
    return math.perm(n, r)


def nCr(n, r):
    return math.comb(n, r)


def d3(x):
    """Probability to 3 decimal places, as a string."""
    return f"{float(x):.3f}"


def frac(x):
    x = F(x)
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else f"{x.numerator}"


# ------------------------------------------------------------------- tables
LABELS = {"R": "Right", "L": "Left", "B": "Both", "USA": "USA", "Other": "Other countries"}


def table_html(t, row_title, col_title):
    rows = list(t)
    cols = list(t[rows[0]])
    col_tot = {c: sum(t[r][c] for r in rows) for c in cols}
    n = sum(col_tot.values())
    head = "".join(f"<th>{LABELS.get(c, c)}</th>" for c in cols)
    body = "".join(f"<tr><td><strong>{LABELS.get(r, r)}</strong></td>" + "".join(f"<td>{t[r][c]:,}</td>" for c in cols)
                   + f"<td>{sum(t[r].values()):,}</td></tr>" for r in rows)
    foot = "<tr><td><strong>Total</strong></td>" + "".join(f"<td>{col_tot[c]:,}</td>" for c in cols) + f"<td><strong>{n:,}</strong></td></tr>"
    return f"""<div class="table-wrap"><table>
          <thead><tr><th>{row_title} ↓ &nbsp; {col_title} →</th>{head}<th>Total</th></tr></thead>
          <tbody>{body}{foot}</tbody>
        </table></div>"""


# ------------------------------------------------------------------- figures
def tree(ax, levels, *, labels=("B", "G"), probs=None, leaf_text=None):
    """A full binary tree with `levels` stages. probs: list per level of (p_first, p_second) strings or None."""
    ax.axis("off")
    leaves = 2 ** levels
    ax.set_xlim(-0.2, levels + 1.6)
    ax.set_ylim(-0.6, leaves - 0.4)

    def ypos(level, idx):
        span = leaves / 2 ** level
        return leaves - (idx + 0.5) * span - 0.5

    paths = {(0, 0): ""}
    for lv in range(levels):
        for i in range(2 ** lv):
            y0 = ypos(lv, i)
            for b in (0, 1):
                j = 2 * i + b
                y1 = ypos(lv + 1, j)
                ax.plot([lv, lv + 1], [y0, y1], color=GRAY, lw=1)
                ax.text(lv + 1, y1, labels[b], ha="center", va="center", fontsize=9, color=INK,
                        bbox=dict(boxstyle="circle,pad=0.25", fc=SURFACE, ec=MUTED, lw=.8))
                if probs:
                    ax.text(lv + .5, (y0 + y1) / 2 + (0.18 if b == 0 else -0.18), probs[lv][b], ha="center",
                            va="center", fontsize=7.5, color=MUTED)
                paths[(lv + 1, j)] = paths[(lv, i)] + labels[b]
    for j in range(leaves):
        txt = leaf_text(paths[(levels, j)]) if leaf_text else paths[(levels, j)]
        ax.text(levels + .35, ypos(levels, j), txt, va="center", fontsize=8.5, color=INK)


def venn(ax, a_only, both, b_only, a_label, b_label, outside=None):
    from matplotlib.patches import Circle
    ax.add_patch(Circle((0, 0), 1, fc=BLUE, alpha=.25, ec=BLUE, lw=1.4))
    ax.add_patch(Circle((1.1, 0), 1, fc=ORANGE, alpha=.25, ec=ORANGE, lw=1.4))
    ax.text(-0.45, 0, str(a_only), ha="center", va="center", fontsize=11, color=INK)
    ax.text(0.55, 0, str(both), ha="center", va="center", fontsize=11, color=INK, fontweight="bold")
    ax.text(1.55, 0, str(b_only), ha="center", va="center", fontsize=11, color=INK)
    ax.text(-0.3, 1.15, a_label, ha="center", fontsize=9, color=BLUE)
    ax.text(1.4, 1.15, b_label, ha="center", fontsize=9, color=ORANGE)
    if outside is not None:
        ax.text(2.45, -1.05, f"neither: {outside}", ha="right", fontsize=8.5, color=MUTED)
    ax.set_xlim(-1.2, 2.5)
    ax.set_ylim(-1.25, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")


# ------------------------------------------------------------------- page
SECTIONS = {
    1: "Sample Spaces and Probability",
    2: "The Addition Rules for Probability",
    3: "The Multiplication Rules and Conditional Probability",
    4: "Counting Rules",
    5: "Probability and Counting Rules",
}


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


def render_section(here, n, *, lede_html, notes_html, questions, minutes):
    sectionkit.render_section(here, 4, n, chapter_title="Probability and Counting Rules", sections=SECTIONS,
                              quiz_note="15 questions, all five sections", lede_html=lede_html, notes_html=notes_html,
                              questions=questions, minutes=minutes, tools=("basic", "calculator"))

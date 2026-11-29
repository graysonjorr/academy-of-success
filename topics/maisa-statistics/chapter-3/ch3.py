"""Shared pieces for the Maisa Statistics Chapter 3 (Data Description) builds.

  - the real data (reused from Chapter 2's ch2.py, plus 1950s player heights and 1968 team home runs)
  - the textbook statistics: mean, median, modes, midrange, sample/population variance, grouped mean and
    variance, z-scores, percentile ranks and values, quartiles (median-of-halves, the same method the TI-84
    uses), five-number summaries and outlier fences
  - a boxplot drawer in the Chapter 8 figure style
  - render_section(): the section page (notes on top, practice questions below)
"""
import math
import statistics as st
import sys
from pathlib import Path

import pandas as pd

CH3 = Path(__file__).resolve().parent
sys.path.insert(0, str(CH3.parent / "chapter-2"))
sys.path.insert(0, str(CH3.parent))
import sectionkit  # noqa: E402
from ch2 import (BLUE, DATA, DEBUT19, GRAY, HR19, INK, MUTED, ORANGE, SAL16, SURFACE, TEAMS19, WINS19,  # noqa: E402,F401
                 figure, grouped, grouped_html, plt, save, style, values_html)

AL = sorted(int(w) for w in TEAMS19[TEAMS19.lgID == "AL"].W)
NL = sorted(int(w) for w in TEAMS19[TEAMS19.lgID == "NL"].W)
SALARIES = sorted(float(s) for s in SAL16)
HEIGHTS19 = sorted(int(h) for h in DEBUT19.height)
WEIGHTS19 = sorted(int(w) for w in DEBUT19.weight)

_teams = pd.read_csv(DATA / "lahman" / "Teams.csv")
HR68 = _teams[_teams.yearID == 1968]
_p = pd.read_csv(DATA / "lahman" / "People.csv")
_p["debut_year"] = pd.to_datetime(_p["debut"], errors="coerce").dt.year
HEIGHTS50S = sorted(int(h) for h in _p[_p.debut_year.between(1950, 1959)].height.dropna())


# ------------------------------------------------------------------- statistics
def mean(x):
    return sum(x) / len(x)


def median(x):
    return st.median(x)


def modes(x):
    """All values tied for most frequent, or [] if every value occurs once."""
    m = st.multimode(x)
    return [] if len(m) == len(set(x)) else sorted(m)


def midrange(x):
    return (min(x) + max(x)) / 2


def var_s(x):
    m = mean(x)
    return sum((v - m) ** 2 for v in x) / (len(x) - 1)


def var_p(x):
    m = mean(x)
    return sum((v - m) ** 2 for v in x) / len(x)


def sd_s(x):
    return math.sqrt(var_s(x))


def sd_p(x):
    return math.sqrt(var_p(x))


def grouped_stats(mids, freqs):
    """(mean, sample variance) from a grouped distribution."""
    n = sum(freqs)
    sfx = sum(f * m for f, m in zip(freqs, mids))
    sfx2 = sum(f * m * m for f, m in zip(freqs, mids))
    return sfx / n, (n * sfx2 - sfx ** 2) / (n * (n - 1)), sfx, sfx2


def quartiles(x):
    """(Q1, Q2, Q3) by the median-of-halves method; the median is left out of both halves when n is odd."""
    x = sorted(x)
    n, h = len(x), len(x) // 2
    lo, hi = x[:h], (x[h + 1:] if n % 2 else x[h:])
    return median(lo), median(x), median(hi)


def five(x):
    q1, q2, q3 = quartiles(x)
    return min(x), q1, q2, q3, max(x)


def fences(x):
    q1, _, q3 = quartiles(x)
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr


def percentile_rank(x, v):
    """Textbook percentile rank: (number of values below v + 0.5) ÷ n × 100, rounded to a whole number."""
    below = sum(1 for a in x if a < v)
    return round((below + 0.5) / len(x) * 100)


def percentile_value(x, p):
    """Textbook value at the pth percentile: c = n·p/100; if c isn't whole, round up and take that value;
    if it is whole, average the cth and (c+1)th values."""
    x = sorted(x)
    c = len(x) * p / 100
    if c != int(c):
        return x[math.ceil(c) - 1]
    c = int(c)
    return (x[c - 1] + x[c]) / 2


def z(v, m, s):
    return round((v - m) / s, 2)


# ------------------------------------------------------------------- figures
def boxplot(ax, data, labels, *, colors=None, xlabel="", modified=True):
    """Horizontal boxplots (modified: whiskers stop at the most extreme non-outliers, outliers as dots)."""
    colors = colors or [BLUE] * len(data)
    for i, (x, c) in enumerate(zip(data, colors)):
        y = len(data) - i
        q1, q2, q3 = quartiles(x)
        lo, hi = fences(x) if modified else (-math.inf, math.inf)
        inside = [v for v in x if lo <= v <= hi]
        out = [v for v in x if v < lo or v > hi]
        ax.add_patch(plt.Rectangle((q1, y - .22), q3 - q1, .44, fc=c, ec=INK, lw=1, alpha=.85))
        ax.plot([q2, q2], [y - .22, y + .22], color="white", lw=2.2)
        ax.plot([min(inside), q1], [y, y], color=INK, lw=1)
        ax.plot([q3, max(inside)], [y, y], color=INK, lw=1)
        for e in (min(inside), max(inside)):
            ax.plot([e, e], [y - .12, y + .12], color=INK, lw=1)
        if out:
            ax.scatter(out, [y] * len(out), s=16, facecolor="white", edgecolor=INK, lw=.9, zorder=3)
    ax.set_yticks(range(len(data), 0, -1))
    ax.set_yticklabels(labels)
    ax.set_ylim(.4, len(data) + .6)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="x", color="#e8e7e1", lw=.6)
    ax.set_axisbelow(True)
    ax.set_xlabel(xlabel)


# ------------------------------------------------------------------- HTML helpers
def f1(v):
    return f"{v:.1f}".replace("-", "−")


def deviation_table_html(x, name="x"):
    m = mean(x)
    rows = "".join(f"<tr><td>{v}</td><td>{v - m:g}</td><td>{(v - m) ** 2:g}</td></tr>".replace("-", "−") for v in x)
    tot = sum((v - m) ** 2 for v in x)
    return f"""<div class="table-wrap"><table>
          <thead><tr><th>{name}</th><th>{name} − x̄</th><th>({name} − x̄)²</th></tr></thead>
          <tbody>{rows}<tr><td><strong>Σ = {sum(x)}</strong></td><td><strong>0</strong></td><td><strong>{tot:g}</strong></td></tr></tbody>
        </table></div>"""


def pre(text):
    return f"<pre><code>{text}</code></pre>"


# ------------------------------------------------------------------- page
SECTIONS = {
    1: "Measures of Central Tendency",
    2: "Measures of Variation",
    3: "Measures of Position",
    4: "Exploratory Data Analysis",
}


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


def render_section(here, n, *, lede_html, notes_html, questions, minutes):
    sectionkit.render_section(here, 3, n, chapter_title="Data Description", sections=SECTIONS,
                              quiz_note="15 questions, all four sections", lede_html=lede_html, notes_html=notes_html,
                              questions=questions, minutes=minutes, tools=("calculator", "1-Var Stats"))

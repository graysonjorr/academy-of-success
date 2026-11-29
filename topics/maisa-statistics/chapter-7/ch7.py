"""Shared pieces for the Maisa Statistics Chapter 7 (Confidence Intervals and Sample Size) builds.

  - critical values from Chapter 8 (book z values 1.65 / 1.96 / 2.58 and the computed Table F), so the two
    chapters can't disagree
  - real data from the Lahman database in data/lahman/: heights and batting hands of the 2,394 players who debuted
    in 2010–2019 (the population for every sampling example), and 2016 salaries
  - confidence-interval and sample-size functions, a coverage-figure drawer
  - render_section(): the section page (notes on top, practice questions below)

Rounding follows the textbook: intervals from raw data get one more decimal than the data; from summary statistics,
the same decimals as the mean; proportions to 3 decimals; sample sizes always round UP.
"""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

CH7 = Path(__file__).resolve().parent
sys.path.insert(0, str(CH7.parent / "chapter-8"))
sys.path.insert(0, str(CH7.parent))
import sectionkit  # noqa: E402
from ch8 import (BLUE, DATA, GRAY, INK, MUTED, ORANGE, RED, SURFACE, TABLE_F, Z, figure, plt, save,  # noqa: E402,F401
                 t_crit, z_crit)

# ------------------------------------------------------------------- real data
_p = pd.read_csv(DATA / "lahman" / "People.csv")
_p["debut_year"] = pd.to_datetime(_p["debut"], errors="coerce").dt.year
PLAYERS = _p[_p.debut_year.between(2010, 2019)].dropna(subset=["height"])          # 2,394
HEIGHTS = PLAYERS.height.to_numpy()
MU_H = float(HEIGHTS.mean())                                                         # 73.66…
SIGMA_H = 2.3                                                                        # population σ, rounded
P_LEFT = float((PLAYERS.bats == "L").mean())                                         # 0.288
SALARIES = (pd.read_csv(DATA / "lahman" / "Salaries.csv").query("yearID == 2016").salary / 1e6).to_numpy()

# z for each confidence level, as read from Table E (book values)
ZC = {90: z_crit(0.10, 2), 95: z_crit(0.05, 2), 98: z_crit(0.02, 2), 99: z_crit(0.01, 2)}


# ------------------------------------------------------------------- intervals
def z_interval(xbar, sigma, n, conf):
    e = ZC[conf] * sigma / math.sqrt(n)
    return xbar - e, xbar + e, e


def t_interval(xbar, s, n, conf):
    alpha = round(1 - conf / 100, 2)
    e = t_crit(alpha, 2, n - 1) * s / math.sqrt(n)
    return xbar - e, xbar + e, e


def p_interval(x, n, conf):
    ph = x / n
    e = ZC[conf] * math.sqrt(ph * (1 - ph) / n)
    return ph - e, ph + e, e, ph


def n_mean(sigma, e, conf):
    return math.ceil((ZC[conf] * sigma / e) ** 2 - 1e-9)


def n_prop(e, conf, p=0.5):
    return math.ceil(p * (1 - p) * (ZC[conf] / e) ** 2 - 1e-9)


# ------------------------------------------------------------------- figures
def coverage_fig(ax, intervals, mu, *, xlabel):
    for i, (lo, hi) in enumerate(intervals):
        hit = lo < mu < hi
        ax.plot([lo, hi], [i, i], color=BLUE if hit else RED, lw=1.6 if not hit else 1.1)
        ax.plot([(lo + hi) / 2], [i], "o", ms=2.2, color=BLUE if hit else RED)
    ax.axvline(mu, color=INK, lw=1.2)
    ax.set_yticks([])
    ax.set_ylim(-1, len(intervals))
    ax.set_xlabel(xlabel)


# ------------------------------------------------------------------- page
SECTIONS = {
    1: "Confidence Intervals",
    2: "Confidence Intervals for the Mean When σ Is Known",
    3: "Confidence Intervals for the Mean When σ Is Unknown",
    4: "Confidence Intervals and Sample Size for Proportions",
}


def ans(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)


def render_section(here, n, *, lede_html, notes_html, questions, minutes):
    sectionkit.render_section(here, 7, n, chapter_title="Confidence Intervals and Sample Size", sections=SECTIONS,
                              quiz_note="15 questions, all four sections", lede_html=lede_html, notes_html=notes_html,
                              questions=questions, minutes=minutes)

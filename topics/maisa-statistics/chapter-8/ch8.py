"""Shared pieces for the Maisa Statistics Chapter 8 (Hypothesis Testing) builds.

  - z and t math done the way a student does it with the tables (round the test value to
    2 decimals, read 4-decimal areas), plus the exact values a TI-84 reports
  - Table F (t critical values), computed rather than typed, so it can't have a typo
  - one matplotlib style and a curve drawer for rejection regions and P-values
  - render_section(): the section page (notes on top, practice questions below)

Builds run on the plain python3 (pandas + matplotlib, no scipy), so the t distribution is
integrated numerically here. tables_check() compares it with known table values.
"""
import math
import sys
from pathlib import Path
from statistics import NormalDist

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

CH8 = Path(__file__).resolve().parent
ROOT = CH8.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from lessonkit import DATA, render_practice_page  # noqa: E402,F401

Z = NormalDist()

# ------------------------------------------------------------------- z (Table E)
def area(z):
    """Table E: area to the LEFT of z, with z rounded to 2 decimals, read to 4 decimals."""
    return round(Z.cdf(round(z, 2)), 4)


def p_from_table(z, tail):
    """P-value the way the book does it: round z to 2 decimals, look up the area."""
    a = area(z)
    if tail == "left":
        return a
    if tail == "right":
        return round(1 - a, 4)
    return round(2 * min(a, 1 - a), 4)


def p_exact(z, tail):
    """What the calculator reports (no rounding of z)."""
    if tail == "left":
        return Z.cdf(z)
    if tail == "right":
        return 1 - Z.cdf(z)
    return 2 * (1 - Z.cdf(abs(z)))


# Critical z values as the book reads them from Table E. Halfway cases round outward (1.645 -> 1.65,
# 2.575 -> 2.58), which is what most intro textbooks print. The calculator gives invNorm exactly.
Z_CRIT = {  # (alpha, tails) -> positive critical value
    (0.10, 1): 1.28, (0.05, 1): 1.65, (0.01, 1): 2.33,
    (0.10, 2): 1.65, (0.05, 2): 1.96, (0.01, 2): 2.58,
    (0.025, 1): 1.96, (0.02, 2): 2.33, (0.005, 1): 2.58,
}


def z_crit(alpha, tails):
    v = Z_CRIT[(alpha, tails)]
    assert abs(v - Z.inv_cdf(1 - alpha / tails)) <= 0.0055, (alpha, tails)
    return v


def z_mean(xbar, mu, sigma, n):
    """(test value rounded to 2 decimals, standard error unrounded)."""
    se = sigma / math.sqrt(n)
    return round((xbar - mu) / se, 2), se


def z_prop(x, n, p):
    phat = x / n
    se = math.sqrt(p * (1 - p) / n)
    return round((phat - p) / se, 2), phat, se


# ------------------------------------------------------------------- t (Table F)
def t_pdf(x, df):
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    return c * (1 + x * x / df) ** (-(df + 1) / 2)


def t_cdf(x, df, steps=4000):
    """Simpson's rule from 0 to |x| (accurate to ~1e-10 for the values used here)."""
    a = abs(x)
    if a == 0:
        return 0.5
    xs = np.linspace(0, a, steps + 1)
    ys = t_pdf_vec(xs, df)
    h = a / steps
    half = h / 3 * (ys[0] + ys[-1] + 4 * ys[1:-1:2].sum() + 2 * ys[2:-1:2].sum())
    return 0.5 + half if x > 0 else 0.5 - half


def t_pdf_vec(xs, df):
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    return c * (1 + xs * xs / df) ** (-(df + 1) / 2)


def t_inv(p, df):
    lo, hi = -50.0, 50.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if t_cdf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


ONE_TAIL = [0.10, 0.05, 0.025, 0.01, 0.005]   # Table F columns; two tails = double these
TABLE_F = {df: [round(t_inv(1 - a, df), 3) for a in ONE_TAIL] for df in range(1, 31)}


def t_crit(alpha, tails, df):
    return TABLE_F[df][ONE_TAIL.index(round(alpha / tails, 3))]


def t_mean(xbar, mu, s, n):
    se = s / math.sqrt(n)
    return round((xbar - mu) / se, 2), se


def t_p_exact(t, df, tail):
    if tail == "left":
        return t_cdf(t, df)
    if tail == "right":
        return 1 - t_cdf(t, df)
    return 2 * (1 - t_cdf(abs(t), df))


def t_p_range(t, df, tails):
    """The P-value interval you can read from Table F: (low, high); None means beyond the table."""
    row = TABLE_F[df]
    cols = [a * tails for a in ONE_TAIL]
    a = abs(t)
    if a < row[0]:
        return (cols[0], None)          # P > largest alpha in the table
    if a >= row[-1]:
        return (None, cols[-1])         # P < smallest alpha
    for k in range(len(row) - 1):
        if row[k] <= a < row[k + 1]:
            return (round(cols[k + 1], 3), round(cols[k], 3))


def tables_check():
    """Spot-check the computed tables against printed ones."""
    printed = {9: [1.383, 1.833, 2.262, 2.821, 3.250], 15: [1.341, 1.753, 2.131, 2.602, 2.947],
               19: [1.328, 1.729, 2.093, 2.539, 2.861], 30: [1.310, 1.697, 2.042, 2.457, 2.750]}
    for df, row in printed.items():
        assert TABLE_F[df] == row, (df, TABLE_F[df])
    assert area(-1.96) == 0.0250 and area(1.65) == 0.9505 and area(-2.33) == 0.0099


tables_check()


def table_f_html(rows):
    """A slice of Table F for the page."""
    head = "".join(f"<th>{a:g}</th>" for a in ONE_TAIL)
    head2 = "".join(f"<th>{2 * a:g}</th>" for a in ONE_TAIL)
    body = "\n".join(
        f"            <tr><td><strong>{df}</strong></td>" + "".join(f"<td>{v:.3f}</td>" for v in TABLE_F[df]) + "</tr>"
        for df in rows)
    zrow = "".join(f"<td>{Z.inv_cdf(1 - a):.3f}</td>" for a in ONE_TAIL)
    return f"""<div class="table-wrap">
        <table>
          <thead>
            <tr><th>d.f.</th><th colspan="5">One tail, α =</th></tr>
            <tr><th></th>{head}</tr>
            <tr><th></th><th colspan="5" style="text-align:left">Two tails, α = {", ".join(f"{2 * a:g}" for a in ONE_TAIL)}</th></tr>
          </thead>
          <tbody>
{body}
            <tr><td><strong>z (∞)</strong></td>{zrow}</tr>
          </tbody>
        </table>
      </div>"""


# ------------------------------------------------------------------- figures
BLUE, GRAY, INK, MUTED, SURFACE, ORANGE, RED = "#2a78d6", "#c3c2b7", "#52514e", "#898781", "#fcfcfb", "#d9822b", "#c8553d"
plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 200,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "axes.edgecolor": GRAY,
    "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "font.size": 9.5,
})


def curve(ax, *, crit=(), stat=None, shade="reject", df=None, title="", xlabel="z", pval_tail=None, stat_side="auto"):
    """Draw a z curve (or a t curve when df is given). crit: critical values. shade='reject' shades the
    critical region; stat marks the test value; pval_tail ('left' | 'right' | 'two') shades the P-value area;
    stat_side: which side of its line the test-value label goes ("auto" = toward the middle)."""
    xs = np.linspace(-4, 4, 801)
    ys = t_pdf_vec(xs, df) if df else np.array([Z.pdf(x) for x in xs])
    ax.plot(xs, ys, color=INK, lw=1.4)
    ax.set_yticks([])
    ax.set_ylim(0, max(ys) * 1.22)
    ax.set_xlim(-4, 4)
    ax.set_xlabel(xlabel)
    if title:
        ax.set_title(title)
    if shade == "reject" and crit:
        for c in crit:
            mask = xs <= c if c < 0 else xs >= c
            ax.fill_between(xs[mask], ys[mask], color=RED, alpha=.35, lw=0)
            ax.axvline(c, color=RED, lw=1, ls="--")
            ax.annotate(f"{c:+.2f}" if df is None else f"{c:+.3f}", (c, max(ys) * 1.1), ha="center", color=RED, fontsize=8.5,
                        bbox=dict(fc=SURFACE, ec="none", pad=1.5))
    if pval_tail and stat is not None:
        s = abs(stat)
        masks = {"left": xs <= stat, "right": xs >= stat, "two": (xs <= -s) | (xs >= s)}
        m = masks[pval_tail]
        ax.fill_between(xs, 0, ys, where=m, color=BLUE, alpha=.4, lw=0)
    if stat is not None:
        ax.axvline(stat, color=BLUE, lw=1.8)
        right = stat < 0 if stat_side == "auto" else stat_side == "right"
        ax.annotate(f"test value\n{stat:+.2f}", (stat, max(ys) * .62), xytext=(6 if right else -6, 0), textcoords="offset points",
                    color=BLUE, fontsize=8.5, ha="left" if right else "right", bbox=dict(fc=SURFACE, ec="none", pad=1.5))


def save(fig, path):
    path.parent.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def figure(src, alt, caption=""):
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure class="target"><img src="img/{src}" alt="{alt}" loading="lazy">{cap}</figure>'


# ------------------------------------------------------------------- page
SECTIONS = {
    1: "Steps in Hypothesis Testing",
    2: "z Test for a Mean",
    3: "t Test for a Mean",
    4: "z Test for a Proportion",
}


def up_next(n):
    items = []
    for k, name in SECTIONS.items():
        if k == n:
            continue
        items.append(f'<li><a href="../section-{k}/index.html"><strong>8.{k} {name}</strong></a></li>')
    return f"""
    <section class="prose">
      <h2>Keep going</h2>
      <ul>
        {"".join(items)}
        <li><a href="../quiz.html"><strong>Chapter 8 quiz</strong></a> <span class="muted">(15 questions, all four sections)</span></li>
      </ul>
      <p><a href="../../index.html">← Maisa Statistics course</a></p>
    </section>
"""


def render_section(here, n, *, lede_html, notes_html, questions, minutes):
    render_practice_page(
        here / "index.html",
        key=f"maisa-8-{n}",
        page_title=f"8.{n} {SECTIONS[n]}",
        crumbs=[("maisa statistics", "../../index.html"), ("chapter 8", "../../index.html#ch8"), (f"8.{n}", None)],
        badges=[("Maisa Statistics", ""), ("Chapter 8 · Hypothesis Testing", ""), (f"Section 8.{n}", "")],
        heading_html=f'8.{n} <span class="gradient-text">{SECTIONS[n]}.</span>',
        lede_html=lede_html,
        stats=[(len(questions), "practice questions"), (minutes, "minutes"), ("calculator", "+ tables")],
        intro_html=notes_html,
        questions=questions,
        after_html=up_next(n),
        root="../../../../",
        legal="",
    )
    print(f"8.{n}: all numbers checked. Wrote notes + {len(questions)} questions to {here / 'index.html'}")

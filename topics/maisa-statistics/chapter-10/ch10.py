"""Shared pieces for the Maisa Statistics Chapter 10 (Correlation and Regression) builds.

  - the column sums (Σx, Σy, Σxy, Σx², Σy²) a student builds by hand, and an HTML table of them
  - r, the t test for r, and Table I (critical values of r), computed from Chapter 8's Table F so the
    two tables can't disagree
  - the regression line y′ = a + bx with the book's formulas
  - a scatter-plot helper in the same figure style as Chapter 8
  - render_section(): the section page (notes on top, practice questions below)

Rounding follows the usual textbook convention for this chapter: r, t, a and b to 3 decimals.
"""
import math
import sys
from pathlib import Path

CH10 = Path(__file__).resolve().parent
sys.path.insert(0, str(CH10.parent / "chapter-8"))
from ch8 import (BLUE, DATA, GRAY, INK, MUTED, ORANGE, RED, SURFACE, TABLE_F, figure, plt,  # noqa: E402,F401
                 render_practice_page, save, t_crit, t_p_exact, t_p_range)
import numpy as np  # noqa: E402,F401


# ------------------------------------------------------------------- sums and r
def sums(xs, ys):
    return dict(n=len(xs), sx=sum(xs), sy=sum(ys), sxy=sum(x * y for x, y in zip(xs, ys)),
                sxx=sum(x * x for x in xs), syy=sum(y * y for y in ys))


def r_exact(xs, ys):
    s = sums(xs, ys)
    n = s["n"]
    return (n * s["sxy"] - s["sx"] * s["sy"]) / math.sqrt((n * s["sxx"] - s["sx"] ** 2) * (n * s["syy"] - s["sy"] ** 2))


def r_of(xs, ys):
    """r to 3 decimals, as the student reports it."""
    return round(r_exact(xs, ys), 3)


def t_for_r(r, n):
    """t = r √((n − 2) / (1 − r²)), from r already rounded to 3 decimals; result to 3 decimals."""
    return round(r * math.sqrt((n - 2) / (1 - r * r)), 3)


def r_crit(n, alpha):
    """Table I: two-tailed critical value of r for a sample of n pairs (d.f. = n − 2)."""
    t = t_crit(alpha, 2, n - 2)
    return round(t / math.sqrt(t * t + n - 2), 3)


TABLE_I = {n: (r_crit(n, 0.05), r_crit(n, 0.01)) for n in range(4, 33)}


def tables_check():
    printed = {5: (0.878, 0.959), 6: (0.811, 0.917), 8: (0.707, 0.834), 10: (0.632, 0.765),
               14: (0.532, 0.661), 30: (0.361, 0.463)}
    for n, row in printed.items():
        assert TABLE_I[n] == row, (n, TABLE_I[n])


tables_check()


def table_i_html(ns):
    body = "\n".join(f"            <tr><td><strong>{n}</strong></td><td>{TABLE_I[n][0]:.3f}</td><td>{TABLE_I[n][1]:.3f}</td></tr>"
                     for n in ns)
    return f"""<div class="table-wrap">
        <table>
          <thead><tr><th>n (pairs)</th><th>α = 0.05</th><th>α = 0.01</th></tr></thead>
          <tbody>
{body}
          </tbody>
        </table>
      </div>"""


# ------------------------------------------------------------------- regression line
def line_exact(xs, ys):
    """(a, b) unrounded, using the book's formulas (a doesn't depend on a rounded b)."""
    s = sums(xs, ys)
    n = s["n"]
    den = n * s["sxx"] - s["sx"] ** 2
    b = (n * s["sxy"] - s["sx"] * s["sy"]) / den
    a = (s["sy"] * s["sxx"] - s["sx"] * s["sxy"]) / den
    return a, b


def line_of(xs, ys):
    a, b = line_exact(xs, ys)
    return round(a, 3), round(b, 3)


# ------------------------------------------------------------------- HTML helpers
def fmt(v):
    """Numbers for tables: thousands separators, a real minus sign."""
    s = f"{v:,}" if isinstance(v, int) else f"{v:,.3f}"
    return s.replace("-", "−")


def sums_table_html(xs, ys, xname="x", yname="y", labels=None):
    """The hand-calculation table: label, x, y, xy, x², y², with a Σ row. labels default to 1, 2, 3, …"""
    s = sums(xs, ys)
    labels = labels or [str(k) for k in range(1, len(xs) + 1)]
    rows = [f"<tr><td>{lab}</td><td>{fmt(x)}</td><td>{fmt(y)}</td><td>{fmt(x * y)}</td><td>{fmt(x * x)}</td><td>{fmt(y * y)}</td></tr>"
            for lab, x, y in zip(labels, xs, ys)]
    rows.append("<tr><td><strong>Σ</strong></td>" + "".join(f"<td><strong>{fmt(s[k])}</strong></td>" for k in ("sx", "sy", "sxy", "sxx", "syy"))
                + "</tr>")
    body = "\n            ".join(rows)
    return f"""<div class="table-wrap">
        <table>
          <thead><tr><th></th><th>{xname}</th><th>{yname}</th><th>xy</th><th>x²</th><th>y²</th></tr></thead>
          <tbody>
            {body}
          </tbody>
        </table>
      </div>"""


def data_table_html(xs, ys, xname, yname, labels=None):
    """A plain two-row data table (no products), for questions where the student does the work."""
    head = "".join(f"<th>{l}</th>" for l in labels) if labels else "".join(f"<th>{k}</th>" for k in range(1, len(xs) + 1))
    rx = "".join(f"<td>{fmt(x)}</td>" for x in xs)
    ry = "".join(f"<td>{fmt(y)}</td>" for y in ys)
    return f"""<div class="table-wrap"><table><thead><tr><th></th>{head}</tr></thead>
          <tbody><tr><th>{xname}</th>{rx}</tr><tr><th>{yname}</th>{ry}</tr></tbody></table></div>"""


# ------------------------------------------------------------------- figures
def scatter(ax, xs, ys, *, line=None, title="", xlabel="x", ylabel="y", s=28, color=BLUE, residuals=False, alpha=1):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    ax.scatter(xs, ys, s=s, color=color, alpha=alpha, zorder=3, edgecolor="white", linewidth=.6)
    if line:
        a, b = line
        lo, hi = xs.min(), xs.max()
        pad = (hi - lo) * .04
        gx = np.array([lo - pad, hi + pad])
        ax.plot(gx, a + b * gx, color=INK, lw=1.4, zorder=2)
        if residuals:
            for x, y in zip(xs, ys):
                ax.plot([x, x], [a + b * x, y], color=ORANGE, lw=1.3, zorder=1)
    ax.spines["left"].set_visible(True)
    ax.grid(color="#e8e7e1", lw=.6)
    ax.set_axisbelow(True)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title)


# ------------------------------------------------------------------- page
SECTIONS = {1: "Correlation", 2: "Regression"}


def up_next(n):
    items = [f'<li><a href="../section-{k}/index.html"><strong>10.{k} {name}</strong></a></li>'
             for k, name in SECTIONS.items() if k != n]
    return f"""
    <section class="prose">
      <h2>Keep going</h2>
      <ul>
        {"".join(items)}
        <li><a href="../quiz.html"><strong>Chapter 10 quiz</strong></a> <span class="muted">(15 questions, both sections)</span></li>
      </ul>
      <p><a href="../../index.html">← Maisa Statistics course</a></p>
    </section>
"""


def render_section(here, n, *, lede_html, notes_html, questions, minutes):
    render_practice_page(
        here / "index.html",
        key=f"maisa-10-{n}",
        page_title=f"10.{n} {SECTIONS[n]}",
        crumbs=[("maisa statistics", "../../index.html"), ("chapter 10", "../../index.html#ch10"), (f"10.{n}", None)],
        badges=[("Maisa Statistics", ""), ("Chapter 10 · Correlation and Regression", ""), (f"Section 10.{n}", "")],
        heading_html=f'10.{n} <span class="gradient-text">{SECTIONS[n]}.</span>',
        lede_html=lede_html,
        stats=[(len(questions), "practice questions"), (minutes, "minutes"), ("calculator", "+ tables")],
        intro_html=notes_html,
        questions=questions,
        after_html=up_next(n),
        root="../../../../",
        legal="",
    )
    print(f"10.{n}: all numbers checked. Wrote notes + {len(questions)} questions to {here / 'index.html'}")

"""Draws the figures for the AP Statistics Unit 1 notes into img/.

  img/transport.png     bar chart of a categorical variable (how 200 students get to school)
  img/dot-hist.png      the 20 commute times as a dotplot and a histogram
  img/ogive.png         cumulative relative frequency graph of the commute times
  img/shapes.png        four common shapes: symmetric, skewed right, skewed left, bimodal
  img/boxplot.png       modified boxplot of the commute times, five-number summary labeled
  img/compare.png       parallel boxplots: commute by car vs by bus
  img/empirical.png     the 68-95-99.7 rule on a normal curve (phone battery life)
  img/normal-area.png   two normal calculations: an area from a value, a value from an area

All example data is made up for teaching and lives in this file, so every number quoted in the
notes is checked here with an assert. Same house style as the Data Analytics Module 2 figures.
Run from anywhere:  python topics/ap-statistics/unit-1/make_figures.py   (needs numpy, matplotlib)
"""
import statistics as st
from pathlib import Path
from statistics import NormalDist

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"

BLUE, GRAY, INK, MUTED, SURFACE = "#2a78d6", "#c3c2b7", "#52514e", "#898781", "#fcfcfb"
ORANGE = "#d9822b"
plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 200,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GRAY,
    "axes.grid": True, "axes.axisbelow": True, "grid.color": "#e1e0d9", "grid.linewidth": 0.8,
    "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "font.size": 9.5,
    "figure.titlesize": 13, "figure.titleweight": "bold",
})

# ---- the example data used throughout the notes -------------------------------------------------
TRANSPORT = {"Car": 84, "Bus": 56, "Walk": 30, "Bike": 18, "Other": 12}
CAR = [5, 8, 10, 10, 12, 12, 14, 15, 15, 15, 18, 20, 20, 22, 25, 25, 30, 35, 40, 65]
BUS = [18, 20, 22, 23, 24, 25, 25, 26, 27, 28, 28, 29, 30, 30, 31, 32, 33, 35, 36, 40]
BATTERY = NormalDist(14, 1.5)  # phone battery life in hours


def five_number(xs):
    """Min, Q1, median, Q3, max: quartiles are medians of each half, leaving out the middle value
    when n is odd. This is the method the TI-84 uses and the one AP readers expect."""
    xs = sorted(xs)
    n, h = len(xs), len(xs) // 2
    lower, upper = xs[:h], (xs[h + 1:] if n % 2 else xs[h:])
    return xs[0], st.median(lower), st.median(xs), st.median(upper), xs[-1]


def check_numbers():
    """Every number quoted in index.html."""
    assert sum(TRANSPORT.values()) == 200
    assert len(CAR) == len(BUS) == 20
    assert st.mean(CAR) == 20.8 and round(st.stdev(CAR), 2) == 13.77
    assert five_number(CAR) == (5, 12, 16.5, 25, 65)
    no_out = CAR[:-1]
    assert round(st.mean(no_out), 2) == 18.47 and st.median(no_out) == 15 and round(st.stdev(no_out), 2) == 9.27
    assert st.mean(BUS) == 28.1 and round(st.stdev(BUS), 2) == 5.52
    assert five_number(BUS) == (18, 24.5, 28, 31.5, 40)
    assert round(st.mean(CAR) / 60, 3) == 0.347 and round(st.stdev(CAR) / 60, 2) == 0.23
    assert round(1 - BATTERY.cdf(16), 4) == 0.0912
    assert round(BATTERY.cdf(15) - BATTERY.cdf(12), 4) == 0.6563
    assert round(BATTERY.inv_cdf(0.10), 2) == 12.08
    heights = NormalDist(64.5, 2.5)
    assert round(1 - heights.cdf(70), 4) == 0.0139 and round(heights.inv_cdf(0.95), 2) == 68.61


# ---- figures ------------------------------------------------------------------------------------
def transport():
    labels, counts = list(TRANSPORT), list(TRANSPORT.values())
    fig, ax = plt.subplots(figsize=(7, 3))
    bars = ax.bar(labels, counts, color=[BLUE] + [GRAY] * 4, width=0.65)
    for b, c in zip(bars, counts):
        ax.text(b.get_x() + b.get_width() / 2, c + 2, f"{c}  ({c / 2:.0f}%)", ha="center", fontsize=9, color=INK)
    ax.set_title("Most students get to school by car")
    ax.set_ylabel("Number of students")
    ax.set_ylim(0, 100)
    ax.grid(axis="x", visible=False)
    fig.tight_layout()
    fig.savefig(IMG / "transport.png", bbox_inches="tight")
    plt.close(fig)


def dot_hist():
    fig, (dot, hist) = plt.subplots(1, 2, figsize=(11, 3.2))
    seen = {}
    for x in CAR:
        seen[x] = seen.get(x, 0) + 1
        dot.scatter(x, seen[x], s=42, color=BLUE, edgecolor=SURFACE, linewidth=1)
    dot.set_title("Dotplot: one dot per student")
    dot.set_xlabel("Commute time (minutes)")
    dot.set_yticks([])
    dot.set_ylim(0.4, 9)
    dot.set_xlim(0, 70)
    dot.grid(axis="y", visible=False)
    dot.spines["left"].set_visible(False)

    hist.hist(CAR, bins=range(0, 80, 10), color=BLUE, edgecolor=SURFACE, linewidth=1.5)
    hist.set_title("Histogram: bins of 10 minutes")
    hist.set_xlabel("Commute time (minutes)")
    hist.set_ylabel("Number of students")
    hist.set_xticks(range(0, 80, 10))
    hist.set_yticks(range(0, 11, 2))
    hist.grid(axis="x", visible=False)
    fig.tight_layout(w_pad=3)
    fig.savefig(IMG / "dot-hist.png", bbox_inches="tight")
    plt.close(fig)


def ogive():
    edges = list(range(0, 80, 10))
    cum = [sum(x < e for x in CAR) / len(CAR) for e in edges]
    assert cum == [0, 0.10, 0.55, 0.80, 0.90, 0.95, 0.95, 1.0]
    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.plot(edges, cum, color=BLUE, marker="o", markersize=5, linewidth=2)
    # reading the 80th percentile off the graph
    ax.plot([0, 30, 30], [0.80, 0.80, 0], color=ORANGE, linestyle="--", linewidth=1.3)
    ax.annotate("80% of students commute\nless than 30 minutes", xy=(30, 0.80), xytext=(38, 0.55),
                fontsize=9, color=INK, arrowprops=dict(arrowstyle="->", color=MUTED))
    ax.set_title("Cumulative relative frequency: what fraction is below each value?")
    ax.set_xlabel("Commute time (minutes)")
    ax.set_ylabel("Cumulative relative frequency")
    ax.set_xlim(0, 70)
    ax.set_ylim(0, 1.05)
    ax.set_xticks(edges)
    fig.tight_layout()
    fig.savefig(IMG / "ogive.png", bbox_inches="tight")
    plt.close(fig)


def shapes():
    rng = np.random.default_rng(7)
    data = {
        "Roughly symmetric": rng.normal(50, 10, 3000),
        "Skewed right": 20 + rng.gamma(2, 8, 3000),
        "Skewed left": 100 - rng.gamma(2, 8, 3000),
        "Bimodal": np.concatenate([rng.normal(35, 6, 1500), rng.normal(70, 6, 1500)]),
    }
    tails = {"Roughly symmetric": "", "Skewed right": "long tail →", "Skewed left": "← long tail", "Bimodal": "two peaks"}
    fig, axes = plt.subplots(1, 4, figsize=(11, 2.6))
    for ax, (name, xs) in zip(axes, data.items()):
        ax.hist(xs, bins=20, color=BLUE, edgecolor=SURFACE, linewidth=0.8)
        ax.set_title(name, fontsize=10)
        ax.set_yticks([])
        ax.set_xticks([])
        ax.grid(False)
        x, ha = {"Skewed right": (0.97, "right"), "Skewed left": (0.03, "left"), "Bimodal": (0.5, "center")}.get(name, (0, ""))
        if ha:
            ax.text(x, 0.85, tails[name], transform=ax.transAxes, ha=ha, fontsize=9, color=MUTED)
    fig.tight_layout(w_pad=1.5)
    fig.savefig(IMG / "shapes.png", bbox_inches="tight")
    plt.close(fig)


def _boxplot(ax, xs, y, color):
    """A modified boxplot drawn by hand so the whiskers and outliers follow the AP rules exactly."""
    mn, q1, med, q3, mx = five_number(xs)
    iqr = q3 - q1
    lo_f, hi_f = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    inside = [x for x in xs if lo_f <= x <= hi_f]
    outliers = [x for x in xs if x < lo_f or x > hi_f]
    h = 0.32
    ax.add_patch(plt.Rectangle((q1, y - h / 2), q3 - q1, h, facecolor=color, alpha=0.25, edgecolor=color, linewidth=1.6))
    ax.plot([med, med], [y - h / 2, y + h / 2], color=color, linewidth=2.4)
    for a, b in [(min(inside), q1), (q3, max(inside))]:
        ax.plot([a, b], [y, y], color=color, linewidth=1.6)
    for end in (min(inside), max(inside)):
        ax.plot([end, end], [y - h / 4, y + h / 4], color=color, linewidth=1.6)
    ax.scatter(outliers, [y] * len(outliers), s=40, facecolor=SURFACE, edgecolor=color, linewidth=1.6, zorder=3)
    return mn, q1, med, q3, mx, min(inside), max(inside), outliers


def boxplot():
    fig, ax = plt.subplots(figsize=(9, 2.6))
    mn, q1, med, q3, mx, lo, hi, outliers = _boxplot(ax, CAR, 0, BLUE)
    assert (lo, hi, outliers) == (5, 40, [65])
    for x, lab in [(mn, "Min = 5"), (q1, "Q1 = 12"), (med, "Median = 16.5"), (q3, "Q3 = 25"), (hi, "largest non-outlier = 40"), (65, "outlier = 65")]:
        up = lab.startswith(("Q1", "Q3", "outlier"))
        ax.annotate(lab, xy=(x, 0.17 if up else -0.17), xytext=(x, 0.42 if up else -0.42), ha="center", fontsize=8.8, color=INK,
                    va="bottom" if up else "top", arrowprops=dict(arrowstyle="-", color=GRAY))
    ax.axvline(44.5, color=ORANGE, linestyle=":", linewidth=1.3)
    ax.text(45.3, 0.62, "upper fence: Q3 + 1.5·IQR = 44.5", fontsize=8.5, color=ORANGE, va="top")
    ax.set_title("Commute times by car (n = 20)")
    ax.set_xlabel("Commute time (minutes)")
    ax.set_yticks([])
    ax.set_ylim(-0.75, 0.75)
    ax.set_xlim(0, 70)
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMG / "boxplot.png", bbox_inches="tight")
    plt.close(fig)


def compare():
    fig, ax = plt.subplots(figsize=(9, 2.8))
    _boxplot(ax, CAR, 1, BLUE)
    _boxplot(ax, BUS, 0, ORANGE)
    ax.set_yticks([1, 0])
    ax.set_yticklabels(["Car (n = 20)", "Bus (n = 20)"])
    ax.tick_params(axis="y", length=0, labelsize=10, labelcolor=INK)
    ax.set_ylim(-0.5, 1.5)
    ax.set_xlim(0, 70)
    ax.set_title("Bus riders have a longer typical commute; car commutes vary much more")
    ax.set_xlabel("Commute time (minutes)")
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMG / "compare.png", bbox_inches="tight")
    plt.close(fig)


def _curve(ax, dist):
    xs = np.linspace(dist.mean - 4 * dist.stdev, dist.mean + 4 * dist.stdev, 400)
    ys = np.array([dist.pdf(x) for x in xs])
    ax.plot(xs, ys, color=INK, linewidth=1.6)
    ax.set_yticks([])
    ax.grid(False)
    ax.spines["left"].set_visible(False)
    ax.set_ylim(0, max(ys) * 1.45)
    return xs, ys


def empirical():
    d = BATTERY
    fig, ax = plt.subplots(figsize=(9, 3.4))
    xs, ys = _curve(ax, d)
    for k, alpha in [(3, 0.12), (2, 0.22), (1, 0.38)]:
        m = (xs >= d.mean - k * d.stdev) & (xs <= d.mean + k * d.stdev)
        ax.fill_between(xs[m], ys[m], color=BLUE, alpha=alpha, linewidth=0)
    top = max(ys)
    for k, pct, h in [(1, "68%", 1.08), (2, "95%", 1.22), (3, "99.7%", 1.36)]:
        a, b = d.mean - k * d.stdev, d.mean + k * d.stdev
        ax.annotate("", xy=(a, top * h), xytext=(b, top * h), arrowprops=dict(arrowstyle="<->", color=MUTED))
        ax.text(d.mean, top * h + top * 0.015, f"{pct} within {k} SD", ha="center", va="bottom", fontsize=8.8, color=INK)
    ticks = [d.mean + k * d.stdev for k in range(-3, 4)]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:g}\n({k:+d} SD)" if k else f"{t:g}\n(mean)" for t, k in zip(ticks, range(-3, 4))])
    ax.set_xlabel("Battery life (hours)")
    ax.set_title("Battery life ~ N(14, 1.5): the 68–95–99.7 rule")
    fig.tight_layout()
    fig.savefig(IMG / "empirical.png", bbox_inches="tight")
    plt.close(fig)


def normal_area():
    d = BATTERY
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3))
    xs, ys = _curve(a1, d)
    m = xs >= 16
    a1.fill_between(xs[m], ys[m], color=BLUE, alpha=0.5, linewidth=0)
    a1.axvline(16, color=BLUE, linewidth=1)
    a1.annotate("area = 0.0912", xy=(16.6, d.pdf(16.6) * 0.5), xytext=(17.2, max(ys) * 0.7), fontsize=9, color=INK,
                arrowprops=dict(arrowstyle="->", color=MUTED))
    a1.set_xticks([11, 14, 16, 17])
    a1.set_title("Value → area: P(X > 16)")
    a1.set_xlabel("Battery life (hours)    z = (16 − 14) / 1.5 = 1.33")

    xs, ys = _curve(a2, d)
    cut = d.inv_cdf(0.10)
    m = xs <= cut
    a2.fill_between(xs[m], ys[m], color=ORANGE, alpha=0.5, linewidth=0)
    a2.axvline(cut, color=ORANGE, linewidth=1)
    a2.annotate("area = 0.10", xy=(cut - 0.6, d.pdf(cut - 0.6) * 0.4), xytext=(9.3, max(ys) * 0.7), fontsize=9, color=INK,
                arrowprops=dict(arrowstyle="->", color=MUTED))
    a2.set_xticks([11, 12.08, 14, 17])
    a2.set_xticklabels(["11", "12.08", "14", "17"])
    a2.set_title("Area → value: the 10th percentile")
    a2.set_xlabel("Battery life (hours)    x = 14 + (−1.28)(1.5) = 12.08")
    fig.tight_layout(w_pad=3)
    fig.savefig(IMG / "normal-area.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    check_numbers()
    IMG.mkdir(exist_ok=True)
    for draw in (transport, dot_hist, ogive, shapes, boxplot, compare, empirical, normal_area):
        draw()
    print("All numbers checked. Wrote 8 figures to", IMG)

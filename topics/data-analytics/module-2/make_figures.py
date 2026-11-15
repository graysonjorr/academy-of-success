"""Draws the figures for the Module 2 notes into img/.

  img/anscombe.png    Anscombe's quartet: four datasets with the same summary statistics
  img/highlight.png   the same bar chart two ways: a color per bar vs. one highlighted bar

Uses the same house style as the Moneyball Charts lesson (BLUE for the subject, GRAY for context).
Run from anywhere:  python topics/data-analytics/module-2/make_figures.py   (needs pandas, matplotlib)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
IMG = HERE / "img"

BLUE, GRAY, INK, MUTED, SURFACE = "#2a78d6", "#c3c2b7", "#52514e", "#898781", "#fcfcfb"
plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 200,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GRAY,
    "axes.grid": True, "axes.axisbelow": True, "grid.color": "#e1e0d9", "grid.linewidth": 0.8,
    "axes.titlesize": 11, "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "font.size": 9.5,
    "figure.titlesize": 13, "figure.titleweight": "bold",
})

# Anscombe (1973), "Graphs in Statistical Analysis", The American Statistician 27(1).
X = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
ANSCOMBE = {
    "I": (X, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    "II": (X, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    "III": (X, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    "IV": ([8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8], [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
}
STORIES = {"I": "a straight-line trend", "II": "a curve", "III": "a line plus one outlier", "IV": "one point does all the work"}


def anscombe():
    fig, axes = plt.subplots(1, 4, figsize=(11, 3.1), sharex=True, sharey=True)
    for ax, (name, (x, y)) in zip(axes, ANSCOMBE.items()):
        x, y = np.array(x), np.array(y)
        # Every set: mean x 9, mean y 7.50, correlation 0.82, best-fit line y = 3 + 0.5x
        assert round(x.mean(), 2) == 9 and round(y.mean(), 2) == 7.50 and round(np.corrcoef(x, y)[0, 1], 2) == 0.82
        xs = np.array([3, 20])
        ax.plot(xs, 3 + 0.5 * xs, color=MUTED, linewidth=1.2, zorder=1)
        ax.scatter(x, y, s=34, color=BLUE, edgecolor=SURFACE, linewidth=1.2, zorder=2)
        ax.set_title(f"{name}: {STORIES[name]}", fontsize=10)
        ax.set_xlim(3, 20)
        ax.set_ylim(2, 14)
    axes[0].set_ylabel("y")
    for ax in axes:
        ax.set_xlabel("x")
    fig.suptitle("Same averages, same correlation (0.82), same best-fit line. Four different stories.", x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(IMG / "anscombe.png", bbox_inches="tight")
    plt.close(fig)


def highlight():
    df = pd.read_csv(ROOT / "data" / "nyc311" / "requests.csv", usecols=["borough"])
    counts = df["borough"].value_counts().drop("Unspecified").sort_values()
    assert counts.idxmax() == "BROOKLYN"
    labels = [b.title() for b in counts.index]
    k = counts / 1000

    fig, (left, right) = plt.subplots(1, 2, figsize=(11, 3.3))
    # Left: the common mistake, a different color for every bar, in no particular order.
    shuffled = k.sample(frac=1, random_state=3)
    left.bar([b.title() for b in shuffled.index], shuffled.values, color=plt.cm.tab10.colors[:5], width=0.7)
    left.set_title("Harder to read: a color per bar, no order, no point")
    left.set_ylabel("Complaints (thousands)")
    left.grid(axis="x", visible=False)

    # Right: sorted, one highlighted bar, a title that states the finding, direct labels.
    colors = [BLUE if b == "BROOKLYN" else GRAY for b in counts.index]
    right.barh(labels, k.values, color=colors, height=0.7)
    for i, v in enumerate(counts.values):
        right.text(v / 1000 + 0.3, i, f"{v:,}", va="center", fontsize=9, color=INK)
    right.set_title("Easier: Brooklyn filed the most 311 complaints")
    right.set_xlabel("Complaints (thousands), Jan 8–14, 2024")
    right.set_xlim(0, k.max() * 1.18)
    right.grid(axis="y", visible=False)
    fig.tight_layout(w_pad=3)
    fig.savefig(IMG / "highlight.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    IMG.mkdir(exist_ok=True)
    anscombe()
    highlight()
    print("Wrote img/anscombe.png and img/highlight.png")

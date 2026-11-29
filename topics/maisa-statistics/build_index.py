"""Builds the Maisa Statistics course page (index.html): every chapter and section, with links and
progress bars for the sections that are built.

When you build a section: add it to BUILT below, and add its progress key to the COURSES catalog in
js/progress.js (same key and question count). Then run:  python3 topics/maisa-statistics/build_index.py
"""
import html
from pathlib import Path

HERE = Path(__file__).resolve().parent
out = HERE / "index.html"

# section number -> (href, progress key, number of practice questions, one-line description)
BUILT = {
    "1.1": ("chapter-1/section-1/index.html", "maisa-1-1", 8, "Populations and samples, parameters and statistics, sampling error"),
    "1.2": ("chapter-1/section-2/index.html", "maisa-1-2", 8, "Qualitative/quantitative, discrete/continuous, the four levels · real MLB records"),
    "1.3": ("chapter-1/section-3/index.html", "maisa-1-3", 8, "Random, systematic, stratified, cluster · biased samples · survey wording"),
    "1.4": ("chapter-1/section-4/index.html", "maisa-1-4", 8, "Experiments vs observation, blinding, designs, misuses of statistics"),
    "2.1": ("chapter-2/section-1/index.html", "maisa-2-1", 8, "Categorical, ungrouped and grouped distributions · limits, boundaries, width"),
    "2.2": ("chapter-2/section-2/index.html", "maisa-2-2", 8, "Histograms, polygons, ogives, shapes · real MLB heights and salaries"),
    "2.3": ("chapter-2/section-3/index.html", "maisa-2-3", 8, "Bar, Pareto, time series, pie, dotplot, stem-and-leaf"),
    "3.1": ("chapter-3/section-1/index.html", "maisa-3-1", 8, "Mean, median, mode, midrange, weighted mean · real MLB salaries"),
    "3.2": ("chapter-3/section-2/index.html", "maisa-3-2", 8, "Range, variance, SD, CVar, Chebyshev, empirical rule"),
    "3.3": ("chapter-3/section-3/index.html", "maisa-3-3", 8, "z-scores, percentiles, quartiles, outliers · 1968 Tigers vs 2019 Twins"),
    "3.4": ("chapter-3/section-4/index.html", "maisa-3-4", 8, "Five-number summaries, boxplots, comparing groups"),
    "4.1": ("chapter-4/section-1/index.html", "maisa-4-1", 8, "Sample spaces, classical and empirical probability, law of large numbers"),
    "4.2": ("chapter-4/section-2/index.html", "maisa-4-2", 8, "Mutually exclusive events, addition rules, Venn diagrams"),
    "4.3": ("chapter-4/section-3/index.html", "maisa-4-3", 8, "Multiplication rules, conditional probability, independence"),
    "4.4": ("chapter-4/section-4/index.html", "maisa-4-4", 8, "Counting rule, factorials, permutations, combinations"),
    "4.5": ("chapter-4/section-5/index.html", "maisa-4-5", 8, "Cards, committees, lotteries, the birthday problem"),
    "5.1": ("chapter-5/section-1/index.html", "maisa-5-1", 8, "Random variables, probability distributions · 100-win seasons"),
    "5.2": ("chapter-5/section-2/index.html", "maisa-5-2", 8, "Mean, variance, SD of a distribution · expected value"),
    "5.3": ("chapter-5/section-3/index.html", "maisa-5-3", 8, "Binomial formula, binompdf/binomcdf, μ = np · a real-data check"),
    "6.1": ("chapter-6/section-1/index.html", "maisa-6-1", 8, "Standard normal curve, Table E, areas, finding z"),
    "6.2": ("chapter-6/section-2/index.html", "maisa-6-2", 8, "Converting to z, percentiles, checking normality · real MLB heights"),
    "6.3": ("chapter-6/section-3/index.html", "maisa-6-3", 8, "Sampling distributions, standard error, the CLT on real salaries"),
    "7.1": ("chapter-7/section-1/index.html", "maisa-7-1", 8, "Point and interval estimates, what 95% confident means"),
    "7.2": ("chapter-7/section-2/index.html", "maisa-7-2", 8, "z intervals, sample size for a mean · real MLB heights"),
    "7.3": ("chapter-7/section-3/index.html", "maisa-7-3", 8, "t intervals, z or t, skewed data with large samples"),
    "7.4": ("chapter-7/section-4/index.html", "maisa-7-4", 8, "Intervals and sample size for proportions, poll margins"),
    "8.1": ("chapter-8/section-1/index.html", "maisa-8-1", 8, "Hypotheses, Type I and II errors, critical values, the 5 steps, P-values"),
    "8.2": ("chapter-8/section-2/index.html", "maisa-8-2", 8, "σ known · traditional and P-value methods · TI-84 Z-Test"),
    "8.3": ("chapter-8/section-3/index.html", "maisa-8-3", 8, "σ unknown · t distribution, Table F · real MLB heights"),
    "8.4": ("chapter-8/section-4/index.html", "maisa-8-4", 8, "Proportions · 1-PropZTest · real MLB batting data"),
    "10.1": ("chapter-10/section-1/index.html", "maisa-10-1", 8, "Scatter plots, r by hand, t test and Table I · real MLB payrolls"),
    "10.2": ("chapter-10/section-2/index.html", "maisa-10-2", 8, "Least-squares line, predictions, r² · 10 runs ≈ 1 win"),
}
# chapter number -> (href, description) for chapter quizzes
QUIZZES = {
    1: ("chapter-1/quiz.html", "15 multiple-choice questions on 1.1–1.4"),
    2: ("chapter-2/quiz.html", "15 multiple-choice questions on 2.1–2.3"),
    3: ("chapter-3/quiz.html", "15 multiple-choice questions on 3.1–3.4"),
    4: ("chapter-4/quiz.html", "15 multiple-choice questions on 4.1–4.5"),
    5: ("chapter-5/quiz.html", "15 multiple-choice questions on 5.1–5.3"),
    6: ("chapter-6/quiz.html", "15 multiple-choice questions on 6.1–6.3"),
    7: ("chapter-7/quiz.html", "15 multiple-choice questions on 7.1–7.4"),
    8: ("chapter-8/quiz.html", "15 multiple-choice questions on 8.1–8.4"),
    10: ("chapter-10/quiz.html", "15 multiple-choice questions on 10.1–10.2"),
}
CH = [
 ("The Nature of Probability and Statistics", "What statistics is, the kinds of data you'll meet, and how data gets collected.",
  ["Descriptive and inferential statistics", "Variables and types of data", "Data collection and sampling techniques", "Experimental design"]),
 ("Frequency Distributions and Graphs", "Organize raw data into tables and turn it into graphs.",
  ["Organizing data", "Histograms, frequency polygons, and ogives", "Other types of graphs"]),
 ("Data Description", "Summarize a data set with its center, spread, and position.",
  ["Measures of central tendency", "Measures of variation", "Measures of position", "Exploratory data analysis"]),
 ("Probability and Counting Rules", "Sample spaces, the addition and multiplication rules, and counting outcomes.",
  ["Sample spaces and probability", "Addition rules for probability", "Multiplication rules and conditional probability", "Counting rules", "Probability and counting rules"]),
 ("Discrete Probability Distributions", "Random variables you can count, their mean and spread, and the binomial distribution.",
  ["Probability distributions", "Mean, variance, standard deviation, and expectation", "Binomial distribution"]),
 ("Normal Distribution", "The bell curve, using it to answer real questions, and the central limit theorem.",
  ["Normal distributions", "Applications of the normal distribution", "The central limit theorem"]),
 ("Confidence Intervals and Sample Size", "Estimate a mean or proportion with a margin of error, and pick a sample size.",
  ["Confidence intervals", "Confidence intervals for the mean when the standard deviation is known", "Confidence intervals for the mean when the standard deviation is unknown", "Confidence intervals and sample size for proportions"]),
 ("Hypothesis Testing", "Test a claim about a mean or proportion with z and t tests.",
  ["Steps in hypothesis testing", "z tests for a mean", "t tests for a mean", "z test for a proportion"]),
 ("Correlation and Regression", "Measure how two variables move together and fit a line to predict one from the other.",
  ["Correlation", "Regression"]),
]
# chapter numbers follow the textbook outline (there is no Chapter 9 in this course)
NUMS = [1, 2, 3, 4, 5, 6, 7, 8, 10]
nsec = sum(len(c[2]) for c in CH)
groups = []
QUIZ_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 11l3 3 8-8"/><path d="M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9"/></svg>'
for i, (name, blurb, secs) in zip(NUMS, CH):
    cards = []
    for j, title in enumerate(secs, 1):
        num = f"{i}.{j}"
        if num in BUILT:
            href, key, total, desc = BUILT[num]
            cards.append(f'''          <a class="module-card" href="{href}">
            <span class="module-num">{num}</span>
            <span class="module-body">
              <strong>{html.escape(title)}</strong>
              <span>Notes + {total} practice questions · {html.escape(desc)}</span>
              <span class="progress" data-progress-group="{key}" data-progress-total="{total}"><span class="progress-bar"><span></span></span><span class="progress-text"></span></span>
            </span>
            <span class="module-status">Start →</span>
          </a>''')
        else:
            cards.append(f'''          <div class="module-card soon">
            <span class="module-num">{num}</span>
            <span class="module-body">
              <strong>{html.escape(title)}</strong>
            </span>
            <span class="module-status">Coming soon</span>
          </div>''')
    if i in QUIZZES:
        href, desc = QUIZZES[i]
        cards.append(f'''          <a class="module-card" href="{href}">
            <span class="module-num">{QUIZ_ICON}</span>
            <span class="module-body">
              <strong>Chapter {i} quiz</strong>
              <span>{html.escape(desc)}</span>
            </span>
            <span class="module-status">Take quiz →</span>
          </a>''')
    cards = "\n".join(cards)
    groups.append(f'''      <div class="module-group" id="ch{i}">
        <h3><span class="eyebrow">Chapter {i}</span>{html.escape(name)}</h3>
        <p class="muted">{html.escape(blurb)}</p>
        <div class="module-list">
{cards}
        </div>
      </div>''')
groups.insert(0, f'''      <div class="module-group" id="practice">
        <h3><span class="eyebrow">All chapters</span>Practice test</h3>
        <p class="muted">Check yourself on the whole course before a final exam.</p>
        <div class="module-list">
          <a class="module-card" href="practice-test/index.html">
            <span class="module-num">{QUIZ_ICON}</span>
            <span class="module-body">
              <strong>Practice test</strong>
              <span>50 multiple-choice questions from every chapter, with a score for each chapter</span>
            </span>
            <span class="module-status">Take test →</span>
          </a>
        </div>
      </div>''')
ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 19C5.5 19 8 6 12 6s6.5 13 10 13"/><path d="M2 19h20"/></svg>'
page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Maisa Statistics · Academy of Success</title>
  <link rel="stylesheet" href="../../css/style.css">
</head>
<body>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="../../index.html"><span class="logo"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"><path d="M5 19V13M12 19V5M19 19V9"/></svg></span><span class="brand-text"><span class="brand-name">Grayson Orr</span>Academy of Success</span></a>
      <nav class="site-nav" aria-label="Main">
        <details class="nav-menu">
          <summary>Available Courses</summary>
          <div class="menu">
            <a data-course="data-analytics" href="../../topics/data-analytics/index.html">Data Analytics</a>
            <a data-course="ap-statistics" href="../../topics/ap-statistics/index.html">AP Statistics</a>
            <a data-course="ap-physics" href="../../topics/ap-physics/index.html">AP Physics 1</a>
            <a data-course="ap-calculus" href="../../topics/ap-calculus/index.html">AP Calculus</a>
            <a data-course="ap-biology" href="../../topics/ap-biology/index.html">AP Biology</a>
            <a data-course="maisa-statistics" href="../../topics/maisa-statistics/index.html">Maisa Statistics</a>
            <a class="menu-all" href="../../courses.html">Browse all courses →</a>
          </div>
        </details>
        <a class="nav-link" href="../../about.html">About</a>
      </nav>
    </div>
  </header>

  <main class="container narrow">
    <nav class="breadcrumb"><a href="../../index.html">home</a> / maisa statistics</nav>

    <section class="lesson-hero section-hero">
      <div class="topic-icon">{ICON}</div>
      <div class="badges"><span class="badge">Statistics</span><span class="badge">{len(CH)} chapters</span></div>
      <h1>Maisa Statistics: <span class="gradient-text">from data to decisions.</span></h1>
      <p class="lede">Collecting and describing data, the rules of probability, the normal curve, and using samples to estimate, test claims, and find relationships, one chapter at a time.</p>
      <div class="stats">
        <div class="stat"><strong>{len(CH)}</strong><span>chapters</span></div>
        <div class="stat"><strong>{nsec}</strong><span>sections</span></div>
      </div>
      <div class="hero-actions"><button class="btn btn-primary" type="button" data-course-toggle="maisa-statistics">+ Add to my courses</button></div>
    </section>

    <section>
      <h2>Chapters</h2>
{chr(10).join(groups)}
    </section>
  </main>

  <footer class="site-footer">
    <a href="../../courses.html">← All courses</a>
    <span>Grayson Orr · Academy of Success</span>
  </footer>
  <script src="../../js/progress.js"></script>
</body>
</html>
'''
out.write_text(page)
print(f"Wrote {out}: {nsec} sections, {len(BUILT)} built, {len(QUIZZES)} quiz(zes)")

"""Shared helpers for lesson build scripts: notebooks, downloads, and the lesson page.

A lesson's build.py defines its questions, then calls these to produce:
  - a starter zip (blank notebook + the CSVs it reads)
  - an executed solutions notebook
  - index.html (the lesson page)
"""
import html
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

import nbformat as nbf
from nbconvert.preprocessors import ExecutePreprocessor

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"><path d="M5 19V13M12 19V5M19 19V9"/></svg>'
ICON_ZIP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>'
ICON_KEY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg>'


# ---------------------------------------------------------------- notebooks

class Notebook:
    """Collects cells: nb.md("...") and nb.code("...")."""

    def __init__(self):
        self.nb = nbf.v4.new_notebook()
        self.nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}

    def md(self, s):
        cell = nbf.v4.new_markdown_cell(s.strip())
        self.nb.cells.append(cell)
        return cell

    def code(self, s, tag=None):
        cell = nbf.v4.new_code_cell(s.strip())
        if tag:
            cell.metadata["tags"] = [tag]
        self.nb.cells.append(cell)
        return cell


def data_files(tables, dataset="lahman"):
    """Map each table name to its CSV in the shared data/<dataset>/ folder."""
    return {t: DATA / dataset / f"{t}.csv" for t in tables}


def write_starter_zip(path, folder, nb, tables, dataset="lahman", extras=()):
    """extras: other files from data/<dataset>/ to ship in data/ too (e.g. a license README)."""
    path.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{folder}/{folder}.ipynb", nbf.writes(nb))
        for table, csv in data_files(tables, dataset).items():
            z.write(csv, f"{folder}/data/{table}.csv")
        for name in extras:
            z.write(DATA / dataset / name, f"{folder}/data/{name}")


def execute(nb, tables, dataset="lahman"):
    """Run a notebook in a scratch folder laid out like the unzipped starter (data/ next to it)."""
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "data").mkdir()
        for table, csv in data_files(tables, dataset).items():
            shutil.copy(csv, Path(tmp) / "data" / f"{table}.csv")
        ExecutePreprocessor(timeout=180, kernel_name="python3").preprocess(nb, {"metadata": {"path": tmp}})
    errors = [o for c in nb.cells if c.cell_type == "code" for o in c.outputs if o.output_type == "error"]
    if errors:
        raise RuntimeError(f"Notebook raised {errors[0].ename}: {errors[0].evalue}")
    return nb


# ---------------------------------------------------------------- text → HTML

KEYWORDS = {
    "sql": "SELECT FROM WHERE JOIN ON AND AS GROUP BY ORDER DESC LIMIT WITH OVER PARTITION CROSS "
           "SUM AVG RANK CORR COUNT ROUND REGR_SLOPE REGR_INTERCEPT".split(),
    "python": "import from as def return for in if else elif lambda None True False and or not "
              "with zip range dict".split(),
}
COMMENT = {"sql": "--", "python": "#"}


def inline_md(s):
    """Tiny markdown → HTML for question text: `code`, **bold**, *italic*."""
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)


def highlight(code, lang):
    """Minimal syntax highlighting: comments, strings, keywords."""
    token = re.compile(
        rf"(?P<com>{re.escape(COMMENT[lang])}.*$)"
        r"|(?P<str>f?\"[^\"\n]*\"|f?'[^'\n]*')"
        rf"|\b(?P<kw>{'|'.join(KEYWORDS[lang])})\b",
        re.M,
    )

    def wrap(m):
        kind = m.lastgroup
        cls = {"com": "tok-com", "str": "tok-str", "kw": "tok-kw"}[kind]
        return f'<span class="{cls}">{html.escape(m.group(), quote=False)}</span>'

    out, pos = [], 0
    for m in token.finditer(code):
        out.append(html.escape(code[pos:m.start()], quote=False))
        out.append(wrap(m))
        pos = m.end()
    out.append(html.escape(code[pos:], quote=False))
    return "".join(out)


# ---------------------------------------------------------------- lesson page

def question_card(i, q, key, lang):
    """q: dict with title, concept, task, check, hint, solution; optional note (+ note_label), target (img src)."""
    target = ""
    if q.get("target"):
        target = f'\n          <figure class="target"><img src="{q["target"]}" alt="Target chart for Q{i}: {html.escape(q["title"])}" loading="lazy"><figcaption>Your target</figcaption></figure>'
    note = ""
    if q.get("note"):
        note = f'\n          <p class="note"><span class="label">{q.get("note_label", "Design note")}</span> {inline_md(q["note"])}</p>'
    return f"""
        <article class="question" id="q{i}" data-progress-mark="{key}:q{i}">
          <header class="question-head">
            <span class="q-num">Q{i}</span>
            <h3>{inline_md(q["title"])}</h3>
            <label class="done-toggle"><input type="checkbox" data-progress="{key}:q{i}"> Done</label>
          </header>
          <p class="concept"><span class="label">New idea</span> {inline_md(q["concept"])}</p>
          <p>{inline_md(q["task"])}</p>{target}
          <p class="check"><span class="label">Check</span> {inline_md(q["check"])}</p>{note}
          <details><summary>Hint</summary><p>{inline_md(q["hint"])}</p></details>
          <details class="solution"><summary>Show solution</summary><pre><code>{highlight(q["solution"], lang)}</code></pre></details>
        </article>"""


def download_card(href, title, desc, meta, primary=False):
    icon = ICON_ZIP if primary else ICON_KEY
    cls = "download-card primary" if primary else "download-card"
    return f"""
      <a class="{cls}" href="{href}" download>
        <span class="dl-icon">{icon}</span>
        <span class="dl-text">
          <span class="dl-title">{title}</span>
          <span class="dl-desc">{desc}</span>
          <span class="dl-meta">{meta}</span>
        </span>
      </a>"""


def render_lesson_page(out, *, key, lang, page_title, crumbs, badges, heading_html, lede_html,
                       stats, downloads, steps, tables, tables_note_html, questions, intro_html="",
                       root="../../../"):
    """Write a lesson's index.html. `tables` is [(name, one row per, key columns)]."""
    total = len(questions)
    crumb_html = f'<a href="{root}index.html">home</a> / ' + " / ".join(
        f'<a href="{href}">{label}</a>' if href else label for label, href in crumbs
    )
    badge_html = "".join(f'<span class="badge{" " + cls if cls else ""}">{text}</span>' for text, cls in badges)
    stats_html = "\n        ".join(f'<div class="stat"><strong>{v}</strong><span>{label}</span></div>' for v, label in stats)
    downloads_html = "".join(download_card(**d) for d in downloads)
    steps_html = "\n          ".join(f"<li>{s}</li>" for s in steps)
    tables_html = "\n".join(
        f"<tr><td><code>{t}</code></td><td>{row}</td><td><code>{cols}</code></td></tr>" for t, row, cols in tables
    )
    jump_html = "".join(f'<a href="#q{i}" data-progress-mark="{key}:q{i}">Q{i}</a>' for i in range(1, total + 1))
    questions_html = "".join(question_card(i, q, key, lang) for i, q in enumerate(questions, 1))

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{page_title} · Academy of Success</title>
  <link rel="stylesheet" href="{root}css/style.css">
</head>
<body>
  <!-- Generated by build.py — edit that file, not this one. -->
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{root}index.html"><span class="logo">{LOGO}</span><span class="brand-text"><span class="brand-name">Grayson Orr</span>Academy of Success</span></a>
      <div class="progress header-progress" data-progress-group="{key}" data-progress-total="{total}">
        <div class="progress-bar"><span></span></div>
        <span class="progress-text"></span>
      </div>
      <nav class="site-nav" aria-label="Main">
        <details class="nav-menu">
          <summary>Available Courses</summary>
          <div class="menu">
            <a data-course="data-analytics" href="{root}topics/data-analytics/index.html">Data Analytics</a>
            <a data-course="ap-statistics" href="{root}topics/ap-statistics/index.html">AP Statistics</a>
            <a data-course="ap-physics" href="{root}topics/ap-physics/index.html">AP Physics 1</a>
            <a data-course="ap-calculus" href="{root}topics/ap-calculus/index.html">AP Calculus</a>
            <a data-course="ap-biology" href="{root}topics/ap-biology/index.html">AP Biology</a>
            <a data-course="maisa-statistics" href="{root}topics/maisa-statistics/index.html">Maisa Statistics</a>
            <a class="menu-all" href="{root}courses.html">Browse all courses →</a>
          </div>
        </details>
        <a class="nav-link" href="{root}about.html">About</a>
      </nav>
    </div>
  </header>

  <main class="container narrow">
    <nav class="breadcrumb">{crumb_html}</nav>

    <section class="lesson-hero">
      <div class="badges">{badge_html}</div>
      <h1>{heading_html}</h1>
      <p class="lede">{lede_html}</p>
      <div class="stats">
        {stats_html}
      </div>
    </section>

    <section class="downloads">{downloads_html}
    </section>
{intro_html}
    <div class="two-col">
      <section>
        <h2>Get started</h2>
        <ol class="steps">
          {steps_html}
        </ol>
      </section>
      <section>
        <h2>The tables</h2>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Table</th><th>One row per</th><th>Key columns</th></tr></thead>
            <tbody>
{tables_html}
            </tbody>
          </table>
        </div>
        <p class="muted">{tables_note_html}</p>
      </section>
    </div>

    <section>
      <h2>Questions</h2>
      <p class="muted">Try each one in the notebook before opening the hint, and the hint before the solution.</p>
      <nav class="jump" aria-label="Jump to question">{jump_html}</nav>
      <div class="timeline">
{questions_html}
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <a href="{root}courses.html">← All courses</a>
    <span>Academy of Success</span>
  </footer>
  <script src="{root}js/progress.js"></script>
</body>
</html>
"""
    Path(out).write_text(page)


# ------------------------------------------------------- on-page practice page
# For courses without notebooks (the AP courses): the data is shown on the page and
# answers are written, so the solution is a model answer in HTML instead of code.

AP_LEGAL = '<p class="legal">AP® is a trademark registered by the College Board, which is not affiliated with, and does not endorse, this site.</p>'


def practice_card(i, q, key):
    """q: dict with title, concept, task (HTML), check, hint, solution (HTML); optional data (HTML), note (+ note_label).
    title, concept, check, hint and note use inline_md; task, data and solution are raw HTML."""
    data = f"\n          {q['data']}" if q.get("data") else ""
    note = ""
    if q.get("note"):
        note = f'\n          <p class="note"><span class="label">{q.get("note_label", "Note")}</span> {inline_md(q["note"])}</p>'
    return f"""
        <article class="question" id="q{i}" data-progress-mark="{key}:q{i}">
          <header class="question-head">
            <span class="q-num">Q{i}</span>
            <h3>{inline_md(q["title"])}</h3>
            <label class="done-toggle"><input type="checkbox" data-progress="{key}:q{i}"> Done</label>
          </header>
          <p class="concept"><span class="label">New idea</span> {inline_md(q["concept"])}</p>{data}
          {q["task"]}
          <p class="check"><span class="label">Check</span> {inline_md(q["check"])}</p>{note}
          <details><summary>Hint</summary><p>{inline_md(q["hint"])}</p></details>
          <details class="solution"><summary>Show model answer</summary><div class="prose">{q["solution"]}</div></details>
        </article>"""


def render_practice_page(out, *, key, page_title, crumbs, badges, heading_html, lede_html, stats,
                         intro_html, questions, after_html="", root="../../../", legal=AP_LEGAL):
    """Write a practice lesson's index.html: hero, intro, then question cards with progress checkboxes.
    legal: footer fine print (the AP trademark line by default; pass "" for non-AP courses)."""
    total = len(questions)
    crumb_html = f'<a href="{root}index.html">home</a> / ' + " / ".join(
        f'<a href="{href}">{label}</a>' if href else label for label, href in crumbs
    )
    badge_html = "".join(f'<span class="badge{" " + cls if cls else ""}">{text}</span>' for text, cls in badges)
    stats_html = "\n        ".join(f'<div class="stat"><strong>{v}</strong><span>{label}</span></div>' for v, label in stats)
    jump_html = "".join(f'<a href="#q{i}" data-progress-mark="{key}:q{i}">Q{i}</a>' for i in range(1, total + 1))
    questions_html = "".join(practice_card(i, q, key) for i, q in enumerate(questions, 1))

    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{page_title} · Academy of Success</title>
  <link rel="stylesheet" href="{root}css/style.css">
</head>
<body>
  <!-- Generated by build.py — edit that file, not this one. -->
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="{root}index.html"><span class="logo">{LOGO}</span><span class="brand-text"><span class="brand-name">Grayson Orr</span>Academy of Success</span></a>
      <div class="progress header-progress" data-progress-group="{key}" data-progress-total="{total}">
        <div class="progress-bar"><span></span></div>
        <span class="progress-text"></span>
      </div>
      <nav class="site-nav" aria-label="Main">
        <details class="nav-menu">
          <summary>Available Courses</summary>
          <div class="menu">
            <a data-course="data-analytics" href="{root}topics/data-analytics/index.html">Data Analytics</a>
            <a data-course="ap-statistics" href="{root}topics/ap-statistics/index.html">AP Statistics</a>
            <a data-course="ap-physics" href="{root}topics/ap-physics/index.html">AP Physics 1</a>
            <a data-course="ap-calculus" href="{root}topics/ap-calculus/index.html">AP Calculus</a>
            <a data-course="ap-biology" href="{root}topics/ap-biology/index.html">AP Biology</a>
            <a data-course="maisa-statistics" href="{root}topics/maisa-statistics/index.html">Maisa Statistics</a>
            <a class="menu-all" href="{root}courses.html">Browse all courses →</a>
          </div>
        </details>
        <a class="nav-link" href="{root}about.html">About</a>
      </nav>
    </div>
  </header>

  <main class="container narrow">
    <nav class="breadcrumb">{crumb_html}</nav>

    <section class="lesson-hero">
      <div class="badges">{badge_html}</div>
      <h1>{heading_html}</h1>
      <p class="lede">{lede_html}</p>
      <div class="stats">
        {stats_html}
      </div>
    </section>
{intro_html}
    <section>
      <h2>Questions</h2>
      <p class="muted">Work each one on paper first. Then compare with the check, then the hint, and only then the model answer.</p>
      <nav class="jump" aria-label="Jump to question">{jump_html}</nav>
      <div class="timeline">
{questions_html}
      </div>
    </section>
{after_html}
  </main>

  <footer class="site-footer">
    <a href="{root}courses.html">← All courses</a>
    <span>Grayson Orr · Academy of Success</span>
    {legal}
  </footer>
  <script src="{root}js/progress.js"></script>
</body>
</html>
"""
    Path(out).write_text(page)

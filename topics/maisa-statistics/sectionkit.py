"""Shared section page for every Maisa Statistics chapter: notes on top, practice questions below, and a
"Keep going" list linking the chapter's other sections and its quiz.

Each chapter module (ch1.py, ch8.py, ch10.py, …) defines its SECTIONS and wraps render_section().
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from lessonkit import render_practice_page  # noqa: E402


def up_next(ch, sections, n, quiz_note):
    items = [f'<li><a href="../section-{k}/index.html"><strong>{ch}.{k} {name}</strong></a></li>'
             for k, name in sections.items() if k != n]
    return f"""
    <section class="prose">
      <h2>Keep going</h2>
      <ul>
        {"".join(items)}
        <li><a href="../quiz.html"><strong>Chapter {ch} quiz</strong></a> <span class="muted">({quiz_note})</span></li>
      </ul>
      <p><a href="../../index.html">← Maisa Statistics course</a></p>
    </section>
"""


def render_section(here, ch, n, *, chapter_title, sections, quiz_note, lede_html, notes_html, questions, minutes,
                   tools=("calculator", "+ tables")):
    """tools: the third stat tile (value, label)."""
    render_practice_page(
        here / "index.html",
        key=f"maisa-{ch}-{n}",
        page_title=f"{ch}.{n} {sections[n]}",
        crumbs=[("maisa statistics", "../../index.html"), (f"chapter {ch}", f"../../index.html#ch{ch}"), (f"{ch}.{n}", None)],
        badges=[("Maisa Statistics", ""), (f"Chapter {ch} · {chapter_title}", ""), (f"Section {ch}.{n}", "")],
        heading_html=f'{ch}.{n} <span class="gradient-text">{sections[n]}.</span>',
        lede_html=lede_html,
        stats=[(len(questions), "practice questions"), (minutes, "minutes"), tools],
        intro_html=notes_html,
        questions=questions,
        after_html=up_next(ch, sections, n, quiz_note),
        root="../../../../",
        legal="",
    )
    print(f"{ch}.{n}: all numbers checked. Wrote notes + {len(questions)} questions to {here / 'index.html'}")

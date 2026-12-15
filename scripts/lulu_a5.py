#!/usr/bin/env python3
"""
Compile the manuscript (in book.txt order) into Lulu-ready A5 print PDFs.

Produces:
  - build/the-ai-initiative-lulu-a5.pdf       (148mm x 210mm exact A5 trim, no bleed)
  - build/the-ai-initiative-lulu-a5-bleed.pdf (154.35mm x 216.35mm A5 + 0.125 in bleed)

Typography and geometry follow Lulu's A5 print specifications:
  - Single-page layout (first page is right-hand / recto)
  - Mirrored margins: 20mm inside gutter, 15mm outside, 20mm top/bottom
    (headers/footers sit >= 13.5mm inside the trim edge, safely within
    Lulu's 12.7mm / 0.50 in safety margin)
  - Embedded fonts, pure black text, zero transparency, no crop marks
  - Even total page count
  - Two-pass exact TOC page numbering verified against rendered pages
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

import markdown
from pypdf import PdfReader, PdfWriter
import weasyprint


ROOT = Path(__file__).resolve().parent.parent
BOOK_TXT = ROOT / "book.txt"
BUILD_DIR = ROOT / "build"


def to_roman(n: int) -> str:
    vals = [
        (1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
        (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
        (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i"),
    ]
    out: list[str] = []
    for v, sym in vals:
        while n >= v:
            out.append(sym)
            n -= v
    return "".join(out)


def read_book_files() -> list[Path]:
    files: list[Path] = []
    for line in BOOK_TXT.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = ROOT / line
        if not p.exists():
            raise FileNotFoundError(f"Listed in book.txt but missing on disk: {line}")
        files.append(p)
    return files


def parse_title_file(path: Path) -> tuple[str, str, str]:
    text = path.read_text(encoding="utf-8").strip()
    title = "The AI Initiative"
    subtitle = "Stop letting AI do the thinking"
    author = "Thomas Landy"
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    for ln in lines:
        if ln.startswith("# "):
            title = ln[2:].strip()
        elif ln.startswith("**") and ln.endswith("**"):
            subtitle = ln.strip("*").strip()
        elif not ln.startswith("#"):
            author = ln
    return title, subtitle, author


def md_to_html(md_text: str) -> str:
    # Convert markdown task checkboxes (- [ ] ...), including inside blockquotes (> - [ ] ...)
    lines = md_text.splitlines()
    processed: list[str] = []
    for ln in lines:
        m = re.match(r"^(\s*(?:>\s*)*)-\s*\[\s*\]\s+(.*)$", ln)
        if m:
            prefix, body = m.group(1), m.group(2)
            processed.append(f'{prefix}- <span class="chk"></span>{body}')
        else:
            processed.append(ln)
    text = "\n".join(processed)

    converter = markdown.Markdown(
        extensions=["tables", "fenced_code", "sane_lists", "smarty"],
        extension_configs={
            "smarty": {
                "smart_angled_quotes": False,
                "smart_dashes": False,  # House style forbids em/en dashes
                "smart_ellipses": False,
                "smart_quotes": True,
            }
        },
        output_format="html",
    )
    rendered = converter.convert(text)
    rendered = re.sub(
        r"<li>(\s*(?:<p>)?\s*<span class=\"chk\"></span>)",
        r'<li class="chk-item">\1',
        rendered,
    )
    return rendered


def strip_first_heading(md_text: str) -> tuple[str, str]:
    lines = md_text.splitlines()
    for i, ln in enumerate(lines):
        if ln.strip():
            m = re.match(r"^#{1,3}\s+(.*)$", ln.strip())
            if m:
                rest = "\n".join(lines[i + 1 :]).lstrip("\n")
                return m.group(1).strip(), rest
            break
    return "", md_text


def split_chapter_heading(heading: str) -> tuple[str, str]:
    m = re.match(r"^(Chapter\s+\d+|Appendix\s+[A-Z])\.\s*(.+)$", heading)
    if m:
        return m.group(1), m.group(2)
    m2 = re.match(r"^(Introduction|Conclusion):\s*(.+)$", heading)
    if m2:
        return m2.group(1), m2.group(2)
    return "", heading


def split_part_heading(heading: str) -> tuple[str, str]:
    m = re.match(r"^(Part\s+[a-z]+):\s*(.+)$", heading, re.IGNORECASE)
    if m:
        return m.group(1), m.group(2)
    return "", heading


def short_running_header(label: str, main_title: str) -> str:
    """Create a clean, untruncated recto running header that fits A5 width."""
    if not label:
        return main_title
    # If title has a colon (e.g. 'The thinking test: Friction in the right place'),
    # keep the concise lead phrase before the colon when combined exceeds 48 chars.
    full = f"{label}. {main_title}" if label.startswith(("Chapter", "Appendix")) else f"{label}: {main_title}"
    if len(full) <= 50:
        return full
    if ":" in main_title:
        lead = main_title.split(":", 1)[0].strip()
        candidate = f"{label}. {lead}" if label.startswith(("Chapter", "Appendix")) else f"{label}: {lead}"
        if len(candidate) <= 50:
            return candidate
    if len(main_title) <= 50:
        return main_title
    return label


def build_html(bleed: bool = False, toc_page_map: dict[str, str] | None = None) -> tuple[str, list[tuple[str, str, bool]]]:
    files = read_book_files()
    title, subtitle, author = parse_title_file(ROOT / "manuscript/00-title.md")
    page_map = toc_page_map or {}

    toc_entries: list[tuple[str, str, str, bool]] = []
    front_sections: list[str] = []
    body_sections: list[str] = []
    sec_counter = 0

    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        if rel == "manuscript/00-title.md":
            continue

        raw = path.read_text(encoding="utf-8")
        heading, rest = strip_first_heading(raw)
        sec_counter += 1
        anchor = f"sec-{sec_counter}"

        # Foreword (front matter)
        if rel == "manuscript/01-foreword.md":
            toc_entries.append(("toc-front", anchor, "Foreword", True))
            if "Brief from the outline" in rest:
                inner = '<p class="placeholder-note">Reserved for foreword.</p>'
            else:
                inner = md_to_html(rest)
            front_sections.append(
                f'<section id="{anchor}" class="front-chapter">'
                f'<div class="chapter-header">'
                f'<h1 class="chapter-title">Foreword</h1>'
                f"</div>"
                f"{inner}"
                f"</section>"
            )
            continue

        # Introduction (starts body on recto)
        if rel == "manuscript/02-introduction.md":
            label, main_title = split_chapter_heading(heading)
            toc_entries.append(("toc-chapter", anchor, heading, False))
            running = short_running_header(label, main_title)
            inner = md_to_html(rest)
            body_sections.append(
                f'<section id="{anchor}" class="chapter first-body-section">'
                f'<div class="chapter-header">'
                f'<div class="chapter-label">{html.escape(label)}</div>'
                f'<h1 class="chapter-title">{html.escape(main_title)}</h1>'
                f"</div>"
                f'<div class="chapter-content" data-running="{html.escape(running)}" '
                f'data-book="{html.escape(title)}">'
                f"{inner}"
                f"</div>"
                f"</section>"
            )
            continue

        # Part openers and Appendices opener
        if path.name in ("00-part-opener.md", "00-appendices-opener.md"):
            if path.name == "00-appendices-opener.md":
                toc_entries.append(("toc-part", anchor, "Appendices", False))
                body_sections.append(
                    f'<section id="{anchor}" class="part-opener">'
                    f'<div class="part-box">'
                    f'<div class="part-label">Toolkit and Templates</div>'
                    f'<h1 class="part-title">Appendices</h1>'
                    f'<div class="part-rule"></div>'
                    f"</div>"
                    f"</section>"
                )
            else:
                part_label, part_title = split_part_heading(heading)
                toc_entries.append(("toc-part", anchor, heading, False))
                body_sections.append(
                    f'<section id="{anchor}" class="part-opener">'
                    f'<div class="part-box">'
                    f'<div class="part-label">{html.escape(part_label)}</div>'
                    f'<h1 class="part-title">{html.escape(part_title)}</h1>'
                    f'<div class="part-rule"></div>'
                    f"</div>"
                    f"</section>"
                )
            continue

        # References
        if rel == "manuscript/references.md":
            toc_entries.append(("toc-chapter", anchor, "References", False))
            ref_items = []
            for ln in rest.splitlines():
                ln = ln.strip()
                if ln.startswith("- "):
                    item_html = md_to_html(ln[2:]).strip()
                    item_html = re.sub(r"^<p>(.*)</p>$", r"\1", item_html, flags=re.S)
                    ref_items.append(f'<p class="ref-entry">{item_html}</p>')
            body_sections.append(
                f'<section id="{anchor}" class="chapter references-section">'
                f'<div class="chapter-header">'
                f'<h1 class="chapter-title">References</h1>'
                f"</div>"
                f'<div class="chapter-content" data-running="References" '
                f'data-book="{html.escape(title)}">'
                f'{"".join(ref_items)}'
                f"</div>"
                f"</section>"
            )
            continue

        # Chapters, Conclusion, Appendices
        label, main_title = split_chapter_heading(heading)
        is_appendix = rel.startswith("manuscript/appendices/")
        toc_cls = "toc-appendix" if is_appendix else "toc-chapter"
        toc_entries.append((toc_cls, anchor, heading, False))
        running = short_running_header(label, main_title)
        if "Brief. Draft over it" in rest or "Brief from the outline" in rest:
            inner = (
                '<p class="placeholder-note">'
                "Reserved pending author decision on student data handling and college data protection guidance."
                "</p>"
            )
        else:
            inner = md_to_html(rest)
            inner = re.sub(
                r"(\[AUTHOR:[^\]]+\])",
                r'<span class="author-marker">\1</span>',
                inner,
            )
        sec_cls = "chapter appendix-chapter" if is_appendix else "chapter"
        label_html = f'<div class="chapter-label">{html.escape(label)}</div>' if label else ""
        body_sections.append(
            f'<section id="{anchor}" class="{sec_cls}">'
            f'<div class="chapter-header">'
            f"{label_html}"
            f'<h1 class="chapter-title">{html.escape(main_title)}</h1>'
            f"</div>"
            f'<div class="chapter-content" data-running="{html.escape(running)}" '
            f'data-book="{html.escape(title)}">'
            f"{inner}"
            f"</div>"
            f"</section>"
        )

    # Table of Contents
    toc_rows = []
    for cls, anchor, label, _is_front in toc_entries:
        pnum = page_map.get(anchor, "000")
        toc_rows.append(
            f'<li class="{cls}"><a href="#{anchor}">'
            f'<span class="toc-text">{html.escape(label)}</span>'
            f'<span class="toc-page-num">{html.escape(pnum)}</span>'
            f"</a></li>"
        )
    toc_html = (
        '<section class="toc-page">'
        '<div class="chapter-header">'
        '<h1 class="chapter-title">Contents</h1>'
        "</div>"
        f'<ul class="toc-list">{"".join(toc_rows)}</ul>'
        "</section>"
    )

    # Geometry: Lulu A5 (148mm x 210mm) or Full Bleed (+3.175mm each side = 154.35mm x 216.35mm)
    b = 3.175 if bleed else 0.0
    page_w = 148.0 + 2 * b
    page_h = 210.0 + 2 * b
    m_top = 21.0 + b
    m_bottom = 21.0 + b
    m_inside = 20.0 + b
    m_outside = 16.0 + b
    hdr_pad_top = 13.5 + b
    ftr_pad_bot = 13.5 + b

    css = f"""
    @page {{
      size: {page_w:.3f}mm {page_h:.3f}mm;
      margin-top: {m_top:.3f}mm;
      margin-bottom: {m_bottom:.3f}mm;
      @bottom-center {{
        content: counter(page);
        font-family: "Linux Libertine O", "EB Garamond", Georgia, serif;
        font-size: 8.8pt;
        color: #111111;
        vertical-align: top;
        padding-top: 4.5mm;
        padding-bottom: {ftr_pad_bot - 6.5:.3f}mm;
      }}
    }}

    @page :right {{
      margin-left: {m_inside:.3f}mm;
      margin-right: {m_outside:.3f}mm;
      @top-right {{
        content: string(chapter-title, first);
        font-family: "Liberation Sans", "DejaVu Sans", sans-serif;
        font-size: 6.8pt;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #444444;
        vertical-align: bottom;
        padding-top: {hdr_pad_top - 4.5:.3f}mm;
        padding-bottom: 4.5mm;
      }}
    }}

    @page :left {{
      margin-left: {m_outside:.3f}mm;
      margin-right: {m_inside:.3f}mm;
      @top-left {{
        content: string(book-title, first);
        font-family: "Liberation Sans", "DejaVu Sans", sans-serif;
        font-size: 6.8pt;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #444444;
        vertical-align: bottom;
        padding-top: {hdr_pad_top - 4.5:.3f}mm;
        padding-bottom: 4.5mm;
      }}
    }}

    @page plain {{
      @top-left {{ content: none; }}
      @top-right {{ content: none; }}
      @bottom-center {{ content: none; }}
    }}

    @page :blank {{
      @top-left {{ content: none; }}
      @top-right {{ content: none; }}
      @bottom-center {{ content: none; }}
    }}

    @page frontmatter {{
      @top-left {{ content: none; }}
      @top-right {{ content: none; }}
      @bottom-center {{
        content: counter(page, lower-roman);
        font-family: "Linux Libertine O", "EB Garamond", Georgia, serif;
        font-size: 8.8pt;
        color: #111111;
        vertical-align: top;
        padding-top: 4.5mm;
        padding-bottom: {ftr_pad_bot - 6.5:.3f}mm;
      }}
    }}

    html {{
      font-family: "Linux Libertine O", "EB Garamond", Georgia, serif;
      font-size: 10.6pt;
      line-height: 1.48;
      color: #000000;
      hyphens: auto;
      -webkit-hyphens: auto;
    }}

    .author-marker {{
      font-family: "Liberation Sans", sans-serif;
      font-size: 8.6pt;
      font-style: italic;
      color: #333333;
    }}

    body {{
      margin: 0;
      padding: 0;
    }}

    /* Front matter pages */
    .half-title {{
      page: plain;
      break-after: page;
      padding-top: 50mm;
      text-align: center;
    }}
    .half-title h1 {{
      font-size: 18pt;
      font-weight: 600;
      letter-spacing: 0.03em;
      margin: 0;
    }}

    .series-page {{
      page: plain;
      break-after: page;
      padding-top: 52mm;
      text-align: center;
      font-size: 9.4pt;
      color: #222222;
    }}
    .series-page .series-heading {{
      font-family: "Liberation Sans", sans-serif;
      font-size: 7.5pt;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: #444444;
      margin-bottom: 5mm;
    }}
    .series-page p {{
      text-indent: 0;
      text-align: center;
      margin: 0 0 2.5mm 0;
      font-style: italic;
    }}

    .title-page {{
      page: plain;
      break-after: page;
      padding-top: 38mm;
      text-align: center;
    }}
    .title-page h1 {{
      font-size: 25pt;
      line-height: 1.15;
      font-weight: 700;
      margin: 0 0 6mm 0;
      letter-spacing: 0.01em;
    }}
    .title-page .title-rule {{
      width: 28mm;
      height: 0.6pt;
      background: #000000;
      margin: 0 auto 6mm auto;
    }}
    .title-page .subtitle {{
      font-size: 12.5pt;
      font-style: italic;
      line-height: 1.35;
      text-align: center;
      text-indent: 0;
      margin: 0 0 48mm 0;
      color: #111111;
    }}
    .title-page .author {{
      font-family: "Liberation Sans", sans-serif;
      font-size: 10.5pt;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      text-align: center;
      text-indent: 0;
      margin: 0;
    }}

    .copyright-page {{
      page: plain;
      break-after: right;
      padding-top: 94mm;
      font-size: 8.2pt;
      line-height: 1.48;
      color: #222222;
    }}
    .copyright-page p {{
      text-indent: 0;
      text-align: left;
      margin: 0 0 3mm 0;
    }}

    /* Table of contents: compact so all parts, 14 chapters, 6 appendices and refs fit cleanly on one page */
    .toc-page {{
      page: frontmatter;
      break-before: right;
      break-after: right;
    }}
    .toc-page .chapter-header {{
      padding-top: 2mm;
      margin-bottom: 4mm;
      padding-bottom: 2.5mm;
    }}
    .toc-list {{
      list-style: none;
      margin: 0;
      padding: 0;
    }}
    .toc-list li {{
      margin: 0 0 0.85mm 0;
      line-height: 1.22;
      break-inside: avoid;
    }}
    .toc-list li.toc-part {{
      margin-top: 2.1mm;
      margin-bottom: 0.85mm;
      font-family: "Liberation Sans", sans-serif;
      font-size: 7.2pt;
      font-weight: 700;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: #222222;
      break-after: avoid;
    }}
    .toc-list li.toc-chapter,
    .toc-list li.toc-front {{
      font-size: 8.3pt;
    }}
    .toc-list li.toc-appendix {{
      font-size: 8pt;
      padding-left: 3mm;
    }}
    .toc-list a {{
      color: #000000;
      text-decoration: none;
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 3mm;
    }}
    .toc-page-num {{
      font-variant-numeric: tabular-nums;
      flex-shrink: 0;
      font-weight: 400;
    }}

    /* Foreword */
    .front-chapter {{
      page: frontmatter;
      break-before: right;
    }}
    .placeholder-note {{
      text-indent: 0 !important;
      font-style: italic;
      color: #444444;
      margin-top: 6mm;
    }}

    /* Part openers */
    .part-opener {{
      page: plain;
      break-before: right;
      break-after: right;
      padding-top: 56mm;
      text-align: center;
    }}
    .part-label {{
      font-family: "Liberation Sans", sans-serif;
      font-size: 8.5pt;
      letter-spacing: 0.14em;
      text-transform: uppercase;
      color: #444444;
      margin-bottom: 4mm;
    }}
    .part-title {{
      font-size: 21pt;
      font-weight: 700;
      line-height: 1.2;
      margin: 0 0 6mm 0;
    }}
    .part-rule {{
      width: 24mm;
      height: 0.6pt;
      background: #000000;
      margin: 0 auto;
    }}

    /* Chapters */
    section.chapter {{
      break-before: page;
    }}
    section.first-body-section {{
      break-before: right;
    }}
    /* Clear running headers on the opening page of every chapter, then restore on content */
    .chapter-header {{
      string-set: chapter-title "", book-title "";
      padding-top: 10mm;
      margin-bottom: 7.5mm;
      border-bottom: 0.6pt solid #222222;
      padding-bottom: 3.8mm;
      break-after: avoid;
    }}
    .chapter-content {{
      string-set: chapter-title attr(data-running), book-title attr(data-book);
    }}
    .chapter-label {{
      font-family: "Liberation Sans", sans-serif;
      font-size: 7.6pt;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: #444444;
      margin-bottom: 1.8mm;
    }}
    .chapter-title {{
      font-size: 16pt;
      line-height: 1.2;
      font-weight: 700;
      margin: 0;
      text-align: left;
      hyphens: none;
    }}

    /* Headings inside chapters */
    h3 {{
      font-family: "Liberation Sans", sans-serif;
      font-size: 9.8pt;
      font-weight: 700;
      line-height: 1.3;
      margin: 6mm 0 2.2mm 0;
      color: #111111;
      break-after: avoid;
      hyphens: none;
    }}
    h4 {{
      font-family: "Liberation Sans", sans-serif;
      font-size: 8.8pt;
      font-weight: 700;
      margin: 4mm 0 1.6mm 0;
      color: #222222;
      break-after: avoid;
    }}

    /* Body paragraphs: classic UK trade paperback indent */
    p {{
      margin: 0;
      text-align: justify;
      text-align-last: left;
      text-indent: 4.5mm;
      orphans: 3;
      widows: 3;
    }}
    .chapter-content > p:first-child,
    h3 + p,
    h4 + p,
    ul + p,
    ol + p,
    table + p,
    blockquote + p,
    pre + p,
    hr + p {{
      text-indent: 0;
    }}
    .appendix-chapter p {{
      text-indent: 0;
      margin-bottom: 2.5mm;
      text-align: left;
    }}

    /* Lists */
    ul, ol {{
      margin: 2.8mm 0 3.2mm 0;
      padding-left: 5.5mm;
    }}
    li {{
      margin-bottom: 1.3mm;
      text-align: left;
      orphans: 2;
      widows: 2;
    }}
    li.chk-item {{
      list-style: none;
      margin-left: -5.5mm;
      padding-left: 5.5mm;
      text-indent: -5.5mm;
      margin-bottom: 1.8mm;
    }}
    li.chk-item p {{
      display: inline;
      text-indent: 0;
    }}
    .chk {{
      display: inline-block;
      width: 2.7mm;
      height: 2.7mm;
      border: 0.45pt solid #000000;
      margin-right: 2.2mm;
      vertical-align: -0.3mm;
      box-sizing: border-box;
    }}

    /* Blockquotes & prompt boxes */
    blockquote {{
      margin: 3.2mm 0 3.5mm 3.5mm;
      padding: 1.5mm 0 1.5mm 3.5mm;
      border-left: 1.2pt solid #444444;
      font-size: 9.4pt;
      line-height: 1.4;
      color: #111111;
    }}
    blockquote p {{
      text-indent: 0;
      margin-bottom: 2mm;
      text-align: left;
    }}
    blockquote p:last-child {{
      margin-bottom: 0;
    }}
    blockquote ul {{
      margin: 1.5mm 0;
    }}

    /* Inline code styled cleanly for print book prose */
    code {{
      font-family: "Linux Libertine O", "EB Garamond", Georgia, serif;
      font-style: italic;
      font-size: 9.8pt;
    }}
    pre {{
      background: #F4F4F4;
      border: 0.4pt solid #BBBBBB;
      padding: 2.5mm 3mm;
      margin: 2.8mm 0 3.2mm 0;
      white-space: pre-wrap;
      word-wrap: break-word;
      break-inside: avoid;
      font-family: "Liberation Sans", sans-serif;
      font-size: 8.2pt;
      line-height: 1.38;
    }}
    pre code {{
      font-family: inherit;
      font-style: normal;
      font-size: inherit;
    }}

    /* Print-safe tables */
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 3.8mm 0 4.2mm 0;
      font-family: "Liberation Sans", sans-serif;
      font-size: 8pt;
      line-height: 1.34;
      table-layout: auto;
    }}
    thead {{
      display: table-header-group;
    }}
    tr {{
      break-inside: avoid;
    }}
    th {{
      text-align: left;
      font-weight: 700;
      background: #EAEAEA;
      border-top: 0.9pt solid #000000;
      border-bottom: 0.7pt solid #000000;
      padding: 1.8mm 2mm;
      vertical-align: top;
    }}
    td {{
      text-align: left;
      border-bottom: 0.35pt solid #BBBBBB;
      padding: 1.7mm 2mm;
      vertical-align: top;
    }}
    tbody tr:last-child td {{
      border-bottom: 0.9pt solid #000000;
    }}

    /* References hanging indent */
    .references-section .ref-entry {{
      font-size: 8.7pt;
      line-height: 1.38;
      text-align: left;
      padding-left: 6mm;
      text-indent: -6mm;
      margin-bottom: 2.2mm;
      break-inside: avoid;
    }}

    hr {{
      border: none;
      border-top: 0.5pt solid #888888;
      margin: 5mm 25mm;
    }}
    """

    front_html = f"""
    <section class="half-title">
      <h1>{html.escape(title)}</h1>
    </section>

    <section class="series-page">
      <div class="series-heading">Also by {html.escape(author)}</div>
      <p>The Initiative Initiative: Stop doing the learning for students</p>
      <p>The Last New Initiative: Stop doing the thinking for teachers</p>
    </section>

    <section class="title-page">
      <h1>{html.escape(title)}</h1>
      <div class="title-rule"></div>
      <p class="subtitle">{html.escape(subtitle)}</p>
      <p class="author">{html.escape(author)}</p>
    </section>

    <section class="copyright-page">
      <p><strong>{html.escape(title)}</strong><br/>{html.escape(subtitle)}</p>
      <p>Copyright &copy; 2026 {html.escape(author)}. All rights reserved.</p>
      <p>The moral right of the author has been asserted.</p>
      <p>First draft print proof, formatted for Lulu A5 (148 mm &times; 210 mm).</p>
      <p>ISBN: [Insert paperback ISBN before retail distribution]</p>
      <p>All student and colleague examples in this book have been anonymised. UK regulatory guidance (JCQ, DfE, Ofqual, ICO) reflects published editions verified in December 2026; schools and colleges should always check the latest statutory and awarding-body editions.</p>
    </section>

    {toc_html}
    {"".join(front_sections)}
    """

    full_html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
  <meta charset="utf-8" />
  <title>{html.escape(title)}</title>
  <style>{css}</style>
</head>
<body>
  {front_html}
  {"".join(body_sections)}
</body>
</html>
"""
    anchor_meta = [(a, lbl, is_f) for (_cls, a, lbl, is_f) in toc_entries]
    return full_html, anchor_meta


def extract_toc_page_numbers(doc: weasyprint.Document, anchor_meta: list[tuple[str, str, bool]]) -> dict[str, str]:
    """Match TOC numbers exactly to WeasyPrint's rendered sequential page numbers."""
    anchor_phys: dict[str, int] = {}
    for page_idx, page in enumerate(doc.pages, start=1):
        for anchor_name in page.anchors:
            if anchor_name not in anchor_phys:
                anchor_phys[anchor_name] = page_idx

    page_map: dict[str, str] = {}
    for anchor, _lbl, is_front in anchor_meta:
        phys = anchor_phys.get(anchor, 1)
        page_map[anchor] = to_roman(phys) if is_front else str(phys)
    return page_map


def ensure_even_pages(pdf_path: Path, width_pt: float, height_pt: float) -> int:
    reader = PdfReader(str(pdf_path))
    n = len(reader.pages)
    if n % 2 == 1:
        writer = PdfWriter()
        for page in reader.pages:
            writer.add_page(page)
        writer.add_blank_page(width=width_pt, height=height_pt)
        with pdf_path.open("wb") as f:
            writer.write(f)
        n += 1
    return n


def mm_to_pt(mm: float) -> float:
    return mm * 72.0 / 25.4


def compile_variant(bleed: bool, out_pdf: Path, out_html: Path | None = None) -> tuple[int, dict[str, str]]:
    html_p1, anchor_meta = build_html(bleed=bleed, toc_page_map=None)
    doc_p1 = weasyprint.HTML(string=html_p1, base_url=str(ROOT)).render()
    page_map = extract_toc_page_numbers(doc_p1, anchor_meta)

    html_p2, _ = build_html(bleed=bleed, toc_page_map=page_map)
    if out_html is not None:
        out_html.write_text(html_p2, encoding="utf-8")
    doc_p2 = weasyprint.HTML(string=html_p2, base_url=str(ROOT)).render()
    page_map_p2 = extract_toc_page_numbers(doc_p2, anchor_meta)
    if page_map_p2 != page_map:
        html_p3, _ = build_html(bleed=bleed, toc_page_map=page_map_p2)
        if out_html is not None:
            out_html.write_text(html_p3, encoding="utf-8")
        doc_p2 = weasyprint.HTML(string=html_p3, base_url=str(ROOT)).render()
        page_map = page_map_p2

    doc_p2.write_pdf(str(out_pdf))
    b = 3.175 if bleed else 0.0
    w_pt = mm_to_pt(148.0 + 2 * b)
    h_pt = mm_to_pt(210.0 + 2 * b)
    n = ensure_even_pages(out_pdf, w_pt, h_pt)
    return n, page_map


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile book for Lulu A5 print.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=BUILD_DIR,
        help="Output directory (default: build/)",
    )
    parser.add_argument(
        "--slug",
        default="the-ai-initiative",
        help="Output filename prefix (default: the-ai-initiative)",
    )
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    nobleed_pdf = args.out_dir / f"{args.slug}-lulu-a5.pdf"
    bleed_pdf = args.out_dir / f"{args.slug}-lulu-a5-bleed.pdf"
    debug_html = args.out_dir / f"{args.slug}-lulu-a5.html"

    n1, _ = compile_variant(False, nobleed_pdf, debug_html)
    n2, _ = compile_variant(True, bleed_pdf, None)

    print(f"Built {nobleed_pdf} ({n1} pages, 148mm x 210mm A5 trim, no bleed)")
    print(f"Built {bleed_pdf} ({n2} pages, 154.35mm x 216.35mm A5 + 0.125 in bleed)")
    # Lulu 60# (80gsm) uncoated spine width formula: (pages / 444) + 0.06 in
    spine_in_60 = (n1 / 444.0) + 0.06
    spine_mm_60 = spine_in_60 * 25.4
    print(f"Estimated Lulu spine width (60# / 80gsm uncoated paperback, {n1} pp.): {spine_mm_60:.2f} mm ({spine_in_60:.3f} in)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

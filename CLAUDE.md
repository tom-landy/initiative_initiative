# The AI Initiative

**Every task starts by reading `README.md` and finishes by updating it.** The README holds the status of each chapter, open items and the work log. See its "Agents: start here, finish here" section.

This is the `AI_Book` branch: *The AI Initiative: Give the admin to the machine, keep the teaching* (working title) by Thomas Landy, a book about cutting teachers' admin with AI, built on the author's own AI use. It is the companion to *The Initiative Initiative* (Book 1, last full text at commit 77954a0). Target 30,000 to 35,000 words, four parts, 14 chapters, 4 appendices. Anyone drafting follows `notes/drafting-prompt.md`. This branch is a separate book and must never be merged back into Book 1's branch or `SLT_Book`.

The Markdown in `manuscript/` is the source of truth. Chapters currently hold their brief and section plan as a blockquote; draft over it and delete it. The first full draft, written to an earlier thesis, is in `notes/salvage/` for reuse: copy from it, never edit it. Files in `archive/` are frozen: never edit them or treat them as current. `archive/2026-11-30-original-import.docx` is Book 1's source.

## Layout

```
book.txt                  reading order; the build follows this, not file names
manuscript/
  00-title.md, 01-foreword.md, 02-introduction.md, 90-conclusion.md, references.md
  part-N-<name>/00-part-opener.md, chNN-<slug>.md
  appendices/appendix-X-<slug>.md
notes/
  outline.md              one paragraph per chapter: argument, key claims
  canon.md                facts, figures and terms that must agree across chapters
scripts/
  build.sh                assemble build/book.md and build/book.docx (build/ is gitignored)
  check.sh                house-style and manifest checks; run before every commit
  wordcount.sh            words per file in reading order
```

Each file starts with its own heading (`# Part ...` for part openers, `## Chapter N. Title` for chapters, `## Appendix X. Title` for appendices). Keep that heading level scheme, the build relies on it.

## Working with several agents at once

The repo is split one chapter per file so agents can work in parallel without merge conflicts.

- One task, one branch, one scope. Name branches after the scope, e.g. `ai-ch04-draft`, `ai-appendix-b`, `ai-refs-check`. Before starting, state which files you will touch and stay inside them.
- Do not edit a chapter outside your scope. If your change needs an edit elsewhere (a cross-reference, a repeated figure, a term), do not make it silently. List it under "Knock-on edits needed" in your PR description, or open an issue.
- `book.txt`, `notes/canon.md` and `references.md` are shared files. Touch them only when your task needs it, keep the diff minimal, and expect to rebase.
- Read `notes/outline.md` and `notes/canon.md` before writing. Read the neighbouring chapters before changing how a chapter opens or closes.
- If you change something listed in `notes/canon.md`, update canon in the same PR and grep the manuscript for every other place that states it.
- Run `scripts/check.sh` before committing. Run `scripts/build.sh` if you touched structure.

## Cross-references

Chapters refer to each other by number in prose ("chapter 5", "part two", "appendix B"). Moving, adding or removing a chapter breaks these. To restructure:

1. Rename the file and update `book.txt`.
2. Update the `## Chapter N.` heading.
3. `grep -rniE 'chapters? [0-9]+|part (one|two|three|four)|appendix [A-D]' manuscript` and fix every hit.
4. Update `notes/outline.md`.

Restructuring is a single-agent task. Do not run it in parallel with other work.

## House style

Taken from Book 1. Match it.

- British spelling (organise, behaviour, programme, recognise). Exception: proper names and cited titles keep their original spelling. Avoid the US spelling "program" even for software (use "tool", "model", "application", "software" or "programme" so `scripts/check.sh` stays clean).
- No em dashes or en dashes. Use commas, full stops or "to" for ranges ("pp.84 to 92", "4 to 5").
- First person, plain, direct. The author is a former tech founder and commercial manager turned FE business teacher. Short declarative sentences, concrete examples from his classroom and working life, no AI hype and no jargon without a plain gloss.
- Numbers: words for small numbers and durations in prose ("ten minutes", "two minutes", "fifteen questions"), digits in tables, chapter numbers and citations. "per cent", not "%", in prose.
- Lowercase for Book 1's model name in prose: "the initiative initiative". Title case only in book titles. Named tools and rules in this book (Teacher Verification Rule; Check-In Viva; Junior Competence Paradox) keep the capitals in `notes/canon.md`.
- Lowercase "part one", "chapter 5", "appendix B" in running text.
- Headings: sentence case.
- Citations: Harvard author-date in text, "(EEF, 2018)", "(JCQ, 2024)". Every citation needs an entry in `manuscript/references.md`, kept alphabetical, in the same format as the existing entries. Do not invent sources or dates. If you cannot verify a source, flag it in `notes/canon.md` and `README.md` rather than citing it.
- Be honest about evidence. Separate durable cognitive science from early AI trials, projections and unproven claims. Never fabricate classroom trial data or vendor results.
- Keep tool examples durable. Refer to categories ("large language models", "chatbots", "AI tools") for principles, and name specific commercial products sparingly so the book does not date within a year.
- Each chapter closes on a short, pointed final paragraph that returns to the central line: give the machine the admin, keep the teaching.

## Markdown conventions

GitHub-flavoured Markdown. Tables are pipe tables. Checklists in the appendices use `- [ ]`. Do not hard-wrap prose: one paragraph per line, which keeps diffs readable per paragraph.

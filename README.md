# The AI Initiative

*Give the admin to the machine, keep the teaching* (working title), by Thomas Landy. A practical book about cutting a further education teacher's admin with AI, built on the author's own year of AI use. Companion to *The Initiative Initiative*.

This branch (`AI_Book`) holds the AI-in-education book only, branched from Book 1 (`77954a0`). The manuscript lives in `manuscript/`, one file per chapter, in the reading order set by `book.txt`. See `CLAUDE.md` for structure and house style, `notes/drafting-prompt.md` for drafting rules, `notes/outline.md` for what each chapter argues, `notes/evidence-map.md` for which parts of the author's record lead each chapter, and `notes/canon.md` for facts and terms that must agree. The retired student-learning first draft is preserved untouched in `notes/salvage/`.

```bash
scripts/build.sh
scripts/build-lulu-a5.sh
```

Output goes to `build/` (not committed). `scripts/build-lulu-a5.sh` compiles Lulu-ready A5 interior PDFs (`build/the-ai-initiative-lulu-a5.pdf` at exact 148mm x 210mm trim and `build/the-ai-initiative-lulu-a5-bleed.pdf` at 154.35mm x 216.35mm with 0.125 in bleed).

## Agents: start here, finish here

1. **Start every task by reading this README in full.** Check the status table for anyone else working on your files, and the open items for anything that affects your scope.
2. **Before you edit**, set your row's status to "In progress" with your branch name in Notes, so other agents can see it.
3. **Finish every task by updating this README** in the same commit as your work:
   - Update the status and word count for every row you touched. Word counts come from `scripts/wordcount.sh`.
   - Add or close open items. Do not delete an item you did not resolve.
   - Add one line to the log, newest at the top.
4. Edit only your own rows and add only your own log line. This file is shared, so keep the diff small and expect to rebase.

Status values: Brief only, In progress, First draft, Revised, Final.

## Status

| Section | File | Status | Notes |
|---|---|---|---|
| Foreword | `01-foreword.md` | Brief only | Not yet commissioned (74 words) |
| Introduction: The fastest shortcut in the room | `02-introduction.md` | First draft | 2,422 words |
| Chapter 1. Where the week goes | `ch01-where-the-week-goes.md` | First draft | 2,920 words; `[AUTHOR]` markers for typical week and optional commercial story |
| Chapter 2. A year of handing it over | `ch02-a-year-of-handing-it-over.md` | First draft | 3,406 words |
| Chapter 3. Give it the admin, keep the teaching | `ch03-give-it-the-admin-keep-the-teaching.md` | First draft | 2,668 words |
| Chapter 4. Email and letters | `ch04-email-and-letters.md` | First draft | 3,683 words; `[AUTHOR]` marker on Outlook sent-as-drafted mix |
| Chapter 5. Mark books, grades and data | `ch05-mark-books-and-data.md` | First draft | 2,744 words; `[AUTHOR]` markers for anonymised 3-row snippet and optional VBA timing |
| Chapter 6. Calendars, timetables and dates | `ch06-calendars-timetables-and-dates.md` | First draft | 2,299 words |
| Chapter 7. Reports, forms and paperwork | `ch07-reports-forms-and-paperwork.md` | First draft | 2,997 words; section 5 (references and access arrangements) gated pending CD 7.9 decision |
| Chapter 8. Placements and employers | `ch08-placements-and-employers.md` | First draft | 3,118 words; `[AUTHOR]` marker for local placement employer views |
| Chapter 9. Prep that behaves like admin | `ch09-prep-that-behaves-like-admin.md` | First draft | 3,356 words; `[AUTHOR]` markers for live quiz run and Drive/ChatGPT verification |
| Chapter 10. The checking bill | `ch10-the-checking-bill.md` | First draft | 3,398 words; `[AUTHOR]` marker for timed checking examples from appendix C |
| Chapter 11. Student data | `ch11-student-data.md` | Brief only | **Gated** pending author decision on CD 7.9 and college data protection check (201 words) |
| Chapter 12. Where admin touches students | `ch12-where-admin-touches-students.md` | First draft | 3,353 words |
| Chapter 13. What the college must provide | `ch13-what-the-college-must-provide.md` | First draft | 3,007 words |
| Chapter 14. Measuring it | `ch14-measuring-it.md` | First draft | 2,983 words; `[AUTHOR]` marker for 4 to 6 week appendix C time log results |
| Conclusion: Keep the teaching | `90-conclusion.md` | First draft | 1,305 words |
| Appendix A. Admin prompt cards | `appendix-a-admin-prompt-cards.md` | First draft | 2,124 words |
| Appendix B. Checking checklist | `appendix-b-checking-checklist.md` | First draft | 677 words |
| Appendix C. Weekly time log | `appendix-c-weekly-time-log.md` | First draft | 678 words |
| Appendix D. One-page college AI policy | `appendix-d-one-page-college-ai-policy.md` | First draft | 755 words |
| References | `references.md` | First draft | 30 verified entries, pruned to 1-to-1 parity with citations |

## Open items

- **Author decision before drafting ch11 and section 5 of ch07 (references and access arrangements):** how, and whether, the book tells the record of student personal data given to a consumer AI tool (`notes/author-ai-evidence-claude-and-drive.md` section 7.9). Check the college's data protection position first.
- **Book 1 pilot figures:** not cited (`notes/author-ai-evidence-claude-and-drive.md` section 3.16). Supply original pilot records if you want them restored.
- Confirm final subtitle wording (*Give the admin to the machine, keep the teaching*).
- **Author input (`[AUTHOR: ...]` markers in text):** four-to-six-week weekly time log (appendix C) for chapters 10 and 14; account of a typical term-time week (and optional commercial rollout anecdote) for chapter 1; Outlook sent-as-drafted mix for chapter 4; anonymised three-row mark-book snippet for chapter 5; live use check on the 89 recap quizzes, Drive SOW, and ChatGPT Sports Direct chart for chapter 9; structured placement employer views for chapter 8.
- Unresolved author evidence questions from `notes/author-ai-evidence-log.md` and `notes/author-ai-evidence-claude-and-drive.md` (college M365, VLE, Claude project chats, full ChatGPT transcripts and local machine not yet searched):
  - Confirm whether the T-Level lesson quiz 1/3/6/12-mark model answers were AI-drafted (CD 4a: probably, from the podcast transcript).
  - Confirm whether the BTEC Unit 1 "do not use any version of AI, including Grammerly" worksheet wording is the author's or the department's (CD 4b: probably a department template he adapted).
  - Confirm whether students used the December 2024 NotebookLM T-Level audio episodes, and whether any student feedback exists (CD 4c: no evidence found).
  - Confirm whether the BTEC Unit 1 `Lesson Plan 2526` to `2526_b` drafts were AI-assisted, and whether the T-Level E3/E6/E7 AI-generated SOW and ChatGPT-generated prep files (Sports Direct organisation chart, Sandpiper Bay text and illustration) were verified and used in class.
- Foreword: not yet commissioned.

## Log

Newest first. One line per task: date, branch, what changed.

- 2026-12-15, `AI_Book`: Completed and substantively expanded the restructured admin book (*Give the admin to the machine, keep the teaching*) across all 18 eligible files (~48,800 words total; ch11 and ch07 section 5 kept gated pending CD 7.9 decision), added verified UK FE/teacher workload surveys (DfE 2025b, DfE 2026d, DfE 2026e, UCU 2022), pruned `references.md` to 30/30 1-to-1 parity, updated `scripts/lulu_a5.py` to 10.6pt/1.48 trade A5 proportions, and recompiled Lulu A5 print PDFs.
- 2026-12-15, `ai-admin-restructure`: Restructured the book around cutting teachers' admin (four parts, 14 chapters, 4 appendices; new subtitle). Moved the first full draft to `notes/salvage/`. New briefs and section plans for every chapter (about 34,900 words). Added `notes/drafting-prompt.md`. Rewrote `notes/outline.md` and `notes/evidence-map.md`; updated `CLAUDE.md`, `notes/canon.md`, `book.txt`, the title page and open items.
- 2026-12-15, `AI_Book`: Added Lulu A5 print compiler (`scripts/lulu_a5.py` and `scripts/build-lulu-a5.sh`) and compiled 144-page print-ready A5 PDFs (no-bleed 148mm x 210mm and full-bleed 154.35mm x 216.35mm) with 100 per cent embedded fonts, mirrored gutter margins, single-page TOC, and headerless chapter openers.
- 2026-12-15, `AI_Book`: Merged `ai-evidence-led-structure` (`9df1a39`), verified all 32 external academic and UK regulatory citations (Bastani et al. 2025, Liang et al. 2023, Weber-Wulff et al. 2023, JCQ 2025a/b, DfE 2025/2026a-c, Ofqual 2026a/b, Ofsted 2025, ICO 2023, EEF 2024/2026, plus cognitive science and vocational sources), pruned `manuscript/references.md` to 1-to-1 parity, and wrote the complete first draft across Introduction, Chapters 1 to 14, Conclusion, and Appendices A to F (~35,200 prose words). Passed `scripts/check.sh` and built `build/book.md`.
- 2026-12-15, `ai-evidence-led-structure`: Added a section-by-section plan and word budget to every chapter, the introduction, conclusion and appendices, and a budget table in `notes/outline.md` (about 34,600 words total).
- 2026-12-15, `ai-evidence-led-structure`: Added `notes/author-ai-evidence-claude-and-drive.md` (Drive, Gmail and the full Claude chat history: 190 school chats, every reference checked, public-safe) and `notes/evidence-map.md`. Rewrote every chapter brief, the introduction, conclusion and appendices C and F to open from the author's record. Swapped ch05 and ch06 (teacher before student). Updated `notes/outline.md`, `notes/canon.md` (chapter columns, Book 1 pilot warning, new confirmed evidence), a pointer in `notes/author-ai-evidence-log.md`, and open items.
- 2026-12-15, `AI_Book`: Merged sanitized ChatGPT Library audit into `notes/author-ai-evidence-log.md` (redacting internal file IDs and an employer acronym in a personal CV filename), updated `notes/canon.md`, ch06 brief, and README open items.
- 2026-12-15, `AI_Book`: Added sanitized `notes/author-ai-evidence-log.md` (Google Workspace audit plus GitHub repository addendum answering question 4d), updated `notes/canon.md`, linked confirmed evidence and open checks into ch06, ch07, ch08 and ch10 briefs, and updated README open items.
- 2026-12-15, `AI_Book`: Branched from Book 1 (`77954a0`). Planned five parts, 14 chapters and 6 appendices for the AI-in-education book. Created chapter and appendix briefs, `book.txt`, `notes/outline.md`, `notes/canon.md`, `CLAUDE.md` and `README.md`.

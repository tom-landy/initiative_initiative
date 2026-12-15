# The AI Initiative

*Give the admin to the machine, keep the teaching* (working title), by Thomas Landy. A book about cutting teachers' admin with AI, built on the author's own AI use. Drafting follows `notes/drafting-prompt.md`. Target 30,000 to 35,000 words.

This branch (`AI_Book`) holds the AI-in-education book only, branched from Book 1 (`77954a0`). The manuscript lives in `manuscript/`, one file per chapter, in the reading order set by `book.txt`. See `CLAUDE.md` for structure and house style, `notes/outline.md` for what each chapter argues, `notes/evidence-map.md` for which parts of the author's record lead each chapter, and `notes/canon.md` for facts and terms that must agree.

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
| Foreword | `01-foreword.md` | Brief only | |
| Introduction: The fastest shortcut in the room | `02-introduction.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 1. Where the week goes | `ch01-where-the-week-goes.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 2. A year of handing it over | `ch02-a-year-of-handing-it-over.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 3. Give it the admin, keep the teaching | `ch03-give-it-the-admin-keep-the-teaching.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 4. Email and letters | `ch04-email-and-letters.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 5. Mark books, grades and data | `ch05-mark-books-and-data.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 6. Calendars, timetables and dates | `ch06-calendars-timetables-and-dates.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 7. Reports, forms and paperwork | `ch07-reports-forms-and-paperwork.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 8. Placements and employers | `ch08-placements-and-employers.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 9. Prep that behaves like admin | `ch09-prep-that-behaves-like-admin.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 10. The checking bill | `ch10-the-checking-bill.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 11. Student data | `ch11-student-data.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 12. Where admin touches students | `ch12-where-admin-touches-students.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 13. What the college must provide | `ch13-what-the-college-must-provide.md` | Brief only | Old draft text in `notes/salvage/` |
| Chapter 14. Measuring it | `ch14-measuring-it.md` | Brief only | Old draft text in `notes/salvage/` |
| Conclusion: Keep the teaching | `90-conclusion.md` | Brief only | Old draft text in `notes/salvage/` |
| Appendix A. Admin prompt cards | `appendix-a-admin-prompt-cards.md` | Brief only | Old draft text in `notes/salvage/` |
| Appendix B. Checking checklist | `appendix-b-checking-checklist.md` | Brief only | Old draft text in `notes/salvage/` |
| Appendix C. Weekly time log | `appendix-c-weekly-time-log.md` | Brief only | Old draft text in `notes/salvage/` |
| Appendix D. One-page college AI policy | `appendix-d-one-page-college-ai-policy.md` | Brief only | Old draft text in `notes/salvage/` |
| References | `references.md` | From first draft, not yet pruned | |

## Open items

- **Author decision before drafting ch11 and the references and access arrangements section of ch07:** how, and whether, the book tells the record of student personal data given to a consumer AI tool (`notes/author-ai-evidence-claude-and-drive.md` section 7.9). The old draft framed it candidly (`notes/salvage/old-ch05-what-the-teacher-does.md`, `old-ch08-equity-send-and-safeguarding.md`). Check the college's data protection position first.
- **Book 1 pilot figures:** not cited (`notes/author-ai-evidence-claude-and-drive.md` section 3.16). Supply original pilot records if you want them restored.
- Confirm final subtitle wording (*Give the admin to the machine, keep the teaching*).
- **Author input:** a weekly time log for four to six weeks (appendix C) for chapters 10 and 14, and his own account of a typical week for chapter 1.
- Unresolved author evidence questions from `notes/author-ai-evidence-log.md` and `notes/author-ai-evidence-claude-and-drive.md` (college M365, VLE, Claude project chats, full ChatGPT transcripts and local machine not yet searched):
  - Confirm whether the T-Level lesson quiz 1/3/6/12-mark model answers were AI-drafted (CD 4a: probably, from the podcast transcript).
  - Confirm whether the BTEC Unit 1 "do not use any version of AI, including Grammerly" worksheet wording is the author's or the department's (CD 4b: probably a department template he adapted).
  - Confirm whether students used the December 2024 NotebookLM T-Level audio episodes, and whether any student feedback exists (CD 4c: no evidence found).
  - Confirm whether the BTEC Unit 1 `Lesson Plan 2526` to `2526_b` drafts were AI-assisted, and whether the T-Level E3/E6/E7 AI-generated SOW and ChatGPT-generated prep files (Sports Direct organisation chart, Sandpiper Bay text and illustration) were verified and used in class.
- Optional author additions: one concrete commercial rollout anecdote for ch01 (admin in a big organisation), and interviews with local T-Level placement employers for ch08.
- Foreword: not yet commissioned.

## Log

Newest first. One line per task: date, branch, what changed.

- 2026-12-15, `ai-admin-restructure`: Restructured the book around cutting teachers' admin (four parts, 14 chapters, 4 appendices; new subtitle). Moved the first full draft to `notes/salvage/`. New briefs and section plans for every chapter (about 34,900 words). Added `notes/drafting-prompt.md`. Rewrote `notes/outline.md` and `notes/evidence-map.md`; updated `CLAUDE.md`, `notes/canon.md`, `book.txt`, the title page and open items.
- 2026-12-15, `AI_Book`: Added Lulu A5 print compiler (`scripts/lulu_a5.py` and `scripts/build-lulu-a5.sh`) and compiled 144-page print-ready A5 PDFs (no-bleed 148mm x 210mm and full-bleed 154.35mm x 216.35mm) with 100 per cent embedded fonts, mirrored gutter margins, single-page TOC, and headerless chapter openers.
- 2026-12-15, `AI_Book`: Merged `ai-evidence-led-structure` (`9df1a39`), verified all 32 external academic and UK regulatory citations (Bastani et al. 2025, Liang et al. 2023, Weber-Wulff et al. 2023, JCQ 2025a/b, DfE 2025/2026a-c, Ofqual 2026a/b, Ofsted 2025, ICO 2023, EEF 2024/2026, plus cognitive science and vocational sources), pruned `manuscript/references.md` to 1-to-1 parity, and wrote the complete first draft across Introduction, Chapters 1 to 14, Conclusion, and Appendices A to F (~35,200 prose words). Passed `scripts/check.sh` and built `build/book.md`.
- 2026-12-15, `ai-evidence-led-structure`: Added a section-by-section plan and word budget to every chapter, the introduction, conclusion and appendices, and a budget table in `notes/outline.md` (about 34,600 words total).
- 2026-12-15, `ai-evidence-led-structure`: Added `notes/author-ai-evidence-claude-and-drive.md` (Drive, Gmail and the full Claude chat history: 190 school chats, every reference checked, public-safe) and `notes/evidence-map.md`. Rewrote every chapter brief, the introduction, conclusion and appendices C and F to open from the author's record. Swapped ch05 and ch06 (teacher before student). Updated `notes/outline.md`, `notes/canon.md` (chapter columns, Book 1 pilot warning, new confirmed evidence), a pointer in `notes/author-ai-evidence-log.md`, and open items.
- 2026-12-15, `AI_Book`: Merged sanitized ChatGPT Library audit into `notes/author-ai-evidence-log.md` (redacting internal file IDs and an employer acronym in a personal CV filename), updated `notes/canon.md`, ch06 brief, and README open items.
- 2026-12-15, `AI_Book`: Added sanitized `notes/author-ai-evidence-log.md` (Google Workspace audit plus GitHub repository addendum answering question 4d), updated `notes/canon.md`, linked confirmed evidence and open checks into ch06, ch07, ch08 and ch10 briefs, and updated README open items.
- 2026-12-15, `AI_Book`: Branched from Book 1 (`77954a0`). Planned five parts, 14 chapters and 6 appendices for the AI-in-education book. Created chapter and appendix briefs, `book.txt`, `notes/outline.md`, `notes/canon.md`, `CLAUDE.md` and `README.md`.

# The AI Initiative

*Stop letting AI do the thinking* (working title), by Thomas Landy. The AI-in-education companion to *The Initiative Initiative*. Target 30,000 to 35,000 words.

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
| Foreword | `01-foreword.md` | Brief only | Not yet commissioned (74 words) |
| Introduction: The fastest shortcut in the room | `02-introduction.md` | First draft | 1,922 words |
| Ch 1. Panic, hype, and the next September initiative | `ch01-panic-and-hype.md` | First draft | 2,093 words |
| Ch 2. The cognitive offloading trap | `ch02-the-thinking-trap.md` | First draft | 1,964 words |
| Ch 3. Why catching them does not work | `ch03-why-detectors-fail.md` | First draft | 2,293 words |
| Ch 4. The thinking test: Friction in the right place | `ch04-the-thinking-test.md` | First draft | 1,981 words |
| Ch 5. Draft, verify, own: What the teacher does and stops doing | `ch05-what-the-teacher-does.md` | First draft | 3,197 words; review section 7 data-handling disclosure with DPO |
| Ch 6. Ask, close, prove: What the student does | `ch06-what-the-student-does.md` | First draft | 1,982 words; student evidence remains thin, see `notes/evidence-map.md` |
| Ch 7. Proof without policing: Redesigning assessment | `ch07-redesigning-assessment.md` | First draft | 2,307 words |
| Ch 8. Equity, SEND, EAL, and safeguarding | `ch08-equity-send-and-safeguarding.md` | First draft | 2,124 words; review section 5 data-handling disclosure with DPO |
| Ch 9. Bound, train, verify: What leaders and colleges must own | `ch09-what-institutions-must-own.md` | First draft | 1,907 words |
| Ch 10. What we know, what we don't, and how to pilot it | `ch10-what-the-evidence-actually-shows.md` | First draft | 2,303 words; Book 1 pilot figures withheld pending raw records |
| Ch 11. The first term: Setting the rules and building the habit | `ch11-the-first-term-with-ai.md` | First draft | 1,922 words |
| Ch 12. Beyond college: Work, recruitment, and the junior paradox | `ch12-beyond-college-and-the-junior-paradox.md` | First draft | 1,790 words |
| Ch 13. Talking to students, parents, and employers | `ch13-talking-to-students-parents-and-employers.md` | First draft | 1,733 words |
| Ch 14. Hard questions from the staff room and SLT table | `ch14-hard-questions-from-the-staff-room.md` | First draft | 1,933 words |
| Conclusion: Keep the thinking human | `90-conclusion.md` | First draft | 789 words |
| Appendix A. The thinking test and classroom AI rules | `appendix-a-the-thinking-test.md` | First draft | 429 words |
| Appendix B. Student prompt patterns for ask, close, prove | `appendix-b-student-prompt-patterns.md` | First draft | 634 words |
| Appendix C. Teacher workflow cards for draft, verify, own | `appendix-c-teacher-workflow-cards.md` | First draft | 703 words |
| Appendix D. Assessment redesign and JCQ compliance checklist | `appendix-d-assessment-redesign-checklist.md` | First draft | 387 words |
| Appendix E. One-page college AI policy template and vendor audit | `appendix-e-college-ai-policy-and-vendor-audit.md` | First draft | 415 words |
| Appendix F. One-term AI pilot and measurement plan | `appendix-f-pilot-measurement-plan.md` | First draft | 351 words |
| References | `references.md` | First draft | 32 verified entries, pruned to 1-to-1 parity with citations |

## Open items

- **Author review on ch05 section 7 and ch08 section 5:** Both sections are drafted with candid, anonymised framing on personal data and consumer AI tools (`notes/author-ai-evidence-claude-and-drive.md` section 7.9) without naming students or identifiable incidents. Check the college's data protection position and confirm exact wording before publication.
- **Author decision on Book 1 pilot figures (`ch10` section 3):** Ch 10 withholds Book 1's pilot figures rather than citing unverified numbers (`notes/author-ai-evidence-claude-and-drive.md` section 3.16). Supply original college pilot records if you want those numbers restored, or keep the current honest framing.
- Confirm working title (*The AI Initiative*) and subtitle (*Stop letting AI do the thinking*) with the author.
- Unresolved author evidence questions from `notes/author-ai-evidence-log.md` and `notes/author-ai-evidence-claude-and-drive.md` (college M365, VLE, Claude project chats, full ChatGPT transcripts and local machine not yet searched):
  - Confirm whether the T-Level lesson quiz 1/3/6/12-mark model answers were AI-drafted (CD 4a: probably, from the podcast transcript).
  - Confirm whether the BTEC Unit 1 "do not use any version of AI, including Grammerly" worksheet wording is the author's or the department's (CD 4b: probably a department template he adapted).
  - Confirm whether students used the December 2024 NotebookLM T-Level audio episodes, and whether any student feedback exists (CD 4c: no evidence found).
  - Confirm whether the BTEC Unit 1 `Lesson Plan 2526` to `2526_b` drafts were AI-assisted, and whether the T-Level E3/E6/E7 AI-generated SOW and ChatGPT-generated prep files (Sports Direct organisation chart, Sandpiper Bay text and illustration) were verified and used in class.
- Optional author additions for revision pass: one concrete commercial software rollout anecdote for ch01, a live classroom transcript of the Hallucination Test for ch11, real teacher time logs / one-term pilot data for ch05 and ch10, and structured interviews with local T-Level placement employers for ch12.
- Foreword: not yet commissioned.

## Log

Newest first. One line per task: date, branch, what changed.

- 2026-12-15, `AI_Book`: Added Lulu A5 print compiler (`scripts/lulu_a5.py` and `scripts/build-lulu-a5.sh`) and compiled 144-page print-ready A5 PDFs (no-bleed 148mm x 210mm and full-bleed 154.35mm x 216.35mm) with 100 per cent embedded fonts, mirrored gutter margins, single-page TOC, and headerless chapter openers.
- 2026-12-15, `AI_Book`: Merged `ai-evidence-led-structure` (`9df1a39`), verified all 32 external academic and UK regulatory citations (Bastani et al. 2025, Liang et al. 2023, Weber-Wulff et al. 2023, JCQ 2025a/b, DfE 2025/2026a-c, Ofqual 2026a/b, Ofsted 2025, ICO 2023, EEF 2024/2026, plus cognitive science and vocational sources), pruned `manuscript/references.md` to 1-to-1 parity, and wrote the complete first draft across Introduction, Chapters 1 to 14, Conclusion, and Appendices A to F (~35,200 prose words). Passed `scripts/check.sh` and built `build/book.md`.
- 2026-12-15, `ai-evidence-led-structure`: Added a section-by-section plan and word budget to every chapter, the introduction, conclusion and appendices, and a budget table in `notes/outline.md` (about 34,600 words total).
- 2026-12-15, `ai-evidence-led-structure`: Added `notes/author-ai-evidence-claude-and-drive.md` (Drive, Gmail and the full Claude chat history: 190 school chats, every reference checked, public-safe) and `notes/evidence-map.md`. Rewrote every chapter brief, the introduction, conclusion and appendices C and F to open from the author's record. Swapped ch05 and ch06 (teacher before student). Updated `notes/outline.md`, `notes/canon.md` (chapter columns, Book 1 pilot warning, new confirmed evidence), a pointer in `notes/author-ai-evidence-log.md`, and open items.
- 2026-12-15, `AI_Book`: Merged sanitized ChatGPT Library audit into `notes/author-ai-evidence-log.md` (redacting internal file IDs and an employer acronym in a personal CV filename), updated `notes/canon.md`, ch06 brief, and README open items.
- 2026-12-15, `AI_Book`: Added sanitized `notes/author-ai-evidence-log.md` (Google Workspace audit plus GitHub repository addendum answering question 4d), updated `notes/canon.md`, linked confirmed evidence and open checks into ch06, ch07, ch08 and ch10 briefs, and updated README open items.
- 2026-12-15, `AI_Book`: Branched from Book 1 (`77954a0`). Planned five parts, 14 chapters and 6 appendices for the AI-in-education book. Created chapter and appendix briefs, `book.txt`, `notes/outline.md`, `notes/canon.md`, `CLAUDE.md` and `README.md`.

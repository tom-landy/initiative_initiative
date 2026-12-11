# The Last New Initiative

*Stop doing the thinking for teachers*, by Thomas Landy. The senior-leadership companion to *The Initiative Initiative*. Target 30,000 to 35,000 words.

This branch (`SLT_Book`) holds the SLT book only. The manuscript lives in `manuscript/`, one file per chapter, in the reading order set by `book.txt`. See `CLAUDE.md` for structure and house style, `notes/outline.md` for what each chapter argues, and `notes/canon.md` for facts and terms that must agree.

```bash
scripts/build.sh
```

Output goes to `build/` (not committed).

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
| Introduction: The one-year illusion | `02-introduction.md` | Brief only | |
| Ch 1. The twelve-month trap and zombie policies | `ch01-the-twelve-month-trap.md` | Brief only | |
| Ch 2. The squeezed middle and returning professional judgement | `ch02-the-squeezed-middle.md` | Brief only | |
| Ch 3. Choosing the one thing | `ch03-choosing-the-one-thing.md` | Brief only | |
| Ch 4. One In, Two Out, the freeze, and the scope test | `ch04-one-in-two-out.md` | Brief only | |
| Ch 5. Retiring policies safely | `ch05-retiring-policies-safely.md` | Brief only | |
| Ch 6. Protected capacity, contracts, and unions | `ch06-protected-capacity.md` | Brief only | |
| Ch 7. What we know, what we don't, and colleges that cannot wait | `ch07-what-we-know-and-dont.md` | Brief only | |
| Ch 8. Year 1: Clear the deck and build the firewall | `ch08-year-1-clear-the-deck.md` | Brief only | |
| Ch 9. Years 2 and 3: Holding your nerve through the dip | `ch09-years-2-and-3-the-dip.md` | Brief only | |
| Ch 10. Years 4 and 5: Surviving boredom, turnover, and the Year 5 decision | `ch10-years-4-and-5-the-decision.md` | Brief only | |
| Ch 11. Honest measurement, Goodhart's law, and SLT self-accountability | `ch11-honest-measurement.md` | Brief only | |
| Ch 12. Governing for permanence: The Board and inspection | `ch12-governing-for-permanence.md` | Brief only | |
| Ch 13. Hard conversations and ten blunt questions from the SLT table | `ch13-hard-conversations.md` | Brief only | |
| Conclusion: Disciplined improvement | `90-conclusion.md` | Brief only | |
| Appendix A. Dual-track roadmap | `appendix-a-dual-track-roadmap.md` | Brief only | |
| Appendix B. Subtraction audit and retirement notice | `appendix-b-subtraction-audit.md` | Brief only | |
| Appendix C. Change-exception decision record | `appendix-c-exception-record.md` | Brief only | |
| Appendix D. Capacity budget and protected-time plan | `appendix-d-capacity-budget.md` | Brief only | |
| Appendix E. Responsibility and handover matrix | `appendix-e-responsibility-matrix.md` | Brief only | |
| Appendix F. Clash log and evidence report | `appendix-f-clash-log-and-evidence-report.md` | Brief only | |
| References | `references.md` | Book 1 list, not yet pruned | |

## Open items

- Ch08 brief says Book 1 has a twelve-week full-course build. Book 1 only gives about six weeks for one unit. Decide before drafting ch08.
- Length target says "roughly half the length of Book 1", but Book 1 is about 36,000 words. Fix the target or the description.
- Policy mini-audit across five colleges (ch01): not done.
- Interviews with four to six Principals and VPs (ch09): not done.
- Foreword: not commissioned.
- `references.md` is Book 1's list. Robinson, Fullan, Kotter and EEF implementation guidance need verified entries before they are cited.

## Log

Newest first. One line per task: date, branch, what changed.

- 2026-12-11, `SLT_Book`: Skeleton created from the outline docx. Every file holds its brief. Outline, canon and CLAUDE.md rewritten for this book. README set up as the agent start and finish point.

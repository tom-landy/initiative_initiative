# Drafting prompt

Use this to brief any agent (or yourself) drafting or redrafting a chapter of this book. Paste the short prompt below into a new session, filling in the chapter. The full rules follow it.

## Short prompt

```
You are drafting [chapter file] of The AI Initiative by Thomas Landy, on branch ai-admin-[chapter]. Read README.md, CLAUDE.md, notes/drafting-prompt.md, notes/outline.md, notes/canon.md and notes/evidence-map.md first, then the chapter's brief and section plan, then every CD and GL item and chat reference the brief cites, then the salvage files it names. Draft the chapter over its brief in the author's voice, following the section plan and word count. The book is about cutting a further education teacher's admin and preparation with AI, using the author's own AI use as the evidence and the thesis. Use only evidence that is in the notes; mark anything the author must supply as [AUTHOR: ...]. Run scripts/check.sh, update README.md, commit and push. Do not open a pull request.
```

## The book in one paragraph

*The AI Initiative: Give the admin to the machine, keep the teaching* is for further education and sixth form teachers who are drowning in admin. Its thesis: AI should take the admin and the repetitive preparation around teaching, and the teacher should keep the teaching, meaning every judgement about what a student needs. The evidence and the thesis come from one place: the author's own year of handing school work to an AI, recorded in `notes/author-ai-evidence-claude-and-drive.md` (CD) and `notes/author-ai-evidence-log.md` (GL). The catch the book never hides: every handover creates a checking bill, and nobody has yet measured whether the time saved beats it.

## The line

Every chapter ends on a short, pointed paragraph that returns to: **Give the machine the admin. Keep the teaching.** Vary the wording around it; keep the line itself.

## Reader

A busy FE or sixth form teacher, course leader or head of section. They want to know which jobs to hand over, how, and what it costs. Write so they can open any part two chapter on its own and use it that week.

## Voice

- First person, the author speaking. Plain, direct, short declarative sentences. A former commercial manager and recruiter turned business teacher: practical, unsentimental, a bit blunt.
- No AI hype, no corporate words (delve, leverage, robust, navigate, ensure, tapestry), no rhetorical "not X, but Y" flourishes, no upbeat transitions. Read each paragraph aloud: if it sounds like a chatbot, rewrite it.
- Admit what went wrong as plainly as what worked. The book's authority comes from showing the receipts.
- House style from `CLAUDE.md`: British spelling, no em or en dashes, small numbers in words, "per cent" in prose, sentence-case headings, Harvard citations.

## Evidence rules

1. **The author's record leads.** Each section opens from a real task in CD or GL wherever one exists. Use the chat references and item numbers the brief gives; read the CD entry before describing it.
2. **Never invent.** No invented timings, hours saved, student outcomes, quotes, conversations or classroom scenes. If a section needs something the record lacks, write `[AUTHOR: what is needed]` and move on.
3. **No hours-saved claims** until the author's time log exists (chapter 14, appendix C). Say plainly that the record has no timings.
4. **Keep confidence honest.** CONFIRMED and INFERRED in the notes stay that way in the prose ("the chat summary records", "probably", "I cannot now show").
5. **Outside sources only if verified.** Every citation needs an entry in `manuscript/references.md`. If you cannot verify a source, flag it in `notes/canon.md` and README instead of citing it.
6. **Book 1's pilot figures are not to be cited** (CD 3.16) unless the original records are found.
7. **Counts:** use the numbers exactly as CD section 6 gives them. Keyword-based admin counts overlap; say "about" and do not add them up.

## Privacy rules (public repository)

- No student, parent or colleague names, initials or identifying details. Describe ("a parent", "a first-year student", "my line manager").
- Never quote students or parents. Quote only the author's own words and, sparingly, the AI's.
- No job-hunting, career or personal material from the private file.
- **Student data (CD 7.9) is pending the author's decision.** Do not draft chapter 11, or the UCAS and access arrangements section of chapter 7, until README says it is decided.

## What counts as admin

| Family | Examples from the record | Chapter |
|---|---|---|
| Communication | parent, student, employer and colleague emails; letters home; templates | 4 |
| Data | mark books, formulas, value-added, results analysis, grade boundaries | 5 |
| Scheduling | calendars, timetables, term dates, exam windows, daily briefs | 6 |
| Paperwork | minutes, self-assessment and course reviews, appraisal, CPD forms, references, access arrangements, forms | 7 |
| Partners | placement and employer outreach, project packs, logbooks, curriculum summaries | 8 |
| Prep that behaves like admin | recap quizzes, directed study updates, cover work, reformatting, mock papers and mark schemes | 9 |

Teaching, which stays with the teacher: deciding what to teach and in what order, judging a student's work, feedback, model answers in a student's voice, and the relationship with a student or parent when it gets hard.

## Each part two chapter follows the same shape

1. The job and how much of it there was in the record.
2. What the AI did well, with real cases.
3. Where the author's judgement or voice had to win.
4. What it got wrong, and what it caught in his work.
5. The data risk for this job and how to avoid it.
6. A working method in a few steps, matching the card in appendix A.
7. The closing line.

## Reusing the old draft

The first full draft argued a different thesis (student learning: "stop letting AI do the thinking"). It is kept in `notes/salvage/old-*.md`. Reuse paragraphs that fit the admin thesis, cut student-learning argument that does not, and rewrite openings and closings for the new line. The brief for each chapter names the salvage files to use. Do not edit the salvage files; copy from them.

| Old file | Mostly reused in |
|---|---|
| old-02-introduction.md | Introduction |
| old-ch01-panic-and-hype.md | Ch 1 |
| old-ch02-the-thinking-trap.md | Ch 12 (briefly) |
| old-ch03-why-detectors-fail.md | Ch 12 |
| old-ch04-the-thinking-test.md | Ch 3 |
| old-ch05-what-the-teacher-does.md | Ch 2, 9, 10, 11 |
| old-ch06-what-the-student-does.md, old-ch07-redesigning-assessment.md | Ch 12 |
| old-ch08-equity-send-and-safeguarding.md | Ch 11 |
| old-ch09-what-institutions-must-own.md | Ch 1, 13 |
| old-ch10-what-the-evidence-actually-shows.md | Ch 10, 14 |
| old-ch11-the-first-term-with-ai.md | Ch 9 |
| old-ch12-beyond-college-and-the-junior-paradox.md | Ch 8, 10 |
| old-ch13-talking-to-students-parents-and-employers.md | Ch 4 |
| old-ch14-hard-questions-from-the-staff-room.md | Questions may become chapter openers or be dropped |
| old-90-conclusion.md | Conclusion |
| old-appendix-a, old-appendix-c | Appendix A |
| old-appendix-e | Appendix D, ch 13 |
| old-appendix-f | Appendix C, ch 14 |
| old-appendix-b, old-appendix-d | Ch 12 only if needed |

## Before you commit

- Word count within about 10 per cent of the section plan (`scripts/wordcount.sh`).
- Every chat reference and figure checked against CD.
- No names, no student quotes, no invented numbers. Grep your diff.
- `scripts/check.sh` passes; `scripts/build.sh` runs.
- README status row and log line updated.

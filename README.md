# The AI Initiative

*Stop letting AI do the thinking* (working title), by Thomas Landy. The AI-in-education companion to *The Initiative Initiative*. Target 30,000 to 35,000 words.

This branch (`AI_Book`) holds the AI-in-education book only, branched from Book 1 (`77954a0`). The manuscript lives in `manuscript/`, one file per chapter, in the reading order set by `book.txt`. See `CLAUDE.md` for structure and house style, `notes/outline.md` for what each chapter argues, and `notes/canon.md` for facts and terms that must agree.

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
| Introduction: The fastest shortcut in the room | `02-introduction.md` | Brief only | |
| Ch 1. Panic, hype, and the next September initiative | `ch01-panic-and-hype.md` | Brief only | |
| Ch 2. The cognitive offloading trap | `ch02-the-thinking-trap.md` | Brief only | |
| Ch 3. Why catching them does not work | `ch03-why-detectors-fail.md` | Brief only | |
| Ch 4. The thinking test: Friction in the right place | `ch04-the-thinking-test.md` | Brief only | |
| Ch 5. Draft, verify, own: What the teacher does and stops doing | `ch05-what-the-teacher-does.md` | Brief only | Was ch 6; moved ahead of the student chapter to follow the evidence |
| Ch 6. Ask, close, prove: What the student does | `ch06-what-the-student-does.md` | Brief only | Was ch 5; student evidence is thin, see `notes/evidence-map.md` |
| Ch 7. Proof without policing: Redesigning assessment | `ch07-redesigning-assessment.md` | Brief only | |
| Ch 8. Equity, SEND, EAL, and safeguarding | `ch08-equity-send-and-safeguarding.md` | Brief only | |
| Ch 9. Bound, train, verify: What leaders and colleges must own | `ch09-what-institutions-must-own.md` | Brief only | |
| Ch 10. What we know, what we don't, and how to pilot it | `ch10-what-the-evidence-actually-shows.md` | Brief only | |
| Ch 11. The first term: Setting the rules and building the habit | `ch11-the-first-term-with-ai.md` | Brief only | |
| Ch 12. Beyond college: Work, recruitment, and the junior paradox | `ch12-beyond-college-and-the-junior-paradox.md` | Brief only | |
| Ch 13. Talking to students, parents, and employers | `ch13-talking-to-students-parents-and-employers.md` | Brief only | |
| Ch 14. Hard questions from the staff room and SLT table | `ch14-hard-questions-from-the-staff-room.md` | Brief only | |
| Conclusion: Keep the thinking human | `90-conclusion.md` | Brief only | |
| Appendix A. The thinking test and classroom AI rules | `appendix-a-the-thinking-test.md` | Brief only | |
| Appendix B. Student prompt patterns for ask, close, prove | `appendix-b-student-prompt-patterns.md` | Brief only | |
| Appendix C. Teacher workflow cards for draft, verify, own | `appendix-c-teacher-workflow-cards.md` | Brief only | |
| Appendix D. Assessment redesign and JCQ compliance checklist | `appendix-d-assessment-redesign-checklist.md` | Brief only | |
| Appendix E. One-page college AI policy template and vendor audit | `appendix-e-college-ai-policy-and-vendor-audit.md` | Brief only | |
| Appendix F. One-term AI pilot and measurement plan | `appendix-f-pilot-measurement-plan.md` | Brief only | |
| References | `references.md` | Book 1 list, not yet pruned | |

## Open items

- **Author decision before drafting ch05 and ch08:** how, and whether, the book tells the record of student personal data given to a consumer AI tool (`notes/author-ai-evidence-claude-and-drive.md` section 7.9). Check the college's data protection position first.
- **Author decision before drafting ch10 or citing Book 1's pilot anywhere:** the pilot figures in `notes/canon.md` first appear as an AI's labelled invented examples (`notes/author-ai-evidence-claude-and-drive.md` section 3.16). Supply the original records or withdraw the figures.
- Every brief now opens from the author's record. `notes/evidence-map.md` shows which chapters are thin (ch06 and appendices A, B, D and E most of all).
- Confirm working title (*The AI Initiative*) and subtitle (*Stop letting AI do the thinking*) with the author.
- Unresolved author evidence questions from `notes/author-ai-evidence-log.md` (college M365, VLE, full AI transcripts and local machine not yet searched):
  - Were the T-Level lesson quiz 1/3/6/12-mark model answers AI-drafted? (Probably, from the podcast transcript; see `notes/author-ai-evidence-claude-and-drive.md` 4a.)
  - Is the BTEC Unit 1 "do not use any version of AI, including Grammerly" worksheet wording the author's or the department's?
  - Did students use the December 2024 NotebookLM T-Level audio episodes, and is there any student feedback? (Files and prompts now found; no student use found.)
  - Were the BTEC Unit 1 `Lesson Plan 2526` to `2526_b` drafts AI-assisted, and were the T-Level E3/E6/E7 AI-generated SOW and ChatGPT-generated teaching/case-study files (Sports Direct organisation chart, Sandpiper Bay text and illustration) verified and used in class?
- Author's classroom AI trial data (teacher time log for ch05, one-term classroom pilot results and honest failures for ch10, worked Hallucination Test transcript for ch11): not yet gathered.
- Employer conversations on the Junior Competence Paradox and T-Level placement AI expectations (ch12, ch13): not yet done.
- Foreword: not yet commissioned.
- Verify current UK regulatory citations before drafting ch03, ch07, ch08 and ch09: JCQ AI assessment guidance, DfE generative AI guidance, DfE KCSIE filtering and monitoring guidance, Ofqual AI approach, and ICO / UK GDPR guidance.
- Verify empirical AI-in-education and detector-bias research entries before citing in ch02, ch03, ch08 and ch10 (e.g., Bastani et al., Liang et al., Weber-Wulff et al., plus cognitive science foundations such as Sweller and Bjork).
- `references.md` is Book 1's list. Prune unused entries and add verified AI sources as chapters are drafted.

## Log

Newest first. One line per task: date, branch, what changed.

- 2026-12-15, `ai-evidence-led-structure`: Added a section plan with word counts to every chapter, the introduction, conclusion and appendices (about 34,600 words in all), each section tied to evidence in the author's record; word budget table in `notes/outline.md`.
- 2026-12-15, `ai-evidence-led-structure`: Added `notes/author-ai-evidence-claude-and-drive.md` (Drive, Gmail and the full Claude chat history: 190 school chats, every reference checked, public-safe) and `notes/evidence-map.md`. Rewrote every chapter brief, the introduction, conclusion and appendices C and F to open from the author's record. Swapped ch05 and ch06 (teacher before student). Updated `notes/outline.md`, `notes/canon.md` (chapter columns, Book 1 pilot warning, new confirmed evidence), a pointer in `notes/author-ai-evidence-log.md`, and open items.
- 2026-12-15, `AI_Book`: Merged sanitized ChatGPT Library audit into `notes/author-ai-evidence-log.md` (redacting internal file IDs and an employer acronym in a personal CV filename), updated `notes/canon.md`, ch06 brief, and README open items.
- 2026-12-15, `AI_Book`: Added sanitized `notes/author-ai-evidence-log.md` (Google Workspace audit plus GitHub repository addendum answering question 4d), updated `notes/canon.md`, linked confirmed evidence and open checks into ch06, ch07, ch08 and ch10 briefs, and updated README open items.
- 2026-12-15, `AI_Book`: Branched from Book 1 (`77954a0`). Planned five parts, 14 chapters and 6 appendices for the AI-in-education book. Created chapter and appendix briefs, `book.txt`, `notes/outline.md`, `notes/canon.md`, `CLAUDE.md` and `README.md`.

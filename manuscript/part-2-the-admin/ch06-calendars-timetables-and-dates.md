## Chapter 6. Calendars, timetables and dates

### Dates are pure admin

Scheduling is the cleanest handover in a teacher's week.

Run the three questions from chapter 3 over turning a college diary into calendar entries, updating week numbers across four schemes of work, or pulling exam windows off an awarding-body schedule. What judgement is in the task? Almost none. Typing Tuesday period three into Outlook or incrementing thirty-six week-commencing dates around half-term uses zero teaching judgement. Who is harmed if it is wrong? You turn up to the wrong room, miss a briefing, or circulate a scheme of work with the wrong assessment week. That causes real irritation, yet it is visible and easy to catch before anyone acts on it. Can I check it faster than I could do it? Yes. Clicking through forty diary entries by hand eats an evening; opening a generated calendar file and running four targeted checks takes minutes.

Across my 190 recorded school chats between June 2025 and mid-December 2026, about fourteen sat in this scheduling family, mostly inside the 49 chats covering my own planning and admin. As across the rest of the record, I kept no timings, so I make no claim about minutes or hours saved. What those chats show is how cleanly repetitive date work moves to a machine, how a machine can catch clashes you missed by eye, and the handful of silent date bugs that catch you out if you import a file unchecked.

### What I handed over

In a further education college, dates arrive scattered across a PDF college diary, a timetable grid from the management system, an INSET schedule emailed as a table, awarding-body spreadsheets and last year's Word schemes of work. Reconciling those sources by hand is pure clerical transcription. Across my record, the jobs fell into four buckets.

First: turning timetables, diaries and one-off schedules into calendar files. In July 2026, I gave the tool my Term 1 teaching timetable and asked for an importable `.ics` calendar file, colour-coded by group. Four days earlier, I had fed it the 2026/27 college diary alongside my planner to build calendar files covering diary dates, classes and end-of-year events. While parsing those two sources together, the tool flagged a room clash I had missed. Earlier in the spring, I used the same approach for two smaller schedules: an hour-by-hour planner for a BTEC Unit 2 workshop day in March 2026, and a student-friendly timetable for T-Level Employer-Set Project exam sessions in April 2026.

Second: rolling term dates and week numbers forward across schemes of work. Every summer and autumn, course leaders burn hours overwriting last year's Monday dates across Word tables around a shifting Easter. In July 2026, I built a scheme of work cover sheet template loaded with confirmed 2026/27 term and week dates for colleagues. The same day, I normalised week numbers across four A-level Economics schemes of work and inserted a clean week calendar. In November 2026, a script updated term dates across four Economics scheme of work documents to 2026/27 in one pass instead of four separate manual edits, keeping every colleague on one calendar without copy-paste drift.

Third: tracking awarding-body exam windows and forward term dates. In early November 2026, I had the tool read City & Guilds key dates spreadsheets and project 2027/28 college term dates, marked explicitly as estimates. Three days later, it researched the 2027/28 Employer-Set Project and Occupational Specialism windows for both T-Levels from awarding-body schedules, flagging typos and overlapping dates in my draft notes. That two-way check turned up outside calendar chats too: in December 2026, while drafting an email to BTEC Unit 1 students and parents about coursework deadlines and catch-up INSET days, the tool fixed a date error in my own draft and flagged missing deadlines rather than guessing. A day later, building an employer-facing T-Level overview, it researched Pearson dates and flagged them as unconfirmed so provisional dates were kept distinct from final ones.

Fourth: daily scheduled briefs. In November 2026, I set up two recurring automated tasks: a morning brief pulling my college timetable and college diary dates, and an afternoon update with a next-day timetable look-ahead. Neither requires creativity; both stop you hunting across three emails and a PDF diary before period one.

Even inside scheduling, a thin line of judgement stays yours. Placing a mock paper so two units do not collide in the same week is curriculum judgement. Deciding whether a provisional 2027/28 date is firm enough to share with employers or parents is professional judgement. Deciding how much plain guidance students need on an exam timetable is teaching judgement. The date arithmetic and file conversion go to the machine; the promises made around those dates stay with you.

### The hour that went missing, and five other date bugs

Even the cleanest admin handover carries a checking bill (chapter 10). My clearest lesson arrived in July 2026, three days after I built my Term 1 timetable file.

I handed over the college INSET training schedule and asked for a calendar file to import straight into my diary. The file generated cleanly, imported without a single warning, and put every session an hour late.

The cause was a missing timezone. UK calendars shift between Greenwich Mean Time (UTC) in winter and British Summer Time (UTC+1) from the last Sunday in March to the last Sunday in October. When a tool writes an `.ics` file in raw UTC without `TZID=Europe/London`, Outlook or Google Calendar reads the timestamps as UTC and adds an hour during British Summer Time. A 09:00 briefing lands at 10:00. Worse, a full-year timetable generated with a fixed UTC offset looks accurate through September and October, then shifts every lesson an hour after the clocks go back. The INSET file had to be regenerated with the timezone locked properly.

Five other silent bugs turn up regularly when language models handle dates loosely:

- **Wrong day-of-week matching.** Large language models predict text rather than computing calendars natively unless they run code. Ask in plain chat for every Monday from September to July, and a model will confidently pair a real date with the wrong weekday (`Monday 16 November` when Monday is the fifteenth), or leave last year's weekday labels beside shifted dates.
- **Bank holiday misses and half-term drift.** A seven-day increment marches straight through October half-term, Christmas, February half-term, shifting Easter dates and both May bank holidays unless every non-teaching week is supplied explicitly. A subtler bug leaves the half-term row blank while failing to pause the lesson counter, shifting every topic from November onwards a week early.
- **Off-by-one week numbers.** Colleges count both calendar weeks (1 to 39 including holidays) and teaching weeks (1 to 36 skipping holidays). If one scheme of work starts Week 1 on INSET week and another on student induction, or if a script increments across half-term, unit maps and assessment deadlines drift by a week across the team.
- **Swapped days and months.** Numeric dates like `04/05/2026` mean 4 May in a British college and 5 April under US defaults. Any day of twelve or below can flip silently. Writing dates in full (`4 May 2026`) removes the bug completely.
- **Exam-board date changes, unlabelled estimates and stale imports.** Awarding bodies amend provisional schedules before final series open, and a model relying on web memory instead of the current PDF can pull an outdated window. Projected term dates look identical to confirmed dates once pasted into a shared sheet unless tagged `ESTIMATE`, and a static `.ics` file imported in July never follows a room swap or moved briefing in October.

Scheduling has one big verification advantage over a mark book: structural bugs repeat across the whole file. A missing timezone shifts every entry by an hour; a skipped half-term shifts every date after October. Targeted spot-checks catch both fast.

### What to hand over and what to keep

Use this table as a desk reference before handing a scheduling task to an AI tool.

| Scheduling task | Hand over or keep? | Main failure risk | What to verify |
|---|---|---|---|
| Turning a confirmed college diary PDF into a personal `.ics` file | Safe to hand over | Missing `Europe/London` timezone shifting BST times by an hour | Test-import first; check first entry, post-clock-change entry in November, and final entry |
| Colour-coding a Term 1 teaching timetable by group code | Safe to hand over | Wrong start times, room typos or missed clashes | Check room numbers and times against MIS export; verify flagged clashes |
| Rolling Monday dates and week numbers across schemes of work | Safe to hand over via script | Skipped half-terms, moving Easter, bank holidays, off-by-one weeks | Check the full week-commencing preview table across every break before updating files |
| Running a daily morning brief or next-day timetable look-ahead | Safe to hand over | Stale static files missing same-day cover or room swaps | Treat as an overview only; check live college email or MIS before period one |
| Turning an awarding-body exam grid into a student timetable | Hand over layout, double-check dates | Outdated series dates, swapped day/month formats, wrong paper codes | Check every date, session time and paper code line by line against the live awarding-body PDF |
| Projecting next year's term dates and exam windows | Hand over with strict labelling | Provisional or guessed dates mistaken for confirmed dates | Separate official exam dates from college projections; tag every unconfirmed date `ESTIMATE` |
| Choosing where mock exams and coursework deadlines sit in the sequence | Keep human | Curriculum clashes and uneven workload across units | Make sequencing decisions yourself first; hand over only the formatting |
| Scheduling access-arrangement rooms, pastoral meetings or parent calls | Keep in college systems | Student personal data entering a consumer AI tool | Never paste student names, SEND rooms or pastoral notes into consumer prompts (chapter 11) |

That last row marks the data boundary. Timetables, term dates and college diaries are the lowest-risk admin in your week, provided personal details stay out of them. Use group codes (`T-Level Year 1`, `BTEC Unit 3`) and room numbers only. Keep student names, access-arrangement lists, colleague absence reasons, pastoral meetings and parent call notes out of consumer prompts, and keep live personal calendar feeds inside college-approved systems (DfE, 2026b). Chapter 11 covers student data red lines in full.

### A working method

A course leader can build a term calendar, a colour-coded `.ics` import or a multi-document scheme of work roll-forward in one sitting using five steps. They match Card 3 in appendix A and the checklist in appendix B.

1. **Assemble one source of truth first.** Gather the college's confirmed term dates, half-terms, Christmas and Easter breaks, May bank holidays, INSET days and any awarding-body key dates PDF. Never ask an AI to guess term dates from memory. Decide upfront whether your team counts teaching weeks (1 to 36) or calendar weeks (1 to 39), and whether Week 1 starts on INSET week or student induction.
2. **Lock four constraints into your prompt.** Specify explicitly: save as a new file without touching masters; set `Europe/London` timezone on every entry so GMT and BST shift cleanly; write dates in full UK format (`14 September 2026`, never `09/14` or `14/09`); use group codes and room numbers only, with zero student names. Ask the tool to flag clashes, overlaps or typos in your source dates and list all assumptions at the end.
3. **Preview a plain date table before generating any file.** Before creating an `.ics` file or running a script across four Word documents, ask for a table showing Week Number, Day, Full Date and Status (`Teaching`, `Half-term`, `Bank holiday`, `INSET`). Check three things: every Monday matches a real calendar, every break and bank holiday is skipped, and the teaching-week counter pauses across every break rather than jumping a number. Generate files only once the table is clean.
4. **Sandbox the import and run a four-point check.** Import `.ics` files into a spare `Test Import` calendar first so you can delete the whole batch in two clicks if anything shifts; run scheme of work scripts on copies, never masters. Check four points immediately: the **first entry** (catches timezone offset and start date), **one entry after a half-term or bank holiday** (catches skipped breaks and off-by-one week numbers), **one entry after the late-October or late-March clock change** (catches GMT/BST drift), and the **final entry of term** (catches total week-count errors). Verify any flagged clash against college MIS before moving anything.
5. **Tag estimates and treat imports as snapshots.** Mark every projected term date or provisional exam window `ESTIMATE` until confirmed, and remember that a static `.ics` file imported in July will not follow mid-term room swaps automatically.

Use this prompt skeleton to run those rules in one pass (appendix A, Card 3):

> "Using only the confirmed term dates, holiday weeks and timetable below, build a [table / `.ics` calendar file] as a new file. Use `Europe/London` local time and include the timezone on every entry. Write all dates in full UK format (for example `14 September 2026`). Count teaching weeks only, pausing the week number across half-terms, holidays and INSET days. Show me the full week-commencing preview table first before generating any file. Never guess unconfirmed dates; tag projected dates `ESTIMATE`. Flag any clashes, overlaps or typos in my dates, and list all assumptions."

Typing forty diary entries by hand or overwriting thirty-six Monday dates across four Word tables proves nothing about your teaching. Lock the rules, preview the table, test four dates, and get back to the class in front of you. Give the machine the admin. Keep the teaching.

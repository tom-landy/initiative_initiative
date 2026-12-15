## Chapter 5. Mark books, grades and data

### The spreadsheet nobody checks

Most further education mark books are held together by habit and luck. Someone built a workbook three years ago. Next September, another teacher copied the file, deleted last year's names, inserted a column for a resit, and dragged a formula across row four. The cell displayed a `P` or an `M`, so everyone moved on. Nobody opened the formula bar on column K to check whether it was still pointing at the right assessment.

In twenty years of commercial management and recruitment, I saw plenty of ugly spreadsheets. School and college mark books are worse because they carry more rules per square inch and get maintained in the twenty minutes after period four. A BTEC National workbook has to turn individual learning aim criteria (`Y`, `N`, `R`) into unit outcomes, map unit outcomes onto points, handle external exams alongside internal assignments, deal with blanks for papers students have not sat yet, and compare the result against a target grade or value-added baseline. One shifted column or one wrong lookup table corrupts the whole sheet without throwing a single error message.

That is what makes data admin different from email. A bad paragraph in a parent letter jumps out the second you read it aloud. A broken mark book sits there quietly displaying neat, plausible grades. You only discover the mistake when a student queries a mock result, a progress tutor challenges a predicted grade, or an internal verifier asks why your unit totals do not match Pearson's calculator.

Across my 190 recorded school chats between June 2025 and mid-December 2026, 49 were my own planning and admin work, and about fifteen of those dealt directly with mark books, grade formulas, results tables, course review data, grade calculators and grade boundaries. I kept no timings on any of them, so I make no claim about hours saved. What that stretch of work proved is simpler. Spreadsheet mechanics saved me more quiet frustration than almost anything else I handed to a machine, and they demanded the tightest checking because spreadsheet errors do not announce themselves.

Run the three questions from chapter 3 over a mark book and the split is clean. Writing an Excel lookup formula carries zero teaching judgement. The harm if it is wrong is high, because grades, intervention lists and reports home depend on it. Checking a formula is fast if you test it methodically against known answers. The mechanics belong to the machine. The checks, the boundaries and the judgements built on the numbers stay with you.

### What it found in mine

The strongest argument for letting an AI audit a mark book came from my own BTEC spreadsheet in October 2026.

I handed the workbook over for a formula review, expecting a tidy-up. Instead, the tool came back with four live calculation errors sitting inside a sheet I was already using:

- The Unit 3 grade formulas were shifted by one column, so the calculation was reading the wrong column for every student on the sheet.
- Averages were summing instead of averaging.
- Unit 8 points were wrong against the Pearson specification.
- Unsat papers were displaying as `U` grades, making a paper a student had not yet taken look like a failed exam.

Not one of those four bugs flashed red in Excel. Every affected cell looked tidy and plausible on screen. If you glance at a `U` next to a student's name during a busy parents' evening prep or a course-team review, you assume an attainment problem or a missed exam. You do not immediately suspect that your own formula is treating an empty cell as zero. Wrong Unit 8 points quietly drag a student's overall qualification projection up or down. Averages that sum instead of average wreck any class-level comparison the moment you paste the number into a tracking report.

The tool checked the Unit 8 points table against the Pearson specification and rebuilt the mark book cleanly with a script. Three months earlier, in July 2026, a smaller job had turned up the same pattern. I asked it to write a value-added actual grade formula for my BTEC mark book. While working through the sheet structure, it found existing Unit 8 cell reference errors sitting in two columns and fixed them as well.

This is the side of the checking bill (chapter 10) that teachers miss when they think of AI only as a generator that hallucinates. Checking runs both ways. A tired teacher does not inspect every cell reference across fifty rows of a copied-forward workbook at the end of a long week. A machine inspects every formula on the sheet without getting bored or skimming past column M.

The catch is obvious. You still have to verify the rebuilt sheet yourself, because the machine that finds your shifted column can introduce a different mistake on the next tab. Before the rebuilt mark book goes anywhere near live tracking, every fixed formula has to be checked against the awarding body's rules on a few test rows.

[AUTHOR: insert an anonymised three-row before-and-after mark-book snippet here showing one of the real October 2026 fixes, such as the shifted Unit 3 column or the unsat-paper `U` formula, using dummy rows `Student 1` to `Student 3` and no live student data.]

### Formulas on request

Once you stop wrestling with nested `IF` statements at nine o'clock at night, the routine spreadsheet tasks become quick, bounded handovers. Between June and December 2026, I handed over a steady run of small formula jobs:

- In June 2026, Excel formulas turning BTEC criteria columns (`Y`, `N`, `R`) into unit grades across assignments, alongside grade averaging formulas for a BTEC work-related learning workbook.
- In July 2026, a value-added actual grade formula, followed a day later by an Excel formula and conditional formatting colour rules comparing an earlier grade to a predicted grade.
- In September 2026, spreadsheet formulas calculating points to the next grade boundary for each student.

That September boundary formula showed a small habit worth copying. The tool's first version returned text labels instead of plain numbers. I pushed back and asked for numbers only. A cell that reads `"4 points to Merit"` looks friendly to a human eye and breaks every downstream filter, sort and conditional format in your workbook. State the exact output type you want before the machine writes the formula, or you end up re-prompting to strip out decorative text.

Not every technical handover went smoothly. In December 2026, I asked for a VBA macro to apply grade colour formatting across multiple mark book sheets. It took several failed attempts before the macro worked. That is a practical boundary to keep in mind. Single-cell Excel formulas are cheap to generate and fast to test. Multi-sheet VBA macros and scripts are brittle, depend on exact sheet names and Excel versions, and eat debugging time fast. Because I kept no timings on that chat, I cannot tell you whether the failed attempts cost more minutes than formatting the sheets by hand. [AUTHOR: add a brief note here if you remember roughly how long the VBA macro took, or leave unmeasured until the chapter 14 time log.] When a macro breaks twice in a row, stop and ask whether conditional formatting on three tabs would finish the job in five minutes.

The same caution applies to qualification tariff tables. In September 2026, I used the tool to find and inspect Pearson's official BTEC grade calculator workbook. During that exchange, the tool corrected its own earlier UCAS points error. Chatbots know the shape of UK qualification tariffs well enough to sound fluent and badly enough to misquote a single boundary or points value. Never ask an AI to recall BTEC points, T-Level uniform mark scales or UCAS tariff tables from memory. Give it the awarding body's official table or calculator, and verify every boundary against the source PDF.

### Analysis and its traps

Formulas are mechanical. Results analysis is where data admin starts edging towards professional judgement, and where unverified AI output causes real damage in front of managers.

Three episodes from my record between June and September 2026 show both halves of the problem.

The first was in August 2026, after results day. I needed to extract BTEC Unit 2 results across qualifications from results files and look at the three-year grade distribution. The analysis showed Merit grades falling and Pass grades rising. Here the tool did something genuinely useful: rather than leaping to a shallow claim about weaker teaching, it framed the shift as a likely cohort-mix effect and noted that we would need a split by qualification to confirm it. That was sensible analytical discipline. Even on that helpful run, though, I still caught a missed set of students in the extraction. If I had taken the summary table at face value without checking the total headcount against who actually sat the exam, the three-year trend would have been built on an incomplete cohort.

The second episode came three weeks later, in early September 2026. I asked the tool to count Unit 2 score bands for the 2025 and 2026 cohorts. For 2025, its script counted 67 students and one Fail. I stated that the cohort had 73 students and seven Fails. That clash went unresolved in the chat. Looking back at the record, either my memory was off, or the file I uploaded was filtered differently, or the script misread rows or blank cells. Either way, the rule is non-negotiable: when your memory and an AI count disagree, never split the difference and never argue inside the chat window. Close the chat and go straight back to the primary register or the awarding body's raw results sheet.

The third episode was the sharpest warning. In June 2026, I was writing my end-of-year course review for the BTEC Business Certificate, covering retention, Unit 1 and Unit 2 achievement, value added and learner groups, computed in Python from my data. Two things went wrong in the same session. First, the tool rewrote my own review prose instead of critiquing it, forcing me to pull it back: `"just feedback on mine, why change it?"` Second, when I checked its factual claims against my own figures, I caught plain errors: wrong cohort sizes, wrong year labels, and a flat statement that no learner achieved above Merit the previous year when three students had achieved Distinction.

Read that again. A tool running Python over my own data still produced wrong cohort sizes, wrong year labels, and erased three Distinctions from the previous year's results. Every sentence arrived neatly structured, ready to paste into a college course review template for my line manager.

I caught those mistakes for one reason: I taught that group, and I knew three of them got Distinction. That is the Junior Competence Paradox from chapter 10 showing up inside routine admin. You can only catch errors in data you already understand. Hand a new course leader an unfamiliar dataset and let an AI draft the commentary unchecked, and those ghost numbers walk straight into a senior leadership review meeting. Let the machine run the counts and test hypotheses like cohort mix. Go back to the primary register for every headline figure, and write the judgement on what the results mean yourself.

### Grade boundaries and judgement

There is one place inside mark-book admin where a formula quietly turns into a teaching decision: setting grade boundaries on internal practice papers and mocks.

In October 2026, I needed grade boundaries for a 72-mark T-Level Element 6 practice paper, along with an Excel lookup formula and colour formatting to turn raw marks into grades. The tool proposed boundaries and built the lookup, with one vital safeguard: the boundaries were explicitly labelled as judgement, not official awarding-body thresholds. A month later, in November 2026, I asked it to rescale grade boundaries to a 38-mark paper. To its credit, it noted that it had assumed old totals and flagged its own doubt rather than hiding the guess behind a clean formula.

That boundary line matters in further education. Awarding bodies set real grade boundaries after each live exam series based on the difficulty of that specific paper and national cohort performance. An internal practice paper written in college has no official grade boundary. Scaling percentages from a past paper onto a shorter 38-mark or 72-mark test is a working estimate, nothing more.

Once you wire an estimate into a coloured Excel lookup cell, it stops looking like an estimate. A student sees `Merit` in green or `D` in amber on a tracking sheet and treats it as a bankable verdict. A parent reads it at consultation evening and asks why the final grade dropped. Writing the lookup formula and formatting the cells is pure admin: hand that to the machine. Deciding where a Pass sits on your mock paper, checking whether the questions ran harder or easier than the live exam, and labelling the column plainly as a working estimate are teaching judgements. Keep them.

### A working method

Before the workflow comes the data red line for this chapter.

Mark books and results tables are the single easiest place to breach student privacy without thinking. In August 2026, sorting T-Level final grades into a three-column list and an Excel file, raw results data went straight into a consumer AI tool. Under UK GDPR and Department for Education data protection guidance on generative AI, personal student data, including names, candidate IDs, grades and learning-difficulty flags, does not belong in unapproved consumer tools (DfE, 2026b; ICO, 2023). I crossed that line myself during busy assessment periods, and I deal with that record and the Teacher Verification Rule in full in chapter 11.

The practical point for this week is that you never need real student data to get the exact same spreadsheet help. A formula does not care whether row two belongs to a real teenager or to `Student 1`. Even if you want a Python script or Excel logic to sort results or count score bands, you can build and test the formula on dummy rows in a consumer tool, then run it locally inside Excel on your college machine. Never upload a live mark book, raw results export or named register to a consumer chatbot.

Here is the working method that matches the data prompt card in appendix A and the checking checklist in appendix B:

1. **Apply the three questions first.** Formula syntax, conditional formatting and auditing broken cell references go to the machine. Setting mock grade boundaries and interpreting why a cohort dipped stay with you.
2. **Strip the sheet to headers and dummy rows.** Save a copy of your workbook. Delete every student row. Enter five dummy rows (`Student 1` to `Student 5`) with made-up scores that force every edge case: a clear Distinction, a borderline Pass, a Fail, a resit, and a completely blank unsat cell. Confirm zero student names, candidate IDs or real grades remain in the file.
3. **Give the tool the rules, not a memory test.** Paste the exact column headers, the spreadsheet software you use (Excel or Google Sheets), the exact output type you want (plain numbers, not text labels), and the official awarding-body points or boundary table. Never let the tool guess UCAS points or unit tariffs from memory.
4. **Test on a separate copy.** Paste every returned formula or script into a test copy first, never straight into your live tracking sheet. If a VBA macro fails twice, drop it and use native formulas or conditional formatting instead.
5. **Check three rows by hand against the primary source.** Pick one standard Pass row, one borderline row and one blank unsat row. Calculate all three by hand and cross-check against the awarding body's official calculator. For any cohort count, retention figure or grade distribution, verify the headcount and every headline grade directly against your primary register.
6. **Label estimates before anyone sees them.** Mark internal mock boundaries as working estimates on the sheet header and on any summary that goes to students, parents or managers.

A broken mark book wastes hours and misleads students quietly. A clean spreadsheet audited on dummy rows and verified by hand on three test cases removes the mechanical headache without putting a single student's data at risk or handing away a single grading judgement. Give the machine the admin. Keep the teaching.

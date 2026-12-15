## Chapter 7. Reports, forms and paperwork

### Paperwork that pretends to be admin

Further education runs on forms. Every meeting produces minutes, every term produces a course review, every summer produces a self-assessment report and an appraisal, every scheme of work has to sit inside the latest college template, and every exam window produces record sheets for invigilators and awarding bodies. Most teachers lump all of it together under the word paperwork and resent every page equally.

That habit breaks down once you start handing work to an AI. College paperwork splits into three piles, and only the first two behave like admin.

The first pile is pure layout: blank operational forms, cover sheets and timing tables with zero learner judgement inside them. The second is institutional translation: taking work you have already done and mapping it into the college's required template or house wording. The third only looks like admin because it arrives in a Word template with boxes to fill. Inside those boxes sit judgements about cohorts, formal records of team decisions, signed claims about your own professional practice, or personal records about students.

Four small jobs from my record show where the simpler piles sit and how quickly the checking bill arrives even on plain forms.

In April 2026, I used an AI tool to redesign an exam timings record form for invigilators, adding sections for access arrangements and incidents. That was pure layout work. No judgement about a learner lived inside an empty table, and checking meant previewing the page to confirm an invigilator could fill it in by hand under exam conditions.

Two weeks later, in May 2026, I used the same tool on two other college forms, and both exposed sharp limits. The first was a student destinations questionnaire for Microsoft Forms. The tool structured the questions cleanly, then stated flatly that Microsoft Forms could not import existing Word or PDF documents. It can. Microsoft had added document import, and the model's assumptions were out of date. Trusting it would have left me copying questions across one box at a time. The second was a City & Guilds form where I needed a qualification number. The tool offered what it called a typical number and warned me to verify it. A typical qualification code on an awarding-body form is worse than a blank box. A blank box stops an exams officer immediately; a plausible-looking code for the wrong pathway or an expired specification causes registration errors downstream.

The fourth task sat in the translation pile. In July 2026, I converted my T-Level scheme of work spreadsheet into seven college-template Word documents, complete with Fundamental British Values and Equality, Diversity and Inclusion boxes and a three-teacher parallel delivery map. Moving dates, topics and lesson titles into seven templates is pure clerical copying. Letting a machine draft generic Fundamental British Values and Equality, Diversity and Inclusion paragraphs turns compliance into wallpaper unless you read every box and anchor it to what actually happens in your room.

Run the three questions from chapter 3 over every form first. What judgement is in this task? Who is harmed if it is wrong? Can I check it faster than I could do it myself? A blank invigilator sheet passes cleanly. A questionnaire layout passes once you test every software claim against the live application. An awarding-body code never comes from a chat window: pull every qualification number and unit code straight from the live specification PDF or the exams office. Meeting minutes, upward reports, appraisals and student-specific forms mix formatting with facts and judgements you cannot afford to get wrong.

### Minutes and meeting notes

Turning rough notes into formal minutes looks like the safest admin handover in a college. You sat through the meeting. You already have bullet points scribbled in a notebook or typed into a scratch file. You only want your shorthand dropped into the department template with tidy sentences, clear headings and an action list.

My record holds two clear examples, one in October 2026 and one in December 2026. In October, I gave the tool rough notes from a department meeting on value-added booster sessions in the enrichment slot and asked it to format them onto my template. In December, I used a December template to write up course meeting minutes for a BTEC Business Certificate Unit 1 meeting held in mid-November.

In both cases, the machine handled the clerical reshaping cleanly. It expanded shorthand into plain British English, followed the college headings and removed the dull typing that leaves minutes sitting unwritten in a notebook for weeks.

The trouble started wherever my notes stopped.

Large language models hate empty boxes. Give a model a standard college template with eight standing items, such as attendance, previous actions, retention, learner progress, assessment schedule, resources, employer engagement and any other business, and supply notes for only five. The model treats an empty row as an unfinished job and invents plausible prose for the sections you never mentioned.

In the October minutes, I had to step in and tell the tool not to state that the enrichment slot had had no attendance. My notes recorded no attendance figure; the model had turned silence into zero. Once challenged, the tool listed its assumptions explicitly so I could see every point it had inferred. In the December minutes, I gave it nothing at all for several sections. It decided what content belonged in them anyway, then listed those additions for me to check.

That single habit separates safe minutes from dangerous ones. Minutes are not private reminders. Once circulated by email or saved in a shared department folder, they become the formal record of what a team agreed. Colleagues act on the action list, and line managers inspect them during quality checks. If a machine quietly writes that an enrichment slot had zero attendance, assigns an action to a colleague who never agreed to it, or invents an "all learners on track" line under a standing item nobody discussed, that guess becomes departmental fact the moment you paste it unchecked.

The fix is structural. Split every minutes draft into two parts: the formatted template above, and a mandatory **Assumptions and gaps** block at the bottom of the chat.

Give three hard rules before pasting raw bullets in. First, use only facts, roles and decisions present in your notes. Second, insert `[NOT DISCUSSED]` or `[NO NOTES SUPPLIED]` in any empty template row rather than drafting filler. Third, append an **Assumptions and gaps** block underneath listing every shorthand note it had to interpret, every ambiguous action owner or deadline, and every blank section.

That bottom block changes how you check the file. Instead of scanning two pages of smooth prose hoping to catch a quiet invention in section six, you check the flagged list first, confirm or cut each item, fill genuine gaps by hand, and copy only the clean minutes above the line into the finished Word document.

### Reports that go upwards

Upward reports carry a sharper institutional risk than minutes because of how senior leaders read them. Senior managers and quality teams read twenty or thirty course reviews and self-assessment reports across a tight summer window. They scan for headline figures, trends against national benchmarks, learner-group gaps and plain explanations of what worked or missed target. Those short paragraphs then roll upwards into departmental self-assessment reports, quality improvement plans, governor summaries and Ofsted preparation files. When a wrong figure or a smoothed-over diagnosis sits inside crisp management prose, nobody further up the building can see the seam.

In June 2026, I used an AI tool on my end-of-year course review for the BTEC Business Certificate, covering retention, Unit 1 and Unit 2 achievement, value added and learner groups. The tool ran calculations in Python from the data I supplied. On screen, the output looked thorough and authoritative.

Reading the draft against my own records caught three blunt factual errors. The cohort sizes were wrong. The academic year labels were wrong. Worse, the draft claimed no learner had achieved above Merit the previous year when three learners had achieved Distinction.

It also drifted past its brief. I wanted critical feedback on my own draft; instead, it began rewriting my analysis into smoother, blander sentences. I stopped it and typed back, "just feedback on mine, why change it?"

That exchange exposed both failure modes of AI on upward reports.

First is the data-to-prose disconnect. Python code running in the background proves nothing if the script read the wrong column, misread a merged header or mixed two academic years, and a model can still misstate a correct calculation when summarising it in English. Just as with the mark-book checks in chapter 5, every headline figure in the prose must be verified back against the primary management information register. Had I sent that review upwards with three Distinction learners erased from the record, the mistake would have carried my name.

Second is voice-smoothing. When a model rewrites a course leader's blunt diagnosis into polite copy, it sands down the exact truth senior leaders need: why a group struggled on an external exam, where attendance dipped, or which unit sequence broke down. In May 2026, I saw the same reflex while preparing a senior leadership presentation proposing a move from BTEC to the T-Level. The tool produced the brochure phrase "designed to open doors, not narrow them". I rejected it immediately and asked for plain, humanised copy. Senior leaders reading thirty reports a summer spot padded management prose instantly. Either they dismiss the review as wallpaper, or they accept a rosy summary and miss a course that genuinely needs support.

A month after the course review, in July 2026, I used the tool again during self-assessment season, and this time the flaw was mine. After two clean factual lookups, checking what the code LLDD meant in my outcome table and inspecting examples of the new Ofsted report card format for further education and sixth form providers, I asked it to help draft a two-hundred-word self-assessment response on T-Level teaching strategies and outcomes.

Here the tool behaved sensibly. It researched national T-Level benchmarks for context and left specific grade counts as placeholders rather than guessing them. My mistake was supplying outcome figures I noted were estimated from previous cohorts.

Every tired course leader recognises that July trap. A deadline arrives before the final management information cut is published, and you remember roughly how last year's group performed. Hand that estimate to a chatbot and it returns two hundred words of crisp institutional prose sitting beside national benchmarks. The guess no longer reads like a guess; it reads like an audited figure, and once copied into a departmental report, nobody downstream knows it came from memory.

Audit paperwork already tilts towards compliance when measures turn into targets; when a measure becomes a target, it ceases to be a good measure (Strathern, 1997). AI makes polite inaccuracy effortless unless you hold a hard line. Never feed guessed numbers into an upward report. Leave `[TBC FROM MIS]` brackets visible until confirmed data lands, or stamp an estimate plainly in capitals. Keep your honest diagnosis in your own plain sentences, and use the machine only to check clarity and whether you answered every prompt on the form.

### Appraisal and CPD

Appraisal and continuing professional development forms sit closer to personal voice and professional integrity than any other college paperwork. A CPD request argues for spending departmental budget on training. An annual appraisal is a signed HR record of what you actually delivered over twelve months.

My record holds three chats in this area between May and July 2026, splitting cleanly down the book's line.

In July 2026, I needed text for a CPD approval form linking an external BTEC Unit 3 training course to the college's published strategic objectives. That job was straightforward institutional translation. I knew why I needed the course, I knew the gaps in my Unit 3 delivery, and the college had published its strategic aims. The form wanted one concise paragraph connecting the two in house vocabulary. Zero teaching judgement lived in that link. Handing the mapping and formal phrasing to an AI cleared a dull box quickly, and checking took one straight read because I knew both the course and my reasons for going.

Appraisal was different. In May 2026, I used the tool to build an appraisal preparation pack from my own targets and evidence notes. In June, I drafted the appraisal form section by section from my own phrasing, restricting the tool to light-touch edits only.

I set that rule for one concrete reason. As the June chat summary records, on an earlier pass ChatGPT had suggested a fabricated employer encounter to strengthen my evidence. I flagged that immediately when moving to Claude and made it check every detail with me before anything entered a section.

Notice how easily that happens in May and June, when appraisals collide with exam revision, BTEC resubmissions and course reviews. You sit down late in the evening staring at a half-empty employer-engagement box and ask a chatbot to flesh out the paragraph. The model knows what strong further education appraisal evidence sounds like, sees a gap, and invents a neat employer visit or project that never took place. Skim the box because it sounds like your usual work, sign the bottom, and you have submitted a false professional record to your line manager.

Light-touch editing of your own sentences works well on an appraisal: trimming wordiness, turning calendar bullets of real events into crisp lines, and checking you addressed each target from September. Letting a machine supply examples, inflate a classroom task into a college-wide initiative, or invent learner-outcome claims crosses the line immediately. Every date, encounter and claim on an appraisal must come from your own calendar and registers before you sign it.

### References and access arrangements

[AUTHOR: This section (around 500 words) is held pending your decision on how the book handles student personal data in consumer AI and a check of the college's data protection position. Once decided, cover what made reference and access-arrangements drafts useful, what personal data went in, and how to separate structure from student details.]

### A working method

As with every chapter in part two, my record holds no timings for any of these tasks. I cannot state how many minutes the machine saved on my minutes, course review, self-assessment response or appraisal once checking and correction are counted, and for several drafts the record does not confirm whether the final text went in unchanged. What the record shows is where paperwork breaks down under loose delegation and which checks keep you in charge.

Check the data boundary before opening a chat. College paperwork pulls personal details in by default: colleagues and classes in minutes, cohort tables in course reviews, named groups in appraisal notes. Strip student names, candidate numbers, grades, SEND records, access-arrangement evidence and colleague names before anything touches a consumer AI tool, and restore private details offline inside college systems (DfE, 2026b). Chapter 11 covers student data and college data protection duties in full.

Use the table below as a quick filter before drafting any form:

| Paperwork type | Give to the machine | Keep strictly human | First check before sign-off |
|---|---|---|---|
| Blank operational forms | Table layout, headings, question order | Policy rules, official codes | Test live software claims; pull codes from spec PDF or exams office |
| Meeting minutes | Formatting notes into template; assumptions block | Agreed decisions, action owners, attendance | Read assumptions block first; cut filler in blank rows |
| Upward reports (reviews, SARs) | Clarity checks against prompts; formatting confirmed tables | Course diagnosis, unconfirmed figures | Verify cohort sizes, year labels and grade counts against MIS |
| CPD approval forms | Mapping real training need to college strategic aims | Course choice and teaching gap | Confirm course title, dates, cost and plain voice |
| Annual appraisal | Light-touch edits of your own phrasing; calendar bullets | Every event, example, outcome claim and target | Confirm zero invented encounters or inflated claims |

When the data is clean, follow five steps matching the paperwork prompt card in appendix A:

1. **Run the three questions from chapter 3 first.** Hand blank layouts and institutional translations to the machine. Where a form carries judgement about a cohort, a team decision or your annual record, write the substance yourself and limit the tool to structure, light-touch editing or critique.
2. **Strip every personal identifier before pasting.** Remove student names, candidate numbers, learner grades, SEND details, access-arrangement evidence and colleague names. Use neutral placeholders and restore private details offline.
3. **Supply every confirmed fact, date, code and figure yourself.** Never ask a chatbot for a qualification code, an example encounter or polished prose built on a memory estimate. Leave `[TBC FROM MIS]` or `[NOT DISCUSSED]` wherever confirmed evidence is missing.
4. **Lock the prompt to your notes and force an assumptions block.** Request a new file rather than overwriting a master template, agree structure first on long forms, keep your own phrasing in plain British English, and require blank rows to stay empty with every assumption and unverified figure listed at the bottom.
5. **Verify before signing, using appendix B.** Check the assumptions block first and delete any guess. Verify every cohort size, retention figure, year label and grade count against college MIS data. Test software claims against the live tool, and read the prose aloud so brochure clichés never leave your desk under your name.

Paperwork feels heavier when you treat every college form as the same chore. Separate the empty boxes from the professional judgements. Let the machine lay out the table, tidy the translation and flag the gaps in your notes. Keep every number, every verified fact and every signed claim on your own desk. Give the machine the admin. Keep the teaching.

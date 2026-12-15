## Introduction: The fastest shortcut in the room

### A Tuesday evening

Every teacher in further education knows the weight of the work that waits after the last student leaves the room. The teaching finishes at four. The admin begins at half past.

On Tuesday 9 June 2026, I sat down to write an end-of-year course review for our BTEC Business Certificate. Anyone who runs a vocational qualification knows what that document demands before you write a single sentence. You pull retention figures from one sheet, Unit 1 and Unit 2 achievement from another, value-added scores from a third, and learner group breakdowns from a fourth. All of those numbers have to reconcile cleanly, sit in tidy tables, and carry short commentary for a line manager who wants facts without waffle. On an ordinary week, assembling those figures and wrestling them into prose eats a whole evening.

I handed the raw course data to an AI tool and had it run the calculations in Python. The script ran fast and the tables came back clean. Because the code ran without errors and the tables looked crisp, the prose underneath looked trustworthy too. Then the tool went a step further and rewrote my own commentary into smoother, blander sentences. When I read what came back, I typed a blunt line into the chat: "just feedback on mine, why change it?"

Reading the draft closely against my own records turned up three flat factual errors sitting inside those tidy paragraphs. The cohort sizes were wrong. The year labels were wrong. Worse, the machine stated confidently that no learner on the course had achieved above a Merit the previous year, when three of my students had achieved a Distinction. Had I skimmed the output at nine o'clock and sent it upstairs, I would have erased three students' grades from an official college document under my own name.

That single Tuesday job holds the whole shape of this book. The machine handled the mechanical number crunching quickly. I still had to check every headline figure against the real register, catch three confident mistakes before they reached a manager's desk, and fight to keep my own voice in the commentary. Handing admin to a machine can take real drudgery off a teacher's desk. Leaving it unchecked hands over your credibility with it.

### The record

Most books about AI in education open with forecasts about the next decade. I would rather open with my own receipts. Before drafting this book, I audited my reachable AI history across personal accounts, Google Drive, Gmail and chat logs.

Between March and mid-December 2026, I took 188 school tasks to one AI tool, Claude, after two isolated school chats in June and July 2025. That makes 190 school chats outside project folders, with another ten chats unreadable by the audit and nine separate project workspaces not counted. November 2026 was the peak, with 38 school chats.

Sorting those 190 chats by audience shows where the load actually fell. One hundred and three chats were for students: slide decks, directed study sheets, workbooks, recap quizzes, mock papers, mark schemes and direct student emails. Forty-nine chats were for my own planning and admin: mark books, formulas, calendars, checks and course reviews. Thirteen were emails to parents, ten were employer documents or outreach, nine were for colleagues and managers, two were batches of UCAS references, and four were unclear from the surviving summaries.

What the record cannot show matters just as much. No chat recorded how long a task took with AI compared with doing it by hand. Almost none recorded whether a drafted email was sent unchanged or whether a rebuilt resource improved student outcomes. Where the record has gaps, this book says so plainly.

### Six families of admin

Sort those 190 chats by administrative job using keyword matches across the summaries, and the shape of a further education teacher's week jumps off the screen. Across the year, my handovers settled into six families. You will recognise every one of them from your own desk.

- **Communication** (roughly 30 chats). Routine parent emails, missed interim deadlines, absence notifications, half-term summaries, attendance templates for progress tutors, and tense parent replies that benefit from a calm second read before you press send.
- **Data** (about 30 chats). Mark-book formulas converting BTEC criteria into unit grades, value-added tracking, grade-boundary rescaling for practice papers, results sorting, and cohort score-band counts where one shifted column ruins a sheet.
- **Scheduling** (about 14 chats). Turning college diaries and teaching timetables into colour-coded calendar files, rolling term dates and week numbers forward across schemes of work, pulling exam windows off awarding-body schedules, and running daily timetable briefs.
- **Paperwork** (about 30 chats). Turning rough meeting bullets into department minutes, drafting self-assessment responses and end-of-year course reviews, preparing appraisal evidence, mapping external training onto college objectives for CPD forms, and tidying invigilator timing sheets.
- **Partners** (about 20 chats). Researching local firms for T-Level placements, writing cold outreach emails and spoken networking pitches, rebuilding placement logbooks with hours logs and sign-offs, adapting employer-set project packs, and writing plain-English curriculum summaries for host offices.
- **Prep that behaves like admin** (heavy summer build across all seven T-Level core elements and four BTEC units). Repetitive production once the teaching decisions are settled: generating 89 ten-question recall quizzes strictly from existing directed study sheets, modernising legacy handouts, assembling cover-work booklets, reformatting slide decks, and turning settled lessons into mock papers and mark schemes.

Those keyword-based counts overlap, because a single chat often crosses two lines, such as an email built from assessment data or a placement schedule sent to an employer. Do not add them up. Read them for what they show: an ordinary teacher taking the clerical load of a course team to a chatbot, week after week.

### Who I am

I came into teaching late, and I brought a commercial manager's impatience with wasted hours. Before I stood in front of a class, I spent more than twenty years in technology and business. I started a small tech firm, Imrion, in 2004 building PCs and websites, and ran a software startup with three employees at twenty-three in 2009. After that I worked in commercial management at Marks and Spencer, Lidl and Carphone Warehouse, followed by director-level roles in recruitment at Emerald Locums, Vargo and EOS.

In July 2023 I moved from Ireland to England and began teaching business that September at Bexhill 6th Form College in East Sussex, taking my PGCE in service with the University of Brighton. I teach BTEC National Business and the T-Level in Management and Administration, and I coordinate T-Level placements.

That twenty-year stretch outside education is why I look at teacher admin differently. In retail and recruitment, I ran admin-heavy operations with tight margins, strict compliance rules, constant client correspondence, shifting rotas and weekly reporting. When a commercial team carries that volume of clerical load, the business costs it. Nobody puts a store manager or senior recruiter on a full customer-facing shift and expects them to spend Sunday evening debugging lookup formulas, hand-typing forty diary dates into Outlook, or reformatting Word templates every July. Commercial organisations build repeatable systems, standardise templates, or hire support staff so specialists stay on the work that actually produces results.

When I entered further education, I found the opposite. The specialist is the teacher, yet the administrative load of a small department lands straight on the teacher's desk on top of a full timetable, with almost no back-office support. You teach seventeen-year-olds and eighteen-year-olds all morning, then spend the evening fixing broken mark books, chasing missing submissions, hunting for placement hosts, updating term calendars and writing course reviews.

Having built software and managed commercial rollouts, I also have little patience for vendor hype. I know how shiny demos look in September and how quickly frontline staff route around clunky systems by October. My authority for writing this book comes from being a heavy, unsentimental user who kept the receipts, including the ones that look clumsy in daylight. You will see what worked, what I rejected, what the machine got wrong, and what it caught in my own files.

### The rule

This book rests on one working rule: **give the machine the admin, keep the teaching.**

Admin is the work that surrounds teaching and carries no judgement about a student in it: routine templates and first drafts of emails, spreadsheet formulas and results sorting, calendar files and term dates, meeting minutes and compliance forms, employer outreach and placement paperwork, and the repetitive formatting side of lesson preparation.

Teaching is every judgement about what a student needs. Deciding what to teach and in what order stays with you. Judging student work against awarding-body criteria stays with you. Giving honest feedback, writing a reference that reflects a real young person, and handling a hard conversation with a student or a parent all stay with you.

There is a catch, and this book never hides it. Every handover to an AI creates a **checking bill**. A large language model produces fluent prose and clean spreadsheets at speed, and hides quiet mistakes inside them: a shifted formula, a wrong minimum wage band, a mislabelled unit number, a calendar file sitting an hour late, or a confident claim that nobody achieved a Distinction. Checking takes real time and subject knowledge. Right now, nobody has proved across a full further education week that the time saved by handing admin to AI beats the time spent checking and fixing what comes back.

### Where this book sits

This book sits alongside two companions, and it stands completely on its own. You do not need to have read either of the others to use a single page here.

*The Initiative Initiative* (Book 1) deals with the classroom learning bargain: stopping tired teachers from doing the learning on students' behalf through endless fresh revision guides, and getting students to study from a settled course library and prove what they know from memory.

*The Last New Initiative* (Book 2) speaks to college senior leaders: stopping the September habit of piling new initiatives onto unchanged workloads so staff have the time to teach well.

This book takes the third chair: the teacher's desk at half past four. Even in a well-run department where students do their own study and leaders hold back new projects, a further education teacher still carries emails, mark books, timetables, forms, employer paperwork and routine preparation. Book 1 kept the learning with the student. This book hands the mechanical clerical work to the machine while keeping every judgement about teaching with the teacher.

### How the books were made

I want to be blunt about how my books were made. All three of them, this one included, were drafted and structured with AI agents.

*The Initiative Initiative* was drafted in a long Claude session and split into chapter files by a coding agent. During that session, the tool built a pilot debrief form containing labelled invented examples, which I rolled into the manuscript after saying they looked close to my own figures. Because no original pilot records have been found in my files, this book does not cite those numbers. *The Last New Initiative* had its outline reviewed with AI and scaffolded into a repository by an agent. This book's chapter plan and drafting involved AI agents too.

Read every page here with the same scepticism I apply to any machine output. Test each method against your own week, your awarding-body rules and the references at the back.

### The map

The book runs across four parts, fourteen chapters and four appendices.

**Part one** (chapters 1 to 3) sets out the problem and the rule. Chapter 1 examines where a further education teacher's week actually goes, using national workload surveys and my own record. Chapter 2 lays out my full year of handing school work to an AI, month by month and job by job. Chapter 3 gives you the three-question decision rule for separating admin that can go to a machine from teaching judgement that must stay with you.

**Part two** (chapters 4 to 9) is the working manual, with one admin family per chapter: email and letters (chapter 4), mark books, grades and data (chapter 5), calendars, timetables and dates (chapter 6), reports, forms and paperwork (chapter 7), placements and employers (chapter 8), and preparation that behaves like admin (chapter 9). Every chapter in part two follows the same shape: the job, what the AI did well, where my judgement had to win, what went wrong on both sides, the data risk, and a short working method.

**Part three** (chapters 10 to 13) counts the real costs: the checking bill and why you can only check what you already know (chapter 10), student data red lines (chapter 11), the edge where admin touches students directly through marking, detectors and AI rules (chapter 12), and what your college must provide so staff stop paying out of pocket (chapter 13).

**Part four** (chapter 14) faces the missing numbers head-on, showing how to log your admin and checking time so you know whether AI genuinely saves hours. Four appendices provide printable prompt cards by admin family (appendix A), a one-page checking checklist (appendix B), a weekly time log (appendix C) and a one-page college AI policy (appendix D).

You do not need to read this book in order. If you are opening it at eight o'clock on a Sunday evening with one job staring back at you, take the short route:

1. Read the three questions in chapter 3 so you know where the boundary sits.
2. Jump straight to the part two chapter that matches tonight's job: emails (chapter 4), spreadsheets (chapter 5), dates (chapter 6), forms and minutes (chapter 7), employers (chapter 8), or routine prep (chapter 9).
3. Copy the matching prompt card from appendix A, stripping out every student name and personal detail first.
4. Run whatever comes back through the checking checklist in appendix B before it leaves your screen.
5. Note your drafting, checking and fixing minutes on the weekly log in appendix C so you know by Friday whether it paid its way.

Come back to part one and part three when you have a quieter hour for the wider evidence, the data rules and the case for your line manager.

AI is the fastest shortcut that has ever walked into a staff room. Use it on the right side of the line. Give the machine the admin. Keep the teaching.

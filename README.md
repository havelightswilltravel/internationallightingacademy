# International Lighting Academy

A complete training program and web platform that takes field technicians from **day one as an
entry-level lighting tech to Senior and Master Lighting Technician**, and that you can license
to other companies.

```
LT1 Entry-Level ─► LT2 ─► LT3 ─► LT4 Senior Lighting Technician ─► LT5 Master Lighting Technician
                         about 24 months of lighting grades

Manager Module (separate): hiring and retention for managers and supervisors
```

The program does **not** lead to a journeyman electrician license. That requires a state-approved
or accredited apprenticeship program, which is outside the scope of this training. The earlier
draft electrical-apprentice levels are kept, unused, in `curriculum/archive/electrical-track/`.

**Advancement is earned, not given for time on the job.** To pass each grade a technician must:

1. Pass every course quiz (80%+, questions drawn at random from a bank).
2. Pass a timed level final exam (80%+; 24-hour wait between attempts).
3. Log the required on-the-job hours, each entry approved by a supervisor.
4. Demonstrate every hands-on skill to an evaluator, who signs off criterion by criterion.
   Critical safety skills fail automatically if a safety deviation is observed.
5. Get final promotion approval, which records the new grade and issues a certificate
   anyone can check at `/verify/<certificate-number>`.

## Curriculum at a glance

| | Lighting track (LT1–LT5) | Manager Module | Total |
|---|---|---|---|
| Courses | 48 | 6 | **54** |
| Lessons | 244 | 21 | **265** |
| Quiz/exam questions | 972 | 90 | **1,062** |
| Hands-on skills | 85 | 6 | **91** |

Plus 127 library guides (including fixture identification and lamp-code quick references) (troubleshooting guides, company field procedures, 34 toolbox talks, 29 case studies, 10 job playbooks,
5 inspection checklists and 3 project-readiness guides), a 20-system Skills Matrix, and two
interview kits. The archived electrical courses (24 courses, 95 lessons) are not counted; see
[Discussion 004](docs/discussions/004-archived-electrical-courses.md). Screenshots are in
[`docs/screenshots/`](docs/screenshots/).

## Where to find things

| What | Where |
|---|---|
| **Launch tracker** (living checklist of every open item, including the publishing gate) | https://claude.ai/artifact/X7gXNQZDJYAivq8jQWX2PZ |
| Publishing gate (record in the repo) | [`docs/LAUNCH_CHECKLIST.md`](docs/LAUNCH_CHECKLIST.md) |
| **Course Review** (current layout, every lesson and quiz in order, flags and reviewed marks; rebuild with `scripts/program-index/build_reader.py`) | https://claude.ai/artifact/2SQJBCek8BY4LDTP3kMnBD |
| Program Index tool (every course, lesson and skill; Get Help; still shows the pre-December layout) | https://claude.ai/artifact/PZ2HcPm76rwMmi2X8BD3WS |
| Curriculum review site (earlier version) | https://claude.ai/artifact/YJhfNMe3qtws53ZXBzp7Ss |
| Program layout for team review | [`docs/Lighting Program Layout - Team Review.xlsx`](docs/) |
| Training video list (November 24 layout; to be re-keyed to the new course codes) | [`docs/Training Video List.xlsx`](docs/) |
| Show me module: flashing pole light (playable sample) | https://claude.ai/artifact/KeMrtGXT3uQGrb1eovMb7s |
| Discussion items | [`docs/discussions/`](docs/discussions/README.md) |

## What's in this repository

| Path | What it is |
|---|---|
| `curriculum/` | All training content as plain text: levels, courses, lessons, question banks, hands-on skill checklists, and the troubleshooting library. See [`curriculum/README.md`](curriculum/README.md). |
| `docs/SYLLABUS.md` | The master syllabus: every grade, course and skill area. |
| `docs/` | Program governance, evaluator guide, licensing model, deployment and roadmap. |
| `src/`, `views/`, `public/` | The web application (Node.js + SQLite). |
| `test/` | Automated tests. |

## Platform features

- **Sign-in and personal records.** Each technician sees their grade, progress toward the next one, test history, hours and skill sign-offs, and can print a transcript.
- **Video lessons.** Every lesson can show a YouTube or Vimeo video, a video link, or an MP4 you upload. Each lesson includes a *suggested video* describing what to film in-house. Licensed companies can swap in their own videos.
- **Quizzes and exams.** Random question draws, shuffled answers, server-side grading and timers, answer review with explanations for course quizzes. Final-exam answer keys are hidden to protect the question bank.
- **Hands-on skills assessments.** Evaluators observe and sign off each skill, with a full history and coaching notes.
- **On-the-job hours.** Technicians log hours and supervisors approve or reject them.
- **Promotions and certificates**, plus *placement* for experienced hires: an admin can grade them after a documented assessment without making them repeat lower levels.
- **Pay scale by grade.** Optional. Technicians see their current rate and the rate at their next grade.
- **Skills Matrix.** Built from the company Master Troubleshooting Guide. Technicians rate themselves on 20 field systems: 1 = I have seen it, 2 = I understand it, 3 = I perform it, 4 = I can teach it. They also write out the troubleshooting steps and components for each system. Evaluators confirm the ratings, and a team grid shows who can do or teach what.
- **Manager Module and Hiring.** A separate track for managers covering hiring and retention: defining the role, sourcing, behavior-based interviewing, legal and fair hiring, reference checks and offers, and onboarding and retention. Managers complete it before interviewing. Digital interview scorecards built from the company's Technician and Electrician interview kits score answers 1–9 and include observation and requirement checklists. Candidates can be compared, blank kits printed, and a hire turned into a technician account in one click.
- **Troubleshooting library.** Searchable guides with review-due tracking. Companies can add private guides or upload PDF and Word files.
- **Multi-company licensing.** You, the platform owner, create licensee companies with technician seat limits, plans and expiry dates. Each company's data is isolated, and suspending a company or letting its license expire blocks sign-in.
- **Reports**, with a CSV export for payroll and HR.

### Roles

| Role | Can do |
|---|---|
| **Platform Owner** (you) | Everything: licensee companies, licenses, curriculum imports, platform-wide videos and guides. |
| **Company Admin** | Users, pay scale, company videos and guides, reports, placements. Also everything an evaluator can do. |
| **Evaluator / Supervisor** | Team progress, skill sign-offs, Skills Matrix confirmations, hours approvals, promotions, hiring scorecards, Manager Module. |
| **Technician** | Study, take tests, log hours, view their own records. |

## Quick start

Requires **Node.js 22.5 or newer**. There is no separate database server: SQLite is built into Node.

```bash
npm install
npm run import-curriculum        # load curriculum/ into the database
npm run seed-demo                # optional: demo company + users (password Demo-pass-2026)
npm start                        # http://localhost:3000
```

For a real installation, skip `seed-demo` and create your own owner account:

```bash
npm run create-owner -- you@yourcompany.com "Your Name"
```

Other commands:

```bash
npm test                         # automated tests
npm run validate-curriculum      # check content files for errors without importing
npm run build-review-site -- review-site.html   # one-file, read-only review copy of the whole curriculum
```

Configuration is through environment variables; see [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md).

## Important

Training content is a **draft until it has been reviewed by a licensed electrician or other
subject-matter expert**; see [`docs/CONTENT_GOVERNANCE.md`](docs/CONTENT_GOVERNANCE.md).
Local codes and licensing rules decide which tasks a technician may perform; some areas reserve
work this program teaches for licensed electricians. See [`docs/DISCLAIMER.md`](docs/DISCLAIMER.md).

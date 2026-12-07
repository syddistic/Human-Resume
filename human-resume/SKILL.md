---
name: human-resume
description: "Writes, rewrites, tailors, reviews and translates resumes and CVs (curriculum vitae, Lebenslauf, hoja de vida, biodata) for any profession, career stage or country, and writes cover letters. Use it for any resume, CV or job-application writing. Triggers: 'resume', 'CV', 'cover letter', 'job application', 'ATS', 'tailor to this job', 'improve my bullets', 'help me get hired', 'update my experience section', applying abroad or to remote roles. Skip it for LinkedIn profiles, personal websites and portfolios, and general document formatting with no job application involved."
---

# Human Resume

Builds and improves resumes, CVs and cover letters for any field (marketing, sales, finance, healthcare, teaching, design, operations, engineering, hospitality, trades, executive, academic), any career stage, and any target country.

Guidance last researched: **December 2026** (sources in `SOURCES.md`). Hiring practice moves fast; if the user asks for the latest view on a point, or a point looks stale, check it with a quick web search before relying on it.

## Reference files (read the ones the job needs before writing)

| File | Read when |
|---|---|
| `references/screening-and-ats.md` | Always, once per job: how resumes are actually screened in 2026 |
| `references/format-and-structure.md` | Building or reformatting any resume |
| `references/writing-content.md` | Writing or rewriting bullets, summary, skills |
| `references/professions-and-career-stages.md` | Any field-specific or stage-specific resume (career change, gap, new grad, executive, academic, freelancer) |
| `references/regional-norms.md` | Target country is not obvious, or the user is applying abroad or to remote roles |
| `references/cover-letters.md` | A cover letter, motivation letter or short application note is wanted |
| `references/ai-writing-check.md` | Always, before delivering any resume, CV or cover letter (can run alongside a general AI-writing skill such as `avoid-ai-writing`) |

## Step 0: Settle the four things that decide everything

Before writing, know these. Infer from what the user gave; ask only for what is missing, in one short round:

1. **Target role and field** (and ideally a job posting). The field decides section order, metrics and which sections exist.
2. **Target country and employer type**: local firm, multinational, or remote/global. This decides photo, personal details, length, paper size, spelling and language. A Pakistani applying to a Dubai agency, a German Mittelstand firm and a US remote startup need three different documents.
3. **Career stage**: student/new grad, early, mid, senior, executive, career changer, returning after a gap, freelancer, academic.
4. **Raw material**: the existing resume or full work history. For each role, get the domain context and real outcomes (see Step 1).

## Step 1: Gather material, especially outcomes and context

For each role collect: title, employer, location, dates, what the employer does, who the user served (B2B, B2C, patients, students, internal teams), scope (budget, team size, accounts, caseload, channels, markets), tools used, and **what changed because of their work**.

When outcomes are missing, ask targeted questions rather than inventing them:
- What was the before and after? How did anyone know it went well?
- How big was it: how many people, accounts, campaigns, students, patients, locations, dollars?
- What would have gone wrong without you?
- What were you trusted with that others weren't?

**Never fabricate.** No invented metrics, titles, employers, tools or dates. If the user gives an approximate figure, use a range or round number they can defend in an interview. If they have no number, describe the concrete result plainly. Every line must be something the user can explain and back up when asked.

## Step 2: Choose the structure

Pick section order from `references/format-and-structure.md` and `references/professions-and-career-stages.md`. Defaults:

- Experienced (most fields): Header → (Summary, if warranted) → Experience → Skills → Education → optional sections (Certifications, Projects, Languages, Volunteering, Awards).
- Students / new grads: Header → Education → Experience (internships, part-time, projects) → Skills → Activities.
- Regulated professions (nursing, teaching, trades, law, accounting): licences near the top.
- Creatives: portfolio link first in the header; the resume stays simple.
- Career changers: hybrid. Summary naming the move → relevant skills → reverse-chronological experience. Never a purely functional resume.
- Academic CVs: full record, longer, publications and grants sections.

## Step 3: Write the content

Follow `references/writing-content.md`. Core rules:
- Each bullet answers: what did you do, how, and why did it matter. XYZ / CAR / STAR are tools, not templates. Vary bullet shape and length so the page doesn't read machine-made.
- Lead with the most relevant, strongest bullets. Specific beats polished: named tools, real scope, concrete outcomes.
- Write plainly from the start: no stock verbs (spearheaded, leveraged, orchestrated), empty adjectives (results-driven, dynamic, passionate), uniform formula bullets, **em dashes**, or summaries that echo the job ad. Step 4 checks this properly.
- Formatting rules (single column, standard headings, fonts, margins, paper size by region) are in `references/format-and-structure.md`; the build script applies them.
- Tailor by putting the user's real, relevant experience first and using the posting's terms where they are true. Don't copy the posting.
- Titles, employers and dates must match the user's LinkedIn.

## Step 4: AI-writing pass

Run `references/ai-writing-check.md` on every resume, CV and cover letter before building the files.
- Apply its resume rules every time.
- If a general AI-writing cleanup skill such as `avoid-ai-writing` is installed (possibly listed with a prefix, e.g. `anthropic-skills:avoid-ai-writing`), run it as an extra pass; where its general rules clash with resume conventions, the resume rules win.
- Use rewrite mode when building or improving; detect mode when the user only asked for a review.
- Protect names, titles, employers, dates, tools, certifications, metrics and URLs.
- Never fix a vague line by inventing a number or detail: ask the user or leave a visible `[gap]`.
- Finish with a short note to the user: what changed and which bullets still need their input.

## Step 5: Build the print-ready PDF

The default deliverable is a **print-ready PDF plus an editable .docx**. Use another format only if the user asks for one.

**If the `resume-pdf-export` skill is available** (possibly listed with a prefix, e.g. `anthropic-skills:resume-pdf-export`), load it with the Skill tool and follow it. Hand it:
- the final content from Steps 1–4
- the settings this skill has decided:
  - `paper`: Letter for US, Canada, Mexico and US remote employers; A4 elsewhere
  - `target_pages`
  - `font` preset
  - section order and `entry_style`
  - `photo` only where regional norms expect one

It builds both files, runs the print and ATS checks, and shows previews. When its report flags a content problem (too many pages, contact line too long, a near-empty last page), fix it here by cutting or tightening words, not by shrinking type, then rebuild.

**If it isn't available:**
1. Build the .docx with the `docx` skill using the rules in `references/format-and-structure.md`.
2. Convert it with LibreOffice (`soffice --headless --convert-to pdf`).
3. Verify with `pdfinfo` (paper size and page count), `pdffonts` (all fonts embedded) and `pdftotext` (text extracts in reading order).
4. If no files can be made, use a document artifact that exports to PDF, and say the print checks weren't run.

Deliver `Firstname-Lastname-Resume.pdf` (or `-CV`) and the `.docx` as files. Say which paper size it's set for, and that the PDF is the version to send or print.

For creatives, optionally make two versions: the ATS-safe PDF for portals, and a designed version for direct emails and portfolio sites.

## Step 6: Review before delivering

Run this checklist:

**Fit**
- [ ] Format matches the target country and employer type (photo, personal details, length, paper size, spelling)
- [ ] Section order matches field and career stage
- [ ] Most relevant experience is most visible; the top third of page 1 tells a recruiter who this is and why they fit

**Content**
- [ ] Every bullet has a concrete action and a result or scope; no "responsible for", "helped with", "worked on"
- [ ] No fabricated or unverifiable claims; every number is the user's
- [ ] No personal pronouns; consistent tense (past for past roles)
- [ ] AI-writing pass done (Step 4): no em dashes, stock verbs, self-description buzzwords or -ing tails; bullets vary in shape and length; the summary is specific; no `[gap]` markers left unless the user knows about them
- [ ] Skills are hard skills and tools, plain text, no ratings or bars; soft skills shown through bullets
- [ ] Knockout facts visible where relevant: licences, work authorization or visa status, location or time zone, required certifications

**Format**
- [ ] Single column, standard headings, consistent dates (e.g., "Mar 2024 – Present")
- [ ] City and country (or "Remote, UTC+X"), not a full street address (unless local norms differ)
- [ ] No ID numbers (SSN, CNIC, NRIC, Emirates ID, passport, CURP) anywhere
- [ ] No "References available upon request" unless local norms expect a referees line
- [ ] Spelling and grammar clean; dates and titles match LinkedIn

**Delivery**
- [ ] Build report shows every check passing and no unresolved warnings
- [ ] Previews look right: no stranded headings, balanced header, even spacing
- [ ] Page count intended; second page at least half full if two pages
- [ ] PDF and .docx both delivered as files, named Firstname-Lastname-Resume (or -CV)

## Language versions

- Write each language version natively, not as a literal translation. Keep industry terms in English where that's normal locally (e.g., SEO, CRM, DevOps).
- Use the spelling variant of the target market (US, UK, Canadian, Australian English).
- Match the language of the job posting.

## Things to say to the user when relevant

- Applying early in a posting's life helps; recruiters often review the first strong batch and pause.
- Referrals and direct outreach beat cold applications at high-volume employers.
- Prepare the story behind the 3–4 strongest bullets; interviews now probe whether claims hold up.
- Using AI to draft is common and generally accepted; a resume that is generic or can't be backed up is what gets rejected.

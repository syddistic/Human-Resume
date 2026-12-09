# Human Resume

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Claude Skills](https://img.shields.io/badge/Claude-Skills-D97757.svg)](#install)
[![GitHub stars](https://img.shields.io/github/stars/syddistic/Human-Resume?style=social)](https://github.com/syddistic/Human-Resume/stargazers)

**Resumes that read like a person wrote them.** Claude skills for writing, tailoring and exporting resumes and CVs, for any job in any country.

Two skills that take you from rough notes to a finished, print-ready resume, built on 2026 hiring research. Free and open source.

**[Install in 2 minutes](#install)** · **[See a sample resume](examples/sample-resume.pdf)** · **[Before and after](#before-and-after)**

---

## Before and after

Most AI-written resumes sound the same, and recruiters have learned to spot them. Here is the same job written two ways.

**Typical AI-written bullets**

> - Spearheaded data-driven performance marketing initiatives, leveraging cutting-edge strategies to drive exponential growth and optimize ROI across multiple channels.
> - Results-driven leader who fostered a culture of innovation and collaboration within a dynamic, fast-paced team.

**Written with Human Resume**

> - Cut cost per funded account from $41 to $26 in 9 months by moving 60% of spend from broad interest targeting to lookalikes built on first-deposit events.
> - Hired and manage 2 media buyers and 1 motion designer.

The second version has real numbers, plain verbs and no buzzwords. Human Resume never makes those numbers up: it asks you for them, and leaves a marked gap when you don't have one yet.

### The finished file

<a href="examples/sample-resume.pdf"><img src="examples/sample-resume.png" alt="Sample one-page resume made with Human Resume" width="600"></a>

Download the [sample PDF](examples/sample-resume.pdf) or the [editable Word version](examples/sample-resume.docx). The person and companies in it are made up.

### Five themes, or your own brand

![Five built-in themes plus a custom brand-font example](resume-pdf-export/assets/themes-preview.png)

---

## The two skills

| Skill | What it does |
|---|---|
| **human-resume** | Writes, rewrites, tailors and reviews resumes, CVs and cover letters. It asks the right questions, uses only your real achievements, follows the norms of the country you're applying to, and removes phrasing that reads as AI-written. |
| **resume-pdf-export** | Turns the finished content into a print-ready PDF and an editable Word file. You pick a theme, fonts and colours, and it checks the PDF for print and ATS (applicant tracking system) problems before handing it over. |

Use them together (the builder hands off to the exporter automatically) or on their own.

---

## What makes it different

- **Any job, any country.** Covers 15+ fields (marketing, sales, finance, nursing, teaching, design, engineering, executive, academic and more) and 16+ countries and regions, including the US, UK, EU, Gulf, Pakistan, India, Australia and Japan. It also covers applying to remote jobs from abroad.
- **Honest by design.** It never invents numbers, titles or experience. When a bullet is vague, it asks you for the real figure or leaves a marked gap for you to fill.
- **Reads as human.** A built-in AI-writing check removes the phrases recruiters now flag: "spearheaded", "results-driven", em dashes, and bullets that all follow the same template.
- **Up to date.** Advice on ATS screening, resume length, AI use and cover letters comes from 2025–2026 sources, all listed in `human-resume/SOURCES.md`.
- **Print-ready output.** Exact Letter or A4 size, embedded fonts, selectable text in the right reading order, and clickable links, all checked automatically.

---

## Install

### Claude apps (web, desktop, mobile)

1. Download [`human-resume.skill`](https://github.com/syddistic/Human-Resume/raw/main/dist/human-resume.skill) and [`resume-pdf-export.skill`](https://github.com/syddistic/Human-Resume/raw/main/dist/resume-pdf-export.skill). They're also attached to every [release](https://github.com/syddistic/Human-Resume/releases).
2. In Claude, open **Settings**, find the **Skills** section and upload both files.
3. Make sure code execution is turned on, since the PDF export runs a script.

Skill uploads depend on your plan and, for organizations, on admin settings.

### Claude Code

Copy both skill folders into your skills directory:

```bash
git clone https://github.com/syddistic/Human-Resume.git
cp -r Human-Resume/human-resume ~/.claude/skills/
cp -r Human-Resume/resume-pdf-export ~/.claude/skills/
```

### Other agents

Both skills follow the standard `SKILL.md` folder format, so any agent that supports it can load them. Copy the folders into wherever that agent reads skills from.

### Requirements for PDF export

These are already available in Claude's own environment. You only need them when running locally:
- Python 3.9+ with `pypdf` and `python-docx`
- One PDF engine: `playwright` with Chromium (preferred), Google Chrome or Chromium, or LibreOffice as a fallback
- `poppler-utils` (`pdftotext`, `pdffonts`, `pdfinfo`, `pdftoppm`) for the checks and previews

---

## How to use

Just talk to Claude. The skills switch on by themselves when you mention a resume, CV or cover letter.

### Have these ready (whatever you have)

- Your current resume, or a list of jobs with dates.
- The job posting you're targeting, if there is one.
- The country you're applying to, and whether the employer is local, a multinational or remote.
- Real results: numbers, team sizes, budgets, clients, before-and-after. Rough figures are fine; Claude will ask for what's missing.

### Example requests

**Build from scratch**
> Help me write a resume. I'm a digital marketing manager with 8 years in FMCG and fintech in Pakistan, applying for remote marketing roles at US companies.

**Improve an existing resume**
> Here's my resume [attach]. Make it stronger and fix anything that sounds AI-written.

**Tailor to a job**
> Tailor my resume to this job posting: [paste the ad]. Keep it to one page.

**Review only (no rewriting)**
> Review my CV for a nursing role in the UK. Just tell me what to fix, don't rewrite it.

**Another country**
> Turn my resume into a German Lebenslauf for a Munich employer.

**Cover letter**
> Write a short cover letter for this role [paste]. I was referred by Sara from their growth team.

**Just export a PDF**
> Export this resume to a print-ready A4 PDF, exactly as written: [paste or attach]

### What you get

1. **A few questions first**, only about what's missing: target role, country, career stage, and your real results.
2. **The rewritten resume**, with a short note on what changed and which bullets still need a number from you.
3. **Two files:** `Your-Name-Resume.pdf` (send, upload or print this one) and `Your-Name-Resume.docx` (for edits later).
4. **A quick report** of any warnings, such as "2 pages, target 1" or "contact line too long", fixed by cutting words rather than shrinking text.

---

## Customizing the look

Ask in plain language. Claude translates it into settings.

> Use the modern theme with my brand colour #7A2E8E.
>
> Make the name and headings Poppins and keep the body in Calibri.
>
> Show me my resume in all five themes so I can pick.
>
> Use my brand fonts: [attach the .ttf files].
>
> Left-align the header, no lines under headings, en-dash bullets.

### Themes

| Theme | Look | Good for |
|---|---|---|
| `classic` | Centred header, clean sans-serif, uppercase headings with a thin rule | Anywhere; the safest default |
| `modern` | Left-aligned, Fira Sans, accent-coloured name and heading bars | Marketing, tech, startups |
| `minimal` | Larger name, small-caps headings, no lines, lots of white space | Design, creative, product |
| `executive` | Serif, uppercase name, double-rule headings | Senior and leadership roles, law, finance |
| `compact` | Smaller type, tighter spacing | Dense one-page resumes, new grads |

### Everything you can change

| Area | Options |
|---|---|
| Fonts | Presets (`classic`, `modern`, `serif`, `book`), any installed font by name, or your own font files. The name and headings can use a different font from the body |
| Colour | One accent colour (any hex) for headings and rules, and optionally the name and links |
| Header | Centred or left, name size, uppercase name, letter spacing, a line under the header |
| Headings | Line, double line, side bar or plain; uppercase, as written, or small caps; size and spacing |
| Body | Bullet style (•, –, ▪, ›), text size, line height, section spacing, margins |
| Page | Letter or A4, target page count, optional photo (only for countries that expect one) |

Full reference: `resume-pdf-export/references/schema.md`.

### Guard rails

Some choices look nice but quietly break things, so the exporter blocks or warns about them whatever you pick:
- **Always single column with real text,** so ATS software can read every word.
- **Letter spacing is capped,** because wide spacing makes "SUMMARY" extract as "S U M M A R Y", which parsers misread.
- **Pale accent colours trigger a warning,** because they vanish in grayscale printing.
- **Body text stays black and at least 10 pt.**
- **Fonts that would embed in a format some print shops reject** trigger a warning.

---

## For developers: running the exporter directly

```bash
python3 resume-pdf-export/scripts/build_resume.py resume.json --out-dir out --preview
```

| Option | Effect |
|---|---|
| `--preview` | Also writes PNG previews of each page |
| `--theme NAME` | Applies a theme on top of the JSON settings |
| `--target-pages N` | Fits to N pages by tightening spacing, then margins |
| `--allow-shrink` | Also lets body text go down to 10 pt when fitting |
| `--no-docx` | Skips the Word file |
| `--engine auto\|chromium\|libreoffice` | Chooses the PDF engine |

Exit codes: `0` all checks passed, `1` built with failed checks, `2` nothing built. The JSON format is documented in `resume-pdf-export/references/schema.md`, and a full example is in `resume-pdf-export/assets/example-resume.json`.

---

## How it works

```
Your notes / old resume / job ad
        │
        ▼
human-resume
  1. Settle target role, country, career stage
  2. Gather real outcomes (asks, never invents)
  3. Pick structure for the field and stage
  4. Write bullets, summary, skills
  5. AI-writing check
        │
        ▼
resume-pdf-export
  6. Lay out with your theme, fonts and colours
  7. Fit to target pages
  8. Check: page size, fonts, reading order, links, page fill
  9. Deliver PDF + DOCX
```

Optional: if you also have a general AI-writing cleanup skill installed (such as `avoid-ai-writing`), the builder runs it as an extra pass.

---

## Limitations

- Tested with Latin-script languages. Right-to-left scripts (Arabic, Urdu) and Japanese, Chinese and Korean text haven't been tested in the PDF export yet.
- Japan's fixed-form rirekisho isn't supported. The exporter produces Western-style resumes and the work-history document.
- The exporter lays out resumes only. Cover letters are written by the builder but not yet exported as styled PDFs.
- Some regional guidance (Gulf, Pakistan, Latin America) relies partly on guide sites rather than official sources. Corrections from people hiring in those markets are welcome.
- Hiring practice changes quickly. The research was last reviewed in December 2026.

---

## Contributing

Issues and pull requests are welcome, especially:
- Regional corrections, with a source.
- New themes.
- Test cases: a realistic request plus what a good result must include.
- Support for more scripts and languages.

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to send one. Changes are listed in [CHANGELOG.md](CHANGELOG.md).

---

## Like it?

If Human Resume helped you land an interview, **star the repo** so other job seekers can find it, and share it with someone who's job hunting. Stories of what worked (and what didn't) are welcome in [Issues](https://github.com/syddistic/Human-Resume/issues).

---

## License

MIT © 2026 Usama Gilani. See [LICENSE](LICENSE).

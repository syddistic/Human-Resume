# Format and structure

## Length

| Situation | Length |
|---|---|
| Students, new grads, under ~5 years | 1 page |
| ~5–10 years | 1–2 pages; content decides |
| 10+ years, senior | 2 pages |
| Executives | 2 pages; 3 only with board roles, publications, speaking |
| Investment banking, consulting, many finance roles | 1 page strictly, at most levels |
| Academic CV | As long as the record needs (often 2–4 pages early, 4+ later) |
| US federal jobs (USAJOBS) | 2 pages maximum, enforced since Sept 2025 |
| Some Gulf, Australia/NZ | Often 2–3 pages by local convention (see `regional-norms.md`) |

Research (Huntr) found no reliable interview penalty for two pages. Content matters more than length. If going to two pages, fill at least half of the second. Put the most relevant material on page 1.

## Default section order

**Experienced professionals**
1. Header (name, contact line, links)
2. Summary: optional, 2–4 lines (see `writing-content.md` for when to include)
3. Experience
4. Skills (move above Experience for career changers and skills-led technical roles)
5. Education
6. Optional: Certifications/Licences, Projects, Languages, Volunteering, Awards, Publications

**Students / new grads**
1. Header
2. Education (GPA if strong, honours, relevant coursework)
3. Experience (internships, part-time, research, clinical rotations, student teaching)
4. Projects / Leadership & Activities
5. Skills (and Interests, in finance and some student templates)

Field- and stage-specific variants are in `professions-and-career-stages.md`.

## Header and contact line

- Name, largest text on the page.
- One line: City, Country (or City, State) | phone with country code | professional email | LinkedIn URL | portfolio, GitHub, Behance or website if relevant.
- Location: city level, not a full street address. Recruiters filter by location; leaving it off can hurt. For relocation: "Relocating to Dubai, Mar 2027". For remote roles: "Islamabad, Pakistan (UTC+5) · Open to remote".
- Work authorization or visa status in the header or summary where it matters (UK, Canada, Australia, Singapore, Gulf, US on-site roles).
- URLs as plain short text (linkedin.com/in/name), no "https://www.", no "Email:" labels. Keep them clickable.
- No ID numbers, ever. Photo, date of birth, marital status, nationality only where local norms call for them (see `regional-norms.md`).

## Section headings

Use plain names: **Summary**, **Experience** (or Work Experience), **Skills**, **Education**, **Certifications**, **Licenses & Certifications**, **Projects**, **Languages**, **Volunteer Experience**, **Awards**, **Publications**. Use "Executive Summary" for executives and "Licensure" for teachers where conventional. Avoid creative headings ("My Journey", "Toolbox").

## Experience entry

```
Job Title                                                   Mon YYYY – Mon YYYY
Employer, City, Country (Remote)
One-line context if the employer isn't well known (what they do, size, market)
• Bullet
• Bullet
```

- Reverse chronological. Group promotions under one employer with each title and its dates.
- Bullets per role: 4–6 for recent and relevant roles, 2–3 for older ones, roles older than 10–15 years condensed or dropped.
- Optional tools line per role ("Tools: HubSpot, GA4, Meta Ads") when tools matter in the field.

## Dates

- Consistent format; month and year is standard ("Mar 2024 – Present"). "Present" for current roles.
- Use the same range marker throughout. An en dash with spaces is conventional ("Jan 2022 – Mar 2024"). Never use em dashes.
- Education: graduation month/year only (drop graduation years for older candidates if age bias is a concern).

## Typography and layout

- Single column. Left-aligned text (not justified). Dates right-aligned with a tab stop.
- Fonts: Calibri, Arial, Aptos, Helvetica, Garamond, Georgia, Lato, Source Sans or similar standard faces.
- Sizes: body 10–11.5 pt (never under 10), headings 11–13 pt bold, name 14–18 pt.
- Margins: 0.6–1 inch (1.5–2.5 cm). Line spacing 1.0–1.15. Clear space between sections.
- Colour: black text. One subtle accent colour for headings or rules is acceptable; creative fields can show more personality in a separate designed version.
- No skill bars, ratings, icons, photos (unless regionally expected), text boxes, layout tables, or important content in headers/footers.
- Bold sparingly: titles and headings, not scattered through bullets.
- Bullet punctuation: consistent (either no full stops or all full stops).

## Paper size

- US Letter: USA, Canada, Mexico, and US-based remote employers.
- A4: UK, Europe, Gulf, Pakistan, India, Australia/NZ, Singapore, Hong Kong, Japan, most of Latin America.
- A PDF made for one prints acceptably on the other if margins are at least 0.6 inch.

## Delivery

- Default: a print-ready PDF and an editable .docx, built by the `resume-pdf-export` skill (which applies the layout rules above and checks page size, embedded fonts, reading order, links and page fill).
- Without that skill: a .docx (via the `docx` skill) plus a text-based PDF converted from it with LibreOffice. Verify with `pdftotext` (text extracts in a sensible order), `pdfinfo` (page count and size) and `pdffonts` (fonts embedded), and look at it.
- File name: `Firstname-Lastname-Resume.pdf` (or `-CV`), optionally with the target role.
- Creatives: plain ATS-safe version for portals, plus an optional designed version for direct emails and portfolio sites.

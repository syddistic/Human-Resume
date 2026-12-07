---
name: resume-pdf-export
description: "Turns finished resume or CV content into a print-ready PDF plus an editable .docx: exact Letter or A4 size, embedded fonts, ATS-readable text, clickable links, with automatic print and layout checks. Use when a resume or CV needs exporting, converting or saving as PDF, a print-ready or ATS-safe PDF, or as the final build step of human-resume."
---

# Resume PDF Export

Builds a print-ready resume/CV PDF and an editable Word file from structured content, then checks the result. It handles layout and output only. For writing or improving the content, use the `human-resume` skill first (it hands off here when done).

## Files

- `scripts/build_resume.py`: the builder and checker.
- `references/schema.md`: the JSON format, every option, and what each check means.
- `assets/example-resume.json`: a complete example (fictional person) to copy from.

## Workflow

### 1. Get the content

- **From human-resume:** use its final, checked content as-is.
- **From an existing resume** (pasted text, .docx, .pdf): extract it faithfully. Don't rewrite, reorder or "improve" wording unless the user asks. Keep their text exactly, apart from fixing obvious extraction breaks.
  - If you spot problems while exporting (em dashes, typos, a missing date), list them for the user and ask before changing anything.
  - Leave the content as it is, but tell the user about layout issues that would hurt the PDF (photo or ID numbers in the wrong region, a contact line too long to fit).

### 2. Settle the output settings

Infer from the conversation; ask only if unclear:

| Setting | Default | Notes |
|---|---|---|
| `paper` | `letter` for US, Canada, Mexico and US remote employers; `a4` everywhere else | |
| `target_pages` | 1 under ~5–8 years of experience, 2 above; executives and academic CVs may need more; US federal (USAJOBS) max 2 | |
| `theme` | `classic` | `modern`, `minimal`, `executive` (senior roles), `compact` (dense one-pagers) |
| `photo` | none | Only where local norms expect it and the user supplies one; never for US, UK, Canada, Australia or portal uploads |
| `entry_style` | `title-first` | `org-first` for banking, consulting and academic CVs |

### Customizing the look

Anything the user says about the look maps to `meta` keys (full list in `references/schema.md`):
- **Fonts:** a preset (`classic`, `modern`, `serif`, `book`), any installed family name, or the user's own font files (`font_files`, `heading_font_files`). The name and headings can use a different font from the body (`heading_font`).
- **Colour:** `accent` (hex), applied to headings and rules; optionally to the name (`name_color`) and links (`link_color`).
- **Header:** `header_align`, `header_rule`, `name_case`, `name_letter_spacing`, `name_pt`.
- **Headings:** `heading_style` (`rule`, `double`, `bar`, `plain`), `heading_case` (`upper`, `title`, `smallcaps`), `heading_letter_spacing`, `heading_pt`.
- **Body:** `bullet`, `body_pt`, `line_height`, `section_gap`, `margin_in`.

If the user isn't sure what they want, build the same content in several themes with `--theme`. Show the previews side by side and let them pick. Brand guidelines (fonts, hex colours) translate directly into `font_files`, `heading_font_files` and `accent`. Respect the guard rails in the schema: the script caps letter spacing and warns about pale colours, because both hurt printing or ATS parsing.

### 3. Write `resume.json`

Follow `references/schema.md`. Section order in the JSON is the order on the page.

- Dates use an en dash with spaces ("Mar 2024 – Present"), never an em dash.
- Plain text only, no Markdown.

### 4. Build

```bash
python3 <this skill's folder>/scripts/build_resume.py resume.json --out-dir out --preview
```

Options:
- `--target-pages N` overrides the JSON setting.
- `--allow-shrink` lets body text go down to 10 pt (only with the user's OK).
- `--no-docx` skips the Word file.
- `--engine auto|chromium|libreoffice` chooses the PDF engine.
- `--theme NAME` applies a theme on top of the JSON settings (for comparing looks).

Engines, in order: Playwright Chromium, then the Chrome CLI, then the .docx converted by LibreOffice. The script prints a JSON report and exits:
- `0`: all checks passed
- `1`: built, but some checks failed
- `2`: nothing could be built

### 5. Read the report and fix

Fix every failed check and every warning, then rebuild. Content problems go back to the source: tell the user, or fix them in human-resume if that's where the content came from.

| Report item | Fix |
|---|---|
| `fits_target_pages: false` | Cut words: older roles to 1–2 bullets, weakest bullets out, merge short lines. The script already tightened spacing; don't shrink type unless the user agrees |
| "Spacing was tightened" | Check the preview. If it looks cramped, cut content and rebuild |
| Last page under 40% full | Cut to drop a page, or add relevant detail the user has |
| Contact line split into two lines | Acceptable; for a cleaner header, shorten it (drop the phone or a link, shorten the location) |
| `no_em_dashes: false` | Replace with commas, semicolons or full stops (en dash in date ranges is fine) |
| `no_unfilled_gaps: false` | `[...?]` placeholders remain; get the facts from the user or remove the line |
| Type 3 fonts | Switch to a preset or a static (non-variable) font file if the user will use a commercial print shop |
| Letter spacing reduced | Fine as is; wider spacing would break ATS parsing |
| Accent too light | Pick a darker shade of the same colour |
| Font isn't installed | Supply the font files with `font_files`, or pick a preset |
| `sections_in_order` / `name_first` false | Usually a photo or header problem; check the HTML preview and the JSON |
| Fewer links than expected | Write URLs as plain domains (linkedin.com/in/name) and emails without labels |

### 6. Look at it

Open the PNG previews (`out/<name>-preview-N.png`) with your image viewer before delivering. Check for:
- a heading stranded at the bottom of a page
- crowded or unbalanced header
- dates not aligned
- odd gaps

### 7. Deliver

Send both files to the user: `Firstname-Lastname-Resume.pdf` (or `-CV`) and the `.docx`. Tell them in one or two lines:
- the paper size it's set for
- that the PDF is the version to send, upload or print
- that the .docx is for future edits (it reflows slightly in Word, so re-export the PDF after editing)

Mention anything left unresolved.

## If the script can't run

- **No Python, or the script fails:** build the .docx with the `docx` skill using the same layout rules (single column, right-aligned dates via a tab stop, bottom-bordered headings, body 10–11.5 pt, margins 0.6–0.75 in). Convert with LibreOffice (`soffice --headless --convert-to pdf`), then verify with `pdfinfo` (page size and count), `pdffonts` (all embedded) and `pdftotext` (reading order).
- **No way to make files:** use a document artifact that exports to PDF, and say that the print checks weren't run.

## Print-ready standard (what the checks enforce)

- **Page:** exact Letter (612×792 pt) or A4 (595×842 pt) on every page; margins of at least 0.5 inch, safe for home and office printers.
- **Fonts:** all embedded and subset, as TrueType rather than Type 3; body text at least 10 pt.
- **Colour:** body text pure black; one accent colour for headings only, legible in grayscale.
- **Text:** real selectable text in reading order, name first, sections in order. No text in images, text boxes or headers/footers.
- **Links:** email, phone, LinkedIn and portfolio are clickable, styled as plain text.
- **Metadata:** PDF title and author set to the person's name.
- **Pages:** no blank or near-empty last page; headings kept with their content; bullets not split across pages.

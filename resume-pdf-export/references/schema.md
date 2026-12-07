# resume.json schema

A complete example is in `../assets/example-resume.json`.

```json
{
  "meta": { ...layout settings, all optional... },
  "name": "Full Name",
  "headline": "Optional one-line headline under the name",
  "contact": ["City, Country", "+00 000 0000000", "email@example.com", "linkedin.com/in/name", "portfolio.com"],
  "sections": [ ...in page order... ]
}
```

## meta

All keys are optional. Precedence: built-in defaults < theme < your keys. `--theme NAME` on the command line applies a theme on top of your keys, which is handy for comparing looks.

**Page and size**

| Key | Default | Values |
|---|---|---|
| `paper` | `letter` | `letter`, `a4` |
| `body_pt` | 10.5 | 10–11.5 recommended; never below 10 |
| `name_pt` | 17 | 14–22 |
| `heading_pt` | 11 | 10–13 |
| `margin_in` | 0.7 | 0.5–1.0 |
| `line_height` | 1.25 | 1.15–1.35 |
| `section_gap` | 1.0 | Multiplier for space between sections and entries (0.75 tight, 1.15 airy) |
| `target_pages` | none | Integer; enables fit-to-page tightening and the page check |

**Look**

| Key | Default | Values |
|---|---|---|
| `theme` | `classic` | `classic`, `modern`, `minimal`, `executive`, `compact` (see below) |
| `font` | `classic` | A preset (`classic`, `modern`, `serif`, `book`) **or any installed font family name**, e.g. `"Lato"` |
| `heading_font` | same as `font` | Preset or family name, used for the name and section headings |
| `font_files` | none | Your own font files for body text: `{"regular": "fonts/Brand-Regular.ttf", "bold": "...", "italic": "...", "bold_italic": "...", "family": "Brand Sans"}`. Paths are relative to the JSON file. `family` is the name written into the .docx |
| `heading_font_files` | none | Same, for the name and headings only |
| `accent` | `#000000` | Hex colour for headings, rules and (optionally) name and links. Must contrast at least 4.5:1 with white |
| `name_color` | `black` | `black`, `accent` |
| `link_color` | `text` | `text`, `accent` |
| `name_case` | `normal` | `normal`, `upper` |
| `name_letter_spacing` | 0 | Points; capped automatically at a safe value (see below) |
| `header_align` | `center` | `center`, `left` |
| `header_rule` | false | `true` draws a line under the header |
| `heading_case` | `upper` | `upper`, `title` (as written), `smallcaps` (slightly smaller capitals) |
| `heading_style` | `rule` | `rule` (line under), `double` (double line), `bar` (accent bar on the left), `plain` |
| `heading_letter_spacing` | 0.5 | Points; capped automatically at a safe value |
| `bullet` | `•` | Any short marker: `•`, `–`, `▪`, `›`, `◦` (no em dash) |
| `entry_style` | `title-first` | `title-first`: **Title** + dates, then *Org, Location*. `org-first`: **Org** + location, then *Title* + dates |
| `photo` | none | Path to an image (relative to the JSON); only for regions that expect one. Placed top right, 3×4 cm |

**Output**

| Key | Default | Values |
|---|---|---|
| `language` | `en` | HTML lang code (affects hyphenation and screen readers) |
| `title` | "<Name> Resume" | PDF title metadata |
| `filename` | `<Name>-Resume` | Output file base name (use `-CV` where that's the local term) |

### Themes

| Theme | Look |
|---|---|
| `classic` | Centred header, Calibri-style font, uppercase headings with a thin rule. Safe everywhere |
| `modern` | Left-aligned, Fira Sans, name and headings in the accent colour, accent bar beside headings |
| `minimal` | Left-aligned, larger name, small-caps headings with no lines, en-dash bullets, extra white space |
| `executive` | Serif, uppercase name with tracking, small-caps headings over a double rule. For senior roles |
| `compact` | Smaller type and tighter spacing with a header rule, for dense one-page resumes |

`assets/themes-preview.png` shows all five plus a custom brand-font example.

### Guard rails (applied whatever you choose)

- **Single column, real text.** No layout option can make the PDF unreadable to ATS software.
- **Letter spacing** on the name and headings is capped at 0.06 em. Wider spacing makes PDF text extract as "S U M M A R Y", which parsers misread. True small caps is drawn as smaller capitals for the same reason.
- **Accent colours** lighter than 4.5:1 contrast with white trigger a warning (they fade in grayscale printing).
- **Body text stays black**, and body size never goes below 10 pt.
- **Fonts:** a family that isn't installed falls back to the classic stack, with a warning. Variable fonts may embed as Type 3, which also triggers a warning (fine for screens and office printers; some print shops reject it).
- **Licensing:** custom font files are embedded (subset) in the PDF, so only use fonts whose licence allows PDF embedding. Most do; check commercial fonts.

## contact

Strings, shown on one line separated by `|`. The script links them automatically:
- emails → `mailto:`
- phone numbers → `tel:`
- domains or URLs → `https://`

Write URLs without `https://www.` and without labels like "Email:". Keep the line short enough to fit on one line; the report warns if it wraps.

## sections

Each section has a `title` and a `type`:

**`text`**: a paragraph (summary, profile).
```json
{"title": "Summary", "type": "text", "text": "..."}
```

**`entries`**: jobs, education, projects, volunteering.
```json
{"title": "Experience", "type": "entries", "items": [
  {"title": "Job Title", "org": "Employer", "location": "City, Country (Remote)", "dates": "Mar 2023 – Present",
   "context": "Optional one-line description of the employer",
   "bullets": ["...", "..."],
   "tools": "Optional tools line"}
]}
```
For several titles at one employer, use `roles` instead of `title`, `dates`, `bullets` and `tools`:
```json
{"org": "Employer", "location": "City", "context": "...", "roles": [
  {"title": "Senior Title", "dates": "Jan 2022 – Present", "bullets": ["..."]},
  {"title": "Earlier Title", "dates": "Jun 2020 – Dec 2021", "bullets": ["..."]}
]}
```
Education example: `{"title": "MBA, Marketing", "org": "University", "location": "City", "dates": "2019", "bullets": ["Optional honours"]}`.

**`lines`**: labelled lines (skills, languages). Items can be objects or plain strings.
```json
{"title": "Skills", "type": "lines", "items": [{"label": "Tools", "text": "HubSpot, GA4, Figma"}, "Plain line"]}
```

**`list`**: a bulleted list.
```json
{"title": "Awards", "type": "list", "items": ["...", "..."]}
```

**`inline`**: items on one line, separated by `·` (certifications, interests).
```json
{"title": "Certifications", "type": "inline", "items": ["...", "..."]}
```

All text is plain. HTML and Markdown are escaped, not rendered.

## Report fields

| Field | Meaning |
|---|---|
| `engine` | `playwright-chromium`, `chrome-cli` or `libreoffice-docx` |
| `files` | Paths to the PDF, the DOCX and the previews |
| `settings` | Final spacing scale, body size, margins and line height after fitting; `font_resolved` is the font actually installed |
| `pages`, `page_size_pt` | Page count and size |
| `fonts` | Embedded fonts with type (TrueType or Type 3) |
| `link_annotations` | Number of clickable links |
| `last_page_fill` | Fraction of the last page used (multi-page only) |
| `checks` | `page_size_matches_*`, `all_pages_same_size`, `fonts_embedded`, `text_extractable`, `name_first`, `sections_in_order`, `no_em_dashes`, `no_unfilled_gaps`, `fits_target_pages` |
| `warnings` | Human-readable problems to fix |

## Fit-to-page behaviour

When `target_pages` is set and the content runs over, the script tightens in this order:
1. Spacing between sections, entries and bullets.
2. Margins (never below 0.5 in) and line height (never below 1.15).
3. Body size, in 0.5 pt steps down to 10 pt, only with `--allow-shrink`.

If it still doesn't fit, it reports the overflow, and the fix is cutting content.

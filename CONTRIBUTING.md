# Contributing to Human Resume

Thanks for helping. You don't need to be a developer: most useful contributions are corrections and examples, written in plain English.

## Ways to help

- **Regional corrections.** If you hire or job-hunt in a country and our advice is wrong or out of date, open an issue with the "Regional correction" template. Include a source (an official site, a recruiter guide, or your own hiring experience).
- **Bug reports.** If a skill gave a bad result or the PDF export failed, use the "Bug report" template. Paste the request you gave Claude and what came back. Remove personal details first.
- **New themes.** Themes live in `resume-pdf-export/scripts/build_resume.py`. Every theme must stay single-column, keep body text black and at least 10 pt, and pass the exporter's checks.
- **Test cases.** A realistic request plus a short list of what a good result must include. These help keep quality steady as the skills change.
- **Other scripts and languages.** Arabic, Urdu, Japanese, Chinese and Korean output in the PDF export is untested. Sample files and fixes are very welcome.

## Sending a change

1. Fork the repo and make a branch.
2. Make your change. If you edit a skill folder, rebuild its `.skill` file in `dist/` (it's a zip of the folder).
3. For exporter changes, run the example and check that it exits with code `0`:

   ```bash
   python3 resume-pdf-export/scripts/build_resume.py resume-pdf-export/assets/example-resume.json --out-dir out --preview
   ```

4. Add a line to `CHANGELOG.md` under "Unreleased".
5. Open a pull request saying what changed and why.

## Ground rules

- The skills must never invent achievements, numbers, titles or experience.
- Keep advice sourced. New hiring claims go in `human-resume/SOURCES.md`.
- Be kind in issues and reviews.

# How resumes are screened (as of December 2026)

## The short version

- Applicant Tracking Systems (Workday, Greenhouse, Lever, iCIMS, SmartRecruiters, Ashby, Bullhorn, Taleo and others) are mainly databases and workflow tools. Most rejection is done by people triaging large volumes, not by software deleting resumes.
- AI **ranking** is now common: Greenhouse Talent Matching, Lever Talent Fit, LinkedIn Hiring Assistant, Workday's HiredScore features and similar. Vendor documentation says these rank or flag candidates and that humans decide. Greenhouse's documentation says it doesn't auto-advance or auto-reject, and resumes it can't parse go to manual review.
- Hard **knockout questions** are real: work authorization, location, licences, clearances, degrees, required certifications. Those facts must be visible and accurate on the resume and in the form.
- Volume is the real problem. Popular roles get hundreds or thousands of applications within days, inflated by AI-assisted and auto-apply tools. So: apply early, make the top third of page 1 count, and use referrals where possible.
- Recruiters' biggest concern has shifted from "can the ATS read it" to "is this real". Generic, unverifiable resumes are what get passed over.

## What recruiters say (small vendor surveys; treat numbers as indicative)

- In a 2025 interview study of 25 US recruiters (Enhancv), most said their systems don't auto-reject on formatting or content. About half had AI match scores, but many ignored or disabled them. Automated filters were used for hard requirements only. Parsing errors were rare, and recruiters opened the original file when they happened.
- A 2026 Greenhouse survey of about 1,350 recruiters and hiring managers found most worried they may have rejected real candidates whose applications looked fake or AI-generated. Many added extra human interviews or skills checks.
- Surveys report that a majority of hiring managers now use AI somewhere in hiring, including resume screening (Resume Genius, 2026). Using AI and treating its score as decisive are different things.
- AI-ranking tools are under legal scrutiny (Mobley v. Workday age-discrimination case, class certification hearing set for 2027). Their use is widespread.

## Format and parsing

- **Layout:** a single column is the low-risk default. One 2026 test of four parsers found what breaks parsing is reading order, not column count: two-column layouts failed when the sidebar text came first in the text stream. A designed two-column resume is therefore a gamble with portals and fine for direct email.
- **Avoid:** text boxes, tables used for page layout, images, icons, skill bars, and key information in headers or footers. Text inside these is often skipped or scrambled.
- **PDF vs DOCX:** both are accepted by modern ATS. A text-based PDF exported from Word or Docs is fine. One vendor's 2026 scan found .docx files parsed cleanly somewhat more often than PDFs (weak evidence, self-selected sample). When a portal offers either and the layout is simple, both work. Never upload an image or scanned PDF.
- **Fonts and design:** no evidence that standard fonts cause rejection. Readability and consistent structure are what matter.
- **Headings:** standard names (Experience, Education, Skills, Certifications, Projects) help both parsers and people.

## Keywords and tailoring

- Matching is increasingly skill- and meaning-based, not a literal keyword count. Recruiters still filter and search by skills, titles and location, so name real tools and skills explicitly.
- Tailor by reordering and emphasizing true, relevant experience, and by using the posting's terms where accurate (e.g., the exact tool name).
- Copying the job description, or a summary that mirrors it with nothing new, reads as AI-generated and backfires with humans.
- **Hidden text** (white or tiny keywords, prompt-injection lines) is detectable. Research in 2026 found detectors catch it with high precision, and recruiters treat it as fraud. Never do it.

## Myths to correct when users raise them

| Myth | Reality (2026) |
|---|---|
| "Three in four resumes never reach a human because the ATS bins them" | No credible source behind it. Volume and human triage drive rejection; hard knockouts exist |
| "You need a special ATS template or score" | Any clean single-column document with real text parses fine |
| "PDFs break ATS" | Text-based PDFs are accepted by modern systems |
| "Stuff keywords / add white text" | Detected and treated as a red flag |
| "Tailoring means copying the posting" | Use true, relevant terms; mirroring reads as AI |
| "Recruiters spend 6 seconds" | Widely repeated, no recent primary data. The point stands: the top of page 1 must work fast |

## AI-assisted writing and screening

- Hiring managers say they spot AI-written resumes through: generic or unnatural phrasing, repetitive buzzwords, vague claims with no tools or numbers, identical bullet shapes, perfect uniform polish, em dashes, and a mismatch with the LinkedIn profile. Tested detection is much weaker than claimed, but the perception drives decisions.
- The fix is specificity and verifiability, not avoiding AI. See `writing-content.md`.

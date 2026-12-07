# AI-writing check for resumes, CVs and cover letters

Run this check on every resume, CV and cover letter before building the files. Surveys from 2026 show most hiring managers believe they can spot AI-written applications. What they actually react to is generic, unprovable writing (see `screening-and-ats.md`). The target is a page that could only describe this one person.

## How to run it

1. **Optional extra pass:** if a general AI-writing cleanup skill is installed (for example `avoid-ai-writing`, possibly listed with a prefix such as `anthropic-skills:avoid-ai-writing`), load it with the Skill tool and run it as well. Where its general-prose rules conflict with the resume rules below, the resume rules win. Resumes have conventions that ordinary prose doesn't.
2. **Always:** apply the rules in this file.

**When to edit and when only to flag**
- Building, rewriting or tailoring a resume or cover letter: edit the text directly.
- The user asked only for feedback on their own document: point out each issue with a suggested fix, and change nothing until they say so.

**Whose voice**
- Plain and professional by default.
- If the user shares their own writing (an old cover letter, a LinkedIn About section, emails), match how they write.
- Plain is good. Don't polish a plain writer into a corporate one.

## Never touch these during the check

These are facts, not style. If one has a problem, tell the user rather than rewording it:
- Names, job titles, employer names, dates, locations
- Degree, certification and licence names, product and tool names
- Numbers and metrics, links
- Wording taken on purpose from the job posting that is true of the user ("stakeholder management", "cross-functional"). Fine once or twice, not stacked.

## Resume conventions that are not problems

Leave these alone. They are normal in resumes even though they'd be odd in an essay:
- Bullets with no subject ("Built…", "Cut…") and no "I".
- Lists everywhere, and a Skills section made of short noun phrases.
- Bullets that don't connect to each other with transitions.
- Approximate figures ("about 40%", "15+ clients"). These are honest; keep them.
- Groups of three when there really are three things.

## What to fix

**1. Em dashes.** None, anywhere in the resume or letter. Recruiters cite them as a giveaway. Use a comma, semicolon, colon or full stop instead. The short en dash in date ranges ("2023 – Present") is fine.

**2. Inflated verbs.** Flag every use, not only repeats. Swap in a plain verb that says what actually happened:

| Flag | Usually better |
|---|---|
| spearheaded | led, started, set up |
| leveraged, utilized | used |
| orchestrated | ran, organised, coordinated |
| streamlined | simplified, sped up, cut (say what and by how much) |
| fostered, cultivated | built, grew |
| honed | built, improved |
| empowered | trained, let, gave |
| elevated, bolstered | improved, raised, strengthened |
| championed | pushed for, backed, led |
| revolutionized, transformed | rebuilt, replaced, changed (say from what to what) |
| facilitated | ran, hosted, led |
| catalyzed, galvanized | started, rallied |
| navigated | handled, worked through |
| harnessed | used |
| drove (on its own) | keep only when a measured result follows |

One deliberate use is fine if nothing plainer fits.

**3. Self-praise and empty labels.** Cut on sight, or replace with evidence:
- results-driven, results-oriented
- detail-oriented, highly motivated, self-starter
- dynamic, dedicated, hard-working, team player
- passionate (unless tied to something named and real)
- proven track record, strong communication skills
- seasoned professional, visionary, thought leader, go-getter
- "a unique blend of", "at the intersection of"

**4. Buzzwords that sound important and say nothing.** Replace with the specific thing, or cut:
- synergy, game-changer, cutting-edge, robust, seamless
- holistic, impactful, transformative, pivotal, comprehensive
- best-in-class, world-class, ecosystem (as a metaphor), landscape (as a metaphor)
- deep dive, delve, tapestry, testament to
- "in today's fast-paced environment"

**5. Unsupported adjectives.** Words like significant, innovative, effective, exceptional, sophisticated, instrumental and key are flagged whenever the same bullet doesn't back them with a number or a named fact. In a resume, an adjective nobody can check is filler.

**6. Wordy constructions.** "Serves as the point of contact" → "Point of contact for…". "In order to" → "to". "Responsible for", "helped with", "worked on", "involved in", "assisted with" → the actual verb.

**7. Hollow outcomes.** Flag phrases that promise a result but don't name one:
- "resulting in significant growth"
- "improved efficiency"
- "enhanced the customer experience"
- "drove engagement"
- "contributed to the success of"
- "played a key role in"
- "across multiple channels", "with various stakeholders"

**8. Decorative -ing tails.** Endings like ", driving engagement and fostering collaboration" or ", ensuring alignment across teams" tacked on after the real point. Cut them, or turn them into a real result with a number.

**9. Template sameness.** Look at the bullets together:
- most bullets follow one pattern ("Verb X, resulting in Y% increase in Z")
- three or more bullets in a row start with the same verb, or every bullet is the same length
- every role has the same number of bullets regardless of importance
- every bullet ends in "resulting in…" or "leading to…"

Vary order and length by letting each bullet follow its own content: some lead with the result, some with the scope, some are short.

**10. Echoing the job ad.** A summary or bullets that paraphrase the posting with nothing new. Use the posting's terms only where they're true, and add the user's own specifics.

**11. Mismatched voices.** Summary, bullets and cover letter that read like three different writers, or wording that is far more polished than the user's LinkedIn. Even them out toward the user's natural register.

**12. Overuse of bold.** Bold the name, headings and job titles only.

## Cover letters: additional checks

- **Stock openers:** "I am writing to express my interest", "I am excited to apply for", "With X years of experience in…". Open with the specific reason instead: a product, a campaign, a referral, a problem the team has.
- **Stock closers:** "I look forward to the opportunity to contribute", or "Thank you for considering my application" as the only closing idea. End with a direct, specific ask.
- **Flattery:** "your innovative company", "your esteemed organization".
- **Filler confidence:** "I am confident that my skills make me an ideal fit".
- **Repetition:** retelling the resume line by line.
- **Flow:** unlike a resume, a letter should flow. Paragraphs should connect, and "Furthermore" or "Moreover" should be rare.

## How to fix: subtract, don't invent

- **Use only the user's facts.** A sharper bullet needs a real number, tool, client or result. If it's missing, ask the user or leave a visible gap for them, such as `[result? e.g. leads or revenue]`. Never supply one yourself.
- **Don't fake personality.** No invented anecdotes, opinions, confessions ("I'll admit…") or dramatic short fragments added to sound human.
- **Most fixes are cuts.** Drop the adjective, drop the -ing tail, swap the inflated verb for a plain one.
- **Keep what's already human.** Odd specific details, plain wording and the user's own phrasing stay. Clear non-native English doesn't need sanding down; making every line equally smooth is itself what reads as machine-made.
- **Variety comes from content.** Bullets should differ because the work differed, not because sentences were chopped or decorated.

**Examples**
- "Spearheaded a dynamic social media strategy, driving engagement and fostering brand loyalty" → "Rebuilt the Instagram content calendar around weekly Reels; engagement rate went from 1.1% to 3.4% in 6 months" (the user's numbers). Without numbers yet: "Rebuilt the Instagram content calendar around weekly Reels [result? engagement or follower change]".
- "Results-driven marketing professional with a proven track record of delivering impactful campaigns" → "Marketing manager, 8 years in FMCG and fintech; ran paid social budgets up to $40K a month" (the user's facts).
- "I am excited to apply for the Brand Manager role at X" → open with why this company and role, specifically.

## Report to the user

After the check, add a short note of a few lines:
- What changed (e.g., "swapped 6 inflated verbs, removed 3 em dashes, rewrote the summary around your numbers").
- **What needs their input:** any `[gap]` left, and bullets that need a number or result only they know.
- Anything kept on purpose (a job-ad term, a phrase they asked to keep).

Give a line-by-line list only if they ask for it.

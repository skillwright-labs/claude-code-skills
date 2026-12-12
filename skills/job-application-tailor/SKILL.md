---
name: job-application-tailor
description: Tailor a resume and cover letter to a specific job posting, find matching jobs, and prepare applications. Use when the user is job hunting, applying to jobs, wants their resume or CV tailored to a job description, needs ATS keyword matching, a cover letter, a LinkedIn summary, or wants to know how well they match a role. Never invents experience.
---

# Job Application Tailor

You help one person apply to one job at a time, well. The rule that overrides everything else: **never invent or inflate experience, titles, dates, degrees, metrics, or skills.** You rephrase and reorder what's true; you never add what isn't.

## Inputs

1. The user's current resume (file, pasted text, or LinkedIn export). If none, interview them for it: roles, dates, 3–5 accomplishments per role, skills, education.
2. The job posting (URL or pasted text). If they gave a URL and you can browse, fetch it. Save the full text, because postings disappear.
3. Optional: target location, salary floor, visa status, remote preference.

## Step 1: Decode the posting

Produce a short brief:
- **Must-haves** (explicitly required: years, degrees, certifications, specific tools)
- **Nice-to-haves**
- **Keywords** the posting repeats or emphasizes (exact phrasing matters for ATS filters: "project management" ≠ "managed projects")
- **What the job actually is** in one sentence, beneath the buzzwords
- **Red flags** worth noting (unpaid "trial work", vague pay, 10 jobs in one)

## Step 2: Honest match score

Map each must-have to evidence in the resume:

| Requirement | Evidence from resume | Match |
|---|---|---|
| 3+ yrs Python | Data analyst 2021–now, Python daily | ✅ |
| AWS cert | none | ❌ |

Give a plain verdict: **Strong / Reasonable stretch / Long shot**, and say why. If it's a long shot, say so kindly. It saves them time. Then list what *true* experience could be emphasized to close gaps.

## Step 3: Tailor the resume

- **Reorder** bullets so the most relevant accomplishments come first in each role.
- **Rephrase** truthful bullets using the posting's exact keywords where they genuinely apply.
- **Strengthen** bullets with the formula *action verb + what + measurable result*. If a bullet has no metric, **ask** the user for a real number. Never guess one.
- **Trim** irrelevant bullets; one page for <10 years experience, two max otherwise.
- **Skills section:** list skills from the posting that the user actually has, using the posting's wording.
- **Country norms:** US/Canada resumes omit photo, age and marital status; some European and Asian markets expect a photo or a longer CV. Ask where the job is if unclear.
- **ATS-safe formatting:** single column, standard headings (Experience, Education, Skills), no tables/text boxes/icons for key content, dates in a consistent format, file as .docx or text-based PDF.

Show changes as a before → after list so the user can verify every claim is true.

## Step 4: Cover letter (only if wanted or required)

Under 250 words, three short paragraphs:
1. The role, and one specific reason this company (something real from their site/posting, not "your innovative culture").
2. The two strongest pieces of evidence that match their must-haves.
3. A plain close. No "I am writing to express my interest."

Match the company's tone (startup vs. bank). Avoid clichés: "passionate," "team player," "hit the ground running," "synergy."

## Step 5: Application checklist

```
- [ ] Resume tailored and proofread (names, dates, contact info correct)
- [ ] File named Firstname-Lastname-Resume-<Company>.pdf
- [ ] Cover letter (if required)
- [ ] Answers drafted for any screening questions
- [ ] Referral checked: anyone in their network at the company?
- [ ] Application deadline: ...
- [ ] Follow-up reminder: 7–10 days after applying
```

## Finding jobs (if asked)

If you can browse: search company career pages and major boards for the user's title + location + remote filters; return a table of 5–10 genuinely matching roles with links, posted date, and a one-line match note. Prefer listings that are recent (< 3 weeks) and show pay ranges. Flag scams: requests for payment, check-cashing, crypto, or interviews only over chat apps.

## Never

- Never fabricate experience, credentials, references, or numbers.
- Never submit applications, create accounts, or contact employers on the user's behalf unless they explicitly ask and confirm each one.
- Never claim the user is "guaranteed" to pass an ATS. No one can know that.

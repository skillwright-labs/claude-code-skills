---
name: resume-builder
description: Build a strong resume from scratch or rebuild an old one, covering format choice, ATS-friendly layout, achievement bullets with real numbers, skills sections, summaries, career changes, gaps, students with little experience, and export to Word, PDF or LaTeX. Use when someone needs a new resume or CV, wants to fix a weak one, or is writing their first resume. For tailoring an existing resume to one specific posting, see job-application-tailor.
---

# Resume Builder

## Rules

- Only the user's real experience. Never invent jobs, titles, dates, degrees, numbers or skills. Put `[number?]` where a real figure would help and ask for it.
- Interview the user to surface achievements; most people underreport them.
- Keep their identity details accurate (name, contact). Leave out photo, age, marital status and nationality unless the target country expects them (some do, e.g. parts of Europe and Asia; US/UK/Canada do not).

## 1. Intake

Target role(s) and country, current resume or LinkedIn text, every job (title, employer, dates, location), education, certifications, tools, languages, projects/volunteering, and constraints (gap, career change, visa status if relevant).

## 2. Dig for achievements

For each role ask: What were you responsible for? What did you improve, build, save, grow or fix? How big (people, money, users, time)? What would have gone worse without you? Any awards, promotions, top-performer rankings?

Turn answers into bullets: **action verb + what you did + result/scale** ("Reduced invoice errors 40% by building a validation checklist used by 6 accountants"). 3–6 bullets for recent roles, 1–3 for older ones; most relevant and impressive first.

## 3. Structure

1. Name + contact line (city/region, phone, email, LinkedIn, portfolio/GitHub if relevant).
2. **Summary** (optional, 2–3 lines): target role + years/strengths + 1 standout result. Skip clichés ("hard-working team player").
3. **Experience** (reverse chronological) is the default. A hybrid format (skills summary first) can help career changers, but avoid pure functional resumes; recruiters distrust them.
4. **Education** (put first for students/new grads), **Skills** (grouped: Technical, Tools, Languages, with proficiency where useful), and optional Projects, Certifications, Volunteering, Publications.

For other countries, follow the local convention (e.g. German Lebenslauf: tabular, photo optional; Japan: rirekisho format; UK/Ireland CVs are often 2 pages).

Length: 1 page for under ~10 years of experience, 2 pages max for most others; academic CVs and some countries differ.

## 4. ATS-friendly formatting

- Single column, standard headings ("Experience", "Education", "Skills"), real text (not images), common fonts at 10–12 pt, consistent dates ("Mar 2022 – Present").
- Avoid tables, text boxes, headers/footers for key info, and icons replacing words; many parsers drop them.
- Include the exact keywords from target postings where they are true.
- Save as .docx or text-based PDF (check the posting); name it `Firstname-Lastname-Resume.pdf`.

## 5. Special cases

- **Students / first resume**: education, relevant coursework, projects, part-time jobs, clubs, volunteering, with the same action + result bullets.
- **Career change**: lead with transferable results, a targeted summary, relevant projects/courses; reframe past bullets toward the new field's language.
- **Gaps**: list a short honest line if useful (caregiving, study, health, travel, freelance) or simply show years; prepare a one-sentence answer for interviews.
- **Many short jobs / contracting**: group under one heading ("Contract Software Engineer, 2021–2024") with client bullets.

## 6. Output

Deliver the full resume text in clean Markdown with consistent formatting. With file tools available, generate a .docx (python-docx) or LaTeX/PDF on request, then check: no typos, consistent tense (past for old roles, present for current), dates line up, contact info correct.

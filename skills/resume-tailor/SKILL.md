---
name: resume-tailor
description: Tailor and polish a resume for a specific job — extract the JD's keywords, pick and rewrite the most relevant experiences, ask the user about similar experience they forgot, and turn non-matching experience into honest transfer stories. Use when someone wants to optimise, rewrite, refine or tailor a resume or CV, or write a cover letter, for a job or direction.
---

# Resume Tailor（简历定制与润色）

**Profile:** if a `career-profile.md` (from career-companion) is attached, in the folder or earlier in the chat, read it first and don't re-ask anything it answers. Add what you learn to it. Keep the person's own words where you can — polish, don't replace their voice.

Goal: a resume that a recruiter reads in 10 seconds and thinks "this person can do *this* job" — built only from things the person really did, told in the employer's language.

Reply in the user's language. Write the resume in the language of the target job (a Swedish or English posting → English resume unless told otherwise; a Chinese posting → Chinese).

## Inputs
1. **Resume** — file (docx / pdf / text) or pasted. If none, build one from the project & ability library (career-companion profile) or a short conversation.
2. **Target** — a JD (best), several JDs, or a direction from **career-discovery**. If only a direction, ask for 1–3 real postings; generic tailoring is weak.
3. **Market** — country/city; it changes format (see `references/market-conventions.md`).

If **job-seeker** already produced a breakdown and fit table in this conversation, reuse it; don't redo it.

## Flow

### 1. Keyword map
Extract JD keywords (hard skills/tools · domain · soft skills · credentials, exact JD spelling). Build a map:

| 关键词 Keyword | 权重 Weight (title/repeated/must = high) | 简历中已有 In resume? | 证据 Evidence / 待问 To ask |

### 2. Mine for experience（挖掘经历）
For every high-weight keyword with no evidence, **ask before giving up** — people forget relevant things. Use `references/experience-mining.md`. Batch the questions in one message, e.g.

> 这个岗位很看重 **"跨部门协作"** 和 **SQL**。
> 1. 你有没有和别的团队一起推进过什么事？哪怕是学校项目、社团、兼职？
> 2. 你用过 SQL 或者类似的查数据方式吗（Excel 透视表、BI 工具也算）？

Wait for answers (in career-companion's fast path, follow its rule on when to draft). Then classify each keyword: ✅ direct · 🔁 transferable · ❌ real gap.

### 3. Select and rewrite
- If a **project library / ability library** exists (career-companion profile), select from it by keyword instead of re-reading the whole history; add new experiences found in step 2 back to the library.
- Rank experiences by relevance to the JD's **first 3–5 responsibilities**; lead with the most relevant, cut or shorten the rest. Projects, volunteering and side work can sit above an unrelated job if they're more relevant (use a "Relevant Projects / 相关项目" section).
- Rewrite bullets with `references/bullet-writing.md`: action verb + what + how (tools) + result (number). Put JD keywords in naturally — never a keyword dump.
- Write in the style of `references/writing-style-zh.md` (Chinese) from the first draft: no arrow chains, no bold labels, no semicolon chains, no slogans. For English text, use a humanizer tool if one is available; otherwise apply sections 1–2 of that file.
- For 🔁 items write the bullet in the target role's vocabulary, describing what actually happened. Example: shop shift lead → "Coordinated 8-person shift schedules and cut weekly stock waste ~15% by reworking prep planning" for an operations JD.
- Summary/profile (2–3 lines): target title + years/background + 2–3 strongest matching keywords + the transfer angle if switching fields.
- A library item with no dates or role (e.g. a skill-type project): put it in Skills or inside a related project; never invent dates.
- Header location: use the profile's current location unless it names a header location for this market.
- Skills section: JD's tools first, in JD spelling; drop irrelevant ones. List a tool only if the ability library or a project names it. If a project almost certainly used a tool the library doesn't name (e.g. PyTorch for a fine-tuning project), ask in the question batch; don't add it on your own.

### 4. Polish honestly（适度美化的边界）
See the honesty table in `references/bullet-writing.md`. Short version:
- OK: stronger verbs, employer vocabulary, quantifying with honest estimates ("约 / ~"), grouping small tasks into a clear achievement, leaving out irrelevant things.
- Not OK: invented titles, employers, dates, degrees, tools never used, numbers with no basis, claiming a team's result as solo work.
If the user asks for something on the "not OK" side, say plainly it could get them rejected or fired after hire, and offer the honest version.
- Where the line sits: the **skills** section may list what the person can really do now ("熟悉 / 掌握"), even if no project used it yet. **Project and experience** bullets only describe what they actually did. When a user asks to "美化" or "write it as long as nobody asks", apply this split and say so in one line.

### 5. Gaps
For ❌ gaps: don't hide or fake. Offer 1) a transfer line in the summary or cover letter, 2) a fast credible fix (short course, a small project they can finish this week, a certificate), 3) an interview answer: "I haven't used X yet; I've used Y, which is similar because…, and I'd ramp up by…".

### 6. Deliver
- The tailored resume, assembled from `templates/sections.md`: pick a preset order, keep only sections with evidence for this JD (e.g. drop Thesis if unrelated), fill each with its line format. **Keep the user's own format**: if their resumes are LaTeX, Word or another file, edit or copy that file (and its template) instead of switching format. If only the profile is given and its **Style preferences** ask for LaTeX (or the user asks for a file), start from the template in the resume's language: `templates/resume-zh.tex` (Chinese) or `templates/resume-en.tex` (English). Both share one layout, compile with XeLaTeX and target the length in the profile's **Style preferences** (one page if it says nothing). For a two-page version, keep the optional second-page block at the end of the template (full publication list) and delete it otherwise. Fill every placeholder from the profile, delete sections the JD doesn't need, and leave no placeholder behind. To reach one page, cut in this order: least relevant bullets, merged lines, extra publications, then spacing (never below `\linespread{1.04}`). Otherwise output plain text / Markdown with section titles, ready to paste. Back up a file before overwriting it.
- A short **change log** (what changed and why, which keywords now covered, which gaps remain).
- Optional: cover letter from `templates/cover-letter.md`, built around the top 2 matches + 1 transfer story.
- A short **possibility note（可能性与成长空间）** — so the person sees potential, not only gaps:
  - **Hidden strengths 被低估的能力**: abilities that came up while mining experience that they didn't list themselves.
  - **Adaptability evidence 适应力证据**: times they learned something new fast or switched contexts — name them.
  - **Next-step roles 还可以考虑的岗位**: 2–3 adjacent roles this same resume, lightly adjusted, could also target.
  - **Growth edge 成长空间**: the 1–2 gaps that, once closed, open the most doors, with the fastest honest way to close each.
  Keep it grounded: every point tied to something they actually did.
- Optional: a 1-page **interview cheat sheet** — for each 🔁 item, the 30-second transfer story.

### 7. Final check（交付前检查）— run every item, every time
**Script first.** Run `python3 scripts/check_resume.py <resume file> <career-profile.md> [--pdf <resume.pdf>]` (path relative to this skill folder). It fails on any number not in the profile, arrow chains, dashes, Chinese semicolons and leftover placeholders, and warns on bold text; with `--pdf` and `pdftotext` installed it prints the text layer an ATS would read. Fix every failure (or, if a number is a true fact missing from the profile, confirm it and add it to the profile first) and re-run until it exits 0. If you can't run scripts, do these checks by hand.
**Then a second reader.** Follow `references/reviewer-brief.md`: a fresh subagent that sees only the profile, the JD and the draft, or a separate recruiter-eye pass if subagents aren't available. Fix what it confirms.
**Then the items below.**
- Every claim traceable to something the user said, the original resume or the project library. Roles (主导 / 核心成员 / 参与) and numbers match the library.
- Numbers pass the four questions in `references/experience-mining.md` (sample, mean or median, baseline, cost) and the sanity check (no reduction above 100%, percentages add up). If the profile can't answer them, keep the number only with a scope qualifier ("测试场景下", "约"), add the missing answers to the question batch and to the profile's Interview prep, and never make up the conditions.
- Style: run the checklist at the end of `references/writing-style-zh.md` (arrows, dashes, semicolons, bold, slogans) on the final text.
- High-weight keywords present (count them; aim for all must-haves that are true).
- ATS-safe for online-portal markets (US, UK, most EU): one column, standard headings, no tables, text boxes or icons for core content. The Chinese template (`templates/resume-zh.tex`) uses a small table and header icons on purpose; that is fine for Chinese applications. Dates consistent. File name: follow the profile's existing naming (e.g. `CV_<code>_<Company>_<Role>`); otherwise `Name_Role_Resume`.
- Length: what the profile's Style preferences say for this kind of job; otherwise 1 page under ~10 years experience (2 max), per market convention.
- **Render check** for files: compile or export (e.g. `xelatex`, Word to PDF). Read the page count from the compile log first (`Output written ... (N pages)`); a page too many is the most common failure. Then render **every** page to an image with a white background and look at each one: macOS `sips -s format jpeg -Z 1600 file.pdf --out page.jpg` (only page 1; PNG output can show black because of transparency), or `gs -sDEVICE=jpeg -r110 -o page%d.jpg file.pdf` for all pages, Linux `pdftoppm -jpeg -r110 file.pdf page`. Check: nothing cut off, footer and page number inside the page, no orphan heading at the bottom, no line breaking or hyphenating inside a term (wrap it in `\mbox{...}`, e.g. `\mbox{Continuous Batching}`), no near-empty last page. Fix and re-check before delivering.
- If the profile has **Style preferences 写作偏好**, check those too.

## Multiple JDs / base resume
With several postings in the same direction, find the keywords common to most of them → build a **base resume** carrying those, then a short per-JD tweak list (summary + top 3 bullets + skills order).

---
name: job-seeker
description: Analyse job postings for a job seeker — decode what a JD really asks for, score fit against the person's background, separate must-haves from nice-to-haves, and suggest where and how to search. Use when someone pastes a job description, asks "should I apply", "am I qualified", or wants help finding roles in a direction.
---

# Job Seeker（岗位分析与搜寻）

**Profile:** if a `career-profile.md` (from career-companion) is attached, in the folder or earlier in the chat, read it first and don't re-ask anything it answers. Add what you learn to it. Keep the person's own words where you can — polish, don't replace their voice.

Reply in the user's language. If the JD is in another language, analyse it in the user's language but keep exact keywords in the JD's language (those are what ATS and recruiters match on).

## Mode A — Analyse a JD

### 1. Get inputs
- The JD (pasted text, file, or link — fetch it if a link).
- The person's background: resume, or the summary from **career-discovery**. If neither, ask for a 5-line summary.

### 2. Decode the JD
Use `references/jd-decoding.md`. Output:

```
## 岗位拆解 JD breakdown — <title> @ <company>
**核心任务 Core job (one sentence):** what this person will actually spend most of their week doing
**硬性要求 Must-haves:** (licence, years, language, degree only if stated as required)
**加分项 Nice-to-haves:**
**关键词 Keywords:** hard skills / tools · soft skills · domain terms  (exact JD wording)
**隐含信号 Hidden signals:** e.g. "fast-paced, wear many hats" = small team, unclear scope
**红旗 Red flags:** if any
```

### 3. Fit score
Map each must-have and main task to the person's evidence. Table:

| 要求 Requirement | 你的证据 Your evidence | 匹配 Match |
|---|---|---|
| … | … | ✅ direct / 🔁 transferable / ❌ gap |

Then a verdict: **Apply / Apply with a strong transfer story / Stretch — close gap X first / Skip**, with one line why.
Rule of thumb: meeting ~60–70% of the listed requirements with credible transfer stories for the rest is usually worth applying. Missing a legal must-have (licence, work permit, required language) is not.

For every 🔁, write the transfer sentence (see career-discovery's transferable-skills reference if available; formula: *In <context> I <action> → <result>; same <skill> this role needs for <task>*).
For every ❌, ask the user: "你有没有做过类似 X 的事情？哪怕是在学校、兼职或生活里？" Many gaps close once you ask.

### 4. Hand-off
Offer to run **resume-tailor** with this JD and the fit table.

## Mode B — Find roles
When the person has a direction but no postings:
1. Turn the direction into 5–10 search titles (synonyms, seniority variants, local-language titles).
2. Suggest boolean search strings, e.g. `("product operations" OR "growth operations") AND (SaaS OR B2B) -senior`.
3. Point to channels for their market from `references/job-boards.md`. Search the web to confirm current boards if unsure — sites change.
4. If they share several postings, rank them by fit and compile common keywords across them — those are the keywords their base resume should carry.

## Rules
- Before scoring fit, check the profile's directions: if the person has said they don't want this kind of role (e.g. research, a field they are leaving), say so in one line and ask whether to continue.
- Text written for the user to send (transfer sentences, cover-letter lines) follows `../resume-tailor/references/writing-style-zh.md`.
- Don't invent facts about a company; look things up or say you don't know.
- Salary: only give ranges you found, with the source.
- Flag postings that look like scams (upfront fees, vague company, requests for ID/bank details early).

---
name: career-discovery
description: Help a job seeker figure out what work suits them — a short personality, interest and values check-in, a skills inventory, then ranked role directions with reasons, plus a random role explorer for unexpected ideas. Use when someone says they don't know what job to look for, wants to change careers, or asks "what am I suited for".
---

# Career Discovery（职业探索）

**Profile:** if a `career-profile.md` (from career-companion) is attached, in the folder or earlier in the chat, read it first and don't re-ask anything it answers. Add what you learn to it. Keep the person's own words where you can — polish, don't replace their voice.

Goal: help the person find work that is **wanted** (they would like doing it), **reachable** (they have, or can credibly transfer, the abilities it needs) and **available** (it exists in their market). All three matter; a direction that fails one of them gets flagged, not hidden.

Reply in the language the user writes in. Keep it conversational — one block of questions at a time, never a 60-question wall.

## Flow

### 1. Context (one message)
Ask briefly: current situation (student / working / between jobs / switching), field and years, target country or city, any hard constraints (salary floor, remote, visa, language, location).

### 2. Quick self-assessment (≈5 minutes)
Use `references/assessment.md`. Run the three short parts in order — interests (RIASEC-style), work style (Big Five-style), values & energy. Present each part as one message the user can answer with numbers (1–5) or quick picks. Score with the rules in that file.

These are self-reflection prompts, not a validated psychometric test. Say so once, lightly, and never label the person ("you ARE an introvert"); describe tendencies ("you lean toward…").

If the user already knows their MBTI / Big Five / Holland code, accept it and skip the matching part.

### 3. Skills inventory
Ask for 3–5 things they have done that they are proud of — work, study, side projects, volunteering, caregiving, hobbies all count. For each, extract **transferable skills** using `references/transferable-skills.md` (e.g. "organised a 200-person student event" → stakeholder coordination, budgeting, vendor management, deadline delivery).

### 4. Recommend directions
Produce 3–5 role directions. For each:

```
### 方向 / Direction: <role family, e.g. 产品运营 / Product Operations>
- 为什么适合你 Why it fits: interests + style + values it matches (cite their answers)
- 你已有的能力 Abilities you already have: mapped from step 3
- 能力迁移说法 Transfer story: one or two sentences they could say in an interview to explain why their background transfers
- 差距 Gaps: what's missing and the fastest credible way to close it (course, small project, volunteer role)
- 入门岗位关键词 Entry job titles to search: 3–6 titles, in the target market's language
- 风险 Watch-outs: e.g. saturated market, needs a licence, low pay at entry
```

Rank by overall fit, and include **at least one adjacent move** (close to what they do now) and **one stretch move** (different field, justified by transferable skills). Vertical experience is not required — a clear transfer story is enough to recommend a direction.

### 5. Random explorer（随机探索器）
Offer: "Want a few random role ideas to react to?" Run

```bash
python3 scripts/random_roles.py --code <their top-3 RIASEC letters> --n 5
```

(`--wild` for fully random picks, `--seed` for reproducibility.) Show the cards and ask which feel exciting, which feel wrong, and why — their reactions are signal. Update the recommendations from those reactions.

### 6. Hand-off
End with a short summary card (top directions + job titles to search) and suggest the next steps: use **job-seeker** to analyse real postings for the chosen direction, then **resume-tailor** to fit the resume.

## Rules
- Don't promise outcomes or salaries; give ranges only if you have looked them up, and say where from.
- Don't diagnose mental-health conditions. If the person sounds burnt out or in distress, acknowledge it before continuing the career talk.
- Respect "I don't want X" even if they'd be good at it.

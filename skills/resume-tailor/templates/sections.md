# Resume section blocks（简历分区积木）

No fixed template. A resume = the sections this job needs, in the order that sells best, filled from the project & ability library. Output format follows resume-tailor SKILL.md step 6: the user's own file format first, `resume-zh.tex` when the profile asks for LaTeX, plain text / Markdown otherwise. The preset order below overrides the section order in any template.

## How to assemble
1. Pick a **preset order** (below).
2. For each section in the catalog, apply its **Keep when / Drop when** rule for *this* JD. A section with no evidence for this job is dropped, not padded.
3. Fill using the section's **line format**. Titles in the resume's language (EN or 中文 column).
4. Tell the user in the change log which sections were dropped and why (one line).

## Presets（预设顺序）
| Preset | Use when | Order |
|---|---|---|
| Chronological 时间型 | same field, steady history | Header · Profile · Experience · Projects* · Education · Skills · extras |
| Hybrid 混合型 | career change, gaps, thin experience | Header · Profile · Core skills · Relevant projects · Experience · Education · extras |
| Graduate 应届/校招 | student or < 2 years | Header · Education · Internships · Projects · Campus/leadership · Skills · Awards |
| Research 学术/研究 | research, PhD, R&D roles | Header · Profile · Education · Research/thesis · Publications · Experience · Skills |

No paid job yet (e.g. a PhD going to industry): treat research and projects as Experience, titled 研究经历 / 项目经历 (Research / Projects), and lead with the section that best proves the JD. Default titles for template placeholders: Profile = 个人简介 (research roles 研究概述), Experience = 项目经历 or 研究经历.

`*` = only if it adds something the jobs don't show.

## Section catalog（分区目录）

| Key | EN title | 中文标题 | Keep when | Drop when | Line format |
|---|---|---|---|---|---|
| header | — | — | always | — | `Name` / `Target title · City · email · phone · link` (+ work permit / languages if relevant) |
| profile | Profile | 个人简介 / 自我评价 | always (EN: top; 中文: top or end) | — | 2–3 lines: target title + background + 2–3 JD keywords + transfer angle |
| core_skills | Core Skills | 核心能力 | hybrid preset, or JD lists many skills | chronological with a full skills section | one line: `keyword · keyword · keyword` (JD spelling) |
| experience | Experience | 工作经历 | any paid work | — | `Title — Company, City · MM/YYYY–MM/YYYY` + 2–5 bullets (fewer for unrelated roles) |
| internships | Internships | 实习经历 | graduate preset | experienced hires (merge into experience) | same as experience |
| projects | Relevant Projects | 项目经历 | project proves a JD keyword the jobs don't | nothing JD-relevant | `Project — role · MM/YYYY` + 1–3 bullets + link if any |
| education | Education | 教育背景 | always | — | `Degree, Major — School · YYYY–YYYY` (+ GPA/rank only if strong, relevant courses only if they prove a keyword) |
| thesis | Thesis / Research | 毕业论文 / 研究经历 | topic or method matches the JD (e.g. data analysis, the industry) | unrelated topic → **drop the section** (at most a few words inside Education if the degree is recent) | `标题：方法，发现` / `Title: method, finding`, 1–2 lines |
| publications | Publications | 发表成果 | research/academic roles; for others, only first-author papers that prove a JD keyword | unrelated to the job | citation style, newest first; research roles add one line with the total count. Which papers: follow the profile's Style preferences |
| certifications | Certifications | 证书 | cert named or implied by JD | irrelevant certs | `Name — issuer · year` |
| skills | Skills | 技能 | always | — | `Tools:` JD tools first · `Languages:` with levels · `Other:` |
| languages | Languages | 语言能力 | multilingual job / non-native market (e.g. Nordics) | if already in skills line | `Language (level, e.g. C1 / B1 / 母语)` |
| leadership | Leadership & Volunteering | 校园/社会实践 | proves a JD soft skill (leading, organising, community) | nothing relevant | same as experience, 1–2 bullets |
| patents | Patents | 专利 | JD names patents, or R&D roles | otherwise (or one clause in Additional) | `Number Title (granted / published), role` |
| additional | Additional | 其他 | small items that don't earn a section (mentoring, teaching, talks, patents) | nothing left | one or two plain sentences |
| awards | Awards | 获奖经历 | competitive, recent or relevant | minor or > 5 years old (experienced hires) | `Award — level/rank · year` |
| portfolio | Portfolio / Links | 作品集 | design, content, dev, data roles | no real work to show | URLs only |
| interests | Interests | 兴趣爱好 | adds culture fit or proves a skill (Nordics/UK often like one line) | generic ("reading, travel") | one short line |

## Fill rules
- Every line comes from the **project library** or **ability library** (or the original resume). No new facts.
- Bullets: verb + what + how + result (see `../references/bullet-writing.md`).
- Section order inside the preset can change if one section is clearly the strongest proof for this JD — lead with the strongest.
- Length budget: 1 page under ~10 years' experience (2 max); cut bullets from the least relevant section first.
- ATS: one column, plain headings exactly as in the title columns, consistent dates.

## Example — dropping a section
JD: Customer Success (SaaS). Library has a thesis on medieval literature, a tutoring project, a retail job.
→ Hybrid preset. **Thesis dropped** (topic unrelated; Education keeps just the degree line). Tutoring becomes the lead project (onboarding, retention). Retail bullets reframed toward customer handling. Change log: "Dropped Thesis — not relevant to this role; degree still listed under Education."

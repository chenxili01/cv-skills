# career-canvas

**One career profile, a tailored resume for every job.**

[中文说明](README.zh-CN.md) · MIT License · Skills for Claude (Claude Code and claude.ai)

career-canvas is a set of four Claude skills for job seekers. You tell your story once. The skills keep it in a single Markdown file, your *career profile*. For every job description you bring, they pick the experiences that matter, ask only about what's missing, and write a one-page resume in your own voice. Every line can be traced back to something you actually did.

The skills grew out of a real, bilingual (Chinese and English) job search across several kinds of roles. Most of the rules here came from mistakes that showed up during that search, and the workflow is tested by giving a fresh Claude session nothing but a profile and a JD.

## What's inside

| Skill | What it does | Use it when |
|---|---|---|
| **career-companion** | Entry point. Keeps your profile, runs the fast path from JD to resume, keeps you moving, turns gaps into learning plans | "Here's my profile and a JD", "Where do I start?", coming back to continue |
| **career-discovery** | Short interest, work-style and values check-in, skills inventory, ranked directions, a random role explorer | "I don't know what job to look for", changing careers |
| **job-seeker** | Decodes a JD (must-haves, keywords, hidden signals), scores your fit, suggests where to search | "Should I apply?", "Am I qualified?" |
| **resume-tailor** | Keyword map, experience mining, rewriting, honest polishing, LaTeX templates, a final check before delivery | "Tailor my resume for this job" |

```mermaid
flowchart LR
    P[("career-profile.md<br/>project library<br/>ability library<br/>style preferences")]
    U([You]) -->|"profile + JD"| C[career-companion]
    C <-->|reads and updates| P
    C -->|"no direction yet"| D[career-discovery]
    C -->|"parse the JD"| J[job-seeker]
    C -->|"write the resume"| R[resume-tailor]
    D --> P
    J --> R
    R -->|"resume.tex / .pdf<br/>+ change log"| U
```

## How it works

### 1. The profile is the single source of truth

You build the profile once, from old resumes, cover letters or a conversation. It holds facts, not resume wording:

- a **project library**: one entry per experience with context, what *you* did, tools, results, and the agreed way to describe your role
- an **ability library**: each ability points to the projects that prove it, plus the keywords and synonyms a JD might use
- your **own words**, **style preferences**, **resume versions**, **interview prep** and **open questions**

```mermaid
flowchart LR
    JD["JD keyword<br/>e.g. 'data analysis'"] --> A["Ability library<br/>Data analysis · solid"]
    A --> P1["Project P2<br/>weekly sales dashboard"]
    A --> P2["Project P4<br/>..."]
    P1 --> B["Resume bullet<br/>written for this JD"]
```

When you correct a fact ("I led it, I didn't build it alone"), the profile changes once and the skills list every resume file that still carries the old wording. When you answer "no, I haven't done that", it goes on a *confirmed not done* list and is never asked again.

### 2. The fast path: from JD to resume in one round of questions

```mermaid
sequenceDiagram
    actor You
    participant CC as career-companion
    participant RT as resume-tailor
    You->>CC: career-profile.md + job description
    CC->>CC: extract must-haves and keywords
    CC->>CC: match keywords to abilities and projects
    CC->>You: one batch of at most 5 questions
    You->>CC: answers
    CC->>RT: selected projects + answers
    RT->>RT: draft from the template, in your voice
    RT->>RT: final check
    RT->>You: resume + short change log
    CC->>CC: update profile (answers, versions, applications)
```

### 3. A final check before anything is delivered

```mermaid
flowchart TD
    S[Draft] --> K{check_resume.py<br/>every number in the profile?<br/>no arrows, dashes, semicolons,<br/>placeholders}
    K -->|fail| S
    K -->|pass| V{Second reader<br/>fresh subagent sees only<br/>profile + JD + draft}
    V -->|issues| S
    V -->|ok| N{Numbers pass the four questions?<br/>sample, mean or median, baseline, cost}
    N -->|"can't answer"| Q[Keep only with a qualifier,<br/>add to questions and interview prep]
    N -->|yes| W
    Q --> W{Style checklist<br/>no arrow chains, bold labels,<br/>semicolon chains, slogans}
    W -->|no| S
    W -->|yes| L{Compile and render every page<br/>page count, footer, nothing cut off}
    L -->|no| S
    L -->|yes| D[Deliver with change log]
```

## Principles

- **Checks in code, not only in instructions.** `check_resume.py` fails the resume if any number is missing from the profile or a style rule is broken, so a careless model can't slip through. A second reader with fresh context then looks for unsupported claims, missing must-haves and echoed JD wording.
- **Real over impressive.** Skills may list what you can do today. Projects only describe what you did. Team results are not written as solo work, and numbers need a source.
- **Ask before giving up.** People forget relevant experience. The skills ask one short batch of questions before calling something a gap.
- **Numbers that survive an interview.** Technical and research interviewers ask how a number was measured, so the skills ask first: how many samples, mean or median, compared with what, at what cost.
- **Your voice, not a chatbot's.** A Chinese writing guide (`writing-style-zh.md`) removes common AI tells: arrow chains, bold labels, semicolon chains, "不是……而是……", buzzwords. English text can go through any humanizer you use.
- **Your format.** If you keep resumes in LaTeX or Word, the skills edit those files. Two LaTeX templates (Chinese and English, same layout, one page by default, optional second page for a full publication list) are included.

## Install

### Claude Code

Copy the skill folders into your skills directory:

```bash
git clone https://github.com/chenxili01/career-canvas.git
cp -R career-canvas/skills/* ~/.claude/skills/        # all projects
# or: cp -R career-canvas/skills/* .claude/skills/   # this project only
```

Start a new session and ask, for example: *"Here is my resume, help me build a career profile."*

### claude.ai

Zip each folder under `skills/` and upload it as a custom skill in your settings. Upload all four: career-companion hands work to the other three.

### Requirements for PDF output

The LaTeX templates compile with XeLaTeX (TeX Live or MacTeX) and fall back to free fonts when the preferred ones are missing. Without LaTeX, the skills write plain-text or Markdown resumes.

## Quick start

1. **Build your profile.** Give Claude your old resumes (any language, any format) and say *"build my career profile"*. Answer the follow-up questions. You get a `career-profile.md`; [examples/career-profile.example.md](examples/career-profile.example.md) shows the shape.
2. **Bring a job.** *"Here's my career-profile.md and this JD, make a resume."* Answer the one batch of questions.
3. **Keep the profile current.** Corrections, new projects and interview answers go back into the profile, so the next resume starts from better facts.

## Repository layout

```
skills/
  career-companion/   entry point, fast path, profile template, learning plans
  career-discovery/   assessment, transferable skills, random role explorer (Python)
  job-seeker/         JD decoding, job boards
  resume-tailor/      bullet writing, experience mining, market conventions,
                      Chinese writing style, reviewer brief, section catalog,
                      LaTeX templates, scripts/check_resume.py
examples/
  career-profile.example.md   a fictional profile to copy from
```

## Contributing

You are welcome to use, fork and improve these skills. Useful contributions:

- **Test reports.** Give a fresh session only a profile and a JD, and note every place where the instructions were unclear or forced a guess. That is how most rules here were found.
- **Market conventions** for countries not covered yet.
- **Writing-style guides** for other languages, in the format of `writing-style-zh.md`.
- **Templates** in other layouts or formats.

Open an issue or a pull request. Please don't include real personal data in examples.

## License

[MIT](LICENSE)

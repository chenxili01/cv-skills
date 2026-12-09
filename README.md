# career-canvas

**Tell your story once. Get a tailored, honest resume for every job.**

![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![Claude Skills](https://img.shields.io/badge/Claude-skills-orange) ![中文 / English](https://img.shields.io/badge/lang-中文%20%2F%20English-green)

[中文说明](README.zh-CN.md)

Four Claude skills for job seekers. Your experience lives in one Markdown file, your *career profile*. Give Claude that file and a job description, and you get a one-page resume written in your voice, where every line traces back to something you actually did.

```mermaid
flowchart LR
    A["career-profile.md"] --> C["Claude + career-canvas"]
    B["Job description"] --> C
    C --> D["Tailored resume<br/>+ short change log"]
```

## Quick start

**1. Install** (Claude Code)

```bash
git clone https://github.com/chenxili01/career-canvas.git
cp -R career-canvas/skills/* ~/.claude/skills/
```

On claude.ai, zip each folder in `skills/` and upload all four as custom skills.

**2. Build your profile once**

> "Here are my old resumes. Build my career profile."

Answer a few follow-up questions. You get `career-profile.md` ([example](examples/career-profile.example.md)).

**3. Bring a job**

> "Here's my career-profile.md and this JD. Make a resume."

You answer at most one batch of five questions, then get the resume.

## Why it's different

- **Honest by design.** The skills section can list what you can do today. Project bullets only state what you did. Team results stay team results.
- **Checked by code, not just instructions.** `check_resume.py` rejects any number that isn't in your profile, plus arrow chains, dash chains and leftover placeholders. A fresh-context reviewer then looks for overclaims and missing must-haves.
- **Numbers that survive interviews.** Before a number goes in, the skills ask four things: how many samples, mean or median, compared with what, at what cost.
- **Sounds like you.** A detailed Chinese anti-AI writing guide is built in. Bullets give the conclusion and one key number, not a test report.
- **Your format.** LaTeX templates in Chinese and English share one layout. One page by default, with an optional second page for a full publication list.
- **Gets better with use.** Corrections, new projects and "I haven't done that" answers go back into the profile, so each resume starts from better facts.

## The four skills

| Skill | Use it for |
|---|---|
| **career-companion** | The entry point. Keeps your profile, takes you from JD to resume, keeps you moving |
| **resume-tailor** | Keyword map, experience mining, rewriting, templates, final check |
| **job-seeker** | Decoding a JD, scoring fit, where to search |
| **career-discovery** | Finding a direction: short self-assessment, ranked roles, random role explorer |

<details>
<summary><b>What happens behind "make a resume"</b></summary>

1. Pull must-haves and keywords from the JD.
2. Match them to your ability library, then to the projects that prove each ability.
3. Ask one batch of questions, at most five, about gaps you could fill.
4. Draft from the template in your voice, following your style preferences.
5. Final check: `check_resume.py`, then a second reader, then compile and look at every page.
6. Deliver with a short change log, and update the profile.

</details>

<details>
<summary><b>Repository layout</b></summary>

```
skills/
  career-companion/   entry point, profile template, learning plans
  resume-tailor/      writing guides, reviewer brief, LaTeX templates,
                      scripts/check_resume.py
  job-seeker/         JD decoding, job boards
  career-discovery/   assessment, random role explorer
examples/
  career-profile.example.md
```

PDF output needs XeLaTeX (TeX Live or MacTeX). Without it, you get plain-text or Markdown resumes.

</details>

## Contributing

Use it, fork it, improve it. The most useful contributions are:

- **Test reports.** Give a fresh session only a profile and a JD, and note every instruction that forced a guess.
- **Market conventions** for more countries.
- **Writing guides** for more languages.
- **Templates.**

Please keep real personal data out of examples.

## License

[MIT](LICENSE)

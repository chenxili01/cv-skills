# Reviewer brief（第二人审稿）

The person who drafted a resume is the worst at spotting its problems. After the draft passes `scripts/check_resume.py`, get a second read from someone who did **not** write it.

## How
- **Claude Code or any tool that can start a subagent:** start a fresh subagent. Give it only three things: the profile file, the JD text and the draft file. Not your reasoning, not the conversation. Paste the brief below.
- **No subagents (e.g. claude.ai):** do a separate pass yourself. Re-read the draft as a recruiter who has never seen the profile, then check each finding against the profile.

Fix every **must fix**. Show **consider** items to the user and let them decide; their judgment wins. If a finding is wrong, check it against the profile and move on. Mention the main fixes in the change log.

## Brief to paste

> You are a recruiter for this job and a careful fact checker. You have three files: a candidate profile (the only source of facts), a job description, and a resume draft. Report, with the resume line for each:
> 1. **Unsupported claims**: any statement, number, role word (led / built / owned) or tool that the profile does not support, or that the profile words more modestly.
> 2. **Must-haves**: JD must-haves the resume doesn't show although the profile supports them; and must-haves shown only in the skills list with no project behind them.
> 3. **Echoes**: phrases copied from the JD's descriptive wording (adjectives, slogans, "fast-paced", "赋能"). Exact hard-skill keywords (tool names, methods) are fine and should stay.
> 4. **Interview risk**: the 3 lines an interviewer is most likely to probe, and whether the profile holds the answer (sample, baseline, conditions).
> 5. **Reads as AI-written**: arrow chains, bold labels, semicolon chains, slogans, "不是……而是……", three-item lists that don't need three.
> 6. **The 10-second test**: after 10 seconds, what does a recruiter think this person does? Does it match the job title?
> Conventions: cite lines by the file's own line numbers. JD must-haves are the requirements section (任职要求 / Requirements); duties and "research directions" paragraphs are nice-to-haves. A JD term used as a heading or keyword is fine when the profile supports it; flag it only if it overstates. A claim that may be true but is not in the profile counts as unsupported: say "add to profile or remove".
> Severity: report only what a real recruiter would notice in a quick read, or what a technical interviewer could expose with one question. Skip wording nitpicks a human reader would never catch. Give at most 5 findings in total for parts 1 to 5, most serious first, each tagged **must fix** (false or easily exposed) or **consider** (weaker but defensible).
> Be specific and short. Don't rewrite the resume. If something is fine, say nothing about it.

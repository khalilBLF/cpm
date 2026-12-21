<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/hero-dark.svg">
    <img alt="Claude P: the prompt engineer that understands before it writes. 4 modes, 5 quality gates, 14 prompt laws, 3 of 3 blind wins against plain Claude, 6 of 8 against v2.0." src="docs/assets/hero-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/version-3.0-257de0">
  <img alt="claude.ai skill" src="https://img.shields.io/badge/claude.ai-skill-257de0">
  <img alt="Claude Opus 5.6 and Sonnet 5.6" src="https://img.shields.io/badge/Opus%20%26%20Sonnet-5.6-257de0">
  <img alt="Blind tests" src="https://img.shields.io/badge/blind%20tests-6%2F8%20vs%20v2.0-008a17">
  <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-57606a"></a>
</p>

<p align="center">
  <a href="#install-in-30-seconds">Install</a> ·
  <a href="#why-claude-p">Why</a> ·
  <a href="#what-you-get">What you get</a> ·
  <a href="#measured-not-promised">Numbers</a> ·
  <a href="#works-with-claude-code-max">Claude Code Max</a> ·
  <a href="README.ar.md">العربية</a>
</p>

---

**Claude P is the thinking half of a two-Claude workflow.** In claude.ai it questions your idea, settles every decision, researches what moves, and only then writes the prompt. [Claude Code Max](https://github.com/khalilBLF/ccm) is the building half in Claude Code. Claude P writes, improves and grades prompts for Claude Code first, then for system prompts and agents, and for image, video, voice and music generators.

## Install in 30 seconds

**claude.ai (web or phone app):** download [`dist/claude-p-v3.0.zip`](dist/claude-p-v3.0.zip), then upload it under Customize → Skills. Turn on code execution so the prompt linter can run.

**Claude Code:** copy the `prompt-p/` folder into your skills folder (`~/.claude/skills/prompt-p/`).

Then just ask: *"write me a Claude Code prompt for this feature"*, *"improve this prompt"*, *"grade this prompt"*, *"Midjourney prompt for my product"*, or *"اكتب لي برومبت"*.

## Why Claude P

Most bad prompts are not badly written: they encode a misunderstanding precisely. Claude P is built against the three ways that happens.

| The failure | What Claude P does about it |
|---|---|
| **The prompt guesses what you meant** | Gate 1 lists every unknown, sorts it into blocking or defaultable, and asks all blocking questions in as few rounds as possible. Nothing is written before you approve the plan. |
| **The receiver fills gaps on its own** | 14 laws: outcome first, scope and non-goals, decisions stated as decisions, a named check for every requirement, a stop rule, honest NOT_RUN reporting. |
| **Confident facts that are out of date** | Moving facts (models, prices, API fields, platform limits) are researched in the chat, including the last few weeks, and written in as requirements. What cannot be verified is marked to verify. |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/pipeline-dark.svg">
    <img alt="Five gates: Understand, Plan, Write, Self-check, Deliver." src="docs/assets/pipeline-light.svg" width="100%">
  </picture>
</p>

## What you get

| | |
|---|---|
| **Four modes** | WRITE from an idea, IMPROVE a prompt you paste, GRADE it out of 100, and FOLLOW-UP: read a Claude Code delivery report as claims, check it, and write the next prompt. |
| **Claude Code first** | A build-prompt skeleton, a model/effort/Ultracode table checked against the Claude Code docs for Opus 5.6 and Sonnet 5.6, cloud-session realities (Docker, Chrome, Postgres, network allowlist), auto-deploy branch safety and a failure catalog. |
| **Beyond code** | System prompts and agents (tool descriptions, prompt caching, injection guards, money rules), and image, video, voice and music prompts with each vendor's current rules. |
| **A prompt linter** | `scripts/lint_prompt.py` catches leaked secrets (Anthropic, OpenAI, Stripe, Supabase, GitHub, Google, AWS keys), unfilled placeholders, references to a chat the receiver never saw, outdated phrases, missing sections, in English and Arabic. |
| **Honest grading** | Three rubrics, hard-fail caps, a quote for every flaw, partial credit, and the score you can expect after the fixes. |
| **Any language** | The prompt follows your language or the target's best default; you can talk to it in Arabic, French or English. |

## Measured, not promised

Every version was tested blind: the same request answered by two versions, scored by an independent judge who checked facts against official docs and never knew which version was which.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/growth-dark.svg">
    <img alt="Blind wins by version: v1.0 beat plain Claude 3 of 3; v2.0 beat v1.0 5 of 5; v3.0 beat v2.0 6 of 8 with 1 tie." src="docs/assets/growth-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/results-dark.svg">
    <img alt="v3.0 vs v2.0 scores: Hermes system prompt 91 vs 79, product video 86 vs 67, product image 85 vs 77, grading 84 vs 78, Suno music 83 vs 80, Claude Code build 88 vs 86, small fix 85 vs 86, improving a phase prompt 81 vs 88." src="docs/assets/results-light.svg" width="100%">
  </picture>
</p>

Each case ran once per version, so a gap of a point or two is close to noise. The one loss came from the older version researching the host's database settings in more depth; v3.0 now verifies such facts in the chat before writing.

## Works with Claude Code Max

Claude P writes the first line Claude Code Max expects (`/ccm:ccm FEATURE — …`), gives it the product, the decisions and the acceptance, and does not repeat its machinery. Older installs named Claude X (`/cx:cx`) or ultron-max keep working.

## FAQ

**Is it current with Claude Opus 5.6 and Sonnet 5.6?** Yes. 3.0 covers their Claude Code aliases, the `medium` default effort, thinking that cannot be turned off, Sonnet 5.6's cost in Claude Code, and Anthropic's tested prompt lines for each known behavior.

**Will it ask me a lot of questions?** Only blocking ones, in as few rounds as possible, with a recommended option first. Say "write it directly" and it states its assumptions in one line instead.

**Does it run my prompt?** No. It says what it checked and never claims a prompt it has not run will work.

**Is it free?** Yes, MIT licensed.

<sub>Claude P is an independent project, not made or endorsed by Anthropic. Claude and Claude Code are trademarks of Anthropic.</sub>

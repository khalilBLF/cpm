# Claude Code Max (ccm): what it does, and how to write prompts that use it

Claude Code Max (skill and plugin `ccm`, version 10.1 as of 2026-12-21; earlier names: Claude X / `cx`, ultron-max) is the user's own harness for Claude Code. It turns a request into a verified build: it plans a contract of features, codes in vertical slices, proves each feature in a real browser or over HTTP, and refuses to call unverified work done. Source: github.com/khalilBLF/ccm. If what you read here conflicts with the installed version, the installed version wins.

The rule for prompts: **give Claude Code Max the product, the decisions and the acceptance; do not re-describe its machinery.** It already knows how to plan, test, verify and report. Repeating its internals wastes the receiver's context and can contradict a newer version. Name a Claude Code Max tool only when you need a specific piece of evidence that its default flow would not produce.

## How to invoke it
- First line of the prompt: `/ccm:ccm <MODE> — <phase>: <outcome>`. The skill can also trigger on its own from the request, but the explicit line is reliable and picks the mode.
- Plugin skills are always `/plugin:skill`. Older installs keep working under their own names: `/cx:cx <MODE>` (Claude X) or `/ultron-max:ultron-max <MODE>`. If you do not know which one is installed, ask once and record it in the ledger.
- Modes: BUILD (new project or major subsystem; say LITE for one-purpose/MVP, FULL for accounts, data, money, multi-user), FEATURE (existing codebase), FIX (bug that survived a first attempt), REFACTOR (behavior-preserving change, upgrade, migration), AUDIT (read-only review: security, performance, accessibility, launch readiness), SHIP (deploy; only when the user asks), RESUME (continue after a new session or compaction).
- Not for one-line edits, text or color tweaks, conceptual questions, throwaway scripts. For those, write a plain short prompt without the invocation.

## What Claude Code Max already does (so the prompt does not need to say it)
- Starts with status (features, last verdicts, git state, HANDOFF.md) and checks which tools can run on the machine.
- Routes the task to 1-3 of about 100 domain playbooks (web, mobile, embedded/IoT, games, AI/LLM apps, data, DevOps, security, Arabic/RTL, e-commerce, payments...) and runs that domain's bug probes on the code.
- Installs its harness into the project on first code change (tools in `.claude/ultron/`, hooks, subagents) and tells the user in one line.
- BUILD: writes SPEC.md and features.json (the acceptance contract: user-visible features with executable steps), reviews the contract as a skeptic, then loops feature by feature: code, gate (typecheck, lint, tests, build), acceptance flow, smoke run, then marks the feature verified with evidence.
- Verdicts are PASS, FAIL or NOT_RUN(reason). NOT_RUN is never reported as passed.
- Iron laws: evidence before claims; features are contracts; the app must really run (browser flows, smoke with screenshots); runtime errors fail; versions from the install, not memory; never weaken tests; preserve the user's work; no secrets read or printed; destructive and outward actions (deploy, publish, history rewrites, DB drops) need the user; packages checked before install.
- Decides cheap-to-reverse things alone and logs them in DECISIONS.md; asks at most one question per project, only when a wrong guess forces a rebuild.
- Uses subagents: ultron-qa (black-box tester, FULL builds), ultron-reviewer (diff review for auth, payments, schema), ultron-scout (cheap wide searches), plus read-only specialists.
- Saves tokens: squeezed command output, outlines instead of large files, PROGRESS.md and HANDOFF.md for resuming.
- Ends with a fixed delivery message in the user's language: what was built, features verified x/y, checks with verdicts, decisions taken alone, NOT_RUN with reasons, remaining risks, how to run.

## What the prompt must still give it
1. **The product truth:** goal, users, market (Algeria first: DZD as integers, cash on delivery, Arabic RTL default plus French and English where relevant), and the main path that must work before anything else.
2. **Settled decisions:** stack choices already made, branch, design document that is frozen, what stays closed (for example signup), naming. Claude Code Max will otherwise decide them itself and log them, which is fine only for cheap choices.
3. **Acceptance in the user's words:** the behaviors that must be proven, including negative ones (invalid input creates nothing, another merchant's data returns 404, double click creates one order). Claude Code Max turns them into features.json steps; you do not need its step syntax unless you want exact steps.
4. **Scope by priority and non-goals.**
5. **Environment limits it cannot know:** no API keys yet (use fake transports; live checks NOT_RUN), hosts the network allowlist blocks, the user cannot open localhost, which host the app deploys to, whether commits and pushes are wanted.
6. **Extra evidence you need beyond its default:** a measured number (cost per request, time to first product, bundle size), screenshots at phone width in RTL and dark mode, a simulation, a specific review (e.g. SSRF review of an importer), a mutation check on money logic.
7. **Delivery additions:** the numbers you asked for, and "what I must do" as steps (keys to set, dashboards to open), in addition to its standard message; the whole delivery at most 10 lines.

## Useful commands the user can run in a Claude Code session
`/ccm:status` (state of the project) · `/ccm:verify` (re-prove everything now) · `/ccm:doctor` (what can run on this machine) · `/ccm:route <task>` (which domain playbooks apply) · `/ccm:probe` (known traps already in the code) · `/ccm:mutate` (are the tests strong enough on the changed lines) · `/ccm:pr` (pull-request body from the evidence).
Suggest one when it is the cheapest way to get an answer, instead of writing a whole prompt. Claude X installs use `/cx:` for the same commands; with ultron-max the prefix is `/ultron-max:` and only status, verify, doctor and pr exist (route, probe and mutate came with version 10).

## Setup facts that affect prompts
- For cloud sessions the plugin is added to the claude.ai account (Customize, Plugins, upload), then a new session is started. Plugins installed on a computer do not reach the cloud.
- Running Claude Code Max's init once per repository (and committing it) makes its hooks work in every later single-repository session on that repo.
- Optional (check the installed SETUP.md; the name may have changed in 10.1): `ULTRON_LEDGER_KEY` as a cloud environment variable and GitHub Actions secret keeps verification evidence valid across sessions; without it, a fresh session re-verifies features. The user generates the key himself; never in a chat.
- `CLAUDE_CODE_AUTO_COMPACT_WINDOW=150000` in the environment variables saves tokens on long sessions.

## Reading a Claude Code Max delivery (FOLLOW-UP mode)
- `x/y verified` is strong evidence only for what the features cover; check that the features cover what was asked.
- NOT_RUN items are open debts: carry them into the next prompt or into the user's to-do list.
- Numbers from its own simulations or test sets it wrote itself are indications, not market facts; say so to the user.
- STALE, REGRESSED or UNVERIFIED features must be fixed or re-verified before new work.
- "Decisions taken alone" can conflict with the ledger; check each one against it.

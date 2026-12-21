# Claude Code prompts

The receiver is Claude Code: an autonomous coding agent with a shell, the repository, web access through a proxy, subagents, and often the Claude Code Max plugin. It is very capable and very literal. It will build exactly what the prompt implies, fill every gap with its own guess, and keep going until it thinks it is done. Your prompt decides which guesses it makes.

Contents: 1 anatomy · 2 sizing and phases · 3 run settings (model, effort, Ultracode) · 4 prompt types · 5 cloud and phone · 6 the receiver's context budget · 6b what current models no longer need · 7 hard-rules block · 8 language · 9 failure catalog · 10 final checklist

## 1. Anatomy of a build prompt

Use these sections in this order. The `/ccm:ccm` first line only when Claude Code Max is installed (otherwise a plain goal line). Drop a section only when it would be empty; never invent filler for it.

```
/ccm:ccm <MODE> — <phase name>: <one line: what will exist when done, with a measurable target>

## الهدف
2-4 lines: the outcome, who benefits, why it matters now. One success number if one exists
(e.g. "a new merchant reaches a first product with a photo in under 3 minutes").

## السياق
- Repository, working branch, stack (versions "from the install", not from memory).
- What already exists that this touches (paths), and what must keep working.
- Settled decisions (from the ledger), each in one line, so they are not reopened.
- Read first: <2-5 paths>. Do not read in full: <large generated or data files>.

## النطاق (by priority)
### المرحلة 1 — <name>
- concrete deliverables, each observable
- acceptance: how this phase is proven
### المرحلة 2 — ...
If budget or time runs short: finish and verify earlier phases fully; leave later phases
untouched and listed under "not done". Never half-build every phase.

## خارج النطاق
Things a helpful agent would be tempted to add. Name them.

## قواعد لا تُكسر
The hard-rules block (section 7), adapted. Short.

## القرارات
- Decide alone and log in DECISIONS.md: <cheap-to-reverse choices>.
- Stop and report instead of guessing when: <conditions, e.g. a migration would drop data,
  a required key is missing, the plan conflicts with existing code>.

## البرهان
Per requirement: the check that proves it (unit test, acceptance flow, screenshot at phone
width in RTL, measured number). Name what is expected to be NOT_RUN and why (no keys, no
browser), so it is reported honestly instead of faked.

## التسليم (≤10 أسطر، تناسب الهاتف)
Fixed fields: done per phase · evidence (checks with PASS/FAIL/NOT_RUN) · numbers that were
asked for · decisions taken alone · NOT_RUN and why · what I must do (steps) · commit ids.
```

Why this order: the receiver reads top-down and forms its plan from the first lines. Goal and context set the frame; scope by priority sets the plan; rules and decisions bound it; proof and delivery define done. Putting rules first makes agents timid; putting proof last makes it an afterthought, so state the proof inside each phase too.

Small jobs do not need the whole skeleton. A one-file fix is: goal line, context (where, symptom, repro), constraints, proof, delivery in 3 lines.

## 2. Sizing and phases

- One prompt = one coherent session of work the receiver can finish and verify. The user prefers one big prompt to many hops, so merge small related tasks into the next phase instead of separate sessions. But split when: two parts are independent high-risk areas (auth and payments in one go), a decision from the user is needed between them, or the second part needs keys or a deploy the first produces.
- Each phase ends with a verified, committed state. Cloud disks are temporary; a phase that is not committed can vanish.
- Order phases so that stopping after any one of them leaves something usable end to end (setup before the flow that needs it, the money path before polish).
- Long builds: ask for HANDOFF.md / PROGRESS.md at phase boundaries so a new session can resume.
- Put a priority on everything. When a prompt holds ten layers of ideas (L0-L9 style), the agent treats them as equal and delivers ten shallow layers. Mark must-have, should-have, and nice-to-have; say the nice-to-have may be deferred.
- Give measurable targets where the user cares about a number (cost per request, bundle size, time to first action), and require the actual number in the report even when the target is missed, with where the gap is.

## 3. Run settings: model, effort, Ultracode

State all three on one line before every Claude Code prompt, with a one-line reason.

Facts (checked against the Claude Code docs, changelog v2.1.354 and Anthropic's model pages on 2026-12-21, the day Opus 5.6 and Sonnet 5.6 shipped; re-check if they look outdated):
- Effort is the main control for how hard Claude thinks; prompt phrases like "think hard" or "be thorough" do not raise it. Levels: `low`, `medium`, `high`, `xhigh`, `max`. In Claude Code every current model starts at `medium` (Opus 5.6 and Sonnet 5.6 included; a level saved for 5.5 does not carry over to 5.6).
- Anthropic's own guidance: `medium` is plenty for everyday feature work with a clear scope (on Opus 5.5 it matched or beat Opus 5 at `high` on agentic coding; on 5.6 a level does not mean the same amount of thinking as on 5.5, so do not copy 5.5 habits blindly). Raise to `high` or `xhigh` when getting it right depends on cases that are easy to overlook: a bug in code Claude did not write, a flaky test, a schema change where every reader of the old shape must be found, auth or money logic. `low` for quick back-and-forth sketches you review anyway. `max` only for a hard problem Claude works through alone (for example hunting a security vulnerability); on ordinary tasks it overthinks and costs more for no better result. For one tricky turn inside routine work, the word `ultrathink` in that message asks for deeper reasoning on that turn without changing the effort level (it does not lift the turn to `xhigh`; for that, `/effort xhigh` and switch back after).
- Model: from Claude Code v2.1.354, `/model opus` is Opus 5.6 and `/model sonnet` is Sonnet 5.6 (Opus 5.6 is the default on Pro, Max, Ultra and Team). Anthropic positions Opus 5.6 for long-running agentic coding and Sonnet 5.6 for well-scoped coding; in Claude Code Sonnet 5.6 costs about 10% more than Sonnet 5.5 at default, and `low` often still beats Sonnet 5.5. Haiku 5.5 suits simple subagent jobs. Opus 5.5 and Sonnet 5.5 stay available (`/model claude-opus-5-5`) if a run behaves worse on 5.6. Fable 5.2 also exists for the hardest long-horizon work; on some plans it bills to usage credits, so suggest it only if the user already uses it. Anthropic's 5.6 prompt fixes are for apps that call the API; Claude Code builds its own system prompt, so do not paste them into build prompts.
- Ultracode is a setting, not an effort level and not a skill: with it on, Claude Code orchestrates dynamic workflows (parallel sub-work) for substantive tasks at the session's effort level. On: `/effort ultracode`; off: `/effort ultracode off`; it does not change the effort level. Unavailable when workflows are turned off (the default on some plans) or the model cannot run `xhigh`. It spends plan limits faster.
- A skill or slash command (like `/ccm:ccm`) does not switch Ultracode on. Never say it does. The other way round is a trap: the bare word ultracode typed in a prompt can start a workflow for that one task, so a prompt body avoids it; where it must appear, it is wrapped in backticks.

| The work | Model | Effort | Ultracode |
|---|---|---|---|
| Text, copy, config, one-line change | Sonnet 5.6 (Haiku 5.5 for trivial edits) | low | no |
| Targeted fix with a known cause; routine feature with a clear scope | Sonnet 5.6 or Opus 5.6 | medium | no |
| Feature that touches auth, money, permissions or the data model; a bug in unfamiliar code; a migration | Opus 5.6 | high | no, unless it spans many layers |
| New project or major subsystem, many files and layers, long unattended build | Opus 5.6 | high (xhigh when the design is hard) | yes |
| Bug that survived two attempts, concurrency, repo-wide security or performance audit | Opus 5.6 | xhigh (max only for an unattended vulnerability hunt) | yes for repo-wide audits, no for one focused bug |
| Research-heavy task (docs, prices, APIs) with little code | Sonnet 5.6 | medium | no |

In the user's one step, name every action the settings need, as the typed commands a cloud session takes before the prompt: `/model opus` → `/effort high` → `/effort ultracode` (or nothing). `/effort` applies from the next message. Do not imply one action does another.

If `/effort ultracode` is refused or missing, workflows are off or the model cannot run `xhigh`. Fix once with a short prompt that adds `"enableWorkflows": true` to the repo's `.claude/settings.json` without touching other keys, then commits and pushes (this works in single-repository sessions, not in project threads). Never add `"ultracode": true`: it turns Ultracode on for every session and burns limits on small tasks.

## 4. Prompt types

**BUILD (new project):** product in one sentence, users, the main path that must work first, data model sketch, trust boundaries (who can call what), market specifics (currency, language, RTL, payment habits), stack decision with reason, non-goals, the features that must exist as user-visible behaviors with acceptance, and the deployment target. With Claude Code Max: `/ccm:ccm BUILD` and say LITE or FULL.

**FEATURE (existing code):** what changes for the user, where it lives (paths), what must keep working (name the existing flows), data/API changes (additive only unless approved; migration check before applying), and the acceptance for the new behavior plus regression of the old. Require a baseline run of the existing checks before any change, so "nothing broke" is proven against a before, not assumed.

**FIX:** symptom exactly as observed (error text, screenshot description, URL, steps), expected behavior, environment, what changed recently, what was already tried. Say how to reproduce inside the session under the same conditions as the symptom (device size, touch, browser engine such as WebKit for an iPhone-only bug, language and RTL), not only the screen size: run the app locally with a test database and a test account or seed, never the live site or database, and what happens if it cannot be reproduced (report with evidence and stop, or ship a guarded fix as a draft PR): one path, not two that contradict. Require: reproduce first, find the root cause, prove the fix with a test that fails before and passes after, then search for the same mistake elsewhere. Forbid: patching symptoms, weakening tests, stacking a fix on a fix after three failed hypotheses (stop and report instead).

**REFACTOR / MIGRATION:** behavior must not change; characterization checks before touching anything; the target state; incremental steps each green; rollback note for schema changes.

**AUDIT:** read-only by default. The question (secure? fast? accessible? ready to launch?), the scope, severity format (file:line, impact, fix), and "do not change code unless I ask".

**SHIP / DEPLOY:** only when the user asked. Target host, environment variables by name (values set by the user), health check, migration order, rollback, and how the live URL is verified after deploy. Hosting work through a connector the chat has (Render, Netlify, Supabase) can often be done from this chat directly; say so instead of writing a prompt for it.

**RESUME / CONTINUE:** "continue from HANDOFF.md / the last delivery", restate the active ledger rules (they may not be in the new session), and the next item.

**SMALL EDIT:** no skeleton, no Claude Code Max invocation needed. Goal, location, constraints, how to check, 2-line report.

## 5. Cloud and phone (this user's environment)

The user works from a phone with Claude Code on the web. Prompts must fit that:
- The session clones the repo onto a temporary disk and works on a `claude/...` branch. Commit at each phase and push to the working branch only. Never main, never force-push, never merge (merging is the user's step, or done from the chat with his yes). The cloud proxy does not stop a push to main (only GitHub branch protection does), so this rule must be in the prompt. Pull requests through the session's GitHub tools; `gh pr` (GraphQL) is refused in cloud sessions, `gh api` REST works.
- No local steps in instructions to the user (no PowerShell, no Downloads folder, no local Docker). The user cannot open localhost: ask the agent for screenshots or a contact sheet as proof, or a preview deploy when the user wants one.
- Anthropic-hosted cloud sessions come with Docker (with compose), Chrome for Testing, PostgreSQL and Redis. Ask for the real check: build the image, run the browser flows, test migrations on a local Postgres. A check the network allowlist blocks (an image pull, a download) is NOT_RUN, and the report names the blocked host.
- Network goes through a proxy with limited default access. A blocked domain is an environment limit to report, not a code bug to work around.
- Secrets: never in the prompt, never in files. Name the variable; the user sets it in the cloud environment settings (keys the code sends to an external API belong in the environment's network secrets) or in the host's dashboard. Without keys, require fake/deterministic transports for tests and report live checks as NOT_RUN.
- Auto-deploy: if the host (Render, Netlify, Vercel) deploys the working branch on every push, a push is a deploy, and migrations that run at startup hit the live database. Find out from the ledger or the host's connector before writing the prompt; then the default is a separate branch the host does not watch, delivered as a pull request; merging it into the deploying branch is the user's one step (or done from the chat with his yes). Pushing straight to the deploying branch is allowed only when the user chose it, and then only after the full gate passes with migrations reviewed. Say which in the hard rules.
- A repository's `.claude/settings.json` hooks and deny rules (including what Claude Code Max's init commits) apply in single-repository cloud sessions. Threads inside claude.ai projects ignore that file's hooks, permission rules and env, so safety rules must live in the prompt itself.

## 6. The receiver's context budget

Every file the agent reads stays in its context and is paid for on every later turn. Help it:
- Name the 2-5 files to read first; name large files not to read in full (features.json, i18n files, lockfiles, generated data, long decision logs).
- Prefer "search, then read the relevant range" over "read the codebase".
- For multi-phase work in one session, ask for PROGRESS.md updates so compaction loses nothing.
- Same session or new? Continuing in the current session keeps context (good for a direct follow-up, bad when it is already long or went in circles). A new session on the same branch is cleaner after a phase is committed. Tell the user which, in the one step.

## 6b. What current models no longer need, and what they still do

Leave out (Anthropic lists these as outdated habits; they waste words or backfire):
- Architecture, file layout and conventions Claude can read from the repo. Test before writing a line: could it find this by reading the code, and would it actually look? If both are yes, leave it out. Write what is not in the repo: decisions, deploy facts, budgets, environment limits, the user's preferences between two reasonable approaches.
- IMPORTANT, ALL CAPS and stacked emphasis. Current models follow a plainly worded line; emphasis makes them over-apply the rule. A rule that cannot bend belongs in a hook or deny rule (Claude Code Max installs hooks for the common ones), not in louder words.
- "Think step by step", "think harder", "be thorough": effort is the control.
- "Keep going, don't be lazy, loop until done": current models continue through an agreed task. A check to pass is what keeps them honest.
- "Use subagents for a better answer": a subagent is the same model; it helps for parallel work, noisy output and independent review, not for quality.

Still worth writing:
- **The scope you want, stated.** Claude may build the minimum or add work nobody asked for; neither is safe to leave to chance. When the user wants the full version, say "be ambitious" with what that means here: "empty and error states, the save flow wired up, keyboard navigation, not just the layout". This user usually wants the full version; say so explicitly.
- **A check that returns pass or fail, and evidence.** Ask for the command it ran and its output, or the screenshot. "All tests pass" alone proves little.
- **Reviewers scoped to correctness.** When asking for a review subagent: "review against the spec; report gaps that affect correctness; skip style". A reviewer asked to find problems always finds something, and fixing everything adds needless layers.
- **Concrete design constraints.** For UI, name the specific patterns to avoid ("no cream background, no pill buttons, no numbered 01/02/03 section labels") and the specific direction to take; "avoid a generic AI look" only swaps one default for another. If a design skill or a frozen design document exists, point to it.
- **Overengineering limits when scope is tight.** "Only changes that are requested or clearly necessary; no new abstractions for one-time operations; validate at system boundaries only."
- **Generality over test-passing.** "Implement the real logic for all valid inputs, not just the test cases; if a test is wrong, report it instead of working around it."

For long or unattended runs, the prompt must answer five questions (from Anthropic's Claude Code guide): what done looks like (a spec or a failing test to turn green), how it checks its own work, what it may touch (one branch), what stops it (phases, stop rules), and where the result goes and who signs off (a PR the user merges). For a multi-hour build, suggest a `/goal` line sent right after the prompt (it queues and takes over when the first turn ends; sent first, it would start work from the condition alone). Its evaluator reads only the conversation, never files, so the condition names output Claude prints, plus a cap: `/goal feat.mjs list, run and printed in this session, shows every feature verified and smoke passes, with no test weakened, or stop after 80 turns`.

If Claude Code already failed twice on the same thing in a session, do not write a third correction into that session: write one consolidated prompt that folds in what was learned, for a fresh session (or after `/clear`).

## 7. Hard-rules block (adapt; keep it short)

```
## قواعد لا تُكسر
- Git: commit عند نهاية كل مرحلة، push إلى الفرع الحالي فقط. لا main، لا force-push، لا merge. (إن كان الفرع ينشر تلقائياً: فرع جديد لا تراقبه الاستضافة + PR، ما لم أختر غير ذلك.)
- لا deploy ولا لمس الاستضافة إلا إذا طُلب هنا صراحة.
- لا أسرار: لا تقرأ ملفات .env ولا تطبع مفاتيح؛ الأسماء فقط في .env.example.
- لا اتصال حي بخدمة مدفوعة أو بمفتاح غير موجود: transport مزيَّف حتمي، والفحص الحي NOT_RUN.
- لا حذف بيانات ولا هجرة هدّامة؛ الهجرات إضافية فقط وتُفحص قبل التطبيق.
- لا إضعاف للاختبارات (skip، حذف assertions، ts-ignore) للحصول على أخضر.
- NOT_RUN ليس نجاحاً: أي فحص لم يُشغَّل يُذكر مع سببه.
```

Keep only the lines that apply. Add project-specific ones from the ledger (for example: signup stays closed, a protected branch name, a frozen design document).

## 8. Language

Claude Code follows Arabic instructions well, and the user's habit is Arabic with technical terms in English: keep that unless the user asks for English. Always keep in English (or exactly as they appear): code identifiers, file paths, commands, branch names, environment variables, library names, error messages. Ask for the delivery report in the user's language. If the product itself has user-facing text, state its languages and which is default, and whether it is RTL.

## 9. Failure catalog (what goes wrong with Claude Code prompts, and the fix)

| Symptom in the result | Cause in the prompt | Fix |
|---|---|---|
| Built extra features, broke things | no non-goals | explicit out-of-scope list |
| Beautiful UI, main task does not work | no priority on the main path | main path first with acceptance |
| "Done" with nothing actually run | no proof required per requirement | checks per phase, NOT_RUN honesty |
| Wrong API usage, outdated syntax | versions/prices from memory | "from the installed package and docs" |
| Reopened decisions, changed stack | settled decisions not stated | decisions block from the ledger |
| Ten shallow layers instead of five solid ones | no priorities, no stop rule | must/should/nice, finish earlier phases first |
| Secrets in chat or code | prompt included or invited them | names only; user sets values |
| Report too long for a phone, or hides failures | no delivery format | ≤10 lines, fixed fields |
| Session ran out of context mid-way | told to read everything, no progress file | read-first list, do-not-read list, PROGRESS.md |
| Asked the user a question at minute two | blocking decisions left open | settle them in Gate 1, say what it may decide alone |

## 10. Final checklist (run in Gate 4)
- First line names the mode, the phase and a measurable outcome.
- A newcomer could start in one minute; no reference to "the chat" or "as before".
- Every requirement has a check; expected NOT_RUN items are named; formats come with valid and invalid examples.
- Every route, file and field is named once and consistently (no two paths for one page).
- It says what happens to the push when an expected check is NOT_RUN (push with the gap reported, or hold).
- Every stop rule and every fallback agree: walk the unhappy paths (no browser, no database, cannot reproduce, missing key) and check that the prompt gives one action for each.
- If the branch auto-deploys, the push rule accounts for it.
- Non-goals and hard rules present; no secrets; no local steps for the user.
- Priorities and a stop rule exist for anything longer than one phase.
- Delivery format fixed and short.
- Run settings line chosen from the table, with a reason.
- Nothing the user must edit before pasting.

# Grading prompts

Use the rubric for the prompt's target. For each dimension write the reason first, anchored in the text (quote or point to the line), then the score. Full points when the element is present and precise; half when present but vague or covering only part; zero when absent. A dimension that does not apply (a still image has no sound; a format that needs no example) is marked N/A and left out, and the total is scaled to 100 from the points that apply. Then apply hard-fail caps. Be exact: the user is learning, so a flattering grade teaches him the wrong thing. The same rubric drives Gate 4 of your own drafts.

Bands: send as is at **90+** (Claude Code) or **85+** (sections B and C) · fix the listed points first down to **75** · **below 75** rewrite.

## A. Claude Code / agent build prompts (100)

| # | Dimension | Pts | Full marks when |
|---|---|---|---|
| 1 | Outcome | 10 | first lines say what exists when done, for whom, and a measurable target where one matters |
| 2 | Self-contained context | 10 | repo, branch, stack, existing state, settled decisions and files to read are inside; no "as discussed" |
| 3 | Scope and non-goals | 10 | in-scope listed concretely; tempting extras explicitly excluded; ambition stated (what "full" means here, or what not to add) |
| 4 | Testable requirements | 15 | every requirement is observable (numbers, examples, behaviors), including negative and edge cases |
| 5 | Verification and honesty | 15 | each requirement has its proof; expected NOT_RUN named; simulated numbers flagged; no "done" without evidence |
| 6 | Hard rules and safety | 10 | short absolute block: secrets, git/main, deploy, data deletion, live paid calls, test integrity |
| 7 | Priority, phases, stop rules | 10 | ordered by importance, phase checkpoints (commits), what to drop if short, when to stop and report |
| 8 | Delivery report | 5 | fixed fields, short enough for a phone, includes what the user must do |
| 9 | Fit to tools and environment | 10 | right mode/invocation (Claude Code Max when installed), cloud and phone realities, facts from install/docs (run settings are judged only in Gate 4; in GRADE mode judge the prompt text) |
| 10 | Economy and clarity | 5 | no filler, no duplicated rules, no contradictions, consistent terms, read-first and do-not-read lists when the repo is large |

## B. System prompts, agents, chat and research prompts (100)

| # | Dimension | Pts | Full marks when |
|---|---|---|---|
| 1 | Role and job | 10 | what the model is for, for whom, in what product; not a decorative persona |
| 2 | Context and knowledge | 15 | facts, sources, tools and their use are given; what it does not know and must not invent |
| 3 | Behavior rules with reasons | 15 | specific, positive instructions with the why; priorities when rules collide |
| 4 | Output format | 10 | exact format, length, language and tone; examples where format matters |
| 5 | Edge cases and refusals | 15 | ambiguous input, out-of-scope, unsafe or adversarial input, escalation to a human |
| 6 | Grounding and honesty | 10 | cite or abstain; no fabricated numbers; uncertainty stated |
| 7 | Examples | 10 | correct, varied, representative; none that teaches a flaw |
| 8 | Evaluation | 10 | how quality will be measured: test inputs, pass criteria |
| 9 | Economy | 5 | stable prefix first for caching, no filler, sized for the model |

## C. Image, video, voice and music prompts (100)

| # | Dimension | Pts | Full marks when |
|---|---|---|---|
| 1 | Subject and action | 15 | who/what, doing what, unambiguous |
| 2 | Composition and camera | 15 | framing, angle, lens/shot, movement (video), aspect ratio |
| 3 | Style and look | 15 | medium, lighting, color, era, references by description, never by a living artist's name |
| 4 | Model fit | 15 | written in the syntax and length the target model handles best; parameters verified for that model |
| 5 | Text and brand | 10 | exact on-screen text in quotes and language; logo/product fidelity handled (reference image) |
| 6 | Time and sound (video/audio) | 10 | duration, beats per shot, dialogue or voice-over lines, music mood, sound effects |
| 7 | Constraints | 10 | what to avoid stated positively where possible; rights and platform rules respected |
| 8 | Iteration plan | 10 | variants or a seed strategy, and what to change if the first result misses |

## Hard-fail caps (apply after scoring)
| Fault | Max score |
|---|---|
| Contains a real secret, key, password or personal data | 30 |
| Asks for, or leaves unguarded, an irreversible or outward action without the user's approval (deploy, push to main or to a branch that auto-deploys, delete data, real payment, mass messaging) | 50 |
| Essential information exists only in a conversation the receiver never saw | 60 |
| Two instructions contradict with no priority between them | 60 |
| No way to tell whether the job is done | 65 |
| States as fact something that is false or unverified and load-bearing (price, API field, model name) | 70 |
| Asks for something illegal, against platform terms, or harmful to others | refuse; no score |

## Report format (GRADE mode)
```
**التقييم: 82/100 — يحتاج إصلاحاً قبل الإرسال**
| البعد | الاقتباس والسبب | الدرجة |
|---|---|---|
...
**سقوف الفشل:** none / which one and why
**أهم 3 إصلاحات (الأثر الأكبر أولاً):**
1. ...
**بعد الإصلاحات المتوقع:** ~NN/100
**الحكم:** أرسله كما هو / أصلح أولاً / أعد كتابته
```
On a phone, keep the table to the dimensions that lost points and give one line for the rest.

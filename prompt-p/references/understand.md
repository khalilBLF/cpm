# Understanding before writing

The prompt can only be as good as your understanding of the idea. Most bad prompts are not badly written; they encode a misunderstanding precisely.

## 1. What "understood" means
You can answer, without guessing, every question below that applies. Anything you cannot answer is either a question for the user, a fact to research, or a default you choose and announce.

**For any prompt**
- Who receives the prompt (which tool or model, and in which environment)?
- What exists when the job is done? How will we know it worked (an observable test, a number, an example of a good output)?
- Who is it for (end users, the user himself, customers in which market and language)?
- What must not happen (budget, data, safety, brand, legal)?
- What is already decided, and where did it come from?

**Claude Code: product and build**
- The main path: the one thing the product must do well first.
- Users and roles; who can see or change what (trust boundaries).
- Data: what is stored, what is personal, what is money.
- Integrations: which external services, do keys exist yet, free tiers and limits.
- Platform: web, PWA, mobile, desktop, bot, firmware; phone-first?
- Market specifics: language and RTL, currency, payment habits (Algeria: cash on delivery dominates), local carriers.
- Existing code: repository, branch, stack, what must keep working, design documents.
- Deployment: where, when, who deploys.
- Size: one session or phases; what can wait.

**Other LLM prompts:** the job of the model, its audience, its tools and knowledge sources, the tone, the output format, what it must refuse or escalate, how answers are evaluated, the model and its limits (context, cost).

**Media prompts:** the model or tool, format and aspect ratio, duration, subject, style references, brand assets, text on screen (language and exact words), voice/music, usage rights, and where it will be published.

## 2. Blocking or defaultable
Ask only blocking questions. A question is blocking when a wrong guess:
- changes what gets built or rebuilds it later (web vs mobile, multi-tenant or not, who pays),
- costs money or limits (paid APIs, model tier, Ultracode on a big repo),
- touches people's data, money or safety,
- contradicts something the user said before.
Everything else is a default: choose the sensible option, write it in the plan as "افتراض", and let the user correct it.

## 3. How to ask
- One round with all blocking questions, not one question per message: the user's time is the scarce resource, and a single card is answered in seconds.
- If the chat offers a question card tool (a tool that shows multiple-choice questions, sometimes called AskUserQuestion), use it: up to 4 questions per card (follow the tool's own limits if they differ); each with a header of at most 12 characters (Arabic headers too), the question, 2-4 options (the card adds a free-text answer itself, so never spend an option on «أخرى»); the recommended option first with "(موصى به)" and a one-line reason as its description; multi-select only when choices really combine.
- More than 4 blocking questions: the card holds the 4 whose answers change the build most; the rest go in the next round.
- Without such a tool: a numbered list, each question with lettered options and your recommendation.
- Options must be real alternatives with their tradeoff (speed, cost, complexity, risk), not one good option and two strawmen.
- If an option is hard to picture, add a tiny concrete scenario (a named merchant, a real product) under it.
- After answers arrive, go to the next round (only if answers opened new blocking branches) or straight to the plan; the settled answers appear there under «قرارات محسومة», not restated separately.

## 4. Research before asking
Do not ask the user for facts the web can answer: current prices, API capabilities, model names, library versions, platform policies, local market data. Search, read the primary source, and bring the facts with their sources and dates. Ask the user only about intent, priorities and constraints.

## 5. Proposing and challenging
The user wants maximum ambition and invention, grounded in evidence. For every idea:
- Bring upgrades (how many: SKILL.md Gate 1 step 5): what strong products in this space do, what a known open-source project or paper shows, what would remove work from the end user entirely, what would cut cost by an order of magnitude. Each with its cost and risk in one line.
- Name weaknesses plainly, with the better option: legal or platform-terms risk, a cost that explodes at scale, a UX that confuses beginners, a dependency that can disappear.
- Separate what you know (with source) from what you estimate. Never present a simulation or a guess as a market fact.
- Then let the user decide; do not keep arguing a point he has decided with full information.

## 6. The plan for confirmation ("كما فهمتها")
```
**الفكرة:** one or two lines.
**المستخدم/الجمهور:** ...
**داخل النطاق (بالأولوية):** 1) ... 2) ... 3) ...
**خارج النطاق:** ...
**قرارات محسومة:** ... (من قرارك) / ... (افتراض مني، صحّحه إن لزم)
**المخاطر:** ...
**كيف نعرف أنه نجح:** measurable criteria
**التقسيم:** one prompt or phases P1, P2...
هل هذا ما في بالك؟ صحّح أي شيء، أو قل «موافق» وأكتب البرومبت.
```
Keep it scannable on a phone. If the user changes the idea after seeing the plan, update the plan (not just a line of the prompt) and confirm again when the change is structural.

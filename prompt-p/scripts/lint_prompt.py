#!/usr/bin/env python3
"""Claude P prompt linter: deterministic checks that a model reviewing its own draft tends to miss.

Usage:
  python3 lint_prompt.py PROMPT_FILE [--target cc|llm|media]
  python3 lint_prompt.py - --target cc        (read the prompt from stdin)

Prints one line per finding: LEVEL CODE: message. Levels: FAIL (fix before sending),
WARN (look at it), INFO. Exit code is always 0; the findings are the result.
It checks text, not meaning: a clean run does not mean the prompt is good.
"""
import re
import sys

SECRET_PATTERNS = [
    (r"sk-(?!ant-)[A-Za-z0-9_\-]{16,}", "looks like an API key (sk-...)"),
    (r"\b(?:sk|rk)_(?:org_)?(?:live|test)_[A-Za-z0-9]{16,}", "looks like a Stripe secret key"),
    (r"\bsb_secret_[A-Za-z0-9_\-]{16,}", "looks like a Supabase secret key"),
    (r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}", "looks like a JWT (e.g. a Supabase service_role key)"),
    (r"\bgithub_pat_[A-Za-z0-9_]{30,}", "looks like a GitHub fine-grained token"),
    (r"\bAIza[0-9A-Za-z_\-]{35}", "looks like a Google API key"),
    (r"sk-ant-[A-Za-z0-9_\-]{10,}", "looks like an Anthropic API key"),
    (r"AKIA[0-9A-Z]{16}", "looks like an AWS access key"),
    (r"gh[pousr]_[A-Za-z0-9]{30,}", "looks like a GitHub token"),
    (r"xox[abposr]-[A-Za-z0-9\-]{10,}", "looks like a Slack token"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "contains a private key"),
    (r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"]?(?!process\.env|os\.environ|os\.getenv|env\(|import\.meta\.env|settings\.)[^\s'\"<>{}$]{8,}", "a credential value is written out"),
    (r"(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|amqp)://[^\s:/@]+:[^\s@]{4,}@", "a database URL with a password"),
]

PLACEHOLDERS = (r"((?<!every )(?<!all )(?<!each )(?<!كل )\b(?:TODO|TBD|FIXME|XXX)\b(?!\s*(?:comments?|markers?|items?|تعليق))"
                r"|\[\[[^\]]*\]\]|\[(?:your|insert|fill|أدخل|ضع|اكتب|اسم)[^\]\n]*\]"
                r"|(?<![\w<])<(?![a-z][a-z0-9_-]*(?:\s+[a-z-]+=[^>]*)?/?>)(?=[^\s<>/=])[^<>\n]{1,60}(?<=\S)>"
                r"|؟؟؟|(?:\.\.\.|…)\s*$)")
TEMPLATE_VAR = r"\{\{[^}]*\}\}"

CONTEXT_LEAKS = [
    r"(?i)\bas (we )?discussed\b", r"(?i)\bas (I|we) said\b", r"(?i)\bthe (previous|last) (chat|conversation)\b",
    r"(?i)\bsame as before\b", r"(?i)\bas (mentioned|agreed|noted) (earlier|before|previously)\b", r"(?i)\b(the plan )?we agreed( on)?\b",
    r"(كما|مثل ?ما|متل ما|زي ما|حسب ما)\s*(ناقشنا|قلنا|قلناه|اتفقنا|ذكرت|ذكرنا|حكينا)", r"مثل (السابق|المرة الماضية)", r"في (الشات|المحادثة) (السابق|السابقة)",
]

OUTDATED = [
    (r"(?i)think step[- ]by[- ]step", "effort controls reasoning; this phrase does not raise it"),
    (r"(?i)\bthink (hard|harder|deeply)\b", "effort controls reasoning; this phrase does not raise it"),
    (r"(?i)\bbe thorough\b", "effort controls thoroughness; say what must be covered instead"),
    (r"(?i)don'?t be lazy|keep going until|never stop", "current models continue an agreed task; give a check to pass instead"),
    (r"فكر (خطوة بخطوة|بعمق|جيدا|مليا)", "effort controls reasoning; this phrase does not raise it"),
    (r"كن شاملا|لا تكن كسولا|استمر حتى|لا تتوقف ابدا|لا تتوقف أبدا", "effort and a check to pass do this; say what must be covered instead"),
    (r"(?i)show (me )?your (full )?reasoning|explain your chain of thought|<thinking>|(write|put|include) your (reasoning|thinking)", "asking for reasoning in the response can trigger a refusal; use summarized thinking or ask for a short explanation"),
]

VAGUE = [
    r"(?i)\b(?<!fail )(fast(?![- ]forward)|quick(ly)?(?![- ]?start)|clean(?![- ](build|install|up|slate|tree|checkout))|nice|beautiful|modern|robust|scalable|user[- ]friendly|high[- ]quality|professional|amazing|perfect)\b",
    r"(?<!\w)(?:[وفبلك]?ال|[وف])?(سريع|نظيف|جميل|حديث|احترافي|ممتاز|رائع|قوي|مثالي|خرافي|سهل الاستخدام)(?:ة|ا|ين|ون)?(?!\w)",
]


def nz(s):
    return re.sub(r"[\u064B-\u0652\u0640]", "", s)


def lines_of(text):
    return text.splitlines()


def check(text, target):
    out = []
    add = lambda lvl, code, msg: out.append((lvl, code, msg))
    raw = text
    text = nz(text)  # Arabic diacritics and tatweel removed so "توقَّف" matches "توقف"
    lines = lines_of(text)
    # prose: code spans blanked (same line count) for the style checks
    prose = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    prose = re.sub(r"`[^`\n]*`", "``", prose)
    plines = lines_of(prose)

    for pat, why in SECRET_PATTERNS:
        for m in re.finditer(pat, raw):
            snippet = m.group(0)[:12] + "..."
            add("FAIL", "SECRET", f"{why}: '{snippet}'. Replace with the variable name; the user sets the value.")

    for i, (l, pl) in enumerate(zip(lines, plines), 1):
        if re.search(TEMPLATE_VAR, l):
            if target == "llm":
                add("INFO", "TEMPLATE", f"line {i}: template variable; check the product fills it: {l.strip()[:60]}")
            else:
                add("FAIL", "PLACEHOLDER", f"line {i}: unfilled placeholder: {l.strip()[:80]}")
        if re.search(PLACEHOLDERS, pl):
            add("FAIL", "PLACEHOLDER", f"line {i}: unfilled placeholder: {l.strip()[:80]}")
        for pat in CONTEXT_LEAKS:
            if re.search(pat, l):
                add("FAIL", "CONTEXT", f"line {i}: points to a conversation the receiver never saw: {l.strip()[:80]}")
                break
        for pat, why in OUTDATED:
            if re.search(nz(pat), pl):
                add("WARN", "OUTDATED", f"line {i}: {why}")
        caps = re.findall(r"\b[A-Z]{4,}\b(?!\.[a-z]{1,5}\b)", pl)
        caps = [c for c in caps if c not in {"NOT_RUN", "PASS", "FAIL", "JSON", "HTML", "HTTP", "HTTPS", "CORS", "CSRF", "SSRF", "RTL", "LTR", "README", "TODO", "UUID", "DZD", "WCAG", "OWASP", "LITE", "FULL", "BUILD", "FEATURE", "FIX", "REFACTOR", "AUDIT", "SHIP", "RESUME", "EXIF", "WEBP", "AVIF", "JPEG", "SPEC", "HANDOFF", "PROGRESS", "DECISIONS", "CLAUDE", "AGENTS", "POST", "PATCH", "DELETE", "IPV4", "IPV6", "CRUD", "SMTP", "SHA256", "GZIP", "ASCII", "UTF8", "PWA", "UTC", "ENV", "REST", "STALE", "REGRESSED", "UNVERIFIED", "VERIFIED"}]
        if re.search(r"\b(IMPORTANT|CRITICAL|MUST|NEVER|ALWAYS)\b", pl) or len(caps) >= 3 or "!!!" in pl:
            add("WARN", "EMPHASIS", f"line {i}: capitals or stacked emphasis; current models over-apply shouted rules. Say it plainly with the reason: {l.strip()[:70]}")

    vague_hits = []
    for pat in VAGUE:
        vague_hits += [m.group(0) for m in re.finditer(pat, prose)]
    if target == "media":
        vague_hits += [m.group(0) for m in re.finditer(r"(?i)\b(8k|masterpiece|best quality|ultra[- ]?detailed|hyper[- ]?realistic|trending on artstation)\b", prose)]
    if vague_hits:
        uniq = sorted(set(w.lower() for w in vague_hits))
        add("WARN", "VAGUE", f"{len(vague_hits)} unmeasurable adjectives ({', '.join(uniq[:8])}). Each needs a number, an example or an observable behavior nearby, or delete it.")

    seen = {}
    for i, l in enumerate(lines, 1):
        k = re.sub(r"\s+", " ", l.strip())
        if len(k) > 40:
            if k in seen:
                add("WARN", "DUPLICATE", f"line {i} repeats line {seen[k]}")
            else:
                seen[k] = i

    if target == "cc":
        def has(*pats):
            return any(re.search(nz(p), text, re.I) for p in pats)
        req = [
            ("SCOPE_OUT", ("خارج النطاق", r"out of scope", r"non-goals"), "no out-of-scope list: strong agents add helpful extras"),
            ("PROOF", ("البرهان", "التحقق", r"verif", r"acceptance", "القبول", r"\btests?\b", "اختبار"), "no proof section: how is each requirement checked?"),
            ("NOT_RUN", (r"NOT_RUN", "لم يُشغَّل", "لم يشغل"), "no NOT_RUN honesty: checks that cannot run will be reported as passed or silently skipped"),
            ("DELIVERY", ("التسليم", r"delivery", r"final report", "التقرير"), "no delivery report format"),
            ("GIT", (r"\bmain\b(?!\s+(path|page|flow|screen|menu|feature|goal|task))", r"\bpush\b(?!\s+notifications?)", "الفرع", r"\bbranch\b"), "no git rule: which branch, push or not, main forbidden"),
            ("STOP", ("توقّف", "توقف", r"\bstop\b", "إن نفد", "if time"), "no stop rule: when to stop and report instead of improvising"),
            ("SECRETS_RULE", ("أسرار", "سرّ", r"secret", r"\.env"), "no rule about secrets"),
        ]
        for code, pats, msg in req:
            if not has(*pats):
                add("WARN", code, msg)
        first = next((l for l in lines if l.strip()), "")
        if not re.search(r"^/(ccm:ccm|ccm|cx:cx|ultron-max(:ultron-max)?)\b", first.strip()):
            add("INFO", "INVOKE", "first line does not invoke Claude Code Max (/ccm:ccm MODE). Fine for small edits; for builds, features, audits and bugs that survived a first attempt, add it when Claude Code Max is installed.")
        uc = [r"(?i)(/ccm|/cx|/ultron|skill|plugin|سكيل|الأمر).{0,40}(يفعل|يشغل|enables?|activates?|turns? on|switch(es)? on).{0,20}ultracode",
              r"(?i)ultracode.{0,30}(enabled|activated|turned on|switched on|يتفعل|يفعل|يشتغل).{0,20}(by|via|through|عبر|بواسطة|من خلال).{0,15}(/ccm|/cx|/ultron|skill|plugin|سكيل)"]
        for pat in uc:
            m = re.search(nz(pat), text)
            if m and not re.search(r"(?i)\b(not|never|no)\b|n't|\bلا\b|ليس|لن", m.group(0)):
                add("FAIL", "ULTRACODE", "claims a skill or command switches Ultracode on; it does not")
                break
        if re.search(r"(?i)\bPowerShell\b|\bDownloads (folder|directory)\b|~/Downloads|مجلد (التنزيلات|Downloads)|(?<![\w/])[A-Z]:\\", text):
            add("WARN", "LOCAL", "local-machine step; the user works from a phone with cloud Claude Code")

    if target == "media":
        audio_only = re.search(r"(?i)\b(bpm|tempo|voice-?over|music|song|موسيقى|تعليق صوتي)\b", text) and not re.search(r"(?i)\b(shot|camera|frame|image|photo|video|لقطة|صورة|فيديو)\b", text)
        if not audio_only and not re.search(r"(?i)((?<![\d:])(1:1|4:5|5:4|3:4|4:3|2:3|3:2|9:16|16:9|21:9)(?![\d:])|--ar\b|aspect|نسبة العرض)", text):
            add("WARN", "ASPECT", "no aspect ratio")
        if not re.search(r"(?i)(\d+\s*(s|sec|seconds?|ثوان|ثانية)\b|\d+:\d\d\s*[-–]\s*\d+:\d\d|duration|المدة)", text):
            add("INFO", "DURATION", "no duration (needed for video and audio)")

    n_chars = len(text)
    approx_tokens = int(len(re.findall(r"\w+|[^\w\s]", text)) * 1.3)
    add("INFO", "SIZE", f"{len(lines)} lines, {n_chars} chars, about {approx_tokens} tokens")
    return out


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    target = "cc"
    if "--target" in args:
        i = args.index("--target")
        if i + 1 >= len(args) or args[i + 1] not in ("cc", "llm", "media"):
            sys.exit("--target must be cc, llm or media")
        target = args[i + 1]
        del args[i:i + 2]
    src = args[0]
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    findings = check(text, target)
    order = {"FAIL": 0, "WARN": 1, "INFO": 2}
    findings.sort(key=lambda f: order[f[0]])
    fails = sum(1 for f in findings if f[0] == "FAIL")
    warns = sum(1 for f in findings if f[0] == "WARN")
    for lvl, code, msg in findings:
        print(f"{lvl} {code}: {msg}")
    print(f"SUMMARY: {fails} FAIL, {warns} WARN")


if __name__ == "__main__":
    main()

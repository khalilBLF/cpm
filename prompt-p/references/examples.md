# Worked examples

These show the shape and the level of detail, not text to copy. Adapt every line to the real project.

## Example 1 — WRITE, Claude Code, from an idea to the prompt

**User:** بدي أضيف للمنصة سوق يجمع منتجات كل التجار، المشتري يتصفح ويطلب.

**Gate 1 (one message):**
الحالة: جيد. فهمت: صفحة عامة تعرض منتجات كل متاجر المنصة ليكتشفها المشترون. قبل أي برومبت، 4 قرارات تغيّر البناء:
(question card: where the purchase happens · automatic listing or opt-in · buyer account · cart across stores, each with a recommended option and a one-line reason)
Upgrades I'd add: one-tap "add to cart" from the feed card; orders from the store site visible in the buyer's "my orders" with consent; ads bought from the merchant dashboard that send clicks to the merchant's own site.
Risk: a shared market can dilute a merchant's brand; the fix is that every product click opens the merchant's own store page.

**Gate 2 (after answers):** the plan as "كما فهمتها", with scope by priority, non-goals, decisions with their source, risks, success criteria. Waits for «موافق».

**Gate 5 (after «موافق»):**

الحالة: جيد. الخطة مقفلة والبرومبت جاهز للإرسال.

**الموديل:** Opus 5.6 · **Effort:** xhigh · **Ultracode:** نعم — نظام جديد يمس قاعدة البيانات والواجهة والطلبات معاً، وتصميم سلة تنقسم طلباً لكل متجر صعب.

```
/ccm:ccm FEATURE — P14 «أغورا»: واجهة عرض عامة لمنتجات كل المتاجر، كل نقرة على منتج تفتح صفحته في متجر التاجر، وسلة واحدة لعدة متاجر تُقسم إلى طلب لكل متجر.

## الهدف
المشتري يكتشف منتجات تجار Olympus في مكان واحد دون أن يضعف براند التاجر: أغورا تعرض فقط، والبيع يحدث في متجر التاجر. النجاح: من /agora إلى طلب مؤكد من متجرين في أقل من 90 ثانية على الهاتف.

## السياق
- المستودع Olympus، الفرع claude/olympus-v3. المكدس والإصدارات من الملفات المثبتة.
- موجود: متاجر التجار العامة (/s/{slug})، الطلبات COD، درع الطلبات الوهمية، تأكيد WhatsApp. يجب أن تبقى كلها تعمل.
- قرارات محسومة: أغورا PWA تحت /agora؛ الظهور تلقائي مع خيار إخفاء المتجر أو منتجات بعينها؛ حساب المشتري اختياري برقم الهاتف؛ سلة واحدة تنقسم طلباً لكل متجر بتوصيله ورسومه.
- اقرأ أولاً: docs/DESIGN.md، app/orders/، web/src/storefront/. لا تقرأ كاملة: features.json، DECISIONS.md، i18n/*.json.

## النطاق (بالأولوية)
### المرحلة 1 — العرض والبحث (أساسي)
- /agora: بحث بالنص عن المنتجات والمتاجر، تصنيفات، Feed صور تحتها. بطاقة المنتج: صورة، اسم، سعر بالدينار، اسم المتجر.
- النقر على المنتج ينقل إلى صفحته في متجر التاجر، لا صفحة داخل أغورا.
- إعدادات التاجر: إخفاء المتجر من أغورا، واختيار المنتجات الظاهرة.
- القبول: متجر مخفي لا يظهر في أي نتيجة؛ منتج مخفي لا يظهر؛ RTL صحيح بعرض الهاتف.
### المرحلة 2 — السلة متعددة المتاجر (أساسي)
- «أضف للسلة» من البطاقة؛ نموذج واحد (الاسم، الهاتف، الولاية، العنوان)؛ عند الإرسال طلب منفصل لكل متجر يمر بالدرع والتأكيد كالعادة؛ الأسعار والمجاميع تُحسب في الخادم.
- الهاتف: صالح 0551234567 أو ‎+213551234567؛ غير صالح 021234567 و12345.
- القبول: سلة من متجرين تنشئ طلبين بالضبط؛ النقر المزدوج لا يكرر؛ رقم غير صالح لا ينشئ شيئاً.
### المرحلة 3 — «طلباتي» (مهم)
- برقم الهاتف وكود تحقق: حالات كل الطلبات. إن نفد الوقت أجّل هذه المرحلة كاملة ولا تبدأها نصفاً.

## خارج النطاق
الإعلانات المدفوعة، التقييمات، الدفع الإلكتروني، صفحات منتجات خاصة بأغورا، أي توصية بالذكاء الاصطناعي.

## قواعد لا تُكسر
- commit بعد كل مرحلة على فرع جديد claude/p14-agora من claude/olympus-v3، وpush إليه فقط؛ لا main ولا merge ولا deploy (claude/olympus-v3 ينشر تلقائياً على Render؛ الدمج خطوتي أنا).
- الهجرات إضافية فقط وتُفحص قبل التطبيق؛ لا حذف بيانات.
- لا أسرار في الكود أو السجلات؛ أرقام الهواتف مقنّعة في السجلات.
- لا إضعاف للاختبارات. NOT_RUN ليس نجاحاً.

## القرارات
قرّر وحدك وسجّل في DECISIONS.md: ترتيب الـFeed، حجم الصفحة، تصميم البطاقة ضمن DESIGN.md. توقّف وبلّغ إن تطلّب أي شيء تغيير مخطط الطلبات الحالي بشكل غير إضافي.

## البرهان
flows بالعربية على الهاتف لكل قبول أعلاه، مراجعة أمنية لنقطة الطلبات العامة (حد المعدل، التحقق، عزل المتاجر)، لقطات /agora بالوضعين. متوقع NOT_RUN: إرسال كود التحقق (لا مفاتيح؛ transport مزيَّف)؛ ادفع مع ذكره.

## التسليم (≤10 أسطر)
ما بُني لكل مرحلة · الميزات verified x/y · الفحوص بحالاتها · زمن الرحلة من /agora إلى طلب مؤكد · قرارات اتخذتها وحدك · NOT_RUN وسببه · ما عليّ فعله · أرقام الـcommits.
```

التقييم الذاتي: 92/100 (أضعف نقطة: زمن الـ90 ثانية يُقاس بمحاكاة لا بمستخدمين حقيقيين).

**ما عليك فعله (قبل الإرسال):** افتح جلسة Claude Code جديدة على الفرع claude/olympus-v3، اكتب `/model opus` ثم `/effort xhigh` ثم `/effort ultracode`، ثم الصق البرومبت.

[RAM_State] الهدف الحالي: تنفيذ P14 أغورا | المحظور: main، deploy، حذف بيانات، صفحات منتجات داخل أغورا، الإعلانات قبل P15 | الأسلوب: عربية مختصرة، الحالة أولاً، خطوة واحدة

## Example 2 — IMPROVE, a weak fix prompt

Before (score 38/100):
```
the login is broken fix it asap and make the code better
```
Problems: no symptom or repro (cap: no way to tell done), "make the code better" invites a refactor, no proof, no limits.

After (score 90/100; no `/ccm:ccm FIX`, because Claude Code Max's FIX is for a bug that survived a first attempt):

Run settings, before the prompt: Opus 5.6 · high · Ultracode: لا (bug في منطق المصادقة لم يُعرف سببه بعد؛ مركّز في نقطة واحدة).
```
تسجيل الدخول يرجع 500 بعد آخر commit: أصلحه من السبب الجذري.

## العَرَض
POST /api/auth/login بحساب صحيح يرجع 500 منذ commit a1b2c3d. قبله كان يعمل. السجل: "TypeError: Cannot read properties of undefined (reading 'hash')".

## المطلوب
1. أعد إنتاج الخطأ باختبار يفشل الآن.
2. جد السبب الجذري، وأصلحه بأصغر تغيير.
3. أثبت: الاختبار يفشل قبل الإصلاح وينجح بعده؛ ابحث عن نفس الخطأ في نقاط المصادقة الأخرى.

## خارج النطاق والحدود
- لا refactor ولا تحسينات خارج سبب الخطأ. لا إضعاف للاختبارات. بعد 3 فرضيات فاشلة توقّف واكتب ما جرّبته.
- أعد الإنتاج محلياً بقاعدة اختبار وحساب seed، لا الموقع الحي. إن لم يتكرر: توقّف وبلّغ بالدليل.
- commit وpush إلى الفرع الحالي فقط؛ لا main ولا merge ولا deploy. لا أسرار في الكود أو السجلات.

## التسليم (5 أسطر)
السبب الجذري · الإصلاح (ملفات) · دليل red-green · أخطاء مشابهة وُجدت · ما لم يُشغَّل.
```

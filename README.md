# amr-ramadan-profile

صفحة شخصية مهنية ثابتة لـ Amr Ramadan، مدير تكنولوجيا معلومات ومدرّب رقمي ومرشد برمجة. الصفحة ملف HTML واحد (`index.html`) بلا خطوة بناء ولا مكتبات خارجية.

## الغرض

ملف تعريفي يعرض للزائر الخبرة المهنية والمشاريع المخطط لها والمؤهلات والمهارات وطرق التواصل.

## محتوى الصفحة

- **القائمة العلوية:** About، Experience، Projects، Credentials، Skills، Contact.
- **الواجهة الرئيسية:** الاسم والمسمى الوظيفي، وزر يقود إلى قسم المشاريع، وزر إلى LinkedIn.
- **About:** نبذة مختصرة عن الخلفية المهنية والاهتمامات.
- **Experience:** ثلاث محطات مهنية مع فتراتها.
- **Projects:** أربعة مشاريع، وكل بطاقة تحمل حالة المشروع.
- **Credentials:** المؤهل الجامعي وقائمة بالشهادات والإنجازات المذكورة.
- **Skills:** مجالات التعلم والتطوير المذكورة في الصفحة.
- **Contact:** روابط LinkedIn وGitHub.

## التشغيل

1. نزّل الملف `index.html` أو انسخ المستودع.
2. افتح الملف في أي متصفح حديث.

لا يحتاج الأمر إلى تثبيت أو خادم أو حزم.

## التعديل

- كل المحتوى موجود داخل `index.html`، في أقسام لها المعرّفات: `about` و`experience` و`projects` و`credentials` و`skills` و`contact`.
- ألوان الصفحة معرّفة كمتغيرات CSS في كتلة `:root` داخل وسم `<style>`.
- عند تغيير حالة مشروع، عدّل نص الحالة داخل بطاقته في قسم `projects`.
- تحتوي الصفحة على سياسة أمان محتوى (Content-Security-Policy) تمنع تنفيذ السكربتات والموارد الخارجية. إذا أُضيف JavaScript لاحقًا، يجب تعديل هذه السياسة أولًا.

## النشر

الصفحة ملف ثابت، ويمكن نشرها عبر GitHub Pages إذا كانت مفعّلة لهذا المستودع. لم يُتحقق من إعدادات Pages لهذا المستودع.

## محتويات أخرى في المستودع

- `SECURITY.md`: سياسة الإبلاغ عن الثغرات.
- `projects/it-operations-documentation-toolkit/`: مشروع منفصل متاح بإصدار v0.3 ويضم README وCHANGELOG وملفي Excel للإصدارين 0.2 و0.3، ومجلدات `academy-pilot` و`docs` و`templates`. هذا المجلد موثّق في ملفه الخاص، ولم يُشرح هنا.

---

# amr-ramadan-profile (English, short)

A static one-page professional profile by Amr Ramadan, IT manager and digital learning trainer. The whole site is a single `index.html` file with no build step and no dependencies.

**What it shows:** About, Experience, Projects (four items: the documentation toolkit is available as v0.3, the other three are planned), Credentials, Skills, and Contact links.

**Run it:** open `index.html` in any modern browser.

**Edit it:** content sits in the sections with ids `about`, `experience`, `projects`, `credentials`, `skills` and `contact`. Colours are CSS variables in `:root`. The page sets a Content-Security-Policy that blocks scripts, so JavaScript needs that policy changed first.

**Publish it:** it can be served from GitHub Pages if Pages is enabled for this repository (not checked).

**Related project:** `projects/it-operations-documentation-toolkit/` is available as v0.3 and has its own README.

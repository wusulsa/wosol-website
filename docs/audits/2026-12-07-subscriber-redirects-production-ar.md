# نشر تحويلي التجديد ودعم المشتركين

التاريخ: 7 ديسمبر 2026، بتوقيت الرياض.
الحالة: نُشر على wosol.net بعد اعتماد المستخدم، والتحقق الحي ناجح.

## مطابقة الإعدادات والنسخة الاحتياطية

أعيد تنزيل .htaccess قبل النشر وطابق أساس الاختبار بايتًا ببايت. حفظت نسخة رجوع محلية rollback.htaccess. رُفع ملف .htaccess وحده إلى public_html ثم أعيد تنزيله للتحقق. بقيت صلاحيته 0644؛ لم تُعدل صلاحيات المجلدات أو ملفات المحتوى.

SHA-256 قبل النشر: cfa24155d580ef685ce1ba86da5e57b13bdc32f52cf228b258b4ff7f2822f512

SHA-256 بعد النشر، مطابق للنسخة المختبرة: 6d416c5b466af773e19d88bec210ffb5e85a0e4433fdb359c6eb0576a14f2214

حُفظت جميع بايتات الإعدادات السابقة وأضيفت القاعدة التالية في بدايتها:

~~~apache
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteCond %{HTTP_HOST} ^(?:www\.)?wosol\.net$ [NC]
RewriteCond %{THE_REQUEST} \s/+(renewal|subscriber-support)/?[?\s]
RewriteRule ^ https://www.wosol.net/%1.html [R=301,L,DPI]
</IfModule>
~~~

## التحقق الحي

نجح 32 اختبارًا من 32 على الموقع الفعلي باستخدام GET وHEAD، مع www وبدونها، ومع الشرطة النهائية وبدونها، ومع معاملات UTM وبدونها.

| المسار | الوجهة | النتيجة |
|---|---|---|
| /renewal و/renewal/ | https://www.wosol.net/renewal.html | 301 ثم 200، دون حلقات |
| /subscriber-support و/subscriber-support/ | https://www.wosol.net/subscriber-support.html | 301 ثم 200، دون حلقات |

كل سلسلة تتكون من استجابتين فقط؛ حُفظت معاملات الرابط. الاختبارات كانت HTTPS؛ لا يتضمن هذا العدد مصفوفة HTTP مستقلة. سبقتها 104 اختبارات ناجحة على Apache معزول، موثقة في التقرير السابق.

## حفظ المحتوى

حُفظت بصمات الاستجابات قبل النشر وبعده لخمسة موارد. جميعها 200 وتطابق SHA-256 كامل:

- renewal.html
- subscriber-support.html
- الرئيسية العربية /
- الرئيسية الإنجليزية /en/
- sitemap.xml

لم تُرفع ملفات HTML أو CSS أو JavaScript أو خريطة. لا تغيير للمحتوى أو الاختيارات أو الحملات. لم تُرسل نماذج أو طلبات فهرسة.

## المراجع والمتبقي

- [تقرير اختبار Apache](2026-12-07-subscriber-redirects-apache-test-ar.md)
- [مطابقة الاستضافة قبل النشر](2026-12-07-subscriber-redirects-hosting-ready-ar.md)
- الأدلة المحلية: site-review-20261207/subscriber-redirects/deploy/live-verification.json وcontent-before.json وlive-after.htaccess وrollback.htaccess.
- المتبقي: متابعة ظهور التحويلين في سجل زحف أحدث؛ نجاح النشر لا يثبت وصول Googlebot أو Bingbot إليهما بعده.

هذا التقرير يحل محل حالة انتظار اعتماد النشر في تقرير الجاهزية السابق.

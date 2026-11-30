# تحسين رابغ وبيشة وlastmod — معاينة فقط

التاريخ: 2026-12-01 (الرياض). الفرع: preview/rabigh-bisha-lastmod-20261201. خط الأساس: 86cd765.

لم يتغير الموقع الرسمي أو الحملات، ولم تُرسل نماذج أو طلبات فهرسة.

## نطاق العمل
- رابغ بالعربية والإنجليزية: تفصيل نقاط الالتقاء وعدد الركاب ووقت الوصول والانتظار، وفصل الذهاب والعودة عند اختلاف المجموعات.
- بيشة بالعربية والإنجليزية: شرح الورديات والعودة المتغيرة وجدولة الفرق بين المواقع دون ادعاء تجربة محلية.
- روابط سياقية متبادلة بين رابغ ومدينة الملك عبدالله الاقتصادية، ورابط من بيشة إلى نقل فرق العمل والمشاريع. لم تُنسخ قائمة المدن ولم تُنشأ روابط جماعية.
- لم تتغير العناوين والوصف التعريفي والقوائم والتذييل وLinkedIn. فُحصت مطابقة محتوى الصفحات الأربع الأساسية للموقع الرسمي قبل التحرير.

## سياسة lastmod
الخريطة ما زالت 66 رابطًا؛ أضيفت تواريخ تأليف فعلية موثقة لست صفحات معدلة في المعاينة. بقيت 60 صفحة دون تاريخ لعدم إثبات تاريخ تعديلها الجوهري. ليست هذه تواريخ نشر على الموقع الرسمي.
يحفظ content/sitemap-lastmod.json التاريخ وبصمة الملف ودليل التغيير؛ يتحقق scripts/update-sitemap-lastmod.py من البصمة والتاريخ وعدم تكرار الرابط. التشغيل المتكرر لا يحدث التواريخ. عند أي تعديل لاحق يجب مراجعة البصمة والتاريخ قبل الإصدار؛ لا تحديث آلي بتاريخ اليوم ولا استخدام تاريخ زحف Google بدل تاريخ المحتوى.

## التحقق والجاهزية
نجحت سلامة XML وعدد الروابط وتطابق نسخ البناء والروابط الداخلية للصفحات الست وحفظ الرأس والتذييل. ظهرت النصوص الأربع وLinkedIn في المتصفح.
المراجعة البصرية غير مكتملة: أداة viewport أعادت 1560 بدل 390 و5464 بدل 1366، وفشل التقاط الصور. لا يوجد تجاوز أفقي في قياس DOM عند 1560، لكنه لا يثبت سلامة الجوال عند 390.
المتبقي قبل اعتماد النشر: تأكيد اكتمال تحديث المعاينة المستضافة، وفحص بصري فعلي 390 وكمبيوتر، ثم موافقة المستخدم على نشر مستقل.

## مقارنة النصوص الدقيقة

### employee-transport-rabigh.html

قبل:

  تخطيط المسار حسب الوجهة  إذا كان الطلب يشمل رابغ ووجهة قريبة مثل مدينة الملك عبدالله الاقتصادية، افصل نقاط الوصول والرحلات لكل موقع. وضّح الانتظار ومتطلبات الدخول بدل افتراض أن المواقع تشترك في المسار نفسه.  

بعد:

  تنظيم نقاط السكن والوصول في رابغ  عند انطلاق الموظفين من أكثر من مقر سكن في رابغ، حدّد عدد الركاب في كل نقطة ووقت وصولهم المطلوب إلى العمل. يُراجع ترتيب الالتقاط ووقت الانتظار لكل نقطة، مع فصل رحلة الذهاب عن العودة عند اختلاف المجموعات أو المواعيد.  إذا كان التشغيل يشمل  مدينة الملك عبدالله الاقتصادية ، فحدّد بوابة الدخول وموقع العمل لكل رحلة ومتطلبات الوصول التي تبلغكم بها الجهة المستقبلة. تُراجع هذه الرحلات كمسارات مستقلة بحسب الطلب، ولا يُفترض أنها ضمن المسار نفسه أو السعر نفسه.  

### en/employee-transport-rabigh/index.html

قبل:

  Plan the route for your destination  If your request covers Rabigh and another destination such as KAEC, separate the endpoints and journeys for each site. Specify waiting time and entry requirements instead of assuming a shared route.  

بعد:

  Planning accommodation pickups and workplace arrivals in Rabigh  When employees travel from several accommodation locations in Rabigh, specify the passenger count at each pickup point and the required arrival time at work. Pickup order and waiting time are reviewed for each stop, with outbound and return journeys planned separately when groups or schedules differ.  If operations include  King Abdullah Economic City (KAEC) , specify the entry gate and workplace for each journey, together with access requirements provided by the receiving organisation. These journeys are assessed as separate routes for your request; they are not assumed to share the same route or price.  

### employee-transport-bisha.html

قبل:

  تخطيط المسار حسب الوجهة  لنقل فرق تعمل في بيشة، أرسل جدول الورديات الأسبوعي وأيام التشغيل وأوقات العودة. وضّح إن كانت العودة ثابتة أو تتغير يوميًا لتحديد عدد الرحلات والانتظار ضمن العرض.  

بعد:

  تنظيم الورديات ورحلات العودة في بيشة  لتنظيم نقل الموظفين في بيشة، يُبنى جدول الرحلات على أيام العمل ومواعيد بدء كل وردية وانتهائها، مع تحديد عدد الركاب لكل رحلة. إذا اختلف موعد العودة عن وقت انتهاء الوردية أو تغيّر بين أيام الأسبوع، يُوضّح ذلك في الجدول لتحديد الرحلات والانتظار ضمن عرض السعر.  للمنشآت التي توزّع فرقها بين أكثر من موقع عمل، تساعد خطة  نقل فرق العمل والمشاريع  على توضيح نقطة السكن والوجهة وموعد الوصول لكل مجموعة. ويُحدّد نطاق تعديل الجدول وآلية التنسيق عند تغيّر الوردية ضمن الاتفاق، سواء كان التشغيل برحلات ثابتة أو نقل ترددي.  

### en/employee-transport-bisha/index.html

قبل:

  Plan the route for your destination  For teams working in Bisha, share the weekly shift schedule, working days and return times. State whether return journeys are fixed or vary daily to define trip counts and waiting time in the quote.  

بعد:

  Planning shifts and return journeys in Bisha  Employee transport in Bisha is scheduled around working days and the start and end of each shift, with passenger numbers specified for every trip. If return times differ from shift end times or vary during the week, these details are included in the schedule to define the journeys and waiting time covered by the quote.  For organisations with teams at several workplaces, a  workforce and project transport  plan identifies the accommodation location, destination and arrival time for each group. The agreement defines the scope of schedule changes and coordination when shifts change, whether operations use fixed trips or recurring shuttles.  

### employee-transport-king-abdullah-economic-city.html

قبل:

من جدة أو رابغ كمسارات

بعد:

من جدة أو  رابغ  كمسارات

### en/employee-transport-king-abdullah-economic-city/index.html

قبل:

from Jeddah or Rabigh are assessed

بعد:

from Jeddah or  Rabigh  are assessed


## إغلاق التحقق من المعاينة المستضافة
تم تأكيد نجاح نشر المعاينة الخاصة للإصدار المرتبط بالمصدر 486722f1d963d0502786539d3ad400c21479c964. لا نشر على wosol.net.
فُحصت الصفحات الست باللغتين داخل المعاينة المستضافة. أصبحت لقطات الشاشة تعمل بعد ضبط التكبير؛ قيس innerWidth فعليًا عند 390 للجوال و1366 للكمبيوتر. لا تجاوز أفقي في الفحص، والفقرات ملتفة دون تداخل ظاهر. بقيت الأقسام الخمسة وLinkedIn وروابط تبديل اللغة.
اختُبر الانتقال الفعلي من المدينة الاقتصادية إلى رابغ والعودة؛ العنوان والصفحة مستقلان. فُحصت بطاقات التغطية العربية والإنجليزية: كل بطاقة تشير إلى مدينتها الخاصة، بما فيها بيشة.
أُعيد إعداد viewport للوضع الطبيعي بعد الفحص. لا تغييرات على المحتوى في هذه المراجعة ولا حملات أو نماذج أو طلبات فهرسة.
الجاهزية: جاهزة لاعتماد المستخدم؛ النشر الرسمي يتطلب إذنًا مستقلًا ومطابقة أحدث نسخة وقت النشر. قيد فحص الجوال السابق مغلق.
رابط المعاينة: https://wosol-ui-review.a-m-alyamani.chatgpt.site


## حالة أحدث: نشر معتمد 2026-12-01
نُشرت الصفحات الست والخريطة فقط على wosol.net بعد مطابقة النسخة الحالية. نجح تحقق اللغتين والكاش والجوال 390 بكسل. أُغلقت مهمة انتظار النشر؛ المتبقي متابعة قراءة المحركات دون طلبات جديدة. [تقرير النشر](2026-12-01-city-release-ar.md).

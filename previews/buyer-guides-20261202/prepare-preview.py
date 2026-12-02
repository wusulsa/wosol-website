from pathlib import Path
import re,json,hashlib,html
BASE=Path('C:/Users/a/.codex/.chatgpt-projects/g-p-68d710694e58819184215ea703227625')
R=BASE/'wosol-performance-20261128'
S=BASE/'wosol-performance-site-20261128/.sites-checkout'
OUT=Path('C:/Users/a/AppData/Local/Temp/wosol-buyers-preview')
OUT.mkdir(exist_ok=True)
CSS='''<style id="buyer-guides-style">.buyer-addition{padding-block:2.5rem;line-height:1.9}.buyer-addition h2{font-size:clamp(1.5rem,3vw,2.2rem);line-height:1.5}.buyer-addition h3{font-size:1.15rem;line-height:1.6;margin:0 0 .5rem}.buyer-addition p{margin:.5rem 0 1rem}.buyer-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}.buyer-card{padding:1.25rem;border:1px solid currentColor;border-radius:14px;min-width:0}.buyer-links{display:flex;flex-wrap:wrap;gap:1rem;margin-top:1rem}.buyer-links a{display:block;padding:.75rem 1rem;border:1px solid currentColor;border-radius:10px;min-height:44px}.buyer-addition a{overflow-wrap:anywhere}.buyer-guide{max-width:900px;margin-inline:auto}.buyer-addition ul{padding-inline-start:1.5rem}@media(max-width:640px){.buyer-grid{grid-template-columns:1fr}.buyer-addition{padding-block:1.75rem}.buyer-links{display:grid;grid-template-columns:1fr}.buyer-card{padding:1rem}}</style>'''
DATA={
'ar':{
'scope_title':'خدمة نقل تُجهّز وفق احتياج منشأتك',
'scope':'نوفر المركبات والسائقين وفق متطلبات التشغيل المتفق عليها، مع شمول التأمين والصيانة. ويُحدد عرض السعر والعقد ترتيبات الوقود، وأيام وساعات التشغيل، والمسارات والرحلات، وفترات الانتظار، وأي خدمات أو تكاليف إضافية، بما يناسب احتياج منشأتك.',
'scope_intro':'يبدأ عرض النقل بفهم مواقع السكن والعمل، وعدد الركاب في كل رحلة أو وردية، وأيام التشغيل وساعاته. ولتوضيح نطاق الاتفاق، تُراجع البنود التالية قبل بدء التشغيل:',
'scope_cards':[['المركبات والسائقون','فئة المركبة وسعتها، وعدد المركبات والسائقين، والتجهيزات المطلوبة.'],['المسارات والرحلات','نقاط الانطلاق والوصول، والمحطات، وعدد رحلات الذهاب والعودة.'],['جدول التشغيل','أيام العمل، ومواعيد الرحلات والورديات، وساعات التغطية المطلوبة.'],['نطاق السعر','التأمين والصيانة مشمولان. أما الوقود والانتظار والساعات والرحلات الإضافية فتُحدد ترتيباتها وتكاليفها حسب الاتفاق.'],['المتابعة والتقارير','جهات التواصل والتنسيق، ونوع التقارير ودورية تقديمها وفق الاتفاق.'],['التغييرات والبدائل','آلية تعديل المسار أو الجدول، وترتيبات التعامل مع تعذر المركبة أو السائق وفق العقد.']],
'scope_end':'سواء احتاجت منشأتك رحلات محددة أو مركبة مخصصة خلال فترة تشغيل متفق عليها، تساعد هذه التفاصيل على إعداد عرض يناسب الاستخدام الفعلي. وتُحدد الالتزامات النهائية والخدمات المشمولة في عرض السعر والعقد.',
'choose_title':'كيف تختار الحافلة المناسبة لنقل موظفيك؟',
'choose_intro':'اختيار الحافلة يبدأ بعدد الركاب، لكنه لا يتوقف عنده. توزيع الموظفين بين مواقع السكن والعمل، ومواعيد الورديات، وطبيعة الرحلة، كلها عوامل تؤثر في فئة المركبة وعدد المركبات المطلوبة.',
'choose_cards':[['احسب الركاب في كل رحلة','قد يختلف عدد الموظفين بين وردية وأخرى. لذلك، يُبنى الاختيار على عدد الركاب المتوقع في كل رحلة، مع توضيح أي تغيّر منتظم خلال الأسبوع.'],['راجع توزيع السكن ومواقع العمل','عندما ينطلق الموظفون من سكن واحد إلى مقر عمل واحد، تختلف الخطة عن نقل مجموعات إلى عدة فروع. وقد تكون مركبة واحدة مناسبة لمسار موحد، بينما تستدعي الوجهات المتزامنة أكثر من مركبة. يُحسم الاختيار بعد مراجعة المواعيد والمسارات.'],['وازن بين المقاعد والأمتعة','تضم فئات حافلات وسل سعات 9 أو 11 راكبًا، و21 راكبًا، و51 راكبًا. وتُراجع الأمتعة والتجهيزات المطلوبة إلى جانب عدد الركاب؛ فعدد المقاعد لا يحدد وحده مساحة الحقائب. وتُؤكد الفئة والسعة والتوافر عند إعداد العرض.'],['حدّد طريقة الاستخدام','هل تحتاج رحلتي ذهاب وعودة، أم رحلات متكررة للورديات، أم مركبة مخصصة خلال ساعات محددة؟ يساعد توضيح الاستخدام على اختيار خطة مناسبة. وعند طلب تغطية تشغيلية على مدار 24 ساعة، تُرتب الخدمة وفق نطاق الاتفاق، ولا يعني ذلك عمل سائق واحد بصورة متواصلة.']],
'choose_end':'لتحديد الخيار المناسب، جهّز عدد الركاب لكل رحلة، ومواقع السكن والعمل، والمواعيد، وأيام التشغيل، وأي متطلبات للأمتعة أو التجهيزات.',
'compare_title':'كيف تقارن عروض نقل الموظفين للشركات؟',
'compare_intro':'تكون مقارنة الأسعار مفيدة عندما تغطي العروض الاحتياج نفسه. فقد يشمل عرض رحلتين يوميًا، بينما يشمل آخر مركبة مخصصة لساعات تشغيل أطول. وقد تختلف أيضًا أعداد المركبات أو خدمات المتابعة أو ترتيبات الانتظار. قبل المقارنة، أرسل إلى الموردين وصفًا موحدًا للمسارات، وأعداد الركاب، والورديات، وأيام التشغيل، ومدة العقد.',
'compare_cards':[['نطاق التشغيل','هل تغطي العروض المسارات والرحلات والأيام نفسها؟'],['المركبات','هل الفئة والسعة والعدد والتجهيزات واضحة؟'],['السعر','ما الخدمات المشمولة؟ وما البنود التي تُحتسب بصورة إضافية؟'],['الانتظار والتغييرات','كيف يُتعامل مع تأخر الانصراف، أو إضافة محطة، أو تغيير الوردية؟'],['استمرارية الخدمة','ما الترتيب المتفق عليه عند تعذر المركبة أو السائق؟'],['التنسيق والمتابعة','من يتابع التشغيل؟ وكيف تُرفع الملاحظات وتُتابع معالجتها؟'],['التقارير','ما البيانات التي تستلمها منشأتك، وبأي دورية؟'],['التعاقد','هل مدة العقد وشروط الدفع والتعديل والإلغاء واضحة؟']],
'compare_end':'لا يكفي أن يكون السعر أقل؛ المهم أن تعرف ما تحصل عليه مقابل السعر، وما قد يترتب على تغير احتياجك أثناء التشغيل. وبعد بدء الخدمة، يمكن متابعة مؤشرات مثل الالتزام بالمواعيد، والرحلات المنفذة، والملاحظات التشغيلية ومدة معالجتها. تُحدد المؤشرات وطريقة قياسها وفق الاتفاق والبيانات المتاحة.',
'guides':'أدلة تساعدك على اختيار خدمة النقل','back':'حلول النقل للجهات والشركات','rental':'تأجير باص مع سائق','fleet':'استعرض فئات الأسطول'},
'en':{
'scope_title':'Transport Arranged Around Your Business Needs',
'scope':'We provide vehicles and drivers in line with your agreed operational requirements, with insurance and maintenance included. The quotation and contract specify fuel arrangements, operating days and hours, routes and trips, waiting periods, and any additional services or charges to suit your business needs.',
'scope_intro':'A transport quote starts with accommodation and workplace locations, passenger numbers for each trip or shift, and operating days and hours. Before operations begin, the following items should be clarified:',
'scope_cards':[['Vehicles and drivers','Vehicle category, seating capacity, number of vehicles and drivers, and required features.'],['Routes and trips','Pickup and drop-off points, intermediate stops, and the number of outbound and return trips.'],['Operating schedule','Working days, departure times, shifts and required service coverage.'],['Pricing scope','Insurance and maintenance are included. Fuel, waiting time, additional hours and extra trips are subject to the agreed arrangements and charges.'],['Coordination and reporting','Operational contacts, report types and reporting frequency, as agreed.'],['Changes and replacement arrangements','How route or schedule changes are handled, and arrangements if a vehicle or driver becomes unavailable, as specified in the contract.']],
'scope_end':'Whether your business needs scheduled trips or a dedicated vehicle during agreed operating hours, defining these details helps align the quote with actual usage. Final commitments and included services are specified in the quotation and contract.',
'choose_title':'How Do You Choose the Right Bus for Employee Transport?',
'choose_intro':'Choosing a bus starts with passenger numbers, but capacity is only part of the decision. Accommodation and workplace locations, shift times and journey requirements also affect the vehicle category and number of vehicles needed.',
'choose_cards':[['Count passengers for each trip','Passenger numbers may vary between shifts. Vehicle selection should therefore reflect the expected load on each trip, including any regular changes during the week.'],['Review accommodation and workplace locations','Transporting employees from one accommodation site to one workplace requires a different plan from serving several branches. A single vehicle may suit one shared route, while simultaneous departures to different destinations may require multiple vehicles. The choice depends on the routes and schedules.'],['Consider both seating and luggage','WOSOL’s bus categories include 9- or 11-seat vehicles, 21-seat buses and 51-seat coaches. Luggage and required features are considered alongside passenger numbers; seating capacity alone does not determine luggage space. Vehicle category, capacity and availability are confirmed when preparing the quote.'],['Define how the service will operate','Do you need outbound and return trips, repeated shift transfers, or a dedicated vehicle during specified hours? Clarifying usage helps shape the appropriate plan. Where 24-hour operational coverage is required, service is arranged within the agreed scope; this does not mean one driver works continuously.']],
'choose_end':'To identify the right option, provide passenger numbers for each trip, accommodation and workplace locations, schedules, operating days, and any luggage or equipment requirements.',
'compare_title':'How Should Your Business Compare Employee Transport Quotes?',
'compare_intro':'Price comparisons are meaningful when quotations cover the same requirements. One offer may include two daily trips, while another provides a dedicated vehicle for longer operating hours. Vehicle numbers, reporting services and waiting arrangements may also differ. Before comparing offers, give suppliers the same brief covering routes, passenger numbers, shifts, operating days and contract duration.',
'compare_cards':[['Operating scope','Do the quotations cover the same routes, trips and working days?'],['Vehicles','Are vehicle category, capacity, quantity and required features clearly specified?'],['Price','Which services are included, and which items incur additional charges?'],['Waiting and changes','How are late departures, additional stops or shift changes handled?'],['Service continuity','What arrangements apply if a vehicle or driver becomes unavailable?'],['Coordination and follow-up','Who oversees operations, and how are issues reported and tracked through resolution?'],['Reporting','What information will your business receive, and how often?'],['Contract terms','Are contract duration, payment, amendment and cancellation terms clear?']],
'compare_end':'A lower price is only one part of the decision. Understanding what the price covers—and what happens when requirements change—makes the comparison more useful. Once operations begin, performance can be reviewed through measures such as punctuality, completed trips, operational issues and resolution times. Metrics and measurement methods should reflect the agreement and available data.',
'guides':'Guides to Help You Choose Your Transport Service','back':'Corporate Transport Solutions','rental':'Bus Rental with a Driver','fleet':'Explore Vehicle Categories'}}
def cards(items):return '<div class="buyer-grid">'+''.join('<article class="buyer-card"><h3>'+html.escape(a)+'</h3><p>'+html.escape(b)+'</p></article>' for a,b in items)+'</div>'
def url(slug,lang):return '/'+('en/'+slug+'/' if lang=='en' else slug)
def links(d,lang):return '<nav class="buyer-links" aria-label="'+d['guides']+'">'+''.join('<a href="'+url(slug,lang)+'">'+d[k+'_title']+'</a>' for slug,k in [('choosing-employee-transport-bus','choose'),('comparing-employee-transport-quotes','compare')])+'</nav>'
def preview(s):
 s=re.sub(r'<meta\b[^>]*name=["\']robots["\'][^>]*>','',s,flags=re.I)
 s=s.replace('</head>','<meta name="robots" content="noindex,nofollow">'+CSS+'</head>')
 s=s.replace('<head>','<head><script>document.addEventListener("submit",function(e){e.preventDefault();e.stopImmediatePropagation();},true);</script>',1)
 return s
evidence=[]
for lang,d in DATA.items():
 rel='corporate-transport-saudi-arabia.html' if lang=='ar' else 'en/corporate-transport-saudi-arabia/index.html'
 original=(R/rel).read_text(encoding='utf8')
 addition='<section id="transport-quote-scope" class="container buyer-addition" aria-labelledby="transport-quote-title"><h2 id="transport-quote-title">'+d['scope_title']+'</h2><p>'+d['scope']+'</p><p>'+d['scope_intro']+'</p>'+cards(d['scope_cards'])+'<p>'+d['scope_end']+'</p><h3>'+d['guides']+'</h3>'+links(d,lang)+'</section>'
 candidate=original.replace('</main>',addition+'</main>',1)
 assert candidate.replace(addition,'',1)==original
 dest=OUT/'candidates'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(candidate,encoding='utf8')
 out=preview(candidate)
 targets=[rel]+(['corporate-transport-saudi-arabia/index.html'] if lang=='ar' else [])
 for t in targets:
  p=S/'dist'/t;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(out,encoding='utf8')
 evidence.append({'file':rel,'original_sha256':hashlib.sha256(original.encode()).hexdigest(),'preserved_exactly':True,'new_sections':1,'faq_unchanged':True})
 for slug,k in [('choosing-employee-transport-bus','choose'),('comparing-employee-transport-quotes','compare')]:
  # Inherit header/footer and brand assets, but give each new guide its own content and metadata.
  page=re.sub(r'<main\b[^>]*>.*?</main>','<main id="main-content"><article class="container buyer-addition buyer-guide"><a href="'+url('corporate-transport-saudi-arabia',lang)+'">'+d['back']+'</a><h1>'+d[k+'_title']+'</h1><p>'+d[k+'_intro']+'</p>'+cards(d[k+'_cards'])+'<p>'+d[k+'_end']+'</p>'+links(d,lang)+'<nav class="buyer-links"><a href="'+url('private-day-trips',lang)+'">'+d['rental']+'</a><a href="'+('/en/' if lang=='en' else '/')+'#fleet">'+d['fleet']+'</a></nav></article></main>',original,flags=re.S)
  page=re.sub(r'<script\b[^>]*type="application/ld\+json"[^>]*>.*?</script>','',page,flags=re.S)
  page=re.sub(r'<title>.*?</title>','<title>'+d[k+'_title']+' | '+('وسل' if lang=='ar' else 'WOSOL')+'</title>',page,flags=re.S)
  page=re.sub(r'<meta\b[^>]*(?:name="description"|property="og:[^"]+"|name="twitter:[^"]+")[^>]*>','',page)
  page=re.sub(r'<link\b[^>]*rel="(?:canonical|alternate)"[^>]*>','',page)
  page=page.replace('</head>','<meta name="description" content="'+html.escape(d[k+'_intro'][:155],quote=True)+'"><link rel="canonical" href="https://www.wosol.net'+url(slug,lang)+'"><link rel="alternate" hreflang="ar" href="https://www.wosol.net/'+slug+'"><link rel="alternate" hreflang="en" href="https://www.wosol.net/en/'+slug+'/"></head>')
  # Language switch inherited from the service template must target the corresponding guide.
  other='en' if lang=='ar' else 'ar'
  page=page.replace('href="'+url('corporate-transport-saudi-arabia',other)+'"','href="'+url(slug,other)+'"')
  paths=[slug+'.html',slug+'/index.html'] if lang=='ar' else ['en/'+slug+'/index.html']
  for t in paths:
   p=S/'dist'/t;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(preview(page),encoding='utf8')
  p=OUT/'candidates'/paths[0];p.parent.mkdir(parents=True,exist_ok=True);p.write_text(page,encoding='utf8')
 # Add only a contextual guide link on the existing rental page.
 rentalrel='private-day-trips.html' if lang=='ar' else 'en/private-day-trips/index.html'
 rental=(R/rentalrel).read_text(encoding='utf8')
 extra='<section class="container buyer-addition"><h2>'+d['guides']+'</h2>'+links(d,lang)+'</section>'
 updated=rental.replace('</main>',extra+'</main>',1)
 assert updated.replace(extra,'',1)==rental
 for t in [rentalrel]+(['private-day-trips/index.html'] if lang=='ar' else []):
  p=S/'dist'/t;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(preview(updated),encoding='utf8')
 evidence.append({'file':rentalrel,'preserved_exactly':True,'new_links':2})
 p=OUT/'candidates'/rentalrel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(updated,encoding='utf8')
(OUT/'preservation.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(evidence,ensure_ascii=False))

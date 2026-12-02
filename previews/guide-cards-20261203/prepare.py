from pathlib import Path
import re,json,hashlib
B=Path(r'C:/Users/a/.codex/.chatgpt-projects/g-p-68d710694e58819184215ea703227625');D=B/'wosol-performance-site-20261128/.sites-checkout/dist';E=B/'wosol-performance-20261128/previews/guide-cards-20261203';E.mkdir(parents=True,exist_ok=True)
style='''<style id="decision-guides-style">.decision-guides{padding-block:2rem}.decision-guides h2{font-size:clamp(1.5rem,3vw,2rem);line-height:1.5;margin:0 0 1.25rem}.decision-guides__grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.25rem}.decision-guides__card{display:flex;flex-direction:column;min-width:0;padding:1.5rem;border:1px solid var(--border,#dfe4e8);border-radius:12px;background:var(--paper);color:var(--ink)}.decision-guides__card h3{font-size:1.25rem;line-height:1.6;margin:0 0 .65rem}.decision-guides__card p{font-size:1rem;line-height:1.9;margin:0 0 1rem}.decision-guides__card a{margin-top:auto;display:inline-flex;align-items:center;min-height:44px;font-size:1rem;font-weight:600;text-decoration:underline;text-underline-offset:.25em;align-self:flex-start}.decision-guides__card a:focus-visible{outline:2px solid currentColor;outline-offset:5px}@media(max-width:640px){.decision-guides__grid{grid-template-columns:1fr}.decision-guides__card{padding:1.25rem}}</style>'''
copy={
'ar':('أدلة تساعدك على اتخاذ القرار',[('اختيار حافلة نقل الموظفين','تعرّف على أثر عدد الركاب والمسارات والورديات في اختيار الفئة المناسبة.','اقرأ دليل اختيار الحافلة','/choosing-employee-transport-bus'),('مقارنة عروض أسعار النقل','قارن نطاق الخدمة ومشمولات السعر وساعات التشغيل قبل اعتماد العرض.','اقرأ دليل مقارنة العروض','/comparing-employee-transport-quotes')]),
'en':('Guides to Help You Make an Informed Decision',[('Choosing a Staff Transport Bus','Understand how passenger numbers, routes and shifts affect your choice of vehicle.','Read the Bus Selection Guide','/en/choosing-employee-transport-bus/'),('Comparing Transport Quotes','Compare the service scope, price inclusions and operating hours before accepting a quote.','Read the Quote Comparison Guide','/en/comparing-employee-transport-quotes/')])}
rows=[]
for rel in ['corporate-transport-saudi-arabia.html','corporate-transport-saudi-arabia/index.html','en/corporate-transport-saudi-arabia/index.html']:
 f=D/rel;old=f.read_text(encoding='utf8');assert 'id="decision-guides"' not in old
 title,cards=copy['en' if rel.startswith('en/') else 'ar'];section='<section id="decision-guides" class="container decision-guides" aria-labelledby="decision-guides-title"><h2 id="decision-guides-title">'+title+'</h2><div class="decision-guides__grid">'+''.join('<article class="decision-guides__card"><h3>'+h+'</h3><p>'+p+'</p><a href="'+u+'">'+a+'</a></article>' for h,p,a,u in cards)+'</div></section>'
 m=re.search(r'<section[^>]*id="operating-patterns".*?</section>',old,re.S);assert m
 new=old[:m.end()]+section+old[m.end():];new=new.replace('</head>',style+'</head>',1)
 assert new.replace(section,'',1).replace(style,'',1)==old
 price=lambda s:re.search(r'<section id="transport-quote-scope".*?</section>',s,re.S).group()
 assert price(old)==price(new)
 for folder,s in [('before',old),('after',new)]:
  dest=E/folder/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(s.encode())
 f.write_bytes(new.encode());rows.append({'file':rel,'before_sha256':hashlib.sha256(old.encode()).hexdigest(),'after_sha256':hashlib.sha256(new.encode()).hexdigest(),'entire_previous_content_preserved':True,'pricing_section_identical':True,'placement':'immediately after operating-patterns'})
(E/'comparison.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8');print('3/3 exact preservation checks passed; only 2 cards and scoped style added per page.')

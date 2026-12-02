from pathlib import Path
import re,shutil,json,hashlib
B=Path('C:/Users/a/.codex/.chatgpt-projects/g-p-68d710694e58819184215ea703227625');D=B/'wosol-performance-site-20261128/.sites-checkout/dist';R=B/'wosol-performance-20261128';P=R/'previews/fleet-real-20261202';P.mkdir(parents=True,exist_ok=True)
photos=[('staria','11.48.20','11.48.21',8,'هيونداي ستاريا','Hyundai Staria'),('hiace','11.35.41','11.36.06',10,'تويوتا هايس وما يعادلها','Toyota Hiace or equivalent'),('coaster','11.35.19','11.34.54','19 / 22 / 25','تويوتا كوستر وما يعادلها','Toyota Coaster or equivalent'),('king-long','11.38.08','11.37.31',50,'كينج لونج','King Long')]
assets=D/'assets/fleet/actual';assets.mkdir(exist_ok=True)
for key,ex,ins,cap,ar,en in photos:
 for kind,time in [('exterior',ex),('interior',ins)]:
  src=Path('C:/Users/a/Downloads')/f'WhatsApp Image 2026-12-02 at {time} PM.jpeg';dest=assets/f'{key}-{kind}.jpg';shutil.copy2(src,dest)
shutil.copytree(assets,P/'assets',dirs_exist_ok=True)
replacements=[('9 أو 11','8 أو 10'),('9، 11','8، 10'),('9, 11','8, 10'),('9 or 11, 21 and 51','8 or 10, 19, 22 or 25, and 50'),('9 or 11','8 or 10'),('9- or 11-','8- or 10-'),('21 راكب','19 أو 22 أو 25 راكب'),('51 راكب','50 راكب'),('21-passenger','19-, 22- or 25-passenger'),('51-passenger','50-passenger'),('21-seat','19-, 22- or 25-seat'),('51-seat','50-seat'),('21 passengers','19, 22 or 25 passengers'),('51 passengers','50 passengers'),('>21</b>','>19 / 22 / 25</b>'),('>51</b>','>50</b>')]
style='<style id="real-fleet-style">.real-fleet{padding-block:3rem}.real-fleet-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.5rem}.real-fleet-card{min-width:0;border:1px solid currentColor;border-radius:16px;padding:1rem}.real-fleet-card h3{font-size:1.3rem;line-height:1.6}.real-fleet-card p{line-height:1.8}.real-fleet-images{display:grid;grid-template-columns:1fr 1fr;gap:.75rem}.real-fleet-images figure{margin:0;min-width:0}.real-fleet-images img{width:100%;height:220px;object-fit:contain;border-radius:8px;background:#eee}.real-fleet-images a{display:block;min-height:44px}.real-fleet-images figcaption{font-size:1rem;padding-block:.5rem}@media(max-width:640px){.real-fleet-grid{grid-template-columns:1fr}.real-fleet-images{grid-template-columns:1fr}.real-fleet-images img{height:auto;max-height:380px}.real-fleet{padding-block:2rem}}</style>'
records=[]
for p in D.rglob('*.html'):
 if p.name=='buyer-mobile-qa.html':continue
 old=p.read_text(encoding='utf8');s=old;used=[]
 for a,b in replacements:
  if a in s:s=s.replace(a,b);used.append([a,b,old.count(a)])
 # New photo gallery is additive; preserve all earlier images and descriptions.
 if p in [D/'index.html',D/'en/index.html']:
  en=p==D/'en/index.html'; title='Explore Our Fleet: Exterior and Interior' if en else 'تعرّف على أسطول وسل من الخارج والداخل'
  intro='Passenger capacities below exclude the driver. Vehicle layout, features and availability are confirmed in the quotation.' if en else 'السعات الموضحة أدناه للركاب دون السائق. تُؤكد سعة المركبة المخصصة وترتيب المقاعد وتجهيزاتها وتوافرها عند إعداد العرض.'
  g='<section id="fleet-real-photos" class="container real-fleet"><h2>'+title+'</h2><p>'+intro+'</p><div class="real-fleet-grid">'
  for key,ex,ins,cap,ar,eng in photos:
   name=eng if en else ar;g+='<article class="real-fleet-card"><h3>'+name+'</h3><p>'+str(cap)+(' passengers, excluding the driver' if en else ' راكبًا، دون السائق')+'</p><div class="real-fleet-images">'
   for kind in ['exterior','interior']:
    label=('Exterior' if kind=='exterior' else 'Interior') if en else ('الصورة الخارجية' if kind=='exterior' else 'الصورة الداخلية')
    src='/assets/fleet/actual/'+key+'-'+kind+'.jpg';g+='<figure><a href="'+src+'" target="_blank" rel="noopener" aria-label="'+label+' — '+name+'"><img src="'+src+'" alt="'+name+' — '+label+'" width="'+('960' if key=='king-long' and kind=='interior' else ('1448' if key=='staria' else '1280'))+'" height="'+('1280' if key=='king-long' and kind=='interior' else ('1086' if key=='staria' else ('960' if key=='king-long' else '852')))+'" loading="lazy" decoding="async"></a><figcaption>'+label+'</figcaption></figure>'
   g+='</div><p>'+('Images show a vehicle in this category; seating layouts and features may vary.' if en else 'الصور تعرض نموذجًا من الفئة؛ وقد يختلف ترتيب المقاعد والتجهيزات بين المركبات.')+'</p></article>'
  g+='</div></section>';s=s.replace('</main>',g+'</main>',1).replace('</head>',style+'</head>',1)
  used.append(['additive_gallery',8])
 if s!=old:
  rel=p.relative_to(D);backup=P/'before'/rel;backup.parent.mkdir(parents=True,exist_ok=True);backup.write_text(old,encoding='utf8');out=P/'after'/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(s,encoding='utf8');p.write_text(s,encoding='utf8');records.append({'file':str(rel),'changes':used,'before_sha256':hashlib.sha256(old.encode()).hexdigest(),'after_sha256':hashlib.sha256(s.encode()).hexdigest()})
(P/'comparison.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
print('Updated preview files:',len(records),'Photos:',len(list(assets.glob('*.jpg'))))

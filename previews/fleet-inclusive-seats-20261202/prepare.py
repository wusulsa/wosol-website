from pathlib import Path
import re,json,hashlib
B=Path('C:/Users/a/.codex/.chatgpt-projects/g-p-68d710694e58819184215ea703227625');R=B/'wosol-performance-20261128';D=B/'wosol-performance-site-20261128/.sites-checkout/dist';P=R/'previews/fleet-inclusive-seats-20261202';P.mkdir(parents=True,exist_ok=True)
pairs=[
('8 ركاب، دون السائق','9 مقاعد شاملة السائق — 8 ركاب + السائق'),('10 ركاب، دون السائق','11 مقعدًا شاملًا السائق — 10 ركاب + السائق'),('19 / 22 / 25 راكبًا، دون السائق','20 أو 23 أو 26 مقعدًا شاملًا السائق — حسب المركبة (19 أو 22 أو 25 راكبًا + السائق)'),('50 راكبًا، دون السائق','51 مقعدًا شاملًا السائق — 50 راكبًا + السائق'),
('8 passengers, excluding the driver','9 seats including the driver — 8 passengers + driver'),('10 passengers, excluding the driver','11 seats including the driver — 10 passengers + driver'),('19 / 22 / 25 passengers, excluding the driver','20, 23 or 26 seats including the driver — depending on the vehicle (19, 22 or 25 passengers + driver)'),('50 passengers, excluding the driver','51 seats including the driver — 50 passengers + driver'),
('السعات الموضحة أدناه للركاب دون السائق.','أعداد المقاعد الموضحة أدناه تشمل مقعد السائق، مع بيان سعة الركاب بصورة منفصلة.'),('Passenger capacities below exclude the driver.','Seat totals below include the driver’s seat; passenger capacities are shown separately.'),
('8 أو 10 راكبًا','9 أو 11 مقعدًا شاملًا السائق'),('19 أو 22 أو 25 راكبًا،','20 أو 23 أو 26 مقعدًا شاملًا السائق،'),('50 راكبًا،','51 مقعدًا شاملًا السائق،'),('50 راكبًا.','51 مقعدًا شاملًا السائق.'),
('8- or 10-seat vehicles, 19-, 22- or 25-seat buses and 50-seat coaches','9- or 11-seat vehicles, 20-, 23- or 26-seat buses and 51-seat coaches (all seat totals include the driver)'),('8- or 10-passenger minibuses, 19-, 22- or 25-passenger mid-size buses and 50-passenger coaches','9- or 11-seat minibuses, 20-, 23- or 26-seat mid-size buses and 51-seat coaches (all seat totals include the driver)'),('8 or 10, 19, 22 or 25, and 50 passenger seats','9 or 11, 20, 23 or 26, and 51 seats, including the driver'),('Minibuses for 8 or 10 passengers','Minibuses with 9 or 11 seats including the driver'),('Mid-size buses for 19, 22 or 25 passengers','Mid-size buses with 20, 23 or 26 seats including the driver'),('Large buses for 50 passengers','Large buses with 51 seats including the driver')]
records=[]
for p in D.rglob('*.html'):
 if 'qa.html' in p.name:continue
 old=p.read_text(encoding='utf8');s=old;ops=[]
 for a,b in pairs:
  if a in s:ops.append({'before':a,'after':b,'count':s.count(a)});s=s.replace(a,b)
 for a,b in [('8، 10','9، 11'),('8, 10','9, 11'),('19 / 22 / 25','20 / 23 / 26'),('50','51')]:
  pat=r'(<b\b[^>]*>)'+re.escape(a)+r'(</b>) (راكب|passengers)'
  def sub(m):return m[1]+b+m[2]+(' مقعدًا شاملًا السائق' if m[3]=='راكب' else ' seats including the driver')
  if re.search(pat,s):ops.append({'pattern':pat,'new_seats':b});s=re.sub(pat,sub,s)
 if s!=old:
  rel=p.relative_to(D)
  for folder,value in [('before',old),('after',s)]:
   f=P/folder/rel;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(value,encoding='utf8')
  p.write_text(s,encoding='utf8');records.append({'file':str(rel),'changes':ops,'photos_preserved':re.findall(r'<img[^>]+>',old)==re.findall(r'<img[^>]+>',s),'links_preserved':re.findall(r'href="[^"]+"',old)==re.findall(r'href="[^"]+"',s)})
assert all(r['photos_preserved'] and r['links_preserved'] for r in records)
(P/'comparison.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
print('Updated',len(records),'preview files; all image and link tags preserved')

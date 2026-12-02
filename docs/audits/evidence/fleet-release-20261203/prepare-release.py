from pathlib import Path
import ast,re,json,hashlib,urllib.request,concurrent.futures,difflib,zipfile,shutil
B=Path(r'C:/Users/a/.codex/.chatgpt-projects/g-p-68d710694e58819184215ea703227625');R=B/'wosol-performance-20261128';D=B/'wosol-performance-site-20261128/.sites-checkout/dist';P=Path(r'C:/Users/a/AppData/Local/Temp/wosol-fleet-release-20261203');P.mkdir(exist_ok=True)
rels=[x['file'].replace('\\','/') for x in json.loads((R/'previews/fleet-real-20261202/comparison.json').read_text())];rels=[x for x in rels if (R/x).exists()]
def fetch(rel):
 url='https://www.wosol.net/'+('' if rel=='index.html' else rel.removesuffix('index.html') if rel.startswith('en/') else rel.removesuffix('.html'))
 req=urllib.request.Request(url+'?fleet_check=20261203',headers={'Cache-Control':'no-cache','User-Agent':'Wosol-Release-Verification'})
 with urllib.request.urlopen(req,timeout=40) as res: return rel,url,res.read()
results=list(concurrent.futures.ThreadPoolExecutor(max_workers=5).map(fetch,rels));records=[]
for rel,url,data in results:
 old=data.decode('utf-8');base=(R/'previews/fleet-real-20261202/before'/rel).read_text(encoding='utf8');final=(D/rel).read_text(encoding='utf8');s=old
 changes=[]
 def getpairs(path,name):
  tree=ast.parse(path.read_text(encoding='utf-8-sig'))
  return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in n.targets))
 for aa,bb in getpairs(R/'previews/fleet-real-20261202/prepare.py','replacements')+getpairs(R/'previews/fleet-inclusive-seats-20261202/prepare.py','pairs'):
  if aa in s:
   changes.append({'before':aa,'after':bb,'count':s.count(aa)});s=s.replace(aa,bb)
 for aa,bb in [('8، 10','9، 11'),('8, 10','9, 11'),('19 / 22 / 25','20 / 23 / 26'),('50','51')]:
  pat=r'(<b\b[^>]*>)'+re.escape(aa)+r'(</b>) (راكب|passengers)'
  s=re.sub(pat,lambda m:m[1]+bb+m[2]+(' مقعدًا شاملًا السائق' if m[3]=='راكب' else ' seats including the driver'),s)
 if rel in ['index.html','en/index.html']:
  gallery=re.search(r'<section id="fleet-real-photos".*?</section>',final,re.S).group()
  style=re.search(r'<style id="real-fleet-style">.*?</style>',final,re.S).group()
  assert 'fleet-real-photos' not in s
  m=re.search(r'<section\b[^>]*\bid="fleet".*?</section>',s,re.S)
  assert m,rel
  s=s[:m.end()]+gallery+s[m.end():]
  s=s.replace('</head>',style+'</head>',1)
  changes.append({'add':'approved-gallery-and-style'})
 assert 'noindex' not in s.lower() or 'noindex' in old.lower()
 assert all(tag in s for tag in re.findall(r'<img\b[^>]*>',old))
 assert all(tag in s for tag in re.findall(r'href="[^"]*"',old))
 for folder,content in [('before',old),('after',s)]:
  f=P/folder/rel;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(content.encode())
 records.append({'file':rel,'url':url,'before_sha256':hashlib.sha256(data).hexdigest(),'after_sha256':hashlib.sha256(s.encode()).hexdigest(),'changes':changes,'previous_images_and_links_preserved':True})
assets=D/'assets/fleet/actual';shutil.copytree(assets,P/'after/assets/fleet/actual',dirs_exist_ok=True)
for label in ['before','after']:
 with zipfile.ZipFile(P/(label+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for f in (P/label).rglob('*'):
   if f.is_file():z.write(f,f.relative_to(P/label).as_posix())
(P/'comparison.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'pages':len(records),'files':[r['file'] for r in records],'photos':len(list(assets.glob('*.jpg'))),'archive':str(P/'after.zip')},ensure_ascii=False))


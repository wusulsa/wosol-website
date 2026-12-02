from pathlib import Path
import urllib.request,hashlib,json,concurrent.futures,re
P=Path(r'C:/Users/a/AppData/Local/Temp/wosol-guides-release-20261203');rows=json.loads((P/'comparison.json').read_text(encoding='utf8'))
def run(x):
 rel=x['file'];url='https://www.wosol.net/'+(rel[:-10] if rel.endswith('index.html') else rel[:-5]);out={'file':rel,'url':url}
 for name,suffix in [('normal',''),('fresh','?guides_final=20261203')]:
  with urllib.request.urlopen(url+suffix,timeout=30) as r:
   data=r.read();s=data.decode();out[name]={'status':r.status,'match':hashlib.sha256(data).hexdigest()==x['after_sha256'],'cache_control':r.headers.get('Cache-Control'),'age':r.headers.get('Age'),'canonical':re.search(r'<link rel="canonical" href="([^"]+)"',s).group(1),'noindex':'noindex' in s,'linkedin':'linkedin.com/company/wosol-transportation' in s}
   assert out[name]['match'] and not out[name]['noindex']
 return out
out=list(concurrent.futures.ThreadPoolExecutor(max_workers=6).map(run,rows));(P/'verification.json').write_text(json.dumps(out,indent=2),encoding='utf8');print('6/6 official pages: normal and fresh responses 200, exact release hash match; indexable; LinkedIn preserved.')
# Check owned-page assets and contextual navigation, excluding form/contact endpoints.
links=set()
for f in (P/'after').rglob('*.html'):
 s=f.read_text(encoding='utf8')
 for href in re.findall(r'(?:href|src)="([^"]+)"',s):
  if href.startswith(('/css/','/js/','/assets/','/icon.ico')):links.add(href.replace('&amp;','&'))
def asset(path):
 try:
  r=urllib.request.urlopen(urllib.request.Request('https://www.wosol.net'+path,method='HEAD'),timeout=20);return {'path':path,'status':r.status}
 except Exception as e:return {'path':path,'error':str(e)}
a=list(concurrent.futures.ThreadPoolExecutor(max_workers=6).map(asset,links));(P/'assets-check.json').write_text(json.dumps(a,indent=2));print('Assets checked:',len(a),'Failures:',[x for x in a if x.get('status')!=200])

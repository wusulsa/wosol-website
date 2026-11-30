from pathlib import Path
import json,hashlib,re,datetime
ROOT=Path(__file__).resolve().parents[1]
def update():
 registry=json.loads((ROOT/'content/sitemap-lastmod.json').read_text(encoding='utf-8'))['pages']
 xml=(ROOT/'sitemap.xml').read_text(encoding='utf-8')
 for url,item in registry.items():
  assert hashlib.sha256((ROOT/item['file']).read_bytes()).hexdigest()==item['sha256'], 'Content changed: review lastmod for '+url
  assert datetime.datetime.fromisoformat(item['lastmod'])<=datetime.datetime.now(datetime.timezone.utc), 'Future date'
  pattern=r'<url><loc>'+re.escape(url)+r'</loc>(?:<lastmod>[^<]*</lastmod>)?</url>'
  xml,count=re.subn(pattern,'<url><loc>'+url+'</loc><lastmod>'+item['lastmod']+'</lastmod></url>',xml)
  assert count==1, 'Missing or duplicated URL: '+url
 (ROOT/'sitemap.xml').write_text(xml,encoding='utf-8')
 print('Verified lastmod entries:',len(registry))
if __name__=='__main__': update()

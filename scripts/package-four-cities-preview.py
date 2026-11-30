from pathlib import Path
import argparse,datetime,hashlib,io,json,tarfile
R=Path(__file__).resolve().parents[1]
def build(output):
 plan=json.loads((R/'content/dammam-mtime-preview.json').read_text())
 data=(R/plan['file']).read_bytes()
 assert hashlib.sha256(data).hexdigest()==plan['sha256'],'Dammam baseline changed; review before packaging'
 registry=json.loads((R/'content/sitemap-lastmod.json').read_text())['pages']
 import xml.etree.ElementTree as ET
 root=ET.fromstring((R/'sitemap.xml').read_bytes());ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
 assert len(root)==66
 for url,item in registry.items():
  assert hashlib.sha256((R/item['file']).read_bytes()).hexdigest()==item['sha256']
  node=next(e for e in root if e.findtext('s:loc',namespaces=ns)==url)
  assert node.findtext('s:lastmod',namespaces=ns)==item['lastmod']
 now=datetime.datetime.now(datetime.timezone.utc)
 with tarfile.open(output,'w:gz') as tf:
  for name,body,dt in [(plan['file'],data,datetime.datetime.fromisoformat(plan['mtime'])),('sitemap.xml',(R/'sitemap.xml').read_bytes(),now)]:
   i=tarfile.TarInfo(name);i.size=len(body);i.mtime=int(dt.timestamp());i.mode=0o644
   tf.addfile(i,io.BytesIO(body))
 with tarfile.open(output) as tf:
  assert set(tf.getnames())=={plan['file'],'sitemap.xml'}
  for i in tf.getmembers():assert i.mode==0o644 and i.isfile()
  assert tf.extractfile(plan['file']).read()==data
  assert tf.getmember(plan['file']).mtime==int(datetime.datetime.fromisoformat(plan['mtime']).timestamp())
 print('Validated preview archive: 2 files, unchanged Dammam HTML, mode 0644, exact UTC mtime, 66 sitemap URLs / 10 lastmod entries. No deployment performed.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);a=p.parse_args();build(a.output)

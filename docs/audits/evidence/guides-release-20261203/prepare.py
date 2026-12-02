from pathlib import Path
import re,json,hashlib,urllib.request,zipfile
B=Path(r'C:/Users/a/.codex/.chatgpt-projects/g-p-68d710694e58819184215ea703227625');D=B/'wosol-performance-site-20261128/.sites-checkout/dist';P=Path(r'C:/Users/a/AppData/Local/Temp/wosol-guides-release-20261203');P.mkdir(exist_ok=True)
H=lambda s:hashlib.sha256(s.encode()).hexdigest()
records=[]
for lang,download,rel,url in [('ar','corporate-transport-saudi-arabia.html','corporate-transport-saudi-arabia.html','corporate-transport-saudi-arabia'),('en','index (2).html','en/corporate-transport-saudi-arabia/index.html','en/corporate-transport-saudi-arabia/')]:
 old=Path('C:/Users/a/Downloads',download).read_text(encoding='utf8')
 live=urllib.request.urlopen('https://www.wosol.net/'+url+'?release_match=20261203',timeout=30).read().decode()
 assert live==old,'Hosting/live mismatch '+lang
 preview=(D/rel).read_text(encoding='utf8');section=re.search(r'<section id="transport-quote-scope".*?</section>',preview,re.S).group();style=re.search(r'<style id="buyer-guides-style">.*?</style>',preview,re.S).group()
 assert 'id="transport-quote-scope"' not in old
 new=old.replace('</main>',section+'</main>',1).replace('</head>',style+'</head>',1)
 assert new.replace(section,'',1).replace(style,'',1)==old
 for group,data in [('before',old),('after',new)]:
  f=P/group/rel;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(data.encode())
 records.append({'file':rel,'url':url,'before_sha256':H(old),'after_sha256':H(new),'preserved_all_original_bytes':True})
 for slug in ['choosing-employee-transport-bus','comparing-employee-transport-quotes']:
  grel=slug+'.html' if lang=='ar' else 'en/'+slug+'/index.html';s=(D/grel).read_text(encoding='utf8')
  s=s.replace('<script>document.addEventListener("submit",function(e){e.preventDefault();e.stopImmediatePropagation();},true);</script>','').replace('content="noindex,nofollow"','content="index,follow"')
  # Use current official header/footer, retaining guide-specific language switch.
  guide_toggle=re.search(r'<a[^>]+id="langToggle".*?</a>',s).group()
  header=re.search(r'<header\b.*?</header>',old,re.S).group();header=re.sub(r'<a[^>]+id="langToggle".*?</a>',lambda m:guide_toggle,header,count=1)
  s=re.sub(r'<header\b.*?</header>',lambda m:header,s,count=1,flags=re.S)
  footer=re.search(r'<footer\b.*?</footer>',old,re.S).group();s=re.sub(r'<footer\b.*?</footer>',lambda m:footer,s,count=1,flags=re.S)
  assert re.search(r'<main\b.*?</main>',s,re.S).group()==re.search(r'<main\b.*?</main>',(D/grel).read_text(encoding='utf8'),re.S).group()
  assert 'noindex' not in s and 'stopImmediatePropagation' not in s and 'chatgpt.site' not in s
  f=P/'after'/grel;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(s.encode())
  records.append({'file':grel,'after_sha256':H(s),'new_page':True,'preview_main_exact_match':True,'official_header_footer_preserved':True})
for label in ['before','after']:
 with zipfile.ZipFile(P/(label+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for f in (P/label).rglob('*'):
   if f.is_file():z.write(f,f.relative_to(P/label).as_posix())
(P/'comparison.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(records,ensure_ascii=False,indent=2))

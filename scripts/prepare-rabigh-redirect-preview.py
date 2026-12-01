from pathlib import Path
import re,json,hashlib,difflib,subprocess
R=Path.cwd()
out=R/'docs/previews/rabigh-redirects'
out.mkdir(parents=True,exist_ok=True)
base=(R/'.htaccess').read_bytes()
block=r"""# Preview candidate: exact Rabigh Arabic aliases only.
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteCond %{HTTP_HOST} ^(?:www\.)?wosol\.net$ [NC]
RewriteCond %{THE_REQUEST} \s/+employee-transport-rabigh(?:\.html|/)[?\s]
RewriteRule ^employee-transport-rabigh(?:\.html)?/?$ https://www.wosol.net/employee-transport-rabigh [R=301,L,DPI]
RewriteCond %{HTTP_HOST} ^(?:www\.)?wosol\.net$ [NC]
RewriteRule ^employee-transport-rabigh$ employee-transport-rabigh.html [END]
</IfModule>

"""
candidate=block.encode()+base
(out/'candidate.htaccess').write_bytes(candidate)
(out/'change.patch').write_text(''.join(difflib.unified_diff(base.decode().splitlines(True),candidate.decode().splitlines(True),fromfile='.htaccess',tofile='candidate.htaccess')),encoding='utf-8')
host=re.compile(r'^(?:www\.)?wosol\.net$',re.I)
request=re.compile(r'\s/+employee-transport-rabigh(?:\.html|/)[?\s]')
rule=re.compile(r'^employee-transport-rabigh(?:\.html)?/?$')
def match(h,req,path): return bool(host.search(h) and request.search(req) and rule.search(path))
cases=[]
for suffix in ['.html','/']:
 for method in ['GET','HEAD']:
  for q in ['', '?utm_source=test']:
   path='employee-transport-rabigh'+suffix
   req=f'{method} /{path}{q} HTTP/1.1'
   assert match('www.wosol.net',req,path)
   cases.append({'request':req,'expected':301,'destination':'https://www.wosol.net/employee-transport-rabigh'+q})
for p in ['employee-transport-rabigh','en/employee-transport-rabigh/','en/employee-transport-rabigh/index.html','employee-transport-bisha/','employee-transport-rabigh.html/','employee-transport-rabigh/other']:
 assert not match('www.wosol.net',f'GET /{p} HTTP/1.1',p)
 cases.append({'request':p,'expected':'no match'})
assert not match('www.wosol.net','GET /employee-transport-rabigh HTTP/1.1','employee-transport-rabigh.html')
assert not match('wosoltransportation.com','GET /employee-transport-rabigh.html HTTP/1.1','employee-transport-rabigh.html')
assert match('wosol.net','GET /employee-transport-rabigh.html HTTP/1.1','employee-transport-rabigh.html')
pages=[]
for f,url in [('employee-transport-rabigh.html','https://www.wosol.net/employee-transport-rabigh'),('en/employee-transport-rabigh/index.html','https://www.wosol.net/en/employee-transport-rabigh/')]:
 data=(R/f).read_bytes()
 assert data==subprocess.check_output(['git','show','HEAD:'+f])
 text=data.decode()
 assert re.search(r'<link\b[^>]*rel=["\']canonical["\'][^>]*href=["\']'+re.escape(url),text)
 pages.append({'file':f,'unchangedFromHEAD':True,'sha256':hashlib.sha256(data).hexdigest(),'canonical':url})
assert candidate[len(block.encode()):]==base
evidence={'previewOnly':True,'validation':'static regex and byte-preservation tests; not Apache runtime','apacheAvailable':False,'baseCommit':subprocess.check_output(['git','rev-parse','HEAD']).decode().strip(),'baseHtaccessSha256':hashlib.sha256(base).hexdigest(),'candidateSha256':hashlib.sha256(candidate).hexdigest(),'existingRulesPreserved':True,'internalRewriteLoopGuard':True,'otherDomainExcluded':True,'cases':cases,'pages':pages,'queryStrings':'preserved (no QSD or replacement query)','deploymentPerformed':False}
(out/'validation.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'cases':len(cases),'pages':pages,'existingRulesPreserved':True,'runtimeTest':False}))
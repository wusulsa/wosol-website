from pathlib import Path
import subprocess,shutil,time,http.client,ssl,hashlib,json
R=Path.cwd()
import os
L=Path(os.environ['TEMP'])/'wosol-apache-rabigh-lab'
A=L/'Apache24'; D=L/'www'; D.mkdir(exist_ok=True)
for name in ['employee-transport-rabigh.html','employee-transport-bisha.html','employee-transport-king-abdullah-economic-city.html']:
 shutil.copy2(R/name,D/name)
for city in ['rabigh','bisha','king-abdullah-economic-city']:
 p=Path('en')/('employee-transport-'+city)/'index.html'
 (D/p).parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/p,D/p)
shutil.copy2(R/'docs/previews/rabigh-redirects/candidate.htaccess',D/'.htaccess')
subprocess.run([str(A/'bin/openssl.exe'),'req','-x509','-newkey','rsa:2048','-nodes','-keyout',str(L/'key.pem'),'-out',str(L/'cert.pem'),'-days','1','-subj','/CN=www.wosol.net'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
base=f'''ServerRoot "{A.as_posix()}"
Listen 127.0.0.1:18443
ServerName www.wosol.net:443
PidFile "{L.as_posix()}/httpd.pid"
ErrorLog "{L.as_posix()}/error.log"
LogLevel warn
'''
for m in ['authz_core','authz_host','mime','dir','negotiation','rewrite','ssl']:
 base+=f'LoadModule {m}_module modules/mod_{m}.so\n'
base+=f'''TypesConfig "{A.as_posix()}/conf/mime.types"
DocumentRoot "{D.as_posix()}"
SSLEngine on
SSLCertificateFile "{L.as_posix()}/cert.pem"
SSLCertificateKeyFile "{L.as_posix()}/key.pem"
DirectoryIndex index.html
<Directory "{D.as_posix()}">
AllowOverride All
Require all granted
Options +FollowSymLinks {{OPTIONS}}
</Directory>
'''
ctx=ssl._create_unverified_context()
def fetch(path,method='GET'):
 c=http.client.HTTPSConnection('127.0.0.1',18443,context=ctx,timeout=10)
 c.request(method,path,headers={'Host':'www.wosol.net'})
 r=c.getresponse(); body=r.read(); row={'path':path,'method':method,'status':r.status,'location':r.getheader('Location'),'sha256':hashlib.sha256(body).hexdigest() if method=='GET' else None}; c.close();return row
results=[]
for mode in ['+MultiViews','-MultiViews']:
 conf=L/'lab.conf';conf.write_text(base.replace('{OPTIONS}',mode))
 subprocess.run([str(A/'bin/httpd.exe'),'-t','-f',str(conf)],check=True)
 p=subprocess.Popen([str(A/'bin/httpd.exe'),'-X','-f',str(conf)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=0x08000000)
 try:
  time.sleep(2)
  rows=[]
  for method in ['GET','HEAD']:
   for path in ['/employee-transport-rabigh.html','/employee-transport-rabigh/','/employee-transport-rabigh.html?utm_source=test','/employee-transport-rabigh/?utm_source=test','/employee-transport-rabigh','/en/employee-transport-rabigh/']:
    first=fetch(path,method);chain=[first]
    if first['status'] in [301,302]:
     loc=first['location']; assert loc.startswith('https://www.wosol.net/')
     chain.append(fetch(loc.removeprefix('https://www.wosol.net'),method))
    rows.append(chain)
  results.append({'mode':mode,'requests':rows})
 finally:
  p.terminate();p.wait(timeout=10)
(L/'runtime-results.json').write_text(json.dumps(results,indent=2))
print(json.dumps([{'mode':r['mode'],'chains':[[x['status'] for x in c] for c in r['requests']]} for r in results]))
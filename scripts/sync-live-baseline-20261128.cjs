// Read-only HTTP snapshot; writes only this isolated checkout, never hosting.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const root=path.resolve(__dirname,'..'), origin='https://www.wosol.net';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
async function get(url){const r=await fetch(url);if(!r.ok)throw Error(url+' '+r.status);return Buffer.from(await r.arrayBuffer());}
(async()=>{
 const map=await get(origin+'/sitemap.xml'), urls=[...map.toString().matchAll(/<loc>(.*?)<\/loc>/g)].map(m=>m[1]);
 const pages=[], evidence=[], assets=new Set();
 for(const url of urls){
  if(/\/register\/?$/.test(url))continue;
  const u=new URL(url);if(u.origin!==origin)throw Error('Unexpected origin');
  const file=u.pathname==='/'?'index.html':u.pathname.endsWith('/')?u.pathname.slice(1)+'index.html':u.pathname.slice(1)+'.html';
  const data=await get(url), html=data.toString();
  if(!html.includes('rel="canonical"')||/content="noindex/.test(html))throw Error('Invalid production page '+url);
  for(const base of [root,path.join(root,'content/approved-site')]){const p=path.join(base,file);fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,data);}
  pages.push(file);evidence.push({url,file,sha256:hash(data)});
  for(const m of html.matchAll(/(?:src|href)="(\/(?:assets|css|js)\/[^"?#]+)(?:[^" ]*)"|url\(['"]?(\/(?:assets|css|js)\/[^)'"?#]+)/g))assets.add(m[1]||m[2]);
  for(const m of html.matchAll(/srcset="([^"]+)"/g))for(const s of m[1].split(',')){const p=s.trim().split(/\s/)[0];if(p.startsWith('/assets/'))assets.add(p);}
 }
 for(const a of ['/icon.ico','/logo.png',...assets]){const data=await get(origin+a),p=path.join(root,a.slice(1));fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,data);}
 fs.writeFileSync(path.join(root,'sitemap.xml'),map);
 fs.writeFileSync(path.join(root,'content/approved-site/manifest.json'),JSON.stringify({source:'Verified public production snapshot',capturedAt:new Date().toISOString(),pages},null,2)+'\n');
 fs.mkdirSync(path.join(root,'docs/audits/evidence'),{recursive:true});
 fs.writeFileSync(path.join(root,'docs/audits/evidence/2026-11-28-build-alignment.json'),JSON.stringify({capturedAt:new Date().toISOString(),pages:evidence,assets:[...assets],sitemapUrls:urls.length},null,2));
 console.log(JSON.stringify({pages:pages.length,assets:assets.size,sitemapUrls:urls.length}));
})();

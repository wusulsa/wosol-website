const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const sharp=require(process.env.WOSOL_SHARP_MODULE||'sharp');
const root=path.resolve(__dirname,'..'),out=path.resolve(root,'../wosol-performance-site-20261128/.sites-checkout/dist');
const manifest=require('../content/approved-site/manifest.json');
(async()=>{
 for(const d of ['assets','css','js'])fs.cpSync(path.join(root,d),path.join(out,d),{recursive:true});
 for(const p of ['icon.ico','logo.png'])fs.copyFileSync(path.join(root,p),path.join(out,p));
 const sizes=[];
 for(const width of [480,768]){const b=await sharp(path.join(root,'assets/profile-2026/hero-approved-20261125.webp')).resize({width}).webp({quality:95,effort:6}).toBuffer();const name=`hero-approved-20261128-${width}.webp`;fs.writeFileSync(path.join(out,'assets/profile-2026',name),b);sizes.push({width,bytes:b.length,name});}
 const srcset=sizes.map(s=>`/assets/profile-2026/${s.name} ${s.width}w`).concat('/assets/profile-2026/hero-approved-20261125.webp 1179w').join(', ');
 const responsive='(max-width: 768px) 100vw, 50vw';
 for(const file of manifest.pages){let h=fs.readFileSync(path.join(root,'content/approved-site',file),'utf8');
  h=h.replace(/(<meta name="robots" content=")[^"]+/, '$1noindex,nofollow');
  h=h.replace('</head>',`<meta http-equiv="Content-Security-Policy" content="connect-src 'none'; form-action 'none'; frame-src 'none'"><script>document.addEventListener('submit',e=>{e.preventDefault();e.stopImmediatePropagation()},true)</script></head>`);
  h=h.replace(/<script\b[^>]*src="[^" ]*measurement[^" ]*"[^>]*><\/script>/g,'');
  if(file==='index.html'||file==='en/index.html'){
   h=h.replace(/(<img class="signature-hero__art")/,`$1 srcset="${srcset}" sizes="${responsive}"`);
   h=h.replace(/(<link data-home-priority rel="preload" as="image")/,`$1 imagesrcset="${srcset}" imagesizes="${responsive}"`);
  }
  const p=path.join(out,file);fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,h);
  if(!file.startsWith('en/')&&file!=='index.html'){const clean=path.join(out,file.replace(/\.html$/,''),'index.html');fs.mkdirSync(path.dirname(clean),{recursive:true});fs.writeFileSync(clean,h);}
 }
 fs.writeFileSync(path.join(root,'docs/audits/evidence/2026-11-28-mobile-image-preview.json'),JSON.stringify({originalBytes:149488,variants:sizes,pages:manifest.pages.length,productionChanged:false},null,2));
 console.log(JSON.stringify({preview:out,sizes}));
})();

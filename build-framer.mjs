// Vercel build: copies the hand-built Home + assets, and mirrors inner pages from the published Framer site.
import fs from 'fs'; import path from 'path';
const SRC='https://uallam-studio.framer.website';
const PAGES=['about','experiments','work','work/hemaya','work/dento-lab','work/first-step','work/bookoo','work/ain'];
const OUT='dist';
fs.rmSync(OUT,{recursive:true,force:true});fs.mkdirSync(OUT);
for(const f of fs.readdirSync('.')){ if(['dist','.git','node_modules','.vercel'].includes(f))continue; fs.cpSync(f,path.join(OUT,f),{recursive:true}); }
const HEAD=`<script>addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.target==='_blank'||e.metaKey||e.ctrlKey||e.shiftKey)return;var u=new URL(a.href,location.href);if(u.origin!==location.origin)return;if(u.pathname===location.pathname&&u.hash)return;e.preventDefault();e.stopImmediatePropagation();setTimeout(function(){location.href=u.href},130)},true)</script><style>#__framer-badge-container,.__framer-badge{display:none!important}</style>`;
for(const p of PAGES){
  const r=await fetch(`${SRC}/${p}`,{headers:{'user-agent':'Mozilla/5.0'}});
  if(!r.ok) throw new Error(p+' '+r.status);
  let h=await r.text();
  h=h.replace(/<script[^>]*framer\.com\/edit[^>]*><\/script>/g,'')
     .replace(/<link rel="canonical"[^>]*>/g,'')
     .replace(/https:\/\/uallam-studio\.framer\.website/g,'https://usamaallam.vercel.app')
     .replace(/<head>/,'<head>'+HEAD);
  const f=path.join(OUT,p+'.html'); fs.mkdirSync(path.dirname(f),{recursive:true}); fs.writeFileSync(f,h);
  console.log('ok',p,h.length);
}

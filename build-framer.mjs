// Vercel build: copies the hand-built Home + assets, and mirrors inner pages from the published Framer site.
import fs from 'fs'; import path from 'path';
const SRC='https://uallam-studio.framer.website';
const PAGES=['about','experiments','work','work/hemaya','work/dento-lab','work/first-step','work/bookoo','work/ain'];
const OUT='dist';
const SEO=JSON.parse(fs.readFileSync('seo.json','utf8'));const SITE='https://usamaallam.vercel.app';
const esc=s=>s.replace(/&/g,'&amp;').replace(/"/g,'&quot;');
const FR=JSON.parse(fs.readFileSync('navfrag.json','utf8'));
const actOf=p=>p.startsWith('experiments')?'Experiments':p.startsWith('about')?'About me':'Work';
fs.rmSync(OUT,{recursive:true,force:true});fs.mkdirSync(OUT);
for(const f of fs.readdirSync('.')){ if(['dist','.git','node_modules','.vercel'].includes(f))continue; fs.cpSync(f,path.join(OUT,f),{recursive:true}); }
const HEAD=`<script>try{var c=document.documentElement.classList,s=JSON.parse(localStorage.getItem("a11y")||"{}");if(s.still||(s.still===undefined&&matchMedia("(prefers-reduced-motion: reduce)").matches))c.add("a11y-still");if(s.space)c.add("a11y-space");if(s.links)c.add("a11y-links")}catch(e){}</script><script>addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.target==='_blank'||e.metaKey||e.ctrlKey||e.shiftKey)return;var u=new URL(a.href,location.href);if(u.origin!==location.origin)return;if(u.pathname===location.pathname&&u.hash)return;e.preventDefault();e.stopImmediatePropagation();try{var A=window.AudioContext||window.webkitAudioContext;var c=window.__ck||(window.__ck=new A());c.resume&&c.resume();var t=c.currentTime,o=c.createOscillator(),g=c.createGain();o.type='sine';o.frequency.setValueAtTime(180,t);o.frequency.exponentialRampToValueAtTime(90,t+0.08);g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(0.3,t+0.003);g.gain.exponentialRampToValueAtTime(0.0001,t+0.12);o.connect(g);g.connect(c.destination);o.start(t);o.stop(t+0.13)}catch(_){}setTimeout(function(){location.href=u.href},70)},true)</script><style>#__framer-badge-container,.__framer-badge{display:none!important}[data-framer-name^="Caution Tape"]{background:transparent!important;padding:0!important}</style>`;
for(const p of PAGES){
  const r=await fetch(`${SRC}/${p}`,{headers:{'user-agent':'Mozilla/5.0'}});
  if(!r.ok) throw new Error(p+' '+r.status);
  let h=await r.text();
  h=h.replace(/<title>([^<]*)<\/title>/,(x,t)=>'<title>'+t.replace(/Hemaya App(?: Solution)?\b/,'Hemaya Mobile App')+'</title>');
  h=h.replace(/<script[^>]*framer\.com\/edit[^>]*><\/script>/g,'')
     .replace(/<link rel="canonical"[^>]*>/g,'')
     .replace(/https:\/\/uallam-studio\.framer\.website/g,'https://usamaallam.vercel.app')
     .replace(/https:\/\/framerusercontent\.com\/assets\/[A-Za-z0-9]+\.pdf/g,'/assets/Usama-Allam-CV.pdf')
     .replace(/osamaalaa20000@gmail\.com/g,'usamaalllam@gmail.com')
     .replace(/<html([^>]*)>/,(m,a)=>/\blang=/.test(a)?m:'<html lang="en"'+a+'>')
     .replace(/<meta[^>]+name="description"[^>]*>/g,'')
     .replace(/<meta[^>]+(?:property|name)="(?:og:[a-z:_]+|twitter:[a-z:_]+)"[^>]*>/g,'')
     .replace(/<head>/,()=>{const t=(h.match(/<title>([^<]*)<\/title>/)||[])[1]||'Usama Allam';const d=esc(SEO[p]||'');const u=SITE+'/'+p;
        return '<head><meta name="description" content="'+d+'"><link rel="canonical" href="'+u+'"><meta property="og:type" content="website"><meta property="og:site_name" content="Usama Allam"><meta property="og:url" content="'+u+'"><meta property="og:title" content="'+t+'"><meta property="og:description" content="'+d+'"><meta property="og:image" content="'+SITE+'/assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Usama Allam, Product Designer"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="'+t+'"><meta name="twitter:description" content="'+d+'"><meta name="twitter:image" content="'+SITE+'/assets/og.png">';})
     .replace(/<head>/,'<head>'+HEAD+'<link rel="stylesheet" href="/assets/nav.css"><link rel="stylesheet" href="/assets/fr-fix.css">')
     .replace(/<body([^>]*)>/,(m)=>m+FR[actOf(p)])
     .replace(/<\/body>/,'<script src="/assets/nav.js" defer></script><script src="/assets/fx.js" defer></script><script src="/assets/a11y.js" defer></script><script src="/assets/fr-fix.js" defer></script></body>');
  const f=path.join(OUT,p+'.html'); fs.mkdirSync(path.dirname(f),{recursive:true}); fs.writeFileSync(f,h);
  console.log('ok',p,h.length);
}

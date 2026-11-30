// Vercel build: copies the hand-built Home + assets, and mirrors inner pages from the published Framer site.
import fs from 'fs'; import path from 'path';
const SRC='https://uallam-studio.framer.website';
const PAGES=['about','experiments','work','work/hemaya','work/dento-lab','work/first-step','work/bookoo','work/ain'];
const OUT='dist';
const FR=JSON.parse(fs.readFileSync('navfrag.json','utf8'));
const actOf=p=>p.startsWith('experiments')?'Experiments':p.startsWith('about')?'About me':'Work';
fs.rmSync(OUT,{recursive:true,force:true});fs.mkdirSync(OUT);
for(const f of fs.readdirSync('.')){ if(['dist','.git','node_modules','.vercel'].includes(f))continue; fs.cpSync(f,path.join(OUT,f),{recursive:true}); }
const HEAD=`<script>try{var c=document.documentElement.classList,s=JSON.parse(localStorage.getItem("a11y")||"{}");if(s.still||(s.still===undefined&&matchMedia("(prefers-reduced-motion: reduce)").matches))c.add("a11y-still");if(s.space)c.add("a11y-space");if(s.links)c.add("a11y-links")}catch(e){}</script><script>addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.target==='_blank'||e.metaKey||e.ctrlKey||e.shiftKey)return;var u=new URL(a.href,location.href);if(u.origin!==location.origin)return;if(u.pathname===location.pathname&&u.hash)return;e.preventDefault();e.stopImmediatePropagation();try{var A=window.AudioContext||window.webkitAudioContext;var c=window.__ck||(window.__ck=new A());c.resume&&c.resume();var t=c.currentTime,o=c.createOscillator(),g=c.createGain();o.type='sine';o.frequency.setValueAtTime(180,t);o.frequency.exponentialRampToValueAtTime(90,t+0.08);g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(0.3,t+0.003);g.gain.exponentialRampToValueAtTime(0.0001,t+0.12);o.connect(g);g.connect(c.destination);o.start(t);o.stop(t+0.13)}catch(_){}setTimeout(function(){location.href=u.href},70)},true)</script><style>#__framer-badge-container,.__framer-badge{display:none!important}[data-framer-name^="Caution Tape"]{background:transparent!important;padding:0!important}</style>`;
for(const p of PAGES){
  const r=await fetch(`${SRC}/${p}`,{headers:{'user-agent':'Mozilla/5.0'}});
  if(!r.ok) throw new Error(p+' '+r.status);
  let h=await r.text();
  h=h.replace(/<script[^>]*framer\.com\/edit[^>]*><\/script>/g,'')
     .replace(/<link rel="canonical"[^>]*>/g,'')
     .replace(/https:\/\/uallam-studio\.framer\.website/g,'https://usamaallam.vercel.app')
     .replace(/https:\/\/framerusercontent\.com\/assets\/[A-Za-z0-9]+\.pdf/g,'/assets/Usama-Allam-CV.pdf')
     .replace(/osamaalaa20000@gmail\.com/g,'usamaalllam@gmail.com')
     .replace(/<head>/,'<head>'+HEAD+'<link rel="stylesheet" href="/assets/nav.css">')
     .replace(/<body([^>]*)>/,(m)=>m+FR[actOf(p)])
<<<<<<< HEAD
     .replace(/<\/body>/,'<script src="/assets/nav.js" defer></script><script src="/assets/fx.js" defer></script><script src="https://cdn.jsdelivr.net/npm/sienna-accessibility@latest/dist/sienna-accessibility.umd.js" defer></script></body>');
=======
     .replace(/<\/body>/,'<script src="/assets/nav.js" defer></script><script src="/assets/fx.js" defer></script><script src="/assets/a11y.js" defer></script></body>');
>>>>>>> parent of aa4ce6e (Revert "A11y: built-in accessibility settings (stop motion, readable spacing, underline links, high contrast reading view), heading order fix, keyboard-scrollable carousels, labelled navs, burger state")
  const f=path.join(OUT,p+'.html'); fs.mkdirSync(path.dirname(f),{recursive:true}); fs.writeFileSync(f,h);
  console.log('ok',p,h.length);
}

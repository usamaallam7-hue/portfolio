# Horizon Dahab case study: story sections (exec'd from build.py)
def hz_sec(n, label, title, body):
    return f'<header class="hs-head"><span class="hs-k">{n} · {label}</span><h2>{title}</h2>{body}</header>'

def hz_vid(k, w, h, alt, cls="hz-v"):
    return f'<video class="{cls}" muted loop playsinline preload="none" poster="/assets/horizon/{k}-poster.jpg" data-src="/assets/horizon/{k}.mp4" width="{w}" height="{h}" aria-label="{alt}"></video>'

def hz_img(name, w, h, alt):
    return f'<img src="/assets/horizon/{name}.jpg" srcset="/assets/horizon/{name}-m.jpg 1200w, /assets/horizon/{name}.jpg 2400w" sizes="(max-width:1199.98px) 100vw, 1200px" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">'

HZ_SCORES = [("Visual design", 3.5), ("Responsive", 3.5), ("Nielsen heuristics", 3.0), ("WCAG 2.2 AA", 3.0), ("Contrast and colour", 3.0),
             ("Interaction design", 3.0), ("Usability", 3.0), ("Accessibility in use", 3.0), ("Performance", 3.0), ("UX writing", 2.5),
             ("Consistency", 2.5), ("Navigation and IA", 2.5), ("Content and microcopy", 2.5), ("Trust and credibility", 2.0)]
HZ_SW = [("Horizon Navy", "#0E2F4E", "Logo, headings, dark sections"), ("Horizon Gold", "#C7A16E", "Sun, fine lines, accents"),
         ("Deep Gold", "#856637", "Buttons and small labels"), ("Sea Blue", "#2D6A96", "Dive centre only"),
         ("Limestone", "#F4EEE4", "Page background"), ("Ink", "#1D211F", "Body text")]
HZ_TABS = [("Home", "16", 1400, 874, "#0b0d12"), ("Rooms", "18", 1400, 800, "#141110"), ("Stay & Dive", "21", 1400, 760, "#0d1a2c"), ("Booking", "26", 2100, 1470, "#ffffff")]

_scores = "".join(f'<li><span>{n}</span><i><b style="--w:{s/5*100:.0f}%"></b></i><em>{s:.1f}</em></li>' for n, s in HZ_SCORES)
_sw = "".join(f'<button type="button" class="hs-sw" data-hex="{h}"><i style="background:{h}"></i><b>{n}</b><span>{h}</span><small>{u}</small></button>' for n, h, u in HZ_SW)
_tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-i="{i}">{t}</button>' for i, (t, *_ ) in enumerate(HZ_TABS))
_panes = "".join(f'<div class="hs-pane{" on" if i == 0 else ""}" style="background:{bg}">{hz_vid(k, w, h, t + " page of the new Horizon Dahab website", "hz-v hs-tv")}</div>' for i, (t, k, w, h, bg) in enumerate(HZ_TABS))

HZ_STORY = f'''
<figure class="hs-media hs-first"><img src="/assets/horizon/hero.jpg" srcset="/assets/horizon/hero-m.jpg 1200w, /assets/horizon/hero.jpg 2400w" sizes="(max-width:1199.98px) 100vw, 1200px" width="2400" height="1350" alt="A laptop showing the new Horizon Dahab home page, on the water in front of the Dahab mountains" decoding="async"></figure>

<section class="hs">{hz_sec("01", "The Challenge", "A Hotel Hidden Behind 63 Trips",
 "<p>Horizon Dahab is a small hotel around a courtyard pool, a 12-minute walk from the Octopus World dive centre. Its old website had 82 pages, and 63 of them were trips. Only 4 were about the rooms, and none of them showed a price.</p><p>A guest who wanted to book got three different answers: Booking.com from the home page, WhatsApp from the header, and Booking.com again from the rooms.</p>")}
<div class="hs-stats">
<div><b data-n="82">82</b><span>pages on the old site</span></div>
<div><b data-n="63">63</b><span>of them were trips</span></div>
<div><b data-n="0" data-suf=" of 4">0 of 4</b><span>rooms showed a price</span></div>
<div><b data-n="3">3</b><span>ways to book one room</span></div>
</div></section>

<figure class="hs-media">{hz_img("11", 2400, 1543, "Boats on the water in front of the mountains in Dahab")}</figure>

<section class="hs">{hz_sec("02", "The Audit", "82 Pages, Checked Rule by Rule",
 "<p>I went through every page against Nielsen&rsquo;s heuristics, WCAG 2.2 AA and 12 more lenses. The site looked calm and premium, but it scored 2.9 out of 5, and trust scored lowest: the reviews on the hotel&rsquo;s home page were about the dive centre.</p>")}
<div class="hs-audit"><div class="hs-score"><b data-n="2.9" data-dec="1">2.9</b><span>out of 5, overall</span></div><ul class="hs-bars">{_scores}</ul></div>
<div class="hs-cards">
<div><em>01</em><h3>What worked</h3><p>Real photos of the hotel, a solid accessibility base with focus rings and alt text on every image, and a trip search with filters.</p></div>
<div><em>02</em><h3>What was broken</h3><p>No room prices, three routes for one &ldquo;Book&rdquo; button, no cancellation terms on any of the 82 pages, and 63 trip pages without a photo.</p></div>
<div><em>03</em><h3>The opportunity</h3><p>Put the hotel first: the rooms with their prices, the rules a guest needs before paying, and one clear way to ask for a stay.</p></div>
</div></section>

<section class="hs">{hz_sec("03", "Structure", "From 82 Pages Down to 16",
 "<p>Trips moved out, the rooms moved up, and the rules that used to hide in WhatsApp messages got pages of their own. Scroll to watch the old site turn into the new one.</p>")}</section>
<div class="hs-ia" id="hs-ia"><div class="hs-ia-in">
<div class="hs-ia-top"><b class="hs-ia-n">82</b><span class="hs-ia-cap">pages on the old site</span></div>
<div class="hs-ia-stage" aria-hidden="true"><svg class="hs-ia-lines"></svg></div>
<ul class="hs-ia-key"><li><i style="background:#6b5a3e"></i>Trips</li><li><i style="background:#C7A16E"></i>Rooms</li><li><i style="background:#2D6A96"></i>Diving</li><li><i style="background:#5f6f68"></i>Dahab and guides</li><li><i style="background:#8a8a8a"></i>Other</li></ul>
<p class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">The new site map: Home; main menu with Rooms, Check Availability, Stay and Dive, Offers, About Us and Contact; four room pages: Single, Double, Triple and Dormitory; and five pages in the footer: Booking Terms, Cancellation and Refunds, House Rules, Privacy Policy and Cookie Policy.</p>
</div></div>

<section class="hs">{hz_sec("04", "Identity", "Colours Taken From Dahab",
 "<p>Navy from the sea at night, gold from the wall lights, limestone from the houses on the shore. Sea blue is kept for the dive centre&rsquo;s buttons only. Tap a colour to copy it.</p>")}
<div class="hs-sws">{_sw}</div>
<div class="hs-type">
<div class="hs-t1"><small>Headings · Cormorant Garamond</small><p>A Calm Base <em>For Your Days in Dahab</em></p></div>
<div class="hs-t2"><small>Text and buttons · Plus Jakarta Sans</small><p>Comfortable rooms around a courtyard pool and a team that lives here. Nothing to pay yet.</p><span class="hs-btn">Check Availability</span></div>
<div class="hs-t3"><img src="/assets/horizon/card-logo.png" alt="Horizon Dahab logo" width="2056" height="448" loading="lazy"><small>The H stands like two stone pillars, with the sun resting on the horizon between them.</small></div>
</div></section>

<figure class="hs-media">{hz_img("divers", 2182, 1166, "Four divers at the surface of the Red Sea")}</figure>

<section class="hs">{hz_sec("05", "Final UI", "16 Pages, One Way to Book",
 "<p>Every room shows its price before you ask. Every Check Availability button leads to one request form, with nothing to pay when you send it. Stay &amp; Dive walks you from your room to the reef in one scroll.</p>")}
<div class="hs-browser"><div class="hs-bar"><i></i><i></i><i></i><span>horizondahab.com</span></div>
<div class="hs-tabs" role="tablist" aria-label="Pages of the new website">{_tabs}</div>
<div class="hs-screen">{_panes}</div></div>
<figure class="hs-media hs-phones">{hz_vid("30", 1400, 874, "The new site scrolling on two phones")}</figure>
<p class="hs-note">Built for the phone in a guest&rsquo;s hand: the booking button stays at the bottom of the screen, and forms stack in one column.</p>
</section>

<section class="hs">{hz_sec("06", "Result", "Live on 24 December 2026", "")}
<div class="hs-ba"><div class="hs-ba-h"><span></span><b>Before</b><b>After</b></div>
<div><span>Pages</span><s>82</s><strong>16</strong></div>
<div><span>Rooms with a price</span><s>0 of 4</s><strong>4 of 4</strong></div>
<div><span>Ways to book</span><s>3</s><strong>1 request form</strong></div>
<div><span>Cancellation terms</span><s>Not on the site</s><strong>On every room</strong></div>
</div></section>
'''

HZ_STORY_CSS = '''<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,600&family=Plus+Jakarta+Sans:wght@400;600&display=swap" rel="stylesheet"><style>
.hs-media{margin:96px 0 0;border-radius:24px;overflow:hidden;box-shadow:3px 3px 0 #4026E8;background:#1c1b1c}.hs-media.hs-first{margin-top:64px}
.hs-media img,.hs-media video{display:block;width:100%;height:auto}
.hs{margin-top:96px}.hs-head{max-width:760px}.hs-k{display:block;color:#D6F24E;font-size:16px;font-weight:700;margin-bottom:12px}
.hs h2{font-size:40px;font-weight:800;line-height:1.15;margin:0 0 20px;letter-spacing:-.01em}.hs-head p{font-size:18px;line-height:1.6;color:rgba(255,255,255,.72);margin:0 0 14px}
.hs-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:40px}
.hs-stats div,.hs-cards div,.hs-score{border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:28px;background:#1a191a}
.hs-stats b,.hs-score b{display:block;font-size:56px;font-weight:800;color:#D6F24E;line-height:1;margin-bottom:12px;font-variant-numeric:tabular-nums}.hs-stats span,.hs-score span{font-size:16px;color:rgba(255,255,255,.7)}
.hs-audit{display:grid;grid-template-columns:280px 1fr;gap:16px;margin-top:40px;align-items:start}.hs-score b{font-size:88px}
.hs-bars{list-style:none;margin:0;padding:8px 0;display:grid;gap:10px}.hs-bars li{display:grid;grid-template-columns:200px 1fr 40px;gap:16px;align-items:center;font-size:15px;color:rgba(255,255,255,.8)}
.hs-bars i{height:10px;border-radius:10px;background:rgba(255,255,255,.1);overflow:hidden}.hs-bars i b{display:block;height:100%;width:0;border-radius:10px;background:#D6F24E;transition:width 1s cubic-bezier(.2,.7,.2,1)}
.hs-bars li:last-child i b{background:#ff7a59}.hs-bars em{font-style:normal;font-weight:700;text-align:right}.hs-in .hs-bars i b{width:var(--w)}
.hs-bars li:nth-child(n) i b{transition-delay:calc(var(--d,0)*60ms)}
.hs-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:16px}.hs-cards em{font-style:normal;color:#D6F24E;font-weight:800;font-size:16px}.hs-cards h3{font-size:22px;margin:12px 0 10px}.hs-cards p{margin:0;font-size:16px;line-height:1.55;color:rgba(255,255,255,.7)}
.hs-ia{position:relative;height:340vh;margin-top:8px}.hs-ia-in{position:sticky;top:0;height:100vh;max-width:1200px;margin:0 auto;display:flex;flex-direction:column;justify-content:center;gap:20px;padding-top:80px;box-sizing:border-box}
.hs-ia-top{display:flex;align-items:baseline;gap:16px}.hs-ia-n{font-size:72px;font-weight:800;color:#D6F24E;line-height:1;font-variant-numeric:tabular-nums;min-width:2.2ch}.hs-ia-cap{font-size:20px;font-weight:600;color:rgba(255,255,255,.85)}
.hs-ia-stage{position:relative;height:min(58vh,520px);width:100%}.hs-ia-lines{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.hs-ia-lines path{fill:none;stroke:rgba(255,255,255,.28);stroke-width:1.5}
.hs-t{position:absolute;left:0;top:0;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:700;white-space:nowrap;overflow:hidden;will-change:transform,width,height,opacity}
.hs-t span{opacity:0;padding:0 10px}
.hs-ia-key{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px 20px;font-size:14px;color:rgba(255,255,255,.7)}.hs-ia-key i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:8px;vertical-align:-1px}
.hs-sws{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;margin-top:40px}
.hs-sw{all:unset;cursor:pointer;display:flex;flex-direction:column;gap:4px;border:1px solid rgba(255,255,255,.14);border-radius:20px;padding:10px 10px 16px;background:#1a191a;transition:transform .2s}.hs-sw:hover{transform:translateY(-4px)}.hs-sw:focus-visible{outline:2px solid #D6F24E;outline-offset:3px}
.hs-sw i{height:120px;border-radius:12px;margin-bottom:10px;border:1px solid rgba(255,255,255,.08)}.hs-sw b{font-size:15px;padding:0 4px}.hs-sw span{font-size:14px;color:#D6F24E;font-weight:700;padding:0 4px}.hs-sw small{font-size:13px;color:rgba(255,255,255,.55);padding:0 4px;line-height:1.35}
.hs-type{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:12px;margin-top:12px}.hs-type>div{border-radius:20px;padding:28px;display:flex;flex-direction:column;gap:16px}
.hs-type small{font-size:13px;font-weight:600;letter-spacing:.02em;opacity:.75}
.hs-t1{background:#0E2F4E;color:#F4EEE4}.hs-t1 p{font-family:"Cormorant Garamond",serif;font-weight:600;font-size:44px;line-height:1.05;margin:0}.hs-t1 em{color:#C7A16E}
.hs-t2{background:#F4EEE4;color:#1D211F}.hs-t2 p{font-family:"Plus Jakarta Sans",sans-serif;font-size:16px;line-height:1.6;margin:0}.hs-btn{align-self:flex-start;font-family:"Plus Jakarta Sans",sans-serif;font-weight:600;font-size:15px;background:#856637;color:#fff;padding:12px 20px;border-radius:4px}
.hs-t3{background:#F4EEE4;color:#1D211F;justify-content:space-between}.hs-t3 img{width:100%;height:auto}
.hs-browser{margin-top:40px;border-radius:24px;overflow:hidden;background:#1d1c1d;border:1px solid rgba(255,255,255,.12);box-shadow:3px 3px 0 #4026E8}
.hs-bar{display:flex;align-items:center;gap:8px;padding:14px 18px}.hs-bar i{width:12px;height:12px;border-radius:50%;background:rgba(255,255,255,.22)}.hs-bar span{margin-left:12px;flex:1;max-width:420px;background:rgba(255,255,255,.08);border-radius:8px;padding:6px 14px;font-size:13px;color:rgba(255,255,255,.7)}
.hs-tabs{display:flex;gap:8px;padding:0 18px 14px;flex-wrap:wrap}.hs-tabs button{all:unset;cursor:pointer;font-size:14px;font-weight:600;padding:9px 16px;border-radius:100px;border:1px solid rgba(255,255,255,.3);color:#fff}
.hs-tabs button[aria-selected=true]{background:#D6F24E;border-color:#D6F24E;color:#141314}.hs-tabs button:focus-visible{outline:2px solid #D6F24E;outline-offset:3px}
.hs-screen{position:relative;aspect-ratio:1400/874}.hs-pane{position:absolute;inset:0;opacity:0;transition:opacity .45s;display:flex;align-items:center;justify-content:center}.hs-pane.on{opacity:1}
.hs-pane video{width:100%;height:100%;object-fit:contain;display:block}
.hs-phones{margin-top:16px}.hs-note{font-size:16px;color:rgba(255,255,255,.6);margin:16px 0 0}
.hs-ba{margin-top:32px;border:1px solid rgba(255,255,255,.14);border-radius:24px;overflow:hidden}.hs-ba>div{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:16px;padding:20px 28px;border-top:1px solid rgba(255,255,255,.1);font-size:18px;align-items:center}
.hs-ba>div:first-child{border-top:0;background:#1a191a}.hs-ba-h b{font-size:14px;text-transform:uppercase;color:#D6F24E}.hs-ba span{color:rgba(255,255,255,.75)}.hs-ba s{color:rgba(255,255,255,.45)}.hs-ba strong{color:#fff}
.hs-copied{position:fixed;left:50%;bottom:32px;transform:translateX(-50%);background:#D6F24E;color:#141314;font-weight:700;padding:10px 18px;border-radius:100px;font-size:14px;z-index:99;pointer-events:none;opacity:0;transition:opacity .2s}.hs-copied.on{opacity:1}
html.a11y-still .hs-ia,.hs-ia.hs-static{height:auto}html.a11y-still .hs-ia-in,.hs-ia.hs-static .hs-ia-in{position:relative;height:auto;padding:40px 0}
@media (prefers-reduced-motion:reduce){.hs-ia{height:auto}.hs-ia-in{position:relative;height:auto;padding:40px 0}.hs-bars i b{transition:none}}
@media (max-width:1199.98px){.hs-media{margin:56px -20px 0;border-radius:0;box-shadow:none}.hs-media.hs-first{margin-top:40px}.hs{margin-top:56px}.hs h2{font-size:30px}.hs-head p{font-size:16px}
.hs-stats{grid-template-columns:repeat(2,1fr);gap:12px;margin-top:28px}.hs-stats div,.hs-cards div,.hs-score{padding:20px;border-radius:20px}.hs-stats b{font-size:40px}
.hs-audit{grid-template-columns:1fr;margin-top:28px}.hs-score b{font-size:64px}.hs-bars li{grid-template-columns:130px 1fr 32px;gap:10px;font-size:13px}.hs-cards{grid-template-columns:1fr}
.hs-ia{height:300vh;margin:8px 0 0}.hs-ia-in{padding:72px 20px 0;gap:14px}.hs-ia-n{font-size:52px}.hs-ia-cap{font-size:16px}.hs-ia-stage{height:min(62vh,560px)}.hs-t{font-size:12px}.hs-ia-key{font-size:12px;gap:6px 14px}
.hs-sws{grid-template-columns:repeat(2,1fr);margin-top:28px}.hs-sw i{height:80px}.hs-type{grid-template-columns:1fr}.hs-t1 p{font-size:34px}
.hs-browser{margin:28px -20px 0;border-radius:0;border-left:0;border-right:0;box-shadow:none}.hs-phones{margin:12px -20px 0}
.hs-ba>div{grid-template-columns:1fr 1fr 1fr;padding:16px;font-size:14px;gap:10px}}
</style>'''

HZ_STORY_JS = r'''<script>(function(){
var still=function(){return document.documentElement.classList.contains("a11y-still")||matchMedia("(prefers-reduced-motion: reduce)").matches};
/* counters + bars */
function count(el){var t=parseFloat(el.dataset.n),d=+(el.dataset.dec||0),suf=el.dataset.suf||"";if(still()){el.textContent=t.toFixed(d)+suf;return}var s=null,from=t===0?0:0;
function f(ts){if(!s)s=ts;var p=Math.min(1,(ts-s)/1200),e=1-Math.pow(1-p,3);el.textContent=(t===0?0:t*e).toFixed(d)+suf;if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var el=e.target;io.unobserve(el);
if(el.dataset.n!=null)count(el);else el.classList.add("hs-in")})},{threshold:.35});
document.querySelectorAll(".hs-stats b,.hs-score b").forEach(function(b){b.textContent=(b.dataset.dec?"0.0":"0")+(b.dataset.suf||"");io.observe(b)});
document.querySelectorAll(".hs-audit").forEach(function(a){a.querySelectorAll(".hs-bars li").forEach(function(li,i){li.querySelector("b").style.setProperty("--d",i)});io.observe(a)});
/* copy swatches */
var tip=document.createElement("div");tip.className="hs-copied";tip.setAttribute("role","status");document.body.appendChild(tip);var tt;
document.querySelectorAll(".hs-sw").forEach(function(b){b.addEventListener("click",function(){var h=b.dataset.hex;(navigator.clipboard?navigator.clipboard.writeText(h):Promise.reject()).catch(function(){});tip.textContent=h+" copied";tip.classList.add("on");clearTimeout(tt);tt=setTimeout(function(){tip.classList.remove("on")},1400)})});
/* browser tabs */
var tabs=[].slice.call(document.querySelectorAll(".hs-tabs button")),panes=[].slice.call(document.querySelectorAll(".hs-pane")),cur=0,auto=true,timer;
function show(i,user){if(user)auto=false;cur=i;tabs.forEach(function(t,j){t.setAttribute("aria-selected",j===i?"true":"false");t.tabIndex=j===i?0:-1});
panes.forEach(function(p,j){var v=p.querySelector("video");p.classList.toggle("on",j===i);if(j===i){if(!v.src)v.src=v.dataset.src;try{v.currentTime=0}catch(e){}if(!still()){var pr=v.play();pr&&pr.catch&&pr.catch(function(){})}}else{v.pause()}});
clearTimeout(timer);if(auto&&!still()){var v=panes[i].querySelector("video");timer=setTimeout(function(){show((cur+1)%tabs.length)},Math.max(6000,((v.duration||9)*1000)))}}
tabs.forEach(function(t,i){t.addEventListener("click",function(){show(i,true)});t.addEventListener("keydown",function(e){var k=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(k){e.preventDefault();var n=(i+k+tabs.length)%tabs.length;show(n,true);tabs[n].focus()}})});
var br=document.querySelector(".hs-browser"),started=false;if(br)new IntersectionObserver(function(es){es.forEach(function(e){var v=panes[cur].querySelector("video");if(e.isIntersecting){if(!started){started=true;show(0)}else if(!still()){var p=v.play();p&&p.catch&&p.catch(function(){})}}else{v.pause()}})},{threshold:.3}).observe(br);
/* 82 -> 16 */
var ia=document.getElementById("hs-ia");if(!ia)return;var stage=ia.querySelector(".hs-ia-stage"),svg=ia.querySelector(".hs-ia-lines"),numEl=ia.querySelector(".hs-ia-n"),key=ia.querySelector(".hs-ia-key"),cap=ia.querySelector(".hs-ia-cap");
var G=[["Home",1,"#8a8a8a"],["Rooms",4,"#C7A16E"],["Trips",64,"#6b5a3e"],["Diving",4,"#2D6A96"],["Dahab",5,"#5f6f68"],["About",1,"#8a8a8a"],["Book",1,"#8a8a8a"],["Legal",2,"#8a8a8a"]];
var old=[];G.forEach(function(g){for(var i=0;i<g[1];i++)old.push({g:g[0],c:g[2]})});
var NEW=[["Home","home"],["Rooms","nav"],["Check Availability","nav"],["Stay & Dive","nav"],["Offers","nav"],["About Us","nav"],["Contact","nav"],["Single","room"],["Double","room"],["Triple","room"],["Dormitory","room"],["Booking Terms","foot"],["Cancellation","foot"],["House Rules","foot"],["Privacy","foot"],["Cookies","foot"]];
/* which old tile becomes which new page */
var keep=[0,1,79,69,30,78,73,2,3,4,40,50,60,20,80,81];var map={};keep.forEach(function(o,n){map[o]=n});
var tiles=old.map(function(o,i){var d=document.createElement("div");d.className="hs-t";var n=map[i];if(n!=null){d.innerHTML="<span>"+NEW[n][0]+"</span>"}stage.appendChild(d);return d});
var L,W,H,mob;
function layout(){W=stage.clientWidth;H=stage.clientHeight;mob=W<700;var cols=mob?9:14,gap=mob?5:8,tw=(W-(cols-1)*gap)/cols,th=Math.min(tw*.72,(H-(Math.ceil(82/cols)-1)*gap)/Math.ceil(82/cols)),rows=Math.ceil(82/cols),gh=rows*th+(rows-1)*gap,oy=(H-gh)/2;
L={grid:old.map(function(o,i){return{x:(i%cols)*(tw+gap),y:oy+Math.floor(i/cols)*(th+gap),w:tw,h:th}}),node:[]};
var nw,nh,P=[];if(!mob){nw=Math.min(170,W/6-14);nh=42;var row=[H*.02,H*.30,H*.56,H*.86],nav=[1,2,3,4,5,6];
P[0]={x:W/2-nw/2,y:row[0]};nav.forEach(function(n,k){P[n]={x:(k+.5)*W/6-nw/2,y:row[1]}});[7,8,9,10].forEach(function(n,k){P[n]={x:(k+.5)*W/6-nw/2,y:row[2]}});[11,12,13,14,15].forEach(function(n,k){P[n]={x:(k+.5)*W/5-nw/2,y:row[3]}})}
else{nw=(W-8)/2;nh=Math.min(30,(H-9*10)/9);var r=0,y=function(r){return r*(nh+10)};P[0]={x:0,y:0,w:W};var k=0;[1,2,3,4,5,6].forEach(function(n,j){P[n]={x:(j%2)*(nw+8),y:y(1+Math.floor(j/2))}});[7,8,9,10].forEach(function(n,j){P[n]={x:(j%2)*(nw+8),y:y(4+Math.floor(j/2))+8}});[11,12,13,14,15].forEach(function(n,j){P[n]={x:(j%2)*(nw+8),y:y(6+Math.floor(j/2))+16}})}
L.node=P.map(function(p){return{x:p.x,y:p.y,w:p.w||nw,h:nh}});
var d="";if(!mob){var c=function(n){var q=L.node[n];return[q.x+q.w/2,q.y,q.y+q.h]};var h=c(0),mid=(h[2]+L.node[1].y)/2;[1,2,3,4,5,6].forEach(function(n){var t=c(n);d+="M"+h[0]+" "+h[2]+"V"+mid+"H"+t[0]+"V"+t[1]});var r1=c(1),m2=(r1[2]+L.node[7].y)/2;[7,8,9,10].forEach(function(n){var t=c(n);d+="M"+r1[0]+" "+r1[2]+"V"+m2+"H"+t[0]+"V"+t[1]})}
svg.setAttribute("viewBox","0 0 "+W+" "+H);svg.innerHTML=d?'<path pathLength="1" d="'+d+'" style="stroke-dasharray:1;stroke-dashoffset:1"/>':"";render(prog())}
function prog(){if(still())return 1;var r=ia.getBoundingClientRect(),span=ia.offsetHeight-innerHeight;return Math.max(0,Math.min(1,-r.top/span))}
function lerp(a,b,t){return a+(b-a)*t}function ease(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2}function seg(p,a,b){return Math.max(0,Math.min(1,(p-a)/(b-a)))}
var NC={home:["#D6F24E","#141314","#D6F24E"],nav:["#ffffff","#141314","#ffffff"],room:["#1f1e1f","#ffffff","rgba(255,255,255,.6)"],foot:["#141314","rgba(255,255,255,.75)","rgba(255,255,255,.3)"]};
function render(p){var a=ease(seg(p,.12,.42)),b=ease(seg(p,.48,.82)),lab=seg(p,.78,.9);
var vis=Math.round(lerp(82,16,a));numEl.textContent=vis;cap.textContent=p<.12?"pages on the old site, 63 of them trips":p<.48?(vis>16?"trips moving out":"pages left"):"pages in the new site map";
tiles.forEach(function(t,i){var g=L.grid[i],n=map[i],o=old[i];if(n==null){var s=1-a*.6;t.style.width=g.w+"px";t.style.height=g.h+"px";t.style.transform="translate("+(g.x+g.w*(1-s)/2)+"px,"+(g.y+g.h*(1-s)/2)+"px) scale("+s+")";t.style.opacity=String(1-a);t.style.background=o.c;t.style.border="0";return}
var q=L.node[n],c=NC[NEW[n][1]],x=lerp(g.x,q.x,b),y=lerp(g.y,q.y,b),w=lerp(g.w,q.w,b),h=lerp(g.h,q.h,b);t.style.transform="translate("+x+"px,"+y+"px)";t.style.width=w+"px";t.style.height=h+"px";t.style.opacity="1";
t.style.background=a<1?o.c:c[0];if(a>=1){t.style.background=b>.5?c[0]:"#D6F24E"}t.style.color=c[1];t.style.border=b>.5?"1px solid "+c[2]:"0";t.style.borderRadius=lerp(4,8,b)+"px";t.firstChild.style.opacity=String(lab)});
key.style.opacity=String(1-b);var pa=svg.firstChild;if(pa)pa.style.strokeDashoffset=String(1-seg(p,.84,1))}
var raf=0;function tick(){raf=0;render(prog())}addEventListener("scroll",function(){if(!raf)raf=requestAnimationFrame(tick)},{passive:true});
addEventListener("resize",layout);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(layout);layout();
})()</script>'''

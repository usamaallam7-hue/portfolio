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
HZ_SW = [("Deep blue", "#0E2F4E", "#fff"), ("Gold", "#856637", "#fff"), ("Light gold", "#C9A877", "#141314"),
         ("Sand", "#F4EEE4", "#141314"), ("Night brown", "#312514", "#fff"), ("Dive blue", "#2D689F", "#fff")]
HZ_TABS = [("Home", "16", 1400, 874, "#0b0d12"), ("Rooms", "18", 1400, 800, "#141110"), ("Stay & Dive", "21", 1400, 760, "#0d1a2c"), ("Booking", "26", 2100, 1470, "#ffffff")]

_scores = "".join(f'<li><span>{n}</span><i><b style="--w:{s/5*100:.0f}%"></b></i><em>{s:.1f}</em></li>' for n, s in HZ_SCORES)
_sw = "".join(f'<button type="button" class="hs-pc" data-hex="{h}" style="background:{h};color:{c}"><span><b>{n}</b>{h}</span></button>' for n, h, c in HZ_SW)
_g = lambda t: "".join('<u></u>' if c == " " else f'<i><em{" class=it" if k > 2 and t == "Aa Aa" else ""}>{c}</em></i>' for k, c in enumerate(t))
_tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-i="{i}">{t}</button>' for i, (t, *_ ) in enumerate(HZ_TABS))
_panes = "".join(f'<div class="hs-pane{" on" if i == 0 else ""}" style="background:{bg}">{hz_vid(k, w, h, t + " page of the new Horizon Dahab website", "hz-v hs-tv")}</div>' for i, (t, k, w, h, bg) in enumerate(HZ_TABS))

def hz_ui(name, w, h, alt):
    return f'<img src="/assets/horizon/ui-{name}.jpg" srcset="/assets/horizon/ui-{name}-m.jpg 1200w, /assets/horizon/ui-{name}.jpg 2400w" sizes="(max-width:1199.98px) 100vw, 1200px" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">'
def hz_br(k, w, h, alt, url="horizondahab.com"):
    return f'<div class="hs-browser"><div class="hs-bar"><i></i><i></i><i></i><span>{url}</span></div><div class="hs-scr">{hz_vid(k, w, h, alt)}</div></div>'
def hz_ps(kind, text, media):
    return f'<div class="hs-ps hs-{kind.lower()}"><span class="hs-tag">{kind}</span><p>{text}</p>{media}</div>'
def hz_half(name, alt):
    return f'<img src="/assets/horizon/ui-{name}.jpg" srcset="/assets/horizon/ui-{name}-m.jpg 800w, /assets/horizon/ui-{name}.jpg 1600w" sizes="(max-width:1199.98px) 100vw, 588px" width="1600" height="1000" alt="{alt}" loading="lazy" decoding="async">'
def fig(x, cls=""):
    return f'<figure class="hs-fig {cls}">{x}</figure>'

HZ_STORY = f"""
<figure class="hs-media hs-first"><img src="/assets/horizon/hero.jpg" srcset="/assets/horizon/hero-m.jpg 1200w, /assets/horizon/hero.jpg 2400w" sizes="(max-width:1199.98px) 100vw, 1200px" width="2400" height="1350" alt="A laptop showing the new Horizon Dahab home page" decoding="async"></figure>

<section class="hs">{hz_sec("01", "The Challenge", "A Hotel Hidden Behind 63 Trips",
 "<p>Horizon Dahab is a small hotel around a courtyard pool, a 12-minute walk from the Octopus World dive centre. Its old website had 82 pages, and 63 of them were trips. Only 4 were about the rooms, and none of them showed a price.</p><p>My job was to make it obvious that this is a hotel, show what a stay costs, and give guests one clear way to book.</p>")}
<div class="hs-stats">
<div><b data-n="82">82</b><span>pages on the old site</span></div>
<div><b data-n="63">63</b><span>of them were trips</span></div>
<div><b data-n="0" data-suf=" of 4">0 of 4</b><span>rooms showed a price</span></div>
<div><b data-n="3">3</b><span>ways to book one room</span></div>
</div></section>

<figure class="hs-media">{hz_img("11", 2400, 1543, "Boats on the water in front of the mountains in Dahab")}</figure>

<section class="hs">{hz_sec("02", "The Audit", "82 Pages, Checked Rule by Rule",
 "<p>I went through every page against Nielsen&rsquo;s heuristics, WCAG 2.2 AA and 12 more lenses. The site looked calm and premium, but it scored 2.9 out of 5. Four problems stood out, and each one became a part of the redesign.</p>")}
<div class="hs-cards">
<div><em>01</em><h3>What worked</h3><p>Real photos of the hotel, a solid accessibility base with focus rings and alt text on every image, and a trip search with filters.</p></div>
<div><em>02</em><h3>What was broken</h3><p>No room prices, three routes for one &ldquo;Book&rdquo; button, no cancellation terms on any of the 82 pages, and 63 trip pages without a photo.</p></div>
<div><em>03</em><h3>The opportunity</h3><p>Put the hotel first: the rooms with their prices, the rules a guest needs before paying, and one clear way to ask for a stay.</p></div>
</div></section>

<section class="hs">{hz_sec("03", "First Impression", "The First Screen Never Said &ldquo;Hotel&rdquo;", "")}
{hz_ps("Problem", "The headline was &ldquo;Make Dahab your next base&rdquo;. Three business names shared the first paragraph, and the reviews under it were about the dive centre, not the rooms.", fig(hz_ui("oldreviews", 1069, 551, "Old home page reviews, all about the dive centre")))}
{hz_ps("Solution", "The new home page opens with &ldquo;Hotel in Dahab&rdquo; and a calm headline about the stay, with dates and guests right under it. Drag to compare.",
 '<div class="hs-ba-sl" style="--x:50%"><img src="/assets/horizon/ui-newhome.jpg" width="1280" height="800" alt="New home page: Hotel in Dahab, A Calm Base For Your Days in Dahab" loading="lazy"><div class="hs-ba-old"><img src="/assets/horizon/ui-oldhome16.jpg" width="1280" height="800" alt="Old home page: Make Dahab your next base" loading="lazy"></div><span class="hs-ba-l">Before</span><span class="hs-ba-r">After</span><i class="hs-ba-h" aria-hidden="true"></i><input type="range" min="0" max="100" value="50" aria-label="Compare the old and new home page"></div>' + hz_br("16", 1400, 874, "The new home page, section by section"))}
</section>

<section class="hs">{hz_sec("04", "Rooms", "No Room Had a Price", "")}
{hz_ps("Problem", "All four rooms said &ldquo;Ask for rates&rdquo;. Price is the first question every hotel guest asks, and the site sent them to WhatsApp to get it.", fig(hz_ui("oldrates", 1070, 520, "Old room cards, each saying Ask for rates")))}
{hz_ps("Solution", "Every room shows its price, size and beds before you ask. On the room page the price stays in view while you scroll.",
 fig(hz_vid("18", 1400, 800, "Moving through the four rooms and their prices"), "hs-lift") + '<div class="hs-two">' + fig(hz_half("rooms-live", "Rooms page listing the rooms with size, beds and price")) + fig(hz_half("room-live", "Room page with the price kept in view")) + '</div>')}
</section>

<section class="hs">{hz_sec("05", "Booking", "Three Ways to Book One Room", "")}
{hz_ps("Problem", "The home page sent guests to Booking.com, the header to a page that said &ldquo;book on WhatsApp&rdquo;, and every trip to a WhatsApp chat. No page explained cancellation.", fig(hz_ui("oldbook", 2182, 904, "Three old booking buttons and where each one led")))}
{hz_ps("Solution", "One path, from any page to a request the hotel can confirm. Every Check Availability button opens the same page, each step answers one question, and nothing is paid until the hotel says yes.",
 '''<div class="hs-fl" data-steps="horizondahab.com~The same button on every page, with dates and guests already in reach.|horizondahab.com/availability~Dates and guests first. The deposit and cancellation rules sit beside the form.|horizondahab.com/availability~Every room with its size, beds and price per night. No &ldquo;ask for rates&rdquo;.|horizondahab.com/availability~Only what the hotel needs to reach you. Nothing to pay at this point.|horizondahab.com/request-sent~A clear next step: the hotel checks the dates and replies within 24 hours."><div class="hs-fl-tabs" role="tablist" aria-label="Booking steps"><button type="button" role="tab" aria-selected="true" data-i="0"><em>01</em><b>Check Availability</b></button><button type="button" role="tab" aria-selected="false" data-i="1"><em>02</em><b>Your stay</b></button><button type="button" role="tab" aria-selected="false" data-i="2"><em>03</em><b>Choose your room</b></button><button type="button" role="tab" aria-selected="false" data-i="3"><em>04</em><b>Your details</b></button><button type="button" role="tab" aria-selected="false" data-i="4"><em>05</em><b>Request received</b></button><i class="hs-fl-bar"><b></b></i></div><p class="hs-fl-t" aria-hidden="true">Check Availability</p><p class="hs-fl-d" aria-live="polite">The same button on every page, with dates and guests already in reach.</p><div class="hs-browser"><div class="hs-bar"><i></i><i></i><i></i><span class="hs-fl-u">horizondahab.com</span></div><div class="hs-fl-s"><img class="hs-fl-i on" src="/assets/horizon/bk-1.jpg" width="1400" height="875" alt="Step 1: Check Availability" loading="lazy" decoding="async"><img class="hs-fl-i" src="/assets/horizon/bk-2.jpg" width="1400" height="875" alt="Step 2: Your stay" loading="lazy" decoding="async"><img class="hs-fl-i" src="/assets/horizon/bk-3.jpg" width="1400" height="875" alt="Step 3: Choose your room" loading="lazy" decoding="async"><img class="hs-fl-i" src="/assets/horizon/bk-4.jpg" width="1400" height="875" alt="Step 4: Your details" loading="lazy" decoding="async"><img class="hs-fl-i" src="/assets/horizon/bk-5.jpg" width="1400" height="875" alt="Step 5: Request received" loading="lazy" decoding="async"></div></div></div>''' + '<ul class="hs-rules"><li>No payment when you send the request</li><li>Reply within 24 hours</li><li>Deposit: 20% or the first night</li><li>Free cancellation until 72 hours before</li><li>Stays of 1 to 30 nights</li></ul>')}
</section>

<section class="hs">{hz_sec("06", "Structure", "63 Trip Pages Buried the Hotel", "")}
{hz_ps("Problem", "63 trips sat in one flat list, 43 phone screens long, sharing two photos. A trip page like Petra had no photo and no price.", fig(hz_ui("oldtrip", 2184, 1572, "Old Petra trip page with no photo and price on request")))}
<div class="hs-ps hs-solution"><span class="hs-tag">Solution</span><p>Trips moved out, the rooms moved up, and the rules got pages of their own.</p>
<div class="hs-ia" id="hs-ia"><div class="hs-ia-in"><div class="hs-ia-top" aria-hidden="true"><b class="hs-ia-n">16</b><span class="hs-ia-cap">pages in the new site map</span></div>
<div class="hs-ia-stage" aria-hidden="true"><svg class="hs-ia-lines"></svg></div></div>
<p style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);margin:0">The new site map has 16 pages, down from 82: Home; Rooms, Check Availability, Stay and Dive, Offers, About Us and Contact; four room pages: Single, Double, Triple and Dormitory; and Booking Terms, Cancellation, House Rules, Privacy and Cookies.</p></div></div>
<div class="hs-ps hs-more"><p>Diving got one page with Octopus World: Stay &amp; Dive, where one scroll walks you from your room to the reef.</p>
{hz_br("21", 1400, 760, "One scroll walks you from your bed to the reef", "horizondahab.com/octopus-world")}</div>
</section>

<figure class="hs-media">{hz_img("divers", 2182, 1166, "Four divers at the surface of the Red Sea")}</figure>

<section class="hs">{hz_sec("07", "Identity", "Colours Taken From Dahab",
 "<p>Blue from the sea, gold from the wall lights at night, sand from the houses on the shore. Dive blue is kept for the dive centre&rsquo;s buttons. Tap a colour to copy it.</p>")}
<figure class="hs-media hs-logo">{hz_vid("13", 2100, 1080, "The Horizon logo being drawn: two pillars, the sun on the horizon and its light on the sea")}</figure>
<div class="hs-pal" id="hs-pal">
<div class="hs-pt"><small>Headings</small><div class="hs-pg" aria-hidden="true">{_g("Aa Aa")}</div><strong>Cormorant Garamond</strong></div>
<div class="hs-pt hs-pt2"><small>Text and buttons</small><div class="hs-pg" aria-hidden="true">{_g("Aa 24")}</div><strong>Plus Jakarta Sans</strong></div>
{"".join(f'<picture class="hs-pp"><source media="(max-width:819.98px)" srcset="/assets/horizon/pal-{n}-m.jpg"><img src="/assets/horizon/pal-{n}.jpg" alt="{a}" loading="lazy" decoding="async"></picture>' for n, a in ((1, "A diver in the deep blue water of the Red Sea"), (2, "The hotel sign and wall lights at night"), (3, "Sand-coloured houses on the shore in Dahab")))}
{_sw}
</div></section>

<section class="hs">{hz_sec("08", "Mobile", "Built for the Phone in a Guest&rsquo;s Hand",
 "<p>The booking button stays at the bottom of the screen, forms stack in one column, and nothing scrolls sideways.</p>")}
<figure class="hs-media hs-phones">{hz_vid("30", 1400, 874, "The new site scrolling on two phones")}</figure></section>

<section class="hs">{hz_sec("09", "Result", "Live on 24 December 2026", "")}
<div class="hs-ba"><div class="hs-ba-h2"><span></span><b>Before</b><b>After</b></div>
<div><span>Pages</span><s>82</s><strong>16</strong></div>
<div><span>Rooms with a price</span><s>0 of 4</s><strong>4 of 4</strong></div>
<div><span>Ways to book</span><s>3</s><strong>1 request form</strong></div>
<div><span>Cancellation terms</span><s>Not on the site</s><strong>On every room</strong></div>
</div></section>
"""

HZ_STORY_CSS = '''<style>
@font-face{font-family:HCormorant;font-weight:500;font-display:swap;src:url(/assets/horizon/f-cg.woff2) format("woff2")}@font-face{font-family:HCormorant;font-weight:500;font-style:italic;font-display:swap;src:url(/assets/horizon/f-cgi.woff2) format("woff2")}@font-face{font-family:HJakarta;font-weight:500;font-display:swap;src:url(/assets/horizon/f-pj.woff2) format("woff2")}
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
.hs-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}.hs-cards em{font-style:normal;color:#D6F24E;font-weight:800;font-size:16px}.hs-cards h3{font-size:22px;margin:12px 0 10px}.hs-cards p{margin:0;font-size:16px;line-height:1.55;color:rgba(255,255,255,.7)}
.hs-ia{position:relative}.hs-ia.scroll{height:380vh}.hs-ia.scroll .hs-ia-in{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;justify-content:center;padding-top:88px;box-sizing:border-box}@media (min-width:1200px) and (max-height:760px){.hs-ia.scroll .hs-ia-top{margin-bottom:20px}.hs-ia.scroll .hs-ia-n{font-size:56px}}.hs-ia-top{display:flex;align-items:baseline;gap:16px;margin-bottom:40px}.hs-ia-n{font-size:72px;font-weight:800;color:#D6F24E;line-height:1;font-variant-numeric:tabular-nums;min-width:1.25em}.hs-ia-cap{font-size:20px;font-weight:600;color:rgba(255,255,255,.85)}
.hs-ia-stage{position:relative;width:100%;height:479px}.hs-ia-lines{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.hs-ia-lines path{fill:none;stroke:rgba(255,255,255,.28);stroke-width:1.5}
.hs-t{position:absolute;box-sizing:border-box;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:700;white-space:nowrap;border:1px solid transparent;transition:background-color .35s,color .35s,border-color .35s}.hs-t .pg,.hs-t .pg2{position:absolute;inset:-1px;border-radius:inherit}.hs-t .pg{background:linear-gradient(rgba(255,255,255,.2),rgba(255,255,255,.2)) 50% 30%/66% 30% no-repeat,linear-gradient(rgba(255,255,255,.2),rgba(255,255,255,.2)) 50% 66%/66% 5% no-repeat,linear-gradient(rgba(255,255,255,.2),rgba(255,255,255,.2)) 50% 76%/66% 5% no-repeat,linear-gradient(rgba(255,255,255,.2),rgba(255,255,255,.2)) 50% 86%/66% 5% no-repeat;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.24);opacity:0}.hs-t .pg2{background:linear-gradient(#141314,#141314) 50% 30%/66% 30% no-repeat,linear-gradient(#141314,#141314) 50% 66%/66% 6% no-repeat,linear-gradient(#141314,#141314) 50% 76%/66% 6% no-repeat,linear-gradient(#141314,#141314) 50% 86%/44% 6% no-repeat,#f2f2f0}.hs-t span{position:relative}.hs-ia.scroll .hs-t{will-change:transform,opacity;left:0;top:0}
.hs-t-home{background:#D6F24E;color:#141314}.hs-t-nav{background:#fff;color:#141314}.hs-t-room{background:#1f1e1f;color:#fff;border:1px solid rgba(255,255,255,.6)}.hs-t-foot{background:#141314;color:rgba(255,255,255,.75);border:1px solid rgba(255,255,255,.3)}
.hs-ia.wait .hs-t{opacity:0;transform:translateY(12px);transition:opacity .5s,transform .5s;transition-delay:calc(.35s + var(--l)*.28s)}.hs-ia.wait.on .hs-t{opacity:1;transform:none}
.hs-ia.wait .hs-ia-lines path{stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.1s ease .6s}.hs-ia.wait.on .hs-ia-lines path{stroke-dashoffset:0}
.hs-pal{position:relative;height:674px;--r:20px}
.hs-pp{position:absolute;overflow:hidden;border-radius:var(--r)}.hs-pp img{width:100%;height:100%;object-fit:cover;display:block}
.hs-pc{all:unset;position:absolute;box-sizing:border-box;cursor:pointer;-webkit-tap-highlight-color:transparent}.hs-pc span{position:absolute;left:18px;bottom:16px;font-size:14px;line-height:1.4;font-weight:500;white-space:nowrap}.hs-pc b{display:block;font-size:16px;font-weight:700}.hs-pc:focus-visible{outline:3px solid #D6F24E;outline-offset:3px}
.hs-pt{position:absolute;box-sizing:border-box;border-radius:var(--r);overflow:hidden;background:#F4EEE4;color:#0E2F4E;padding:clamp(20px,3vw,34px);display:flex;flex-direction:column;justify-content:space-between}.hs-pt2{background:#1f1e1f;color:#fff}
.hs-pt small{font-size:14px;font-weight:600;opacity:.75}.hs-pt strong{font-weight:500;font-size:clamp(24px,3.2vw,40px);line-height:1.1;font-family:HCormorant,Georgia,serif}.hs-pt2 strong{font-family:HJakarta,system-ui,sans-serif;font-size:clamp(20px,2.6vw,32px)}
.hs-pg{display:flex;font:500 clamp(84px,14vw,188px)/.95 HCormorant,Georgia,serif}.hs-pt2 .hs-pg{font:500 clamp(74px,12.2vw,164px)/1.05 HJakarta,system-ui,sans-serif;letter-spacing:-.04em}
.hs-pg i{overflow:hidden;padding:0 .05em .1em 0;font-style:normal}.hs-pg em{display:block;font-style:normal}.hs-pg .it{font-style:italic}.hs-pg u{width:.28em}
.hs-browser{margin-top:40px;border-radius:24px;overflow:hidden;background:#1d1c1d;border:1px solid rgba(255,255,255,.12);box-shadow:3px 3px 0 #4026E8}
.hs-bar{display:flex;align-items:center;gap:8px;padding:14px 18px}.hs-bar i{width:12px;height:12px;border-radius:50%;background:rgba(255,255,255,.22)}.hs-bar span{margin-left:12px;flex:1;max-width:420px;background:rgba(255,255,255,.08);border-radius:8px;padding:6px 14px;font-size:13px;color:rgba(255,255,255,.7)}
.hs-tabs{display:flex;gap:8px;padding:0 18px 14px;flex-wrap:wrap}.hs-tabs button{all:unset;cursor:pointer;font-size:14px;font-weight:600;padding:9px 16px;border-radius:100px;border:1px solid rgba(255,255,255,.3);color:#fff}
.hs-tabs button[aria-selected=true]{background:#D6F24E;border-color:#D6F24E;color:#141314}.hs-tabs button:focus-visible{outline:2px solid #D6F24E;outline-offset:3px}
.hs-screen{position:relative;aspect-ratio:1400/874}.hs-pane{position:absolute;inset:0;opacity:0;transition:opacity .45s;display:flex;align-items:center;justify-content:center}.hs-pane.on{opacity:1}
.hs-pane video{width:100%;height:100%;object-fit:contain;display:block}
.hs-phones{margin-top:16px}.hs-note{font-size:16px;color:rgba(255,255,255,.6);margin:16px 0 0}
.hs-ba{margin-top:32px;border:1px solid rgba(255,255,255,.14);border-radius:24px;overflow:hidden}.hs-ba>div{display:grid;grid-template-columns:1.2fr 1fr 1fr;gap:16px;padding:20px 28px;border-top:1px solid rgba(255,255,255,.1);font-size:18px;align-items:center}
.hs-ba>div:first-child{border-top:0;background:#1a191a}.hs-ba-h2 b{font-size:14px;text-transform:uppercase;color:#D6F24E}.hs-ba span{color:rgba(255,255,255,.75)}.hs-ba s{color:rgba(255,255,255,.45)}.hs-ba strong{color:#fff}
.hs-ps{margin-top:40px}.hs-ps>p{font-size:18px;line-height:1.6;color:rgba(255,255,255,.78);max-width:760px;margin:14px 0 24px}.hs-tag{display:inline-block;font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;padding:7px 14px;border-radius:100px}.hs-problem .hs-tag{border:1.5px solid #ff7a59;color:#ff7a59}.hs-solution .hs-tag{background:#D6F24E;color:#141314}.hs-fig{margin:0;border-radius:20px;overflow:hidden;background:#1c1b1c;border:1px solid rgba(255,255,255,.1)}.hs-fig img{display:block;width:100%;height:auto}.hs-half{max-width:720px}.hs-two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}.hs-scr video{display:block;width:100%;height:auto}.hs-ps .hs-browser{margin-top:16px}.hs-ps .hs-ba-sl+.hs-browser{margin-top:16px}.hs-tight{margin-top:0}.hs-tight .hs-ps{margin-top:0}.hs-rules{list-style:none;margin:16px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}.hs-rules li{font-size:14px;font-weight:600;padding:9px 16px;border-radius:100px;border:1px solid rgba(214,242,78,.5);color:#D6F24E}.hs-ba-sl{position:relative;aspect-ratio:1280/800;border-radius:20px;overflow:hidden;box-shadow:3px 3px 0 #4026E8;user-select:none;touch-action:pan-y}.hs-ba-sl img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}.hs-ba-old{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--x)) 0 0)}.hs-ba-h{position:absolute;top:0;bottom:0;left:var(--x);width:3px;margin-left:-1.5px;background:#D6F24E;pointer-events:none}.hs-ba-h::after{content:'';position:absolute;top:50%;left:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#D6F24E url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='22' height='22' viewBox='0 0 24 24' fill='none' stroke='%23141314' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M9 6l-6 6 6 6M15 6l6 6-6 6'/%3E%3C/svg%3E") center no-repeat}.hs-ba-sl input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}.hs-ba-sl input:focus-visible~.hs-ba-h{outline:2px solid #fff}.hs-ba-l,.hs-ba-r{position:absolute;top:16px;font-size:13px;font-weight:800;padding:6px 12px;border-radius:100px;background:rgba(20,19,20,.75);color:#fff;pointer-events:none}.hs-ba-l{left:16px}.hs-ba-r{right:16px}
.hs-fl-tabs{position:relative;display:grid;grid-template-columns:repeat(5,1fr);gap:8px;padding-bottom:14px}
.hs-fl-tabs button{all:unset;cursor:pointer;display:flex;flex-direction:column;gap:6px;padding:4px 0;color:rgba(255,255,255,.45);transition:color .25s}.hs-fl-tabs em{font-style:normal;font-size:14px;font-weight:800}.hs-fl-tabs b{font-size:16px;font-weight:700}
.hs-fl-tabs button[aria-selected=true]{color:#fff}.hs-fl-tabs button[aria-selected=true] em{color:#D6F24E}.hs-fl-tabs button:focus-visible{outline:2px solid #D6F24E;outline-offset:4px;border-radius:4px}
.hs-fl-bar{position:absolute;left:0;right:0;bottom:0;height:3px;border-radius:3px;background:rgba(255,255,255,.12)}.hs-fl-bar b{display:block;height:100%;width:20%;border-radius:3px;background:#D6F24E;transition:width .5s cubic-bezier(.2,.7,.2,1)}
.hs-fl-d{font-size:17px;color:rgba(255,255,255,.8);margin:var(--md,24px) 0 0;min-height:1.5em}.hs-fl .hs-browser{margin-top:var(--md,24px)}
.hs-fl-s{position:relative;aspect-ratio:1400/875;background:#F4EEE4}.hs-fl-i{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;opacity:0;transition:opacity .45s}.hs-fl-i.on{opacity:1}
@media (max-width:1199.98px){.hs-fl-tabs{display:flex;overflow-x:auto;gap:20px;scrollbar-width:none}.hs-fl-tabs button{flex:0 0 auto}.hs-fl-tabs b{font-size:14px}.hs-fl-d{font-size:15px}}
@media (min-width:700px) and (max-width:1199.98px){.hz-meta{grid-template-columns:repeat(3,1fr)!important}.hs-stats{grid-template-columns:repeat(4,1fr)!important}.hs-stats b{font-size:36px!important}}
@media (max-width:399.98px){.hs-stats div{padding:16px}.hs-stats b{font-size:30px;white-space:nowrap}.hs-ba>div{font-size:13px;padding:14px 12px;gap:8px}.hz-live{font-size:15px;padding:15px 20px}}
.hz-be,.hz-live{white-space:nowrap}
.hs-copied{position:fixed;left:50%;bottom:32px;transform:translateX(-50%);background:#D6F24E;color:#141314;font-weight:700;padding:10px 18px;border-radius:100px;font-size:14px;z-index:99;pointer-events:none;opacity:0;transition:opacity .2s}.hs-copied.on{opacity:1}
html.a11y-still .hs-ia.wait .hs-t{opacity:1;transform:none}html.a11y-still .hs-ia.wait .hs-ia-lines path{stroke-dashoffset:0}
@media (prefers-reduced-motion:reduce){.hs-bars i b{transition:none}}
@media (max-width:1199.98px){.hs-media{margin:56px -20px 0;border-radius:0;box-shadow:none}.hs-media.hs-first{margin-top:40px}.hs{margin-top:56px}.hs h2{font-size:30px}.hs-head p{font-size:16px}
.hs-stats{grid-template-columns:repeat(2,1fr);gap:12px;margin-top:28px}.hs-stats div,.hs-cards div,.hs-score{padding:20px;border-radius:20px}.hs-stats b{font-size:40px}
.hs-audit{grid-template-columns:1fr;margin-top:28px}.hs-score b{font-size:64px}.hs-bars li{grid-template-columns:130px 1fr 32px;gap:10px;font-size:13px}.hs-cards{grid-template-columns:1fr}
.hs-ia-n{font-size:52px}.hs-ia-cap{font-size:16px}.hs-ia-top{margin-bottom:24px;gap:12px}.hs-ia.scroll{height:320vh}.hs-ia.scroll .hs-ia-in{padding-top:64px}.hs-t{font-size:12px}
.hs-browser{margin:28px -20px 0;border-radius:0;border-left:0;border-right:0;box-shadow:none}.hs-phones{margin:12px -20px 0}
.hs-ba>div{grid-template-columns:1fr 1fr 1fr;padding:16px;font-size:14px;gap:10px}.hs-ps>p{font-size:16px}.hs-two{grid-template-columns:1fr;gap:12px}.hs-ba-sl{margin:0 -20px;border-radius:0;box-shadow:none}.hs-ps .hs-browser{margin:16px -20px 0}.hs-fig{border-radius:14px}}
/* Spacing: one scale for the whole page. --sec between sections, --head title to content, --blk problem to solution, --tx text to media, --md media to media */
.hz{--sec:144px;--head:56px;--blk:96px;--tx:40px;--md:24px}
.hz .hs,.hz .hs-media{margin-top:var(--sec)}.hz .hs-media.hs-first{margin-top:64px}
.hz .hs-k{margin-bottom:16px}.hz .hs h2{margin:0}.hz .hs-head p{margin:24px 0 0}.hz .hs-head p+p{margin-top:16px}
.hz .hs-head+*{margin-top:var(--head)}.hz .hs-ps+.hs-ps{margin-top:var(--blk)}
.hz .hs-ps>p{margin:20px 0 var(--tx)}.hz .hs-more>p{margin-top:0}
.hz .hs-ps>*{margin-top:0}.hz .hs-ps>.hs-tag+p{margin-top:20px}
.hz .hs-fig+.hs-two,.hz .hs-ba-sl+.hs-browser,.hz .hs-browser+.hs-browser,.hz .hs-browser+.hs-rules{margin-top:var(--md)}
.hz .hs-two{display:grid;grid-template-columns:1fr 1fr;gap:var(--md)}.hz .hs-logo+.hs-pal{margin-top:var(--md)}.hz .hs-logo{box-shadow:none}
.hz .hs-fig,.hz .hs-ba-sl,.hz .hs-browser,.hz .hs-media{border-radius:24px}.hs-lift{box-shadow:3px 3px 0 #4026E8}.hs-fig video{display:block;width:100%;height:auto}
.hz .hz-end{margin:64px 0 120px}
@media (min-width:1200px) and (max-width:1295.98px){.hz{padding-left:48px;padding-right:48px}}
@media (max-width:559.98px){.hs-pc span{left:12px;bottom:12px;font-size:13px}.hs-pc b{font-size:14px}}
@media (max-width:1199.98px){.hz{--sec:88px;--head:32px;--blk:64px;--tx:24px;--md:16px}.hz .hs-media.hs-first{margin-top:40px}.hz .hs-head p{margin-top:16px}.hz .hs-head p+p{margin-top:12px}.hz .hs-ps>.hs-tag+p{margin-top:16px}
.hz .hs-fig,.hz .hs-ba-sl,.hz .hs-browser,.hz .hs-media{margin-left:0;margin-right:0;border-radius:16px}.hz .hs-browser{border:1px solid rgba(255,255,255,.12)}.hz .hs-lift{box-shadow:none}.hz .hs-two{grid-template-columns:1fr}.hz .hz-end{margin:48px 0 72px}}
.hz .hs-fl+.hs-rules{margin-top:var(--md)!important}
.hz .hs-k{font-size:14px;font-weight:600}.hz .hs h2{font-size:40px;line-height:1}
.hz .hs-head p,.hz .hs-ps>p{font-size:20px;font-weight:600;line-height:1.5}
.hz .hs-cards h3{font-size:24px;font-weight:800}.hz .hs-cards p{font-size:18px;font-weight:600;line-height:1.4}
@media (max-width:1199.98px){.hz h1{font-size:24px;line-height:1.1}.hz .hz-sub{font-size:18px;font-weight:600;line-height:1.4}.hz .hz-meta b{font-size:14px}.hz .hz-meta span,.hz .hz-be{font-size:15px}
.hz .hs h2{font-size:24px;line-height:1}.hz .hs-head p,.hz .hs-ps>p{font-size:15px;font-weight:400;line-height:24px}
.hz .hs-cards h3{font-size:20px}.hz .hs-cards p{font-size:15px;font-weight:400;line-height:24px}
.hz .hs-tag{font-size:11px;padding:6px 12px}.hz .hs-rules li{font-size:12px;padding:7px 12px}.hz .hs-fl-d{font-size:14px}.hz .hs-stats span{font-size:14px}.hz .hs-ba>div{font-size:14px}
.hz .hs-ia-n{font-size:44px}.hz .hs-ia-cap{font-size:15px}}
.hz .hs-media,.hz .hs-fig,.hz .hs-browser,.hz .hs-ba-sl{border-radius:24px!important;box-shadow:3px 3px 0 #4026E8!important;overflow:hidden}
.hz .hs-fig,.hz .hs-browser{border:0!important}
@media (max-width:1199.98px){.hz .hs-media,.hz .hs-fig,.hz .hs-browser,.hz .hs-ba-sl{border-radius:16px!important;margin-left:0!important;margin-right:0!important}}
.hz .hs-bar span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
@media (max-width:1199.98px){.hz .hs-bar{padding:9px 12px;gap:6px}.hz .hs-bar i{width:8px;height:8px}.hz .hs-bar span{margin-left:8px;font-size:11px;padding:4px 10px;border-radius:6px}}
.hz .hs-media:not(.hs-first){margin-top:var(--head)!important}.hz .hs .hs-media{margin-top:var(--tx)!important}
.hz .hs-more{margin-top:var(--head)!important}.hz .hs-head+.hs-logo,.hz .hs .hs-head+.hs-media{margin-top:var(--head)!important}
.hz .hs-ia.scroll .hs-ia-in{height:auto!important;padding-top:0!important;top:max(96px,calc(50vh - var(--ih,560px)/2))!important;display:block!important}
.hz .hs-fl-t{display:none}
@media (max-width:1199.98px){
.hz .hs-fl-tabs{display:grid!important;grid-template-columns:repeat(5,1fr);gap:6px;overflow:visible;padding-bottom:12px}
.hz .hs-fl-tabs button{flex:none;align-items:center;padding:6px 0}.hz .hs-fl-tabs b{display:none}.hz .hs-fl-tabs em{font-size:15px}
.hz .hs-fl-t{display:block;font-size:18px;font-weight:800;color:#fff;margin:var(--md) 0 0}.hz .hs-fl-t+.hs-fl-d{margin-top:6px}
.hz .hs-rules{display:block}.hz .hs-rules li{border:0;border-bottom:1px solid rgba(255,255,255,.1);border-radius:0;padding:12px 0 12px 28px;position:relative;font-size:14px;font-weight:500;color:rgba(255,255,255,.85)}
.hz .hs-rules li:last-child{border-bottom:0}.hz .hs-rules li::before{content:"";position:absolute;left:2px;top:50%;width:14px;height:8px;margin-top:-6px;border-left:2px solid #D6F24E;border-bottom:2px solid #D6F24E;transform:rotate(-45deg)}}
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
document.querySelectorAll(".hs-pc").forEach(function(b){b.addEventListener("click",function(){var h=b.dataset.hex;(navigator.clipboard?navigator.clipboard.writeText(h):Promise.reject()).catch(function(){});tip.textContent=h+" copied";tip.classList.add("on");clearTimeout(tt);tt=setTimeout(function(){tip.classList.remove("on")},1400)})});
/* palette: photos, colours picked from them, then swatches and type. Same motion as the Behance slide */
(function(){var B=document.getElementById("hs-pal");if(!B)return;var q=function(s){return[].slice.call(B.querySelectorAll(s))},pp=q(".hs-pp"),pc=q(".hs-pc"),pt=q(".hs-pt"),pg=q(".hs-pg em"),ps=q(".hs-pt strong");
var DP=[[0,.826,.87],[1,.271,.445],[2,.159,.349],[2,.523,.55],[1,.764,.709],[0,.432,.356]],MP=[[0,.371,.831],[1,.127,.6],[2,.267,.302],[2,.563,.531],[1,.639,.729],[0,.478,.251]];
var G,raf=0,END=4.75;
function geo(){var W=B.clientWidth,m=innerWidth<820,g=m?10:14,o={m:m,P:[],S:[],T:[]},i;
if(!m){var H=Math.round(W*.5613),w=(W-2*g)/3,sw=(W-5*g)/6,sh=Math.round(H*.42);o.H=H;for(i=0;i<3;i++)o.P.push([i*(w+g),0,w,H]);for(i=0;i<6;i++)o.S.push([i*(sw+g),0,sw,sh]);var tw=(W-g)/2;for(i=0;i<2;i++)o.T.push([i*(tw+g),sh+g,tw,H-sh-g]);o.r=32}
else{var c=(W-2*g)/3,ch=Math.max(96,c*.95),th=W<560?172:230,two=W>=560;o.H=2*ch+2*g+(two?th:2*th+g);var ph=(o.H-2*g)/3;for(i=0;i<3;i++)o.P.push([0,i*(ph+g),W,ph]);for(i=0;i<6;i++)o.S.push([(i%3)*(c+g),Math.floor(i/3)*(ch+g),c,ch]);var y=2*ch+2*g;if(two){var t2=(W-g)/2;o.T.push([0,y,t2,th],[t2+g,y,t2,th])}else o.T.push([0,y,W,th],[0,y+th+g,W,th]);o.r=20}
B.style.height=o.H+"px";var put=function(e,r){e.style.left=r[0]+"px";e.style.top=r[1]+"px";e.style.width=r[2]+"px";e.style.height=r[3]+"px"};pp.forEach(function(e,i){put(e,o.P[i])});pt.forEach(function(e,i){put(e,o.T[i])});
var ar=m?2:830/1428;o.K=(m?MP:DP).map(function(k){var b=o.P[k[0]],bw=b[2],bh=b[3],iw=Math.max(bw,bh*ar),ih=iw/ar;return[Math.max(b[0]+o.r+8,Math.min(b[0]+bw-o.r-8,b[0]+(bw-iw)/2+k[1]*iw)),Math.max(b[1]+o.r+8,Math.min(b[1]+bh-o.r-8,b[1]+(bh-ih)/2+k[2]*ih))]});G=o}
var cl=function(x){return Math.min(1,Math.max(0,x))},io3=function(t){return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2},ou=function(t){return 1-Math.pow(1-t,4)},S=function(t,a,b,e){return(e||io3)(cl((t-a)/(b-a)))},L=function(a,b,k){return a+(b-a)*k};
function draw(t){pc.forEach(function(e,i){var a=S(t,.45+i*.14,.95+i*.14,ou),k=S(t,2+i*.07,3.05+i*.07),f=G.S[i],r=G.r*a,w=L(2*r,f[2],k),h=L(2*r,f[3],k),x=L(G.K[i][0],f[0]+f[2]/2,k),y=L(G.K[i][1],f[1]+f[3]/2,k)-Math.sin(k*Math.PI)*24,s=e.style;
s.width=w+"px";s.height=h+"px";s.left=x-w/2+"px";s.top=y-h/2+"px";s.borderRadius=L(r,20,k)+"px";s.boxShadow=k<1?"0 0 0 "+3*a*(1-k)+"px #fff":"none";e.firstChild.style.opacity=S(t,3+i*.05,3.4+i*.05,ou)});
pp.forEach(function(e,i){var k=S(t,2.05+i*.1,2.95+i*.1);e.style.clipPath="inset(0 0 "+100*k+"% 0 round 20px)";e.style.visibility=k>=1?"hidden":"visible"});
pt.forEach(function(e,i){e.style.clipPath="inset("+100*(1-S(t,2.75+i*.14,3.7+i*.14))+"% 0 0 0 round 20px)"});
pg.forEach(function(e,i){e.style.transform="translateY("+110*(1-S(t,3.35+i*.06,4.05+i*.06,ou))+"%)"});ps.forEach(function(e,i){e.style.opacity=S(t,3.9+i*.15,4.5+i*.15,ou)})}
var now=still()?END:0;function set(t){now=t;draw(t)}
function play(){cancelAnimationFrame(raf);if(still()){set(END);return}var s=null;raf=requestAnimationFrame(function f(ts){if(s===null)s=ts;var t=(ts-s)/1000;set(Math.min(t,END));if(t<END)raf=requestAnimationFrame(f)})}
geo();set(now);addEventListener("resize",function(){geo();draw(now)});
new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&e.intersectionRatio>=.45){if(now===0)play()}else if(!e.isIntersecting&&!still()){cancelAnimationFrame(raf);set(0)}})},{threshold:[0,.45]}).observe(B)})();
/* booking flow */
document.querySelectorAll(".hs-fl").forEach(function(f){var tb=[].slice.call(f.querySelectorAll(".hs-fl-tabs button")),im=f.querySelectorAll(".hs-fl-i"),S=f.dataset.steps.split("|").map(function(x){return x.split("~")}),u=f.querySelector(".hs-fl-u"),d=f.querySelector(".hs-fl-d"),bar=f.querySelector(".hs-fl-bar b"),cur=0,auto=true,tm,seen=false;
function go(i,user){if(user)auto=false;cur=i;tb.forEach(function(t,j){t.setAttribute("aria-selected",j===i?"true":"false");t.tabIndex=j===i?0:-1});im.forEach(function(x,j){x.classList.toggle("on",j===i)});u.textContent=S[i][0];d.innerHTML=S[i][1];var ft=f.querySelector(".hs-fl-t");if(ft)ft.textContent=tb[i].querySelector("b").textContent;bar.style.width=((i+1)/tb.length*100)+"%";
if(user)tb[i].scrollIntoView({block:"nearest",inline:"center",behavior:"smooth"});clearTimeout(tm);if(auto&&!still())tm=setTimeout(function(){go((cur+1)%tb.length)},3800)}
tb.forEach(function(t,i){t.addEventListener("click",function(){go(i,true)});t.addEventListener("keydown",function(e){var k=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(k){e.preventDefault();var n=(i+k+tb.length)%tb.length;go(n,true);tb[n].focus()}})});
im.forEach(function(x){x.loading="eager"});tb.forEach(function(t){t.tabIndex=-1});tb[0].tabIndex=0;
new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!seen){seen=true;go(0)}else if(!e.isIntersecting)clearTimeout(tm);else if(auto&&!still())go(cur)})},{threshold:.4}).observe(f)});
/* before/after slider */
document.querySelectorAll(".hs-ba-sl").forEach(function(w){var r=w.querySelector("input");function set(){w.style.setProperty("--x",r.value+"%")}r.addEventListener("input",set);set()});
/* 82 -> 16 on scroll, as in the Behance case study: trips shrink away, the rest slide into the site map */
var ia=document.getElementById("hs-ia");if(!ia)return;var stage=ia.querySelector(".hs-ia-stage"),svg=ia.querySelector(".hs-ia-lines"),numEl=ia.querySelector(".hs-ia-n"),cap=ia.querySelector(".hs-ia-cap");
var NEW=[["Home","home",0],["Rooms","nav",1],["Check Availability","nav",78],["Stay & Dive","nav",68],["Offers","nav",72],["About Us","nav",77],["Contact","nav",73],["Single","room",2],["Double","room",3],["Triple","room",4],["Dormitory","room",69],["Booking Terms","foot",79],["Cancellation","foot",80],["House Rules","foot",81],["Privacy","foot",74],["Cookies","foot",75]];
var src={};NEW.forEach(function(n,k){src[n[2]]=k});var MERGE={70:3,71:3,76:5};
function isTrip(i){return i>=5&&i<68}
var cards=[];for(var i=0;i<82;i++){var d=document.createElement("div"),k=src[i];d.className="hs-t";d.innerHTML='<i class="pg"></i><i class="pg2"></i>'+(k!=null?"<span>"+NEW[k][0]+"</span>":"");stage.appendChild(d);cards.push(d)}
/* a fixed order for the trips: positions in the grid are spread through the old site, so shuffle which cells are trips */
var R=[];for(i=0;i<82;i++){var x=Math.sin(i*12.9898+4.1)*43758.5453;R.push(x-Math.floor(x))}
var cell=[];for(i=0;i<82;i++)cell.push(i);cell.sort(function(a,b){return R[(a*7+3)%82]-R[(b*7+3)%82]});
var G=[],P=[],W,H,nh,anim=!still(),cur=anim?0:1,tgt=cur,loop=0;
function layout(){W=stage.clientWidth;var mob=W<760,nw;P=[];
if(!mob){nw=Math.min(170,W/6-14);nh=42;var row=[0,146,281,437];H=479;P[0]=[W/2-nw/2,row[0],nw];[1,2,3,4,5,6].forEach(function(n,k){P[n]=[(k+.5)*W/6-nw/2,row[1],nw]});[7,8,9,10].forEach(function(n,k){P[n]=[(k+.5)*W/6-nw/2,row[2],nw]});[11,12,13,14,15].forEach(function(n,k){P[n]=[(k+.5)*W/5-nw/2,row[3],nw]})}
else{nw=(W-8)/2;nh=40;var y=function(r,g){return r*(nh+8)+g*16};P[0]=[0,0,W];[1,2,3,4,5,6].forEach(function(n,j){P[n]=[(j%2)*(nw+8),y(1+Math.floor(j/2),1),nw]});[7,8,9,10].forEach(function(n,j){P[n]=[(j%2)*(nw+8),y(4+Math.floor(j/2),2),nw]});[11,12,13,14,15].forEach(function(n,j){P[n]=[(j%2)*(nw+8),y(6+Math.floor(j/2),3),j===4?W:nw]});H=y(8,3)+nh}
var cols=mob?10:21,gap=mob?8:14,tw=(W-(cols-1)*gap)/cols,th=tw*1.3,rows=Math.ceil(82/cols),gh=rows*th+(rows-1)*gap;if(gh>H){th=(H-(rows-1)*gap)/rows;tw=th/1.3;gh=H}var gw=cols*tw+(cols-1)*gap,ox=(W-gw)/2,oy=(H-gh)/2;
G=[];for(i=0;i<82;i++){var c0=cell[i];G.push([ox+(c0%cols)*(tw+gap),oy+Math.floor(c0/cols)*(th+gap),tw,th])}
stage.style.height=H+"px";if(anim){var inn=ia.querySelector(".hs-ia-in");ia.style.setProperty("--ih",inn.offsetHeight+"px");ia.style.height=(inn.offsetHeight+innerHeight*2.8)+"px"}
var d="";if(!mob){var link=function(a,list){var x=P[a][0]+nw/2,y0=P[a][1]+nh,y1=P[list[0]][1],m=(y0+y1)/2;list.forEach(function(n){d+="M"+x+" "+y0+"V"+m+"H"+(P[n][0]+nw/2)+"V"+y1})};link(0,[1,2,3,4,5,6]);link(1,[7,8,9,10])}
svg.setAttribute("viewBox","0 0 "+W+" "+H);svg.innerHTML=d?'<path pathLength="1" d="'+d+'" style="stroke-dasharray:1"/>':"";render(cur)}
function prog(){if(!anim)return 1;var r=ia.getBoundingClientRect(),span=ia.offsetHeight-innerHeight;return span>0?Math.max(0,Math.min(1,-r.top/span)):1}
function lerp(a,b,t){return a+(b-a)*t}function ss(t){return t*t*(3-2*t)}function eo(t){return 1-Math.pow(1-t,3)}function seg(p,a,b){return Math.max(0,Math.min(1,(p-a)/(b-a)))}
function render(p){var lt=ss(seg(p,.1,.2)),gone=0,ln=ss(seg(p,.86,.98));
for(var i=0;i<82;i++){var c=cards[i],g=G[i],k=src[i],m=MERGE[i],a1=c.firstChild,a2=c.children[1];
if(k==null&&m==null){var t0=.22+R[i]*.2,u=ss(seg(p,t0,t0+.13));if(u>=.5)gone++;
var dx=(R[(i+5)%82]-.5)*34*u,dy=(R[(i+9)%82]-.5)*28*u,sc=1-.55*u;
c.style.width=g[2]+"px";c.style.height=g[3]+"px";c.style.borderRadius="5px";c.style.transform="translate3d("+(g[0]+dx).toFixed(2)+"px,"+(g[1]+dy).toFixed(2)+"px,0) scale("+sc.toFixed(3)+")";c.style.opacity=(1-u).toFixed(3);
a1.style.opacity=lt.toFixed(3);a2.style.opacity=(1-lt).toFixed(3);continue}
var tg=k!=null?P[k]:P[m],st=(k!=null?k:m)*.007,u2=ss(seg(p,.56+st,.76+st)),mo=ss(seg(p,.66+st,.82+st));
if(m!=null){c.style.width=g[2]+"px";c.style.height=g[3]+"px";c.style.borderRadius="5px";c.style.transform="translate3d("+lerp(g[0],tg[0]+tg[2]/2-g[2]/2,u2).toFixed(2)+"px,"+lerp(g[1],tg[1]+nh/2-g[3]/2,u2).toFixed(2)+"px,0) scale("+(1-.4*u2).toFixed(3)+")";c.style.opacity=(1-ss(seg(p,.68,.76))).toFixed(3);a1.style.opacity="0";a2.style.opacity="1";if(u2>=.5)gone++;continue}
var w=lerp(g[2],tg[2],mo),h=lerp(g[3],nh,mo),x2=lerp(g[0],tg[0]+(tg[2]-w)/2,u2),y2=lerp(g[1],tg[1]+(nh-h)/2,u2);
c.style.zIndex="2";c.style.width=w.toFixed(2)+"px";c.style.height=h.toFixed(2)+"px";c.style.borderRadius=lerp(5,8,mo).toFixed(2)+"px";c.style.transform="translate3d("+x2.toFixed(2)+"px,"+y2.toFixed(2)+"px,0)";c.style.opacity="1";
a1.style.opacity="0";a2.style.opacity=(1-mo).toFixed(3);c.classList.toggle("hs-t-"+NEW[k][1],mo>=.5);c.lastChild.style.opacity=eo(seg(p,.76+st,.88+st)).toFixed(3)}
numEl.textContent=82-gone;cap.textContent=p<.1?"pages on the old site":p<.22?"of them, 63 were trip pages with no photo at all":p<.56?"trips now live in Stay & Dive":"pages, each with one job";
var pa=svg.firstChild;if(pa)pa.style.strokeDashoffset=(1-ln).toFixed(3)}
function tick(){cur+=(tgt-cur)*.2;if(Math.abs(tgt-cur)<.0004)cur=tgt;render(cur);loop=cur!==tgt?requestAnimationFrame(tick):0}
if(anim){ia.classList.add("scroll");addEventListener("scroll",function(){tgt=prog();if(!loop)loop=requestAnimationFrame(tick)},{passive:true});tgt=cur=prog()}
layout();addEventListener("resize",layout);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(layout);
})()</script>'''

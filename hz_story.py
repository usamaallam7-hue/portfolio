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

def hz_ui(name, w, h, alt):
    return f'<img src="/assets/horizon/ui-{name}.jpg" srcset="/assets/horizon/ui-{name}-m.jpg 1200w, /assets/horizon/ui-{name}.jpg 2400w" sizes="(max-width:1199.98px) 100vw, 1200px" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">'
def hz_br(k, w, h, alt, url="horizondahab.com"):
    return f'<div class="hs-browser"><div class="hs-bar"><i></i><i></i><i></i><span>{url}</span></div><div class="hs-scr">{hz_vid(k, w, h, alt)}</div></div>'
def hz_brimg(name, w, h, alt, url):
    return f'<div class="hs-browser"><div class="hs-bar"><i></i><i></i><i></i><span>{url}</span></div><div class="hs-scr"><img src="/assets/horizon/{name}.jpg" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></div></div>'
ROOMS=[('Single','single','A quiet private room for one guest, with its own bathroom.','17.25 m²','1 bed, 150 × 195 cm','1 guest',33,1),('Double','double','Two single beds, warm wood and soft light, for two guests.','19.75 m²','2 single beds','Up to 2 guests',44,2),('Triple','triple','Space for three, with three single beds and its own bathroom.','19.75 m²','3 single beds','Up to 3 guests',55,3),('Dormitory','dorm','A shared room with two bunk beds and its own bathroom. Book a bed or the whole room.','18 m²','2 bunk beds','Up to 4 guests',15,4)]
def hz_rooms():
    t=''.join(f'<button type="button" role="tab" aria-selected="{"true" if i==1 else "false"}" data-i="{i}"><b>{n}</b><span>€{p}{" / bed" if k=="dorm" else ""}</span></button>' for i,(n,k,d,a,bd,g,p,m) in enumerate(ROOMS))
    v=''.join(f'<div class="hs-rm-p{" on" if i==1 else ""}"><img src="/assets/horizon/rm-{k}.jpg" alt="{n} room at Horizon Dahab" loading="lazy"><div class="hs-rm-i"><small>0{i+1} · Room</small><h4>{n}</h4><p>{d}</p><ul><li>{a}</li><li>{bd}</li><li>{g}</li></ul><div class="hs-rm-pr">From <b>€{p}</b> / {"bed" if k=="dorm" else "night"}</div><span class="hs-rm-cta">Check Availability</span></div></div>' for i,(n,k,d,a,bd,g,p,m) in enumerate(ROOMS))
    return f'<div class="hs-rm"><div class="hs-rm-tabs" role="tablist" aria-label="Rooms">{t}</div><div class="hs-rm-v">{v}</div></div><p class="hs-try">Try it: pick a room. The price is there before you ask.</p>'
HZ_BOOK='''<div class="hs-bk" data-step="1"><ol class="hs-bk-steps"><li data-s="1"><em>01</em><b>Choose your stay</b><span>Dates, guests and room</span></li><li data-s="2"><em>02</em><b>Your details</b><span>So we can reach you</span></li><li data-s="3"><em>03</em><b>We confirm</b><span>Usually within 24 hours</span></li></ol>
<div class="hs-bk-p"><div class="hs-bk-s" data-s="1"><h4>Your stay</h4><div class="hs-bk-d"><div><small>Check-in</small>12 Mar 2027</div><div><small>Check-out</small>15 Mar 2027</div><div><small>Guests</small><span class="hs-bk-g"><button type="button" data-g="-1" aria-label="Fewer guests">−</button><b>2</b><button type="button" data-g="1" aria-label="More guests">+</button></span></div></div>
<small class="hs-bk-l">Room</small><div class="hs-bk-r"><button type="button" data-p="33" data-m="1">Single <i>€33</i></button><button type="button" data-p="44" data-m="2" class="on">Double <i>€44</i></button><button type="button" data-p="55" data-m="3">Triple <i>€55</i></button><button type="button" data-p="15" data-m="4" data-bed="1">Dorm <i>€15 / bed</i></button></div>
<div class="hs-bk-t"><span>3 nights · <b class="hs-bk-rn">Double</b></span><strong class="hs-bk-tot">€132</strong></div><p class="hs-bk-n">Nothing to pay now. Deposit only after we confirm.</p><button type="button" class="hs-bk-go" data-to="2">Continue</button></div>
<div class="hs-bk-s" data-s="2"><h4>Your details</h4><div class="hs-bk-f"><label>Full name<span>Sara Ahmed</span></label><label>Email<span>sara@example.com</span></label><label>WhatsApp number<span>+20 100 000 0000</span></label></div><div class="hs-bk-t"><span>3 nights · <b class="hs-bk-rn">Double</b></span><strong class="hs-bk-tot">€132</strong></div><button type="button" class="hs-bk-go" data-to="3">Send Booking Request</button><button type="button" class="hs-bk-back" data-to="1">Back</button></div>
<div class="hs-bk-s hs-bk-done" data-s="3"><div class="hs-bk-ok">✓</div><h4>Request sent</h4><p>Nothing to pay yet. We usually reply within 24 hours on WhatsApp or email.</p><button type="button" class="hs-bk-back" data-to="1">Start again</button></div></div></div><p class="hs-try">Try it: a working copy of the booking request, from dates to confirmation.</p>'''
def hz_ps(kind, text, media):
    return f'<div class="hs-ps hs-{kind.lower()}"><span class="hs-tag">{kind}</span><p>{text}</p>{media}</div>'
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
 hz_rooms() + hz_brimg("ui-roomslist", 1265, 708, "Rooms page listing all four rooms with size, beds and price", "horizondahab.com/rooms"))}
</section>

<section class="hs">{hz_sec("05", "Booking", "Three Ways to Book One Room", "")}
{hz_ps("Problem", "The home page sent guests to Booking.com, the header to a page that said &ldquo;book on WhatsApp&rdquo;, and every trip to a WhatsApp chat. No page explained cancellation.", fig(hz_ui("oldbook", 2182, 904, "Three old booking buttons and where each one led")))}
{hz_ps("Solution", "Every Check Availability button now leads to one request form, step by step. Nothing to pay when you send it, and the rules sit beside the form.",
 HZ_BOOK + hz_brimg("ui-avail", 1265, 800, "Check Availability page with three steps", "horizondahab.com/availability") + '<ul class="hs-rules"><li>No payment when you send the request</li><li>Reply within 24 hours</li><li>Deposit: 20% or the first night</li><li>Free cancellation until 72 hours before</li><li>Stays of 1 to 30 nights</li></ul>')}
</section>

<section class="hs">{hz_sec("06", "Structure", "63 Trip Pages Buried the Hotel", "")}
{hz_ps("Problem", "63 trips sat in one flat list, 43 phone screens long, sharing two photos. A trip page like Petra had no photo and no price.", fig(hz_ui("oldtrip", 2184, 1572, "Old Petra trip page with no photo and price on request")))}
<div class="hs-ps hs-solution"><span class="hs-tag">Solution</span><p>Trips moved out, the rooms moved up, and the rules got pages of their own. Scroll to watch the old site become the new one.</p></div>
</section>
<div class="hs-ia" id="hs-ia"><div class="hs-ia-in">
<div class="hs-ia-top"><b class="hs-ia-n">82</b><span class="hs-ia-cap">pages on the old site</span></div>
<div class="hs-ia-stage" aria-hidden="true"><svg class="hs-ia-lines"></svg></div>
<ul class="hs-ia-key"><li><i style="background:#6b5a3e"></i>Trips</li><li><i style="background:#C7A16E"></i>Rooms</li><li><i style="background:#2D6A96"></i>Diving</li><li><i style="background:#5f6f68"></i>Dahab and guides</li><li><i style="background:#8a8a8a"></i>Other</li></ul>
<p class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">The new site map: Home; main menu with Rooms, Check Availability, Stay and Dive, Offers, About Us and Contact; four room pages: Single, Double, Triple and Dormitory; and five pages in the footer: Booking Terms, Cancellation and Refunds, House Rules, Privacy Policy and Cookie Policy.</p>
</div></div>
<p class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">The new site map: Home and Check Availability; Rooms, Offers, Stay and Dive, About and Contact; four room pages; and five policy pages in the footer.</p>
</div></div>
<section class="hs hs-tight">
<div class="hs-ps hs-solution"><p>Diving got one page with Octopus World: Stay &amp; Dive, where one scroll walks you from your room to the reef, and each kind of diver gets a card with the right course.</p>
{hz_br("21", 1400, 760, "One scroll walks you from your bed to the reef", "horizondahab.com/octopus-world")}{hz_brimg("ui-divecards", 1265, 410, "Three kinds of diver, each with a card", "horizondahab.com/octopus-world")}</div>
</section>

<figure class="hs-media">{hz_img("divers", 2182, 1166, "Four divers at the surface of the Red Sea")}</figure>

<section class="hs">{hz_sec("07", "Identity", "Colours Taken From Dahab",
 "<p>Navy from the sea at night, gold from the wall lights, limestone from the houses on the shore. Sea blue is kept for the dive centre&rsquo;s buttons only. Tap a colour to copy it.</p>")}
<div class="hs-sws">{_sw}</div>
<div class="hs-type">
<div class="hs-t1"><small>Headings · Cormorant Garamond</small><p>A Calm Base <em>For Your Days in Dahab</em></p></div>
<div class="hs-t2"><small>Text and buttons · Plus Jakarta Sans</small><p>Comfortable rooms around a courtyard pool and a team that lives here. Nothing to pay yet.</p><span class="hs-btn">Check Availability</span></div>
<div class="hs-t3"><img src="/assets/horizon/card-logo.png" alt="Horizon Dahab logo" width="2056" height="448" loading="lazy"><small>The H stands like two stone pillars, with the sun resting on the horizon between them.</small></div>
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
.hs-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}.hs-cards em{font-style:normal;color:#D6F24E;font-weight:800;font-size:16px}.hs-cards h3{font-size:22px;margin:12px 0 10px}.hs-cards p{margin:0;font-size:16px;line-height:1.55;color:rgba(255,255,255,.7)}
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
.hs-ba>div:first-child{border-top:0;background:#1a191a}.hs-ba-h2 b{font-size:14px;text-transform:uppercase;color:#D6F24E}.hs-ba span{color:rgba(255,255,255,.75)}.hs-ba s{color:rgba(255,255,255,.45)}.hs-ba strong{color:#fff}
.hs-ps{margin-top:40px}.hs-ps>p{font-size:18px;line-height:1.6;color:rgba(255,255,255,.78);max-width:760px;margin:14px 0 24px}.hs-tag{display:inline-block;font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;padding:7px 14px;border-radius:100px}.hs-problem .hs-tag{border:1.5px solid #ff7a59;color:#ff7a59}.hs-solution .hs-tag{background:#D6F24E;color:#141314}.hs-fig{margin:0;border-radius:20px;overflow:hidden;background:#1c1b1c;border:1px solid rgba(255,255,255,.1)}.hs-fig img{display:block;width:100%;height:auto}.hs-half{max-width:720px}.hs-two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}.hs-scr video{display:block;width:100%;height:auto}.hs-ps .hs-browser{margin-top:16px}.hs-ps .hs-ba-sl+.hs-browser{margin-top:16px}.hs-tight{margin-top:0}.hs-tight .hs-ps{margin-top:0}.hs-rules{list-style:none;margin:16px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}.hs-rules li{font-size:14px;font-weight:600;padding:9px 16px;border-radius:100px;border:1px solid rgba(214,242,78,.5);color:#D6F24E}.hs-ba-sl{position:relative;aspect-ratio:1280/800;border-radius:20px;overflow:hidden;box-shadow:3px 3px 0 #4026E8;user-select:none;touch-action:pan-y}.hs-ba-sl img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}.hs-ba-old{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--x)) 0 0)}.hs-ba-h{position:absolute;top:0;bottom:0;left:var(--x);width:3px;margin-left:-1.5px;background:#D6F24E;pointer-events:none}.hs-ba-h::after{content:'';position:absolute;top:50%;left:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#D6F24E url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='22' height='22' viewBox='0 0 24 24' fill='none' stroke='%23141314' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M9 6l-6 6 6 6M15 6l6 6-6 6'/%3E%3C/svg%3E") center no-repeat}.hs-ba-sl input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}.hs-ba-sl input:focus-visible~.hs-ba-h{outline:2px solid #fff}.hs-ba-l,.hs-ba-r{position:absolute;top:16px;font-size:13px;font-weight:800;padding:6px 12px;border-radius:100px;background:rgba(20,19,20,.75);color:#fff;pointer-events:none}.hs-ba-l{left:16px}.hs-ba-r{right:16px}.hs-try{font-size:14px;color:rgba(255,255,255,.55);margin:10px 0 0}.hs-try::before{content:'↳ ';color:#D6F24E}
.hs-rm{border-radius:20px;overflow:hidden;background:#F4EEE4;color:#0E2F4E;box-shadow:3px 3px 0 #4026E8}.hs-rm-tabs{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid rgba(14,47,78,.15)}
.hs-rm-tabs button{all:unset;cursor:pointer;padding:18px 22px;display:flex;flex-direction:column;gap:4px;border-right:1px solid rgba(14,47,78,.12);font-family:"Plus Jakarta Sans",sans-serif;transition:background .2s}.hs-rm-tabs button:last-child{border-right:0}
.hs-rm-tabs b{font-family:"Cormorant Garamond",serif;font-size:24px;font-weight:600}.hs-rm-tabs span{font-size:14px;color:#856637;font-weight:600}.hs-rm-tabs button[aria-selected=true]{background:#0E2F4E;color:#F4EEE4}.hs-rm-tabs button[aria-selected=true] span{color:#C7A16E}.hs-rm-tabs button:focus-visible{outline:2px solid #856637;outline-offset:-4px}
.hs-rm-v{position:relative;aspect-ratio:1185/520}.hs-rm-p{position:absolute;inset:0;display:grid;grid-template-columns:1.55fr 1fr;opacity:0;visibility:hidden;transition:opacity .45s,visibility .45s}.hs-rm-p.on{opacity:1;visibility:visible}
.hs-rm-p img{width:100%;height:100%;object-fit:cover;display:block}.hs-rm-i{padding:36px;display:flex;flex-direction:column;gap:12px;font-family:"Plus Jakarta Sans",sans-serif}.hs-rm-i small{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#856637;font-weight:600}
.hs-rm-i h4{font-family:"Cormorant Garamond",serif;font-size:46px;font-weight:600;margin:0;line-height:1}.hs-rm-i p{margin:0;font-size:15px;line-height:1.55;color:#555A57}.hs-rm-i ul{margin:0;padding:0;list-style:none;font-size:14px;display:grid;gap:6px;color:#1D211F}.hs-rm-i li::before{content:'';display:inline-block;width:6px;height:6px;border-radius:50%;background:#C7A16E;margin-right:10px;vertical-align:2px}
.hs-rm-pr{margin-top:auto;font-size:14px;color:#555A57}.hs-rm-pr b{font-family:"Cormorant Garamond",serif;font-size:40px;color:#856637;font-weight:600}.hs-rm-cta{align-self:flex-start;background:#856637;color:#fff;font-weight:600;font-size:14px;padding:12px 20px;border-radius:4px}
.hs-bk{display:grid;grid-template-columns:320px 1fr;border-radius:20px;overflow:hidden;background:#F4EEE4;color:#1D211F;font-family:"Plus Jakarta Sans",sans-serif;box-shadow:3px 3px 0 #4026E8;margin-bottom:16px}
.hs-bk-steps{list-style:none;margin:0;padding:36px 28px;background:#0E2F4E;color:#F4EEE4;display:flex;flex-direction:column;gap:26px}.hs-bk-steps li{display:grid;grid-template-columns:44px 1fr;row-gap:2px;opacity:.45;transition:opacity .3s}.hs-bk-steps em{grid-row:span 2;font-style:normal;font-family:"Cormorant Garamond",serif;font-size:30px;color:#C7A16E;line-height:1}
.hs-bk-steps b{font-size:15px}.hs-bk-steps span{font-size:13px;opacity:.75}.hs-bk[data-step="1"] li[data-s="1"],.hs-bk[data-step="2"] li[data-s="2"],.hs-bk[data-step="3"] li[data-s="3"]{opacity:1}
.hs-bk-p{padding:32px 36px;min-height:400px;display:flex}.hs-bk-s{display:none;flex-direction:column;gap:14px;width:100%}.hs-bk[data-step="1"] .hs-bk-s[data-s="1"],.hs-bk[data-step="2"] .hs-bk-s[data-s="2"],.hs-bk[data-step="3"] .hs-bk-s[data-s="3"]{display:flex;animation:hsIn .35s}
@keyframes hsIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.hs-bk h4{font-family:"Cormorant Garamond",serif;font-size:36px;font-weight:600;margin:0;color:#0E2F4E}.hs-bk small{display:block;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#856637;font-weight:600;margin-bottom:6px}
.hs-bk-d{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}.hs-bk-d>div,.hs-bk-f label{background:#fff;border:1px solid rgba(14,47,78,.15);border-radius:4px;padding:12px 14px;font-size:15px}
.hs-bk-g{display:flex;align-items:center;gap:14px}.hs-bk-g button{all:unset;cursor:pointer;width:26px;height:26px;border-radius:50%;border:1px solid #0E2F4E;text-align:center;line-height:24px;font-size:16px}.hs-bk-g button:focus-visible,.hs-bk-r button:focus-visible,.hs-bk-go:focus-visible,.hs-bk-back:focus-visible{outline:2px solid #856637;outline-offset:2px}
.hs-bk-r{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.hs-bk-r button{all:unset;cursor:pointer;background:#fff;border:1px solid rgba(14,47,78,.2);border-radius:4px;padding:12px;font-size:14px;font-weight:600;display:flex;flex-direction:column;gap:2px}.hs-bk-r i{font-style:normal;font-weight:400;color:#856637;font-size:13px}.hs-bk-r button.on{border-color:#0E2F4E;background:#0E2F4E;color:#fff}.hs-bk-r button.on i{color:#E3CFA6}.hs-bk-r button[disabled]{opacity:.35;cursor:not-allowed}
.hs-bk-t{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid rgba(14,47,78,.15);padding-top:14px;margin-top:4px;font-size:15px}.hs-bk-t strong{font-family:"Cormorant Garamond",serif;font-size:34px;color:#856637}
.hs-bk-n{margin:0;font-size:13px;color:#555A57}.hs-bk-go{all:unset;cursor:pointer;align-self:flex-start;background:#856637;color:#fff;font-weight:600;font-size:15px;padding:13px 22px;border-radius:4px}.hs-bk-go:hover{background:#6E5229}.hs-bk-back{all:unset;cursor:pointer;font-size:14px;text-decoration:underline;color:#0E2F4E;align-self:flex-start}
.hs-bk-f{display:grid;gap:10px}.hs-bk-f label{display:flex;flex-direction:column;gap:4px;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#856637;font-weight:600}.hs-bk-f span{font-size:15px;letter-spacing:0;text-transform:none;color:#555A57;font-weight:400}
.hs-bk-done{align-items:flex-start;justify-content:center}.hs-bk-ok{width:56px;height:56px;border-radius:50%;background:#0E2F4E;color:#C7A16E;display:flex;align-items:center;justify-content:center;font-size:26px}.hs-bk-done p{margin:0;font-size:16px;color:#555A57;max-width:420px;line-height:1.55}
.hs-ps .hs-rm+.hs-try+.hs-browser,.hs-ps .hs-bk+.hs-try+.hs-browser{margin-top:24px}
.hs-copied{position:fixed;left:50%;bottom:32px;transform:translateX(-50%);background:#D6F24E;color:#141314;font-weight:700;padding:10px 18px;border-radius:100px;font-size:14px;z-index:99;pointer-events:none;opacity:0;transition:opacity .2s}.hs-copied.on{opacity:1}
html.a11y-still .hs-ia,.hs-ia.hs-static{height:auto}html.a11y-still .hs-ia-in,.hs-ia.hs-static .hs-ia-in{position:relative;height:auto;padding:40px 0}
@media (prefers-reduced-motion:reduce){.hs-ia{height:auto}.hs-ia-in{position:relative;height:auto;padding:40px 0}.hs-bars i b{transition:none}}
@media (max-width:1199.98px){.hs-media{margin:56px -20px 0;border-radius:0;box-shadow:none}.hs-media.hs-first{margin-top:40px}.hs{margin-top:56px}.hs h2{font-size:30px}.hs-head p{font-size:16px}
.hs-stats{grid-template-columns:repeat(2,1fr);gap:12px;margin-top:28px}.hs-stats div,.hs-cards div,.hs-score{padding:20px;border-radius:20px}.hs-stats b{font-size:40px}
.hs-audit{grid-template-columns:1fr;margin-top:28px}.hs-score b{font-size:64px}.hs-bars li{grid-template-columns:130px 1fr 32px;gap:10px;font-size:13px}.hs-cards{grid-template-columns:1fr}
.hs-ia{height:300vh;margin:8px 0 0}.hs-ia-in{padding:72px 20px 0;gap:14px}.hs-ia-n{font-size:52px}.hs-ia-cap{font-size:16px}.hs-ia-stage{height:min(62vh,560px)}.hs-t{font-size:12px}.hs-ia-key{font-size:12px;gap:6px 14px}
.hs-sws{grid-template-columns:repeat(2,1fr);margin-top:28px}.hs-sw i{height:80px}.hs-type{grid-template-columns:1fr}.hs-t1 p{font-size:34px}
.hs-browser{margin:28px -20px 0;border-radius:0;border-left:0;border-right:0;box-shadow:none}.hs-phones{margin:12px -20px 0}
.hs-ba>div{grid-template-columns:1fr 1fr 1fr;padding:16px;font-size:14px;gap:10px}.hs-ps>p{font-size:16px}.hs-two{grid-template-columns:1fr;gap:12px}.hs-ba-sl{margin:0 -20px;border-radius:0;box-shadow:none}.hs-ps .hs-browser{margin:16px -20px 0}.hs-fig{border-radius:14px}.hs-rm,.hs-bk{margin-left:-20px;margin-right:-20px;border-radius:0;box-shadow:none}.hs-rm-tabs{grid-template-columns:repeat(2,1fr)}.hs-rm-tabs button{padding:14px 16px;border-bottom:1px solid rgba(14,47,78,.12)}.hs-rm-tabs b{font-size:20px}.hs-rm-v{aspect-ratio:auto;min-height:560px}.hs-rm-p{grid-template-columns:1fr;grid-template-rows:220px 1fr}.hs-rm-i{padding:22px}.hs-rm-i h4{font-size:36px}.hs-bk{grid-template-columns:1fr}.hs-bk-steps{flex-direction:row;padding:18px 16px;gap:12px;overflow:auto}.hs-bk-steps li{grid-template-columns:1fr}.hs-bk-steps em{font-size:22px}.hs-bk-steps span{display:none}.hs-bk-p{padding:22px 18px;min-height:0}.hs-bk-d{grid-template-columns:1fr 1fr}.hs-bk-d>div:last-child{grid-column:span 2}.hs-bk-r{grid-template-columns:1fr 1fr}}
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
/* rooms switcher */
document.querySelectorAll(".hs-rm").forEach(function(r){var tb=[].slice.call(r.querySelectorAll(".hs-rm-tabs button")),ps=r.querySelectorAll(".hs-rm-p");function go(i){tb.forEach(function(t,j){t.setAttribute("aria-selected",j===i?"true":"false");t.tabIndex=j===i?0:-1});ps.forEach(function(p,j){p.classList.toggle("on",j===i)})}
tb.forEach(function(t,i){t.addEventListener("click",function(){go(i)});t.addEventListener("keydown",function(e){var k=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(k){e.preventDefault();var n=(i+k+tb.length)%tb.length;go(n);tb[n].focus()}})});go(1)});
/* booking prototype */
document.querySelectorAll(".hs-bk").forEach(function(b){var g=2,room=b.querySelector(".hs-bk-r .on");function upd(){var p=+room.dataset.p,m=+room.dataset.m,bed=room.dataset.bed;b.querySelectorAll(".hs-bk-r button").forEach(function(x){x.disabled=+x.dataset.m<g});
if(+room.dataset.m<g){room.classList.remove("on");room=[].slice.call(b.querySelectorAll(".hs-bk-r button")).find(function(x){return +x.dataset.m>=g});room.classList.add("on");p=+room.dataset.p;bed=room.dataset.bed}
b.querySelector(".hs-bk-g b").textContent=g;var tot=3*p*(bed?g:1);b.querySelectorAll(".hs-bk-tot").forEach(function(e){e.textContent="€"+tot});b.querySelectorAll(".hs-bk-rn").forEach(function(e){e.textContent=room.firstChild.textContent.trim()+(bed?" · "+g+" beds":"")})}
b.querySelectorAll(".hs-bk-g button").forEach(function(x){x.addEventListener("click",function(){g=Math.max(1,Math.min(4,g+ +x.dataset.g));upd()})});
b.querySelectorAll(".hs-bk-r button").forEach(function(x){x.addEventListener("click",function(){if(x.disabled)return;room.classList.remove("on");room=x;x.classList.add("on");upd()})});
b.querySelectorAll("[data-to]").forEach(function(x){x.addEventListener("click",function(){b.dataset.step=x.dataset.to;var f=b.querySelector('.hs-bk-s[data-s="'+x.dataset.to+'"] button');if(f)f.focus({preventScroll:true})})});upd()});
/* before/after slider */
document.querySelectorAll(".hs-ba-sl").forEach(function(w){var r=w.querySelector("input");function set(){w.style.setProperty("--x",r.value+"%")}r.addEventListener("input",set);set()});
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

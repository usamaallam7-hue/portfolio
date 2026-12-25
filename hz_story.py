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

<section class="hs">{hz_sec("02", "The Audit", "82 Pages, Checked Rule by Rule",
 "<p>I went through every page against Nielsen&rsquo;s heuristics, WCAG 2.2 AA and 12 more lenses. The site looked calm and premium, but it scored 2.9 out of 5. Four problems stood out, and each one became a part of the redesign.</p>")}
<div class="hs-cards">
<div><em>01</em><h3>What worked</h3><p>Real photos of the hotel, a solid accessibility base with focus rings and alt text on every image, and a trip search with filters.</p></div>
<div><em>02</em><h3>What was broken</h3><p>No room prices, three routes for one &ldquo;Book&rdquo; button, no cancellation terms on any of the 82 pages, and 63 trip pages without a photo.</p></div>
<div><em>03</em><h3>The opportunity</h3><p>Put the hotel first: the rooms with their prices, the rules a guest needs before paying, and one clear way to ask for a stay.</p></div>
</div></section>

<section class="hs">{hz_sec("03", "First Impression", "The First Screen Never Said &ldquo;Hotel&rdquo;", "")}
{hz_ps("Problem", "The headline was &ldquo;Make Dahab your next base&rdquo;. Three business names shared the first paragraph, and the reviews under it were about the dive centre, not the rooms.", fig(hz_ui("oldreviews", 1069, 551, "Old home page reviews, all about the dive centre"), "hs-half"))}
{hz_ps("Solution", "The new home page opens with &ldquo;Hotel in Dahab&rdquo; and a calm headline about the stay, with dates and guests right under it. Drag to compare.",
 '<div class="hs-ba-sl" style="--x:50%"><img src="/assets/horizon/ui-newhome.jpg" width="1280" height="800" alt="New home page: Hotel in Dahab, A Calm Base For Your Days in Dahab" loading="lazy"><div class="hs-ba-old"><img src="/assets/horizon/ui-oldhome16.jpg" width="1280" height="800" alt="Old home page: Make Dahab your next base" loading="lazy"></div><span class="hs-ba-l">Before</span><span class="hs-ba-r">After</span><i class="hs-ba-h" aria-hidden="true"></i><input type="range" min="0" max="100" value="50" aria-label="Compare the old and new home page"></div>' + hz_br("16", 1400, 874, "The new home page, section by section"))}
</section>

<section class="hs">{hz_sec("04", "Rooms", "No Room Had a Price", "")}
{hz_ps("Problem", "All four rooms said &ldquo;Ask for rates&rdquo;. Price is the first question every hotel guest asks, and the site sent them to WhatsApp to get it.", fig(hz_ui("oldrates", 1070, 520, "Old room cards, each saying Ask for rates"), "hs-half"))}
{hz_ps("Solution", "Every room shows its price, size and beds before you ask. On the room page the price stays in view while you scroll.",
 hz_br("18", 1400, 800, "Moving through the four rooms and their prices", "horizondahab.com/rooms") + '<div class="hs-two">' + fig(hz_ui("rooms", 1068, 668, "All four rooms with size, beds and price")) + fig(hz_ui("roomprice", 1068, 668, "Room page with the price kept in view")) + '</div>')}
</section>

<section class="hs">{hz_sec("05", "Booking", "Three Ways to Book One Room", "")}
{hz_ps("Problem", "The home page sent guests to Booking.com, the header to a page that said &ldquo;book on WhatsApp&rdquo;, and every trip to a WhatsApp chat. No page explained cancellation.", fig(hz_ui("oldbook", 2182, 904, "Three old booking buttons and where each one led")))}
{hz_ps("Solution", "Every Check Availability button now leads to one request form, step by step. Nothing to pay when you send it, and the rules sit beside the form.",
 hz_br("26", 2100, 1470, "A booking request filled in step by step", "horizondahab.com/availability") + '<div class="hs-two">' + fig(hz_ui("book1", 1070, 654, "Booking page with a price beside every room")) + fig(hz_ui("book2", 1070, 659, "Booking form with nothing to pay")) + '</div><ul class="hs-rules"><li>No payment when you send the request</li><li>Reply within 24 hours</li><li>Deposit: 20% or the first night</li><li>Free cancellation until 72 hours before</li><li>Stays of 1 to 30 nights</li></ul>')}
</section>

<section class="hs">{hz_sec("06", "Structure", "63 Trip Pages Buried the Hotel", "")}
{hz_ps("Problem", "63 trips sat in one flat list, 43 phone screens long, sharing two photos. A trip page like Petra had no photo and no price.", fig(hz_ui("oldtrip", 2184, 1572, "Old Petra trip page with no photo and price on request")))}
<div class="hs-ps hs-solution"><span class="hs-tag">Solution</span><p>Trips moved out, the rooms moved up, and the rules got pages of their own. Scroll to watch the old site become the new one.</p></div>
</section>
<div class="hs-ia" id="hs-ia"><div class="hs-ia-in">
<div class="hs-ia-top"><b class="hs-ia-n">82</b><span class="hs-ia-cap">pages on the old site</span></div>
<div class="hs-ia-stage" aria-hidden="true"><svg class="hs-ia-lines"></svg><div class="hs-ia-flab">Rules and policies, each on its own page</div></div>
<p class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">The new site map: Home and Check Availability; Rooms, Offers, Stay and Dive, About and Contact; four room pages; and five policy pages in the footer.</p>
</div></div>
<section class="hs hs-tight">
<div class="hs-ps hs-solution"><p>Diving got one page with Octopus World: Stay &amp; Dive, where one scroll walks you from your room to the reef, and each kind of diver gets a card with the right course.</p>
{hz_br("21", 1400, 760, "One scroll walks you from your bed to the reef", "horizondahab.com/octopus-world")}<div class="hs-two">{fig(hz_ui("dive1", 1123, 668, "Three kinds of diver, three cards"))}{fig(hz_ui("dive2", 1067, 667, "Dive courses with prices"))}</div></div>
</section>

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
.hs-ia{position:relative;height:420vh;margin-top:8px}.hs-ia-in{position:sticky;top:0;height:100vh;max-width:1200px;margin:0 auto;display:flex;flex-direction:column;justify-content:center;gap:20px;padding-top:80px;box-sizing:border-box}
.hs-ia-top{display:flex;align-items:baseline;gap:16px}.hs-ia-n{font-size:72px;font-weight:800;color:#D6F24E;line-height:1;font-variant-numeric:tabular-nums;min-width:2.2ch}.hs-ia-cap{font-size:20px;font-weight:600;color:rgba(255,255,255,.85)}
.hs-ia-stage{position:relative;height:min(58vh,520px);width:100%}.hs-ia-lines{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.hs-ia-lines path{fill:none;stroke:rgba(255,255,255,.28);stroke-width:1.5}
.hs-t{position:absolute;left:0;top:0;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:700;white-space:nowrap;will-change:transform,opacity;box-sizing:border-box}
.hs-t .pg{position:absolute;inset:0;border-radius:3px;background:linear-gradient(#2b2a2b,#2b2a2b) top/100% 17% no-repeat,linear-gradient(#cfcfcf,#cfcfcf) 50% 36%/78% 30% no-repeat,linear-gradient(#bdbdbd,#bdbdbd) 18% 70%/58% 6% no-repeat,linear-gradient(#bdbdbd,#bdbdbd) 18% 82%/36% 6% no-repeat,#f4f4f2}
.hs-t span{position:relative;opacity:0;padding:0 12px;overflow:hidden;text-overflow:ellipsis}
.hs-ia-flab{position:absolute;left:0;font-size:14px;color:rgba(255,255,255,.6);opacity:0}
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
.hs-ps{margin-top:40px}.hs-ps>p{font-size:18px;line-height:1.6;color:rgba(255,255,255,.78);max-width:760px;margin:14px 0 24px}.hs-tag{display:inline-block;font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;padding:7px 14px;border-radius:100px}.hs-problem .hs-tag{border:1.5px solid #ff7a59;color:#ff7a59}.hs-solution .hs-tag{background:#D6F24E;color:#141314}.hs-fig{margin:0;border-radius:20px;overflow:hidden;background:#1c1b1c;border:1px solid rgba(255,255,255,.1)}.hs-fig img{display:block;width:100%;height:auto}.hs-half{max-width:720px}.hs-two{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}.hs-scr video{display:block;width:100%;height:auto}.hs-ps .hs-browser{margin-top:16px}.hs-ps .hs-ba-sl+.hs-browser{margin-top:16px}.hs-tight{margin-top:0}.hs-tight .hs-ps{margin-top:0}.hs-rules{list-style:none;margin:16px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}.hs-rules li{font-size:14px;font-weight:600;padding:9px 16px;border-radius:100px;border:1px solid rgba(214,242,78,.5);color:#D6F24E}.hs-ba-sl{position:relative;aspect-ratio:1280/800;border-radius:20px;overflow:hidden;box-shadow:3px 3px 0 #4026E8;user-select:none;touch-action:pan-y}.hs-ba-sl img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}.hs-ba-old{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--x)) 0 0)}.hs-ba-h{position:absolute;top:0;bottom:0;left:var(--x);width:3px;margin-left:-1.5px;background:#D6F24E;pointer-events:none}.hs-ba-h::after{content:'';position:absolute;top:50%;left:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#D6F24E url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='22' height='22' viewBox='0 0 24 24' fill='none' stroke='%23141314' stroke-width='2.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M9 6l-6 6 6 6M15 6l6 6-6 6'/%3E%3C/svg%3E") center no-repeat}.hs-ba-sl input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}.hs-ba-sl input:focus-visible~.hs-ba-h{outline:2px solid #fff}.hs-ba-l,.hs-ba-r{position:absolute;top:16px;font-size:13px;font-weight:800;padding:6px 12px;border-radius:100px;background:rgba(20,19,20,.75);color:#fff;pointer-events:none}.hs-ba-l{left:16px}.hs-ba-r{right:16px}.hs-copied{position:fixed;left:50%;bottom:32px;transform:translateX(-50%);background:#D6F24E;color:#141314;font-weight:700;padding:10px 18px;border-radius:100px;font-size:14px;z-index:99;pointer-events:none;opacity:0;transition:opacity .2s}.hs-copied.on{opacity:1}
html.a11y-still .hs-ia,.hs-ia.hs-static{height:auto}html.a11y-still .hs-ia-in,.hs-ia.hs-static .hs-ia-in{position:relative;height:auto;padding:40px 0}
@media (prefers-reduced-motion:reduce){.hs-ia{height:auto}.hs-ia-in{position:relative;height:auto;padding:40px 0}.hs-bars i b{transition:none}}
@media (max-width:1199.98px){.hs-media{margin:56px -20px 0;border-radius:0;box-shadow:none}.hs-media.hs-first{margin-top:40px}.hs{margin-top:56px}.hs h2{font-size:30px}.hs-head p{font-size:16px}
.hs-stats{grid-template-columns:repeat(2,1fr);gap:12px;margin-top:28px}.hs-stats div,.hs-cards div,.hs-score{padding:20px;border-radius:20px}.hs-stats b{font-size:40px}
.hs-audit{grid-template-columns:1fr;margin-top:28px}.hs-score b{font-size:64px}.hs-bars li{grid-template-columns:130px 1fr 32px;gap:10px;font-size:13px}.hs-cards{grid-template-columns:1fr}
.hs-ia{height:360vh;margin:8px 0 0}.hs-ia-in{padding:72px 20px 0;gap:14px}.hs-ia-n{font-size:52px}.hs-ia-cap{font-size:16px}.hs-ia-stage{height:min(62vh,560px)}.hs-t{font-size:12px}.hs-ia-flab{font-size:12px}
.hs-sws{grid-template-columns:repeat(2,1fr);margin-top:28px}.hs-sw i{height:80px}.hs-type{grid-template-columns:1fr}.hs-t1 p{font-size:34px}
.hs-browser{margin:28px -20px 0;border-radius:0;border-left:0;border-right:0;box-shadow:none}.hs-phones{margin:12px -20px 0}
.hs-ba>div{grid-template-columns:1fr 1fr 1fr;padding:16px;font-size:14px;gap:10px}.hs-ps>p{font-size:16px}.hs-two{grid-template-columns:1fr;gap:12px}.hs-ba-sl{margin:0 -20px;border-radius:0;box-shadow:none}.hs-ps .hs-browser{margin:16px -20px 0}.hs-fig{border-radius:14px}}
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
/* before/after slider */
document.querySelectorAll(".hs-ba-sl").forEach(function(w){var r=w.querySelector("input");function set(){w.style.setProperty("--x",r.value+"%")}r.addEventListener("input",set);set()});
/* 82 -> 16 */
var ia=document.getElementById("hs-ia");if(!ia)return;var stage=ia.querySelector(".hs-ia-stage"),svg=ia.querySelector(".hs-ia-lines"),numEl=ia.querySelector(".hs-ia-n"),cap=ia.querySelector(".hs-ia-cap"),flab=ia.querySelector(".hs-ia-flab");
var T=[];for(var i=0;i<82;i++)T.push(i>=5&&i<69);
var NEW=[["Home","home",0],["Check Availability","cta",79],["Rooms","nav",1],["Offers","nav",-1],["Stay & Dive","nav",69],["About","nav",78],["Contact","nav",-1],["Single","room",2],["Double","room",3],["Triple","room",4],["Dormitory","room",-1],["Booking Terms","foot",81],["Cancellation","foot",-1],["House Rules","foot",-1],["Privacy","foot",80],["Cookies","foot",-1]];
var src={},merge={70:4,71:4,72:4,73:5,74:5,75:5,76:5,77:5};NEW.forEach(function(n,k){if(n[2]>=0)src[n[2]]=k});
function el(lbl,pg){var d=document.createElement("div");d.className="hs-t";d.innerHTML=(pg?'<i class="pg"></i>':"")+(lbl?"<span>"+lbl+"</span>":"");stage.appendChild(d);return d}
var tiles=[];for(i=0;i<82;i++){var k=src[i];tiles.push(el(k!=null?NEW[k][0]:"",true))}
var fresh={};NEW.forEach(function(n,k){if(n[2]<0)fresh[k]=el(n[0],false)});
var R=[];for(i=0;i<82;i++){var x=Math.sin(i*12.9898+4.1)*43758.5453;R.push(x-Math.floor(x))}
var L,W,H,mob;
function layout(){W=stage.clientWidth;H=stage.clientHeight;mob=W<700;var cols=mob?10:21,gap=mob?5:7,tw=(W-(cols-1)*gap)/cols,rows=Math.ceil(82/cols),th=Math.min(tw*1.28,(H*.8-(rows-1)*gap)/rows);tw=Math.min(tw,th/1.28);var gw=cols*tw+(cols-1)*gap,ox=(W-gw)/2,oy=(H-(rows*th+(rows-1)*gap))/2;
L={g:[],n:[]};for(i=0;i<82;i++)L.g.push({x:ox+(i%cols)*(tw+gap),y:oy+Math.floor(i/cols)*(th+gap),w:tw,h:th});
var P=[],nh;if(!mob){var nw=Math.min(190,W/5-16);nh=44;P[0]={x:W/2-nw/2,y:0,w:nw};P[1]={x:W/2+nw/2+28,y:0,w:Math.min(200,nw+20)};
[2,3,4,5,6].forEach(function(n,k){P[n]={x:(k+.5)*W/5-nw/2,y:H*.27,w:nw}});[7,8,9,10].forEach(function(n,j){P[n]={x:P[2].x,y:H*.27+nh+16+j*(nh-6+10),w:nw*.82,h:nh-6}});
[11,12,13,14,15].forEach(function(n,k){P[n]={x:(k+.5)*W/5-nw/2,y:H-nh,w:nw}});flab.style.top=(H-nh-30)+"px";flab.style.left=P[11].x+"px"}
else{var cw=(W-8)/2;nh=Math.min(32,(H-11*8)/10);var y=function(r){return r*(nh+8)};P[0]={x:0,y:0,w:cw};P[1]={x:cw+8,y:0,w:cw};
[2,3,4,5,6].forEach(function(n,j){P[n]={x:(j%2)*(cw+8),y:y(1+Math.floor(j/2))+6,w:cw}});[7,8,9,10].forEach(function(n,j){P[n]={x:(j%2)*(cw+8),y:y(4+Math.floor(j/2))+12,w:cw}});
[11,12,13,14,15].forEach(function(n,j){P[n]={x:(j%2)*(cw+8),y:H-y(3)+y(Math.floor(j/2)),w:cw}});flab.style.top=(H-y(3)-22)+"px";flab.style.left="0px"}
L.n=P.map(function(p){return{x:p.x,y:p.y,w:p.w,h:p.h||nh}});
var d="";if(!mob){var hm=L.n[0],hx=hm.x+hm.w/2,hy=hm.y+hm.h;[2,3,4,5,6].forEach(function(n){var q=L.n[n],tx=q.x+q.w/2,ty=q.y,my=(hy+ty)/2;d+="M"+hx+" "+hy+"C"+hx+" "+my+" "+tx+" "+my+" "+tx+" "+ty});
var c=L.n[1];d+="M"+(hm.x+hm.w)+" "+(hm.y+hm.h/2)+"H"+c.x;var r=L.n[2];d+="M"+(r.x+14)+" "+(r.y+r.h)+"V"+(L.n[10].y+L.n[10].h/2)}
svg.setAttribute("viewBox","0 0 "+W+" "+H);svg.innerHTML=d?'<path pathLength="1" d="'+d+'" style="stroke-dasharray:1;stroke-dashoffset:1"/>':"";
[7,8,9,10].forEach(function(n){if(!mob)L.n[n].x+=28});render(prog())}
function prog(){if(still())return 1;var r=ia.getBoundingClientRect(),span=ia.offsetHeight-innerHeight;return Math.max(0,Math.min(1,-r.top/span))}
function lerp(a,b,t){return a+(b-a)*t}function ease(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2}function seg(p,a,b){return Math.max(0,Math.min(1,(p-a)/(b-a)))}
var ST={home:["#D6F24E","#141314","#D6F24E"],cta:["transparent","#D6F24E","#D6F24E"],nav:["#ffffff","#141314","#ffffff"],room:["transparent","#ffffff","rgba(255,255,255,.55)"],foot:["transparent","rgba(255,255,255,.8)","rgba(255,255,255,.3)"]};
function pill(t,n,m){var s=ST[NEW[n][1]];t.style.background=m>0?s[0]:"transparent";t.style.color=s[1];t.style.border=m>0?"1.5px solid "+s[2]:"0";var g=t.querySelector(".pg");if(g)g.style.opacity=String(1-m);t.style.backgroundColor=m>.01?(s[0]==="transparent"?"rgba(20,19,20,"+m+")":s[0]):"transparent"}
function render(p){var dim=seg(p,.07,.17),out=ease(seg(p,.19,.45)),mv=ease(seg(p,.47,.72)),mo=seg(p,.6,.74),ap=ease(seg(p,.7,.84)),lab=seg(p,.74,.88),ln=seg(p,.82,.98);
var n=p<.19?82:p<.47?Math.round(lerp(82,18,out)):Math.round(lerp(18,16,seg(p,.62,.8)));numEl.textContent=n;
cap.textContent=p<.07?"pages on the old site":p<.19?"of them, 63 were trip pages with no photo at all":p<.47?"trips now live in Stay & Dive":"pages, each with one job";
var cx=W/2,cy=H/2;
for(var i=0;i<82;i++){var t=tiles[i],g=L.g[i];
if(T[i]){var dx=(g.x+g.w/2-cx),dy=(g.y+g.h/2-cy),k=1.2+R[i]*1.6,x=g.x+dx*k*out+(R[(i+7)%82]-.5)*260*out,y=g.y+dy*k*out-out*(60+R[(i+3)%82]*160);
t.style.width=g.w+"px";t.style.height=g.h+"px";t.style.transform="translate("+x+"px,"+y+"px) rotate("+((R[(i+11)%82]-.5)*70*out)+"deg) scale("+(1-out*.45)+")";t.style.opacity=String((1-dim*.65)*(1-out));continue}
var k2=src[i];if(k2!=null){var q=L.n[k2],w=lerp(g.w,q.w,mo),h=lerp(g.h,q.h,mo),x2=lerp(g.x,q.x+(q.w-w)/2,mv),y2=lerp(g.y,q.y+(q.h-h)/2,mv);if(mo>=1){x2=q.x;y2=q.y}
t.style.width=w+"px";t.style.height=h+"px";t.style.transform="translate("+x2+"px,"+y2+"px)";t.style.opacity="1";t.style.borderRadius=lerp(3,h/2,mo)+"px";pill(t,k2,mo);t.lastChild.style.opacity=String(lab);continue}
var m=merge[i];if(m!=null){var q2=L.n[m],x3=lerp(g.x,q2.x+q2.w/2-g.w/2,mv),y3=lerp(g.y,q2.y+q2.h/2-g.h/2,mv);t.style.width=g.w+"px";t.style.height=g.h+"px";t.style.transform="translate("+x3+"px,"+y3+"px) scale("+(1-seg(p,.62,.72)*.6)+")";t.style.opacity=String(1-seg(p,.64,.72));continue}
t.style.opacity="0"}
Object.keys(fresh).forEach(function(k3){var t=fresh[k3],q=L.n[k3];t.style.width=q.w+"px";t.style.height=q.h+"px";t.style.borderRadius=q.h/2+"px";t.style.transform="translate("+q.x+"px,"+q.y+"px) scale("+(.6+.4*ap)+")";t.style.opacity=String(ap);pill(t,+k3,1);t.lastChild.style.opacity=String(lab)});
flab.style.opacity=String(lab);var pa=svg.firstChild;if(pa)pa.style.strokeDashoffset=String(1-ln)}
var raf=0;function tick(){raf=0;render(prog())}addEventListener("scroll",function(){if(!raf)raf=requestAnimationFrame(tick)},{passive:true});
addEventListener("resize",layout);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(layout);layout();
})()</script>'''

# Generates index.html from data, so content stays easy to edit.
I="https://framerusercontent.com/images/"
ICON={
"behance":'<svg viewBox="0 0 24 24"><path d="M16.969 16.927a2.561 2.561 0 0 0 1.901.677 2.501 2.501 0 0 0 1.531-.475c.362-.235.636-.584.779-.99h2.585a5.091 5.091 0 0 1-1.9 2.896 5.292 5.292 0 0 1-3.091.88 5.839 5.839 0 0 1-2.284-.433 4.871 4.871 0 0 1-1.723-1.211 5.657 5.657 0 0 1-1.08-1.874 7.057 7.057 0 0 1-.383-2.393c-.005-.8.129-1.595.396-2.349a5.313 5.313 0 0 1 5.088-3.604 4.87 4.87 0 0 1 2.376.563c.661.362 1.231.87 1.668 1.485a6.2 6.2 0 0 1 .943 2.133c.194.821.263 1.666.205 2.508h-7.699c-.063.79.184 1.574.688 2.187ZM6.947 4.084a8.065 8.065 0 0 1 1.928.198 4.29 4.29 0 0 1 1.49.638c.418.303.748.711.958 1.182.241.579.357 1.203.341 1.83a3.506 3.506 0 0 1-.506 1.961 3.726 3.726 0 0 1-1.503 1.287 3.588 3.588 0 0 1 2.027 1.437c.464.747.697 1.615.67 2.494a4.593 4.593 0 0 1-.423 2.032 3.945 3.945 0 0 1-1.163 1.413 5.114 5.114 0 0 1-1.683.807 7.135 7.135 0 0 1-1.928.259H0V4.084h6.947Zm-.235 12.9c.308.004.616-.029.916-.099a2.18 2.18 0 0 0 .766-.332c.228-.158.411-.371.534-.619.142-.317.208-.663.191-1.009a2.08 2.08 0 0 0-.642-1.715 2.618 2.618 0 0 0-1.696-.505h-3.54v4.279h3.471Zm13.635-5.967a2.13 2.13 0 0 0-1.654-.619 2.336 2.336 0 0 0-1.163.259 2.474 2.474 0 0 0-.738.62 2.359 2.359 0 0 0-.396.792c-.074.239-.12.485-.137.734h4.769a3.239 3.239 0 0 0-.679-1.785l-.002-.001Zm-13.813-.648a2.254 2.254 0 0 0 1.423-.433c.399-.355.607-.88.56-1.413a1.916 1.916 0 0 0-.178-.891 1.298 1.298 0 0 0-.495-.533 1.851 1.851 0 0 0-.711-.274 3.966 3.966 0 0 0-.835-.073H3.241v3.631h3.293v-.014ZM21.62 5.122h-5.976v1.527h5.976V5.122Z"/></svg>',
"linkedin":'<svg viewBox="0 0 24 24"><path d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.23 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>',
"gmail":'<svg viewBox="0 0 24 24"><path d="M24 5.46v13.9c0 .9-.73 1.64-1.64 1.64h-3.82V11.73L12 16.64l-6.55-4.91v9.27H1.64A1.64 1.64 0 0 1 0 19.37V5.46c0-2.03 2.31-3.18 3.93-1.97L5.45 4.64 12 9.55l6.55-4.91 1.53-1.15C21.69 2.28 24 3.43 24 5.46z"/></svg>',
"whatsapp":'<svg viewBox="0 0 24 24"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35zM12.05 21.8h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88zM20.46 3.49A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.41z"/></svg>',
"download":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2M7 11l5 5 5-5M12 4v12"/></svg>',
"left":'<svg viewBox="0 0 24 24" fill="none"><path d="M19 12H5M11 6l-6 6 6 6" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
"right":'<svg viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 6l6 6-6 6" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
STAR=lambda fill:f'<svg viewBox="0 0 100 100"><polygon points="50,2 62.2,20.4 83.9,16.1 79.6,37.8 98,50 79.6,62.2 83.9,83.9 62.2,79.6 50,98 37.8,79.6 16.1,83.9 20.4,62.2 2,50 20.4,37.8 16.1,16.1 37.8,20.4" fill="{fill}"/></svg>'
TICK_STAR='<svg viewBox="0 0 24 24"><path d="M12 2l2.9 6.9 7.1.6-5.4 4.7 1.6 7.3L12 17.8 5.8 21.5l1.6-7.3L2 9.5l7.1-.6z"/></svg>'
EMAIL="mailto:usamaalllam@gmail.com"
WA="https://wa.me/201040420017"
CV="/assets/Usama-Allam-CV.pdf"
LINKS=[("Home","/"),("Work","/work"),("Experiments","/experiments"),("About me","/about")]


FIGMA='<svg viewBox="0 0 38 57"><path fill="#1abcfe" d="M19 28.5a9.5 9.5 0 1 1 19 0 9.5 9.5 0 0 1-19 0z"/><path fill="#0acf83" d="M0 47.5A9.5 9.5 0 0 1 9.5 38H19v9.5a9.5 9.5 0 1 1-19 0z"/><path fill="#ff7262" d="M19 0v19h9.5a9.5 9.5 0 1 0 0-19H19z"/><path fill="#f24e1e" d="M0 9.5A9.5 9.5 0 0 0 9.5 19H19V0H9.5A9.5 9.5 0 0 0 0 9.5z"/><path fill="#a259ff" d="M0 28.5A9.5 9.5 0 0 0 9.5 38H19V19H9.5A9.5 9.5 0 0 0 0 28.5z"/></svg>'
FRAMER='<svg viewBox="0 0 16 24"><path d="M0 0h16v8H8zM0 8h8l8 8H0zM0 16h8v8z" fill="#000"/></svg>'
STAR16=lambda fill:f'<svg viewBox="0 0 100 100"><polygon points="50.0,2.0 53.9,30.2 68.4,5.7 61.2,33.2 83.9,16.1 66.8,38.8 94.3,31.6 69.8,46.1 98.0,50.0 69.8,53.9 94.3,68.4 66.8,61.2 83.9,83.9 61.2,66.8 68.4,94.3 53.9,69.8 50.0,98.0 46.1,69.8 31.6,94.3 38.8,66.8 16.1,83.9 33.2,61.2 5.7,68.4 30.2,53.9 2.0,50.0 30.2,46.1 5.7,31.6 33.2,38.8 16.1,16.1 38.8,33.2 31.6,5.7 46.1,30.2" fill="{fill}"/></svg>'
def star2(back,front): return f'<div class="star2">{STAR16(back)}{STAR16(front)}</div>'
def circ(href,key,label,blank=True): return f'<a class="circle" href="{href}"{" target=\"_blank\" rel=\"noopener\"" if blank else ""} aria-label="{label}">{ICON[key]}</a>'

A11Y_PRE='<script>try{var c=document.documentElement.classList,s=JSON.parse(localStorage.getItem("a11y")||"{}");if(s.still||(s.still===undefined&&matchMedia("(prefers-reduced-motion: reduce)").matches))c.add("a11y-still");if(s.space)c.add("a11y-space");if(s.links)c.add("a11y-links")}catch(e){}</script>'
def nav(active):
    l="".join(f'<a href="{h}" class="{"on" if n==active else ""}">{n}</a>' for n,h in LINKS)
    d="".join(f'<a href="{h}">{n}<span>→</span></a>' for n,h in LINKS)
    return f'''<header class="nav"><div class="nav-in">
<a href="/" class="logo">Allam<span class="hl">.Studio</span></a>
<nav class="links" aria-label="Main"><span class="ind"></span>{l}</nav>
<div class="actions">{circ("https://www.behance.net/Usamallam","behance","Behance")}{circ("https://www.linkedin.com/in/usamallam/","linkedin","LinkedIn")}{circ(WA,"whatsapp","WhatsApp")}
<a class="nb-cv" href="{CV}" target="_blank">{ICON["download"]}Download CV</a><a class="nb-talk" href="{EMAIL}"><span>Let’s Talk</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
<button class="a11y-btn" type="button" aria-label="Accessibility settings" aria-expanded="false" aria-controls="a11y-panel"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="4" r="2"/><path d="M4 7.5c2.6.7 5.3 1 8 1s5.4-.3 8-1l.5 1.9c-2 .6-4.2.9-6.3 1.1v3.1l2 7.1-1.9.6-2.2-6.4h-.2l-2.2 6.4-1.9-.6 2-7.1v-3.1c-2.1-.2-4.3-.5-6.3-1.1z"/></svg></button><button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button></div><nav class="drawer" aria-label="Menu">{d}<div class="dr-soc">{circ("https://www.behance.net/Usamallam","behance","Behance")}{circ("https://www.linkedin.com/in/usamallam/","linkedin","LinkedIn")}{circ(WA,"whatsapp","WhatsApp")}{circ(EMAIL,"gmail","Email",False)}</div><div class="dr-act"><a href="{EMAIL}">Let’s Talk</a><a href="{CV}" target="_blank">{ICON["download"]}Download CV</a></div></nav></header>'''

def ticker():
    return '<div class="ticker" data-loop><div class="t">'+("<span>Available for New Challenges!</span>"+TICK_STAR)*3+'</div></div>'

def cta():
    return f'''{ticker()}<section class="cta"><div class="cta-card"><i class="noise" style="opacity:1"></i><div class="cta-in">
<span class="pill">Let’s work together</span><div class="tg"><h2>Looking for a product designer</h2>
<p>Whether it’s a full-time role, a project, or a quick chat about design, my inbox is always open.</p></div>
<div class="cta-btns"><a class="btn b-white" href="{EMAIL}">Let’s talk</a><a class="btn b-lime" href="{CV}" target="_blank">{ICON["download"]}Download CV</a></div>
</div></div></section>'''

def footer():
    return f'''<footer class="footer"><div class="ft"><div class="ex"><b>EXPLORE</b><div class="lk"><a href="/work">Work</a><a href="/about">About</a><a href="/experiments">Experiments</a></div></div>
<div class="fo"><b>Let's Connect</b><div class="ic">{circ("https://www.behance.net/Usamallam","behance","Behance")}{circ("https://www.linkedin.com/in/usamallam/","linkedin","LinkedIn")}{circ(WA,"whatsapp","WhatsApp")}{circ(EMAIL,"gmail","Email",False)}
<a class="btn b-outline" href="{CV}" target="_blank">{ICON["download"]}Download CV</a></div></div></div>
<div class="divider"></div><div class="wm">Allam <span class="hl">Studio</span></div>
<div class="fb"><span>© 2026 Usama Allam</span><span>Designed &amp; built by Usama Allam</span></div></footer>'''

def page(title, active, body, desc="Usama Allam — Product Designer"):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">{A11Y_PRE}<meta name="viewport" content="width=device-width,initial-scale=1"><script defer src="/_vercel/insights/script.js"></script>
<title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://usamaallam.vercel.app/"><meta property="og:type" content="website"><meta property="og:site_name" content="Usama Allam"><meta property="og:image" content="https://usamaallam.vercel.app/assets/og-photo2.jpg"><meta property="og:image:secure_url" content="https://usamaallam.vercel.app/assets/og-photo2.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="630"><meta property="og:image:height" content="758"><meta property="og:image:alt" content="Usama Allam, Product Designer"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://usamaallam.vercel.app/assets/og-photo2.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/styles.css"></head><body><a class="skip" href="#main">Skip to content</a>
{nav(active)}<main id="main" tabindex="-1">{body}</main>{footer()}
<script src="/assets/main.js" defer></script><script src="/assets/nav.js" defer></script><script src="/assets/fx.js" defer></script><script src="/assets/a11y.js" defer></script></body></html>'''

PROJECTS=[
 ("join","purple","/assets/join/card-logo.png",["Web Design","UI Direction","Bilingual"],"JOIN Solutions Website","JOIN connects talent, marketing and technology across Saudi Arabia, the Gulf and MENA. I set the UI direction for its new bilingual website, live on join.sa.","Company : Tremoloo","View Case Study","/assets/join/card.jpg"),
 ("horizon","lime","/assets/horizon/logo.png",["Web Design","UX Audit","Hospitality"],"Horizon Dahab Hotel","Horizon Dahab is a hotel and dive centre on the Red Sea. I audited its old website and redesigned it into a clear, booking-focused site that puts the rooms and the stay first.","Company : ReefStride","View Case Study","/assets/horizon/card.jpg"),
 ("dento-lab","purple","3SE4kMdDdmJQfdIZDyGMjplM.svg",["SaaS","Workflow Management","B2B"],"Dento Lab System","Dento Lab is a digital platform<br>that connects dentists with dental laboratories, bringing their collaboration into one streamlined workflow. It helps simplify communication, manage cases, and coordinate dental lab processes in one place.","Company : EngTechno","View Case Study","p0quVFPXZV9xaoJbmNPWyPOLuHI.png"),
 ("hemaya","lime","qBjozLZw7IkOi4AmijpKiW8768M.png",["UX Research","Mobile App","UI Design"],"Hemaya Mobile App","A government reporting app that makes reporting crimes and violations safer and more accessible.","Project Type : Personal","View Case Study","8IUZwRqFWCFXKAZhDBFEG6CCJRQ.png"),
 ("bookoo","purple","aCeNGuKD7c0v6G3Waj7sYQLkc0.png",["E-commerce","Dashboard","Website builder"],"BOOKOO Store Builder","Designed an e-commerce website builder that helps Egyptian SMEs create online stores and manage their products, offers, promotions, and business activities","Project Type : Freelance","View Case Study","kMUsdWFkVsmtnszqKKRUWKabv8.png"),
 ("ain","lime",None,["Location Monitoring","Mobile App"],"Ain Tracking System","Ain is an IoT-powered tracking solution that enhances safety for businesses and parents through real-time location tracking, zone monitoring, and emergency notifications.","Project Type : Personal","View Case Study","ME1Towo2wwIAgZeU1o3y2GKBNLM.png"),
 ("first-step","purple",None,["Web Design","Landing Page","LMS"],"First Step Platform","First Step is an all-in-one platform that allows users to host their own online learning platform and get a customized mobile app tailored to their needs.","Company : 7P Software & Marketing","View Case Study","qj45jjrdHnFrwpDPszssH3P6FMQ.png"),
]

EXP=[("Tremoloo","UI/UX Designer","Jul 2026 – Present","GAe82GJ6FoWfbngoxhsJQiYJ4.jpeg","big now"),
 ("EngTechno","UI/UX Designer","Mar 2026 – Jul 2026","mdwfVKzkh1YNHVoXCRT2XzeuSg.jpeg","big"),
 ("7P Software &amp; Marketing","UI/UX Designer","2023 – 2024","RVl0vSgC6hcNxUkZ7LStGoAc18A.jpeg",""),
 ("Orange Digital Center","UI/UX Intern","2022 – 2023","UFLuPP9KizbUmcuZ9U4TI2PYZA.png",""),
 ("Egyptian Red Crescent","Graphic Designer","2022 – 2023","lJqCCAQwkH2BzKNXG7usOITzSfw.jpg","")]
def ecard(e):
    n,r,d,img,cls=e
    now=f'<div class="now-sticker">{STAR("#17161A")}<span>NOW</span></div>' if "now" in cls else ""
    return f'<div class="exp-card {cls}"><div class="top"><img class="logo" src="{I}{img}?scale-down-to=256" alt="{n}" loading="lazy">{now}</div><div><h3>{n}</h3><p class="role">{r}</p><p class="date">{d}</p></div></div>'

FIGMA='<svg viewBox="0 0 38 57"><path fill="#1abcfe" d="M19 28.5a9.5 9.5 0 1 1 19 0 9.5 9.5 0 0 1-19 0z"/><path fill="#0acf83" d="M0 47.5A9.5 9.5 0 0 1 9.5 38H19v9.5a9.5 9.5 0 1 1-19 0z"/><path fill="#ff7262" d="M19 0v19h9.5a9.5 9.5 0 1 0 0-19H19z"/><path fill="#f24e1e" d="M0 9.5A9.5 9.5 0 0 0 9.5 19H19V0H9.5A9.5 9.5 0 0 0 0 9.5z"/><path fill="#a259ff" d="M0 28.5A9.5 9.5 0 0 0 9.5 38H19V19H9.5A9.5 9.5 0 0 0 0 28.5z"/></svg>'
FRAMER='<svg viewBox="0 0 24 24"><path d="M4 0h16v8h-8zM4 8h8l8 8H4zM4 16h8v8z" fill="#000"/></svg>'
def badge(txt,bg,fg): return f'<span style="width:44px;height:44px;border-radius:50%;background:{bg};color:{fg};display:grid;place-items:center;font-weight:800;font-size:15px;border:1px solid #2a2a6a">{txt}</span>'
def svgcircle(s): return f'<span style="width:44px;height:44px;border-radius:50%;background:#fff;display:grid;place-items:center;padding:11px">{s}</span>'
TOOLS={"Adobe Photoshop":badge("Ps","#001e36","#31a8ff"),"Figma":svgcircle(FIGMA),"Framer":svgcircle(FRAMER),
 "Adobe Premiere Pro":badge("Pr","#00005b","#9999ff"),"Claude":f'<img src="{I}Hh2EOAwsAVHuzlIdbF4zmemZLE.png?scale-down-to=128" alt="">',"Visual Studio Code":f'<img src="{I}Qa8tlgJnWqFAAqbmTZoyKVPI6U.png?scale-down-to=128" alt="">'}
def tools(order): return "".join(f'<span class="tool">{TOOLS[t]}{t}</span>' for t in order)
R1=["Adobe Photoshop","Figma","Framer","Adobe Premiere Pro","Claude","Visual Studio Code"]
R2=["Claude","Adobe Premiere Pro","Visual Studio Code","Figma","Framer","Adobe Photoshop"]

TESTI=[
("white","Abdo El Gohary","Lead Product Designer & COO at EngTechno","I had the pleasure of working with Usama on the Dento Lab project he was the responsible UX/UI designer at EngTechno where I was his direct manager.\nUsama consistently impressed me with his strong skills, professionalism, and ability to deliver high-quality work within very tight timelines. He is a fast learner, highly responsive, and exceptionally good at turning requirements and feedback into great outcomes without compromising quality.\n\nWhat I particularly appreciated was his excellent communication, collaborative attitude, and ownership of his work. He was always easy to work with, open to feedback, and proactive in keeping things moving.\nUsama is someone you can genuinely rely on to get things done efficiently and deliver great results.\nI highly recommend him and would be happy to work with him again!"),
("black","Hussien Gaber","Founder of Tremoloo Studio","Usama is one of the people I’m really glad I got to know. We worked on some heavy stuff together, and he was always very open to feedback, because he sees the end goal we’re trying to reach rather than seeing feedback as criticism of the work or of him personally. That’s rare to find, even in people who’ve been working for a while; it’s usually something they struggle with.\n\nHe carried solid projects with the team, and they managed to deliver really high quality in record time. He learns fast and handles clients really well.\n\nI genuinely recommend him for whatever the opportunity is and whatever the team. I’m confident he has the skill set and the flexibility to adapt to new requirements. And honestly, I’m glad I got to know him on a personal level, even before work."),
("yellow","Ahmed Abaza","Senior Product Designer at Tawuniya","I worked with Usama early in my career, and we grew, learned, and built our skills together.\n\nOne thing that always stood out about him was his ability to pitch new ideas, connect design decisions to business goals, and present his work in a way that gets stakeholders excited and on board.\n\nI’ve always admired how he could turn design work into a compelling business story. Wishing my friend Usama nothing but success in his career and everything that comes his way!"),
("black","Walaa Mohamed","UX Design Lead at Tremoloo Studio","I had the pleasure of working with Usama from the very start of a project, and he was a big part of building it from the ground up.\n\nUsama is patient and a genuinely good listener. He listens more than he talks, and that made him easy to work with and quick to understand what the project really needed.\n\nHe’s respectful, easygoing, and always brought a positive, collaborative energy to the team. What stood out most was how he took ownership from day one.\n\nI never felt he was hesitant or afraid of the responsibility. Whenever we faced a challenge, he handled it calmly and adapted without losing momentum.\n\nI’d personally love to work with Usama again on future projects, and I’m confident he’ll be a real asset to any team he joins."),
("white","Ammar Yasser","Founder of EngTechno","Usama, you're genuinely one of the best UI/UX designers I've had the pleasure of working with.\nNot just because of your design skills, but also because of your commitment, dedication, and the extra value you always bring to the work. You pay attention to the little details, take ownership of what you do, and are always willing to go the extra mile to make sure everything turns out as good as possible.\nIt's always great working with someone who genuinely cares about the quality of the work and is constantly looking for ways to make things better. I truly appreciate the effort and passion you bring to every project."),
("black","Omar Khaled","Product Designer at Cyshield","Usama, you're genuinely one of the best people I've had the pleasure of working with. Your business mindset is exceptional, and you bring a unique and professional perspective to design.\nYou have a great ability to look beyond the visual side of things, understand the bigger picture, and connect design decisions with real business needs.\nHonestly, the way you think, analyze problems, and approach challenges is something I've learned a lot from and truly benefited from. I particularly appreciate how you look at things from different perspectives, ask the right questions, and always try to find meaningful solutions rather than just focusing on the obvious. Working with you has been a genuinely valuable experience, both professionally and personally."),
]

TESTI=[
("black","Hussien Gaber","Founder of Tremoloo Studio","Usama is one of the people I’m really glad I got to know. We worked on some heavy stuff together, and he was always very open to feedback, because he sees the end goal we’re trying to reach rather than seeing feedback as criticism of the work or of him personally. That’s rare to find, even in people who’ve been working for a while; it’s usually something they struggle with.\n\nHe carried solid projects with the team, and they managed to deliver really high quality in record time. He learns fast and handles clients really well.\n\nI genuinely recommend him for whatever the opportunity is and whatever the team. I’m confident he has the skill set and the flexibility to adapt to new requirements. And honestly, I’m glad I got to know him on a personal level, even before work."),
("white","Abdo El Gohary","Lead Product Designer & COO at EngTechno","I had the pleasure of working with Usama on the Dento Lab project he was the responsible UX/UI designer at EngTechno where I was his direct manager.\nUsama consistently impressed me with his strong skills, professionalism, and ability to deliver high-quality work within very tight timelines. He is a fast learner, highly responsive, and exceptionally good at turning requirements and feedback into great outcomes without compromising quality.\n\nWhat I particularly appreciated was his excellent communication, collaborative attitude, and ownership of his work. He was always easy to work with, open to feedback, and proactive in keeping things moving.\nUsama is someone you can genuinely rely on to get things done efficiently and deliver great results.\nI highly recommend him and would be happy to work with him again!"),
("yellow","Ahmed Abaza","Senior Product Designer at Tawuniya","I worked with Usama early in my career, and we grew, learned, and built our skills together.\n\nOne thing that always stood out about him was his ability to pitch new ideas, connect design decisions to business goals, and present his work in a way that gets stakeholders excited and on board.\n\nI’ve always admired how he could turn design work into a compelling business story. Wishing my friend Usama nothing but success in his career and everything that comes his way!"),
("black","Walaa Mohamed","UX Design Lead at Tremoloo Studio","I had the pleasure of working with Usama from the very start of a project, and he was a big part of building it from the ground up.\n\nUsama is patient and a genuinely good listener. He listens more than he talks, and that made him easy to work with and quick to understand what the project really needed.\n\nHe’s respectful, easygoing, and always brought a positive, collaborative energy to the team. What stood out most was how he took ownership from day one.\n\nI never felt he was hesitant or afraid of the responsibility. Whenever we faced a challenge, he handled it calmly and adapted without losing momentum.\n\nI’d personally love to work with Usama again on future projects, and I’m confident he’ll be a real asset to any team he joins."),
("white","Ammar Yasser","Founder of EngTechno","Usama, you're genuinely one of the best UI/UX designers I've had the pleasure of working with.\nNot just because of your design skills, but also because of your commitment, dedication, and the extra value you always bring to the work. You pay attention to the little details, take ownership of what you do, and are always willing to go the extra mile to make sure everything turns out as good as possible.\nIt's always great working with someone who genuinely cares about the quality of the work and is constantly looking for ways to make things better. I truly appreciate the effort and passion you bring to every project."),
("black","Omar Khaled","Product Designer at Cyshield","Usama, you're genuinely one of the best people I've had the pleasure of working with. Your business mindset is exceptional, and you bring a unique and professional perspective to design.\nYou have a great ability to look beyond the visual side of things, understand the bigger picture, and connect design decisions with real business needs.\nHonestly, the way you think, analyze problems, and approach challenges is something I've learned a lot from and truly benefited from. I particularly appreciate how you look at things from different perspectives, ask the right questions, and always try to find meaningful solutions rather than just focusing on the obvious. Working with you has been a genuinely valuable experience, both professionally and personally."),
]


BRANDS={"horizon":("/assets/horizon/card-logo.png",""),"join":("/assets/join/card-logo.png",""),"dento-lab":("jHTl69ofkrEUvZoSjjQ43QFqT2w.png",""),"hemaya":("qBjozLZw7IkOi4AmijpKiW8768M.png","sm sq"),"bookoo":("aCeNGuKD7c0v6G3Waj7sYQLkc0.png","sq"),"ain":("3SE4kMdDdmJQfdIZDyGMjplM.svg","sq"),"first-step":("mBTd1fJltWUMzTrgnKCzavBxI.png","sq")}
POS={"horizon":"50% 50%","join":"50% 0%","dento-lab":"0% 100%","hemaya":"50% 0%","first-step":"50% 50%","ain":"0% 100%","bookoo":"0% 100%"}
MCOV={}
MPOS={}
MORD={"dento-lab":[0,2,1],"ain":[1,0]}
def pcard(p):
    slug,c,_logo,tags,t,d,m,b,cov=p
    br=BRANDS.get(slug)
    lg=(f'<img class="brand {br[1]}"{' style="filter:brightness(0)"' if br[1]=="dark" else ""} src="{br[0] if br[0].startswith("/") else I+br[0]+"?scale-down-to=1024"}" alt="" loading="lazy">') if br else '<span></span>'
    return f'''<a class="pc {c}" href="/work/{slug}" aria-label="{t}: {b}"><div class="c">{lg}<div class="d"><div><div class="tags t{len(tags)}">{"".join(f'<span class="tag" style="--o:{MORD.get(slug,list(range(9)))[i]}">{x}</span>' for i,x in enumerate(tags))}</div>
<div class="tx"><h3>{t}</h3><p class="desc">{d}</p><p class="meta">{m}</p></div></div><span class="go">{b}</span></div></div>
<div class="im"><picture>{('<source media="(max-width:1199.98px)" srcset="'+I+MCOV[slug]+'?scale-down-to=1024">') if slug in MCOV else ''}<img src="{cov if cov.startswith('/') else I+cov+'?scale-down-to=1024'}" alt="{t}" loading="lazy" style="--op:{POS.get(slug,"50% 50%")};--opm:{MPOS.get(slug,POS.get(slug,"50% 50%"))}"></picture></div></a>'''

def ecard(e):
    n,r,d,img,cls=e
    now=f'<div class="nowst">{STAR("#17161A")}<span>NOW</span></div>' if "now" in cls else ""
    anim={"Tremoloo":"left","EngTechno":"right"}.get(n,"up70")
    return f'<div class="ec {cls}" data-a="{anim}"><div class="tp"><img class="av" src="{I}{img}?scale-down-to=256" alt="{n}" loading="lazy">{now}</div><div class="in"><h3>{n}</h3><p class="r">{r}</p><p class="dt">{d}</p></div></div>'

ADOBE=f'<img src="{I}cnaG0hgDiEp0ZZuEZ57KmJg.png?scale-down-to=128" alt="">'
TOOLS={"Adobe Photoshop":ADOBE,"Figma":FIGMA,"Framer":FRAMER,"Adobe Premiere Pro":ADOBE,
 "Claude":f'<img src="{I}Hh2EOAwsAVHuzlIdbF4zmemZLE.png?scale-down-to=128" alt="">',"Visual Studio Code":f'<img src="{I}Qa8tlgJnWqFAAqbmTZoyKVPI6U.png?scale-down-to=128" alt="">'}
def toolrow(order,rev=""): return f'<div class="row {rev}" data-loop data-a="{"rowr" if rev else "rowl"}"><div class="run">'+"".join(f'<span class="tl"><i>{TOOLS[t]}</i>{t}</span>' for t in order)+'</div></div>'
R1=["Adobe Photoshop","Figma","Framer","Adobe Premiere Pro","Claude","Visual Studio Code"]
R2=["Claude","Adobe Premiere Pro","Visual Studio Code","Figma","Framer","Adobe Photoshop"]

AVATARS={"Abdo El Gohary":"f4XUrQZ9nYpGjrBVZdT87JM.png","Hussien Gaber":"IiPCGBTL1d5h11ZfpcihWQsTAIQ.png","Ahmed Abaza":"WXZJ6kVg3dIATdQ66WbqZjsAYI.png","Walaa Mohamed":"51Q3XNrme6NBgKlGnqlFCnW6zwk.png","Ammar Yasser":"q6zljZjeIey3nIMbVm0W7kfKc.png","Omar Khaled":"BYiC7Spt85glKMF7jzZUiFkd9c.png"}
AVCLS={"Abdo El Gohary":" av-t","Ahmed Abaza":" av-t","Ammar Yasser":" av-t","Walaa Mohamed":" av-w"}
def avatar(n):
    src=f'{I}{AVATARS[n]}?scale-down-to=256'
    if n=="Walaa Mohamed": return f'<span class="av av-w"><img src="{src}" alt="{n}" loading="lazy"></span>'
    return f'<img class="av{AVCLS.get(n,"")}" src="{src}" alt="{n}" loading="lazy">'
def tcard(t):
    c,n,r,q=t
    c={"yellow":"white"}.get(c,c)
    return f'<div class="tc {c}"><div class="who">{avatar(n)}<div><b>{n}</b><small>{r}</small></div></div><div class="q">{"".join("<p>"+x+"</p>" for x in q.split(chr(10)+chr(10)))}</div></div>'

home=f'''
<section class="hero"><i class="noise" style="opacity:1"></i><div class="hero-main">
<div class="video"><video id="hv" aria-hidden="true" tabindex="-1" autoplay muted loop playsinline preload="auto"></video><script>(function(){{var v=document.getElementById("hv"),m=matchMedia("(max-width:1199.98px)").matches;v.poster=m?"https://framerusercontent.com/images/WrlSupZX0vv03aTnbaOOlksxrIM.jpg?width=1280&height=640":"{I}1G7F7azIRlFd3wJ7ciaPYkzlh4.jpg?scale-down-to=1024";v.src=m?"https://framerusercontent.com/assets/5lXmZnoZfuUikXDNPAnuk3FLQA.mp4":"https://framerusercontent.com/assets/oipfiVBng6ZYwvJY3ARIknXW5M.mp4";}})()</script></div>
<div class="copy">{star2("#000","#D6F24E")}<div class="copy-row"><div>
<h1 class="words">Passion for Pixels<br>Mind for Products</h1>
<p>I'm <span class="hl">Usama Allam</span>, a Product Designer with a passion <br>for pixels and a mind for products, turning complex problems <br>into meaningful experiences.</p></div>
<div class="copy-btns"><a class="btn b-lime" href="{EMAIL}">Let's Talk Together</a><a class="btn b-ink" href="/work">Explore My Work</a></div></div></div>
</div>{ticker()}</section>

<section class="work"><i class="noise" style="opacity:0.7"></i><div class="work-pin">
<div class="head"><div><h2 class="h2 hl words">Selected Work</h2><p class="sub" data-a="sub">A collection of ideas, challenges, and digital experiences shaped <span class="hl">through design and problem solving</span></p></div><div class="arrows"><button type="button" class="prev" aria-label="Previous project"><svg viewBox="0 0 24 24" fill="none"><path d="M19 12H5M11 6l-6 6 6 6" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button type="button" class="next" aria-label="Next project"><svg viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 6l6 6-6 6" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></div>
<div class="track" id="projects">{"".join(pcard(p) for p in PROJECTS)}</div>
<div class="dots" data-dots="#projects" data-item=".pc"></div>
<a class="btn b-white vall" href="/work">View All Projects</a>
</div>{ticker()}</section>

<section class="exp"><div class="exp-top">
<div class="exp-head"><div><span class="pill p-outline" data-a="pill">Experience</span><div class="tg"><h2 class="h2 words">Where I’ve <br class="mb">Made an Impact</h2><p class="sub" data-a="sub">Every experience added a new perspective to the way I think, design, and collaborate</p></div></div>
<div class="stats"><div class="stat" data-a="stat"><b>3+</b><small>Years</small></div><div class="stat" data-a="stat" style="--dl:.1s"><b>15+</b><small>Projects</small></div><div class="stat" data-a="stat" style="--dl:.2s"><b>5</b><small>Companies</small></div></div></div>
<div class="cards">{"".join(ecard(e) for e in EXP)}</div></div>
<div class="tools" data-a="tools"><div class="tools-h">{star2("#4026E8","#fff")}<div><span class="pill p-outline" data-a="pill">Expertise</span><h2 class="h2 words">Where Ideas <br class="mb"><span class="hl">Take Shape</span></h2><p class="sub" data-a="sub">The tools I trust to turn every idea into something real.</p></div>{star2("#4026E8","#fff")}</div>
<div class="mq">{toolrow(R1)}{toolrow(R2,"r")}</div></div>
</section>

<section class="testi"><i class="noise" style="opacity:0.5"></i><div class="head"><div><span class="pill p-lime" data-a="pill">Kind Words</span><div class="tg"><h2 class="h2 hl words">Through Their Eyes</h2><p class="sub" data-a="sub">A few words from the people I’ve had the pleasure of working with</p></div></div><div class="arrows"><button type="button" class="prev" aria-label="Previous"><svg viewBox="0 0 24 24" fill="none"><path d="M19 12H5M11 6l-6 6 6 6" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button type="button" class="next" aria-label="Next"><svg viewBox="0 0 24 24" fill="none"><path d="M5 12h14M13 6l6 6-6 6" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></div>
<div class="ttrack" id="testi"><div class="trow">{"".join(tcard(("black" if i%2==0 else "white",)+tuple(t[1:])) for i,t in enumerate(TESTI))}</div></div>
<div class="dots" data-dots="#testi" data-item=".tc"></div></section>

<section class="about"><i class="noise" style="opacity:0.5"></i><div class="about-row"><div class="about-tx"><div class="hd" data-a="up24"><span class="pill p-blue">Off the Clock</span>
<div class="tg"><h2>Hi, I'm Usama 👋<br><span class="hl">Nice to Meet You.</span></h2>
<p class="p">I'm Usama, a designer from Egypt. I started with Computer Science and graphic design, and somewhere along the way, I found my place in UX. But there's a lot more to me than screens. I love working with people and sharing what I learn with them.</p></div>
<p class="st">The rest of the story is one click away.</p></div>
<div class="chips"><span class="chip">Coffee first</span><span class="chip">Sea person</span><span class="chip">Love teaching &amp; public speaking</span></div>
<a class="btn b-lime sh-blue" href="/about">Get to Know Me</a></div>
<div class="portrait"><picture><source media="(max-width:1199.98px)" srcset="{I}50HdSywIo97mMjVrwA22cbeoiBg.png?scale-down-to=1024"><img data-a="photo" class="ph" src="{I}Ep8guwkLpoYSFV2FqUXW5oQiKw.png?scale-down-to=1024" alt="Usama Allam" loading="lazy"></picture><div class="badge">{STAR16("#4026E8")}{STAR16("#D6F24E")}</div></div>
</div></section>
{cta()}'''


# ---- Onboarding loader (Home, first visit per session) ----
LD_CSS='''
#ld{position:fixed;inset:0;z-index:9999;background:#4026E8;color:#D6F24E;display:flex;flex-direction:column;justify-content:space-between;padding:28px var(--pad,120px) 0;font-family:"Bricolage Grotesque",system-ui,sans-serif;overflow:hidden;will-change:transform;transition:transform 1s cubic-bezier(.76,0,.24,1)}
#ld.out{transform:translateY(-100%)}
#ld .ld-top{display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:22px;letter-spacing:-.02em;color:#fff}
#ld .ld-top em{font-style:normal;color:#D6F24E}
#ld .ld-top small{font-size:14px;font-weight:500;opacity:.8;letter-spacing:0}
#ld .ld-mid{display:flex;align-items:center;gap:28px;position:relative}
#ld .ld-star{width:clamp(64px,9vw,120px);flex:none;animation:ldSpin 6s linear infinite}
#ld .ld-star svg{width:100%;height:auto}
#ld .ld-words{position:relative;height:1.15em;overflow:hidden;display:grid;font-size:clamp(34px,5.4vw,84px);font-weight:700;letter-spacing:-.04em;color:#fff;line-height:1.15}
#ld .ld-words span{display:block;grid-area:1/1;white-space:nowrap;transition:transform .7s cubic-bezier(.22,1,.36,1);height:1.15em}
#ld .ld-bot{padding-bottom:28px;margin-top:auto}
#ld .ld-num{font-size:clamp(110px,24vw,340px);font-weight:800;letter-spacing:-.06em;line-height:.8;font-variant-numeric:tabular-nums;display:flex;align-items:flex-end;justify-content:space-between}
#ld .ld-num b{font-size:.22em;letter-spacing:-.02em;opacity:.9;padding-bottom:.35em}
#ld .ld-bar{position:absolute;left:0;right:0;bottom:0;height:10px;background:rgba(255,255,255,.18)}
#ld .ld-bar i{display:block;height:100%;width:0;background:#D6F24E}
@keyframes ldSpin{to{transform:rotate(360deg)}}
@keyframes ldUp{from{opacity:0;transform:translateY(46px) scale(.97)}to{opacity:1;transform:none}}
@keyframes ldNav{from{opacity:0;transform:translateY(-100%)}to{opacity:1;transform:none}}
@keyframes ldPop{from{opacity:0;transform:scale(.4) rotate(-90deg)}to{opacity:1;transform:none}}
html.ld,html.ld body{overflow:hidden!important;height:100%}
html.ld .hero .words.in .w{opacity:0;transform:translateY(24px)}
html.ld .hero .video,html.ld .hero .copy p,html.ld .hero .copy-btns,html.ld .hero .copy .star2,html.ld .hero .ticker,html.ld .nav{opacity:0}
html.ld-go .nav{animation:ldNav .9s cubic-bezier(.22,1,.36,1) .55s both}
html.ld-go .hero .video{animation:ldUp 1.1s cubic-bezier(.22,1,.36,1) .35s both}
html.ld-go .hero .copy .star2{animation:ldPop 1.1s cubic-bezier(.34,1.56,.64,1) .8s both}
html.ld-go .hero .copy p{animation:ldUp .9s cubic-bezier(.22,1,.36,1) .95s both}
html.ld-go .hero .copy-btns{animation:ldUp .9s cubic-bezier(.22,1,.36,1) 1.1s both}
html.ld-go .hero .ticker{animation:ldUp .9s cubic-bezier(.22,1,.36,1) 1.25s both}
@media(max-width:1199.98px){#ld{padding:20px 20px 0}#ld .ld-mid{gap:16px}}
@media(prefers-reduced-motion:reduce){#ld{transition:none}html.ld-go *{animation:none!important}}
'''
LD_HEAD='<script>try{if(!sessionStorage.getItem("ld")&&!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("ld")}catch(e){}</script><style>'+LD_CSS+'</style><noscript><style>#ld{display:none}html.ld,html.ld body{overflow:auto!important}html.ld *{opacity:1!important}</style></noscript>'
LD_HTML='<div id="ld" aria-hidden="true"><div class="ld-bot"><div class="ld-num"><span id="ldn">0</span><b>%</b></div></div><div class="ld-bar"><i id="ldb"></i></div></div>'
LD_JS='''<script>(function(){var h=document.documentElement,L=document.getElementById("ld");if(!h.classList.contains("ld")){if(L)L.remove();return}
var n=document.getElementById("ldn"),b=document.getElementById("ldb"),loaded=document.readyState==="complete",t0=performance.now(),D=2600,v=0,done=0;
addEventListener("load",function(){loaded=true});
function hold(){var q=document.getElementById("hv");if(!q)return;q.autoplay=false;q.pause();if(!q._h){q._h=1;q.addEventListener("play",function(){if(h.classList.contains("ld"))q.pause()})}}
function fin(){if(done)return;done=1;n.textContent="100";b.style.width="100%";setTimeout(function(){L.classList.add("out");h.classList.remove("ld");h.classList.add("ld-go");var q=document.getElementById("hv");if(q){q.currentTime=0;var pr=q.play();if(pr&&pr.catch)pr.catch(function(){})}try{sessionStorage.setItem("ld","1")}catch(e){}setTimeout(function(){L.remove();h.classList.remove("ld-go");dispatchEvent(new Event("resize"))},2800)},350)}
function tick(now){if(done)return;hold();var p=Math.min(1,(now-t0)/D);p=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;var cap=loaded?1:.92;v=Math.min(Math.max(v,p),cap);var r=Math.round(v*100);n.textContent=r;b.style.width=r+"%";if(v>=1)fin();else requestAnimationFrame(tick)}
requestAnimationFrame(tick);setTimeout(fin,8000)})()</script>'''

_hp=page("Usama Allam — Product Designer","Home",home)
_hp=_hp.replace("</head>",LD_HEAD+"</head>",1).replace("<body>","<body>"+LD_HTML+LD_JS,1)
open("index.html","w").write(_hp)
print("ok")

# ---- shared nav for the pages mirrored from Framer (same liquid pill nav everywhere) ----
import re, json
def _blocks(css):
    out=[];i=0;n=len(css)
    while i<n:
        j=css.find('{',i)
        if j<0:break
        sel=css[i:j].strip();d=1;k=j+1
        while k<n and d:
            d+= (css[k]=='{') - (css[k]=='}');k+=1
        out.append((sel,css[j+1:k-1]));i=k
    return out
NAVSEL=re.compile(r'(\.nav\b|\.links\b|\.ind\b|\.logo\b|\.burger\b|\.drawer\b|\.dr-act\b|\.dr-soc\b|body::after|html\.menu-open|\.circle\b|\.actions\b|\.nb-|\.nav-in|\.a11y-btn\b|:root)')
def _keep(sel):
    return any(NAVSEL.search(s) for s in sel.split(','))
def _filter(css):
    res=[]
    for sel,body in _blocks(css):
        if sel.startswith('@media'):
            inner=_filter(body)
            if inner: res.append(sel+'{'+inner+'}')
        elif sel.startswith('@'): continue
        elif _keep(sel): res.append(sel+'{'+body+'}')
    return ''.join(res)
_css=re.sub(r'/\*.*?\*/','',open('assets/styles.css').read(),flags=re.S)
_navcss=(':root{--lime:#D6F24E;--blue:#4026E8;--ink:#141314;--dark:#17161A;--white:#fff;--pad:120px;--max:1200px}'
 '.nav,.nav *{box-sizing:border-box;margin:0;padding:0}.nav{font-family:"Bricolage Grotesque",system-ui,sans-serif;font-size:16px;color:#fff;-webkit-font-smoothing:antialiased}'
 '.nav a{color:inherit;text-decoration:none}.nav button:where(:not(.a11y-btn,.burger)){font:inherit;cursor:pointer;border:0;background:none;color:inherit}.nav .a11y-btn,.nav .burger{font:inherit;color:inherit;cursor:pointer}.nav img,.nav svg{display:block;max-width:100%}.hl{color:var(--lime)}'
 '[data-framer-name="Navbar"]{display:none!important}@media (max-width:1199.98px){html body{padding-top:64px!important;box-sizing:border-box}}'
 +_filter(_css))
open('assets/nav.css','w').write(_navcss)
def _act(p): return {'/work':'Work','/experiments':'Experiments','/about':'About me'}.get('/'+p.split('/')[0] if p else p,'Work')
frag={}
for a in ['Work','Experiments','About me']:
    frag[a]=nav(a)
json.dump(frag,open('navfrag.json','w'))

# ---- Horizon Dahab case study (hand-built page, boards from the Behance case study) ----
HZ_SIZES={"00": [1400, 1500], "01": [2400, 2427], "02": [1400, 1190], "03": [2400, 2007], "04": [2400, 3043], "05": [2400, 504], "06": [1400, 736], "07": [2400, 1821], "08": [2400, 639], "09": [1400, 980], "10": [2400, 1802], "11": [2400, 1543], "12": [2100, 1964], "13": [2100, 1080], "14": [2100, 1730], "15": [2400, 4783], "16": [1400, 874], "17": [2400, 650], "18": [1400, 800], "19": [2400, 2487], "20": [2400, 708], "21": [1400, 760], "22": [2400, 2030], "23": [1400, 900], "24": [2400, 3026], "25": [2400, 605], "26": [2100, 1470], "27": [2400, 914], "28": [2400, 1269], "29": [2400, 497], "30": [1400, 874], "31": [2400, 4258], "32": [2400, 1337], "33": [2400, 2023]}
HZ_ALT={0:"Horizon hotel at night above the water, a diver and an octopus below",1:"A laptop with the new home page on the water in front of the Dahab mountains",2:"The old home page pulling back to show all 82 pages of the old site",3:"Audit findings: 63 pages for trips and 4 pages for rooms",4:"Old home page with three problems marked: no mention of a hotel, dive reviews, no room prices",5:"63 trips shared two photos",6:"63 trip cards gather into two photos",7:"Old Petra trip page with no photo and price on request",8:"The trips page was 43 phone screens long",9:"Scrolling the old trips page on a phone through 43 screens",10:"Three old booking buttons and where each one sent the guest",11:"Boats on the water in front of the mountains in Dahab",12:"82 pages of the old site turning into 16",13:"The Horizon logo being drawn from its shapes",14:"Brand colours picked from photos of Dahab, then the two typefaces",15:"Home page sections",16:"The home page moving from one section to the next",17:"Every room shows its price before you ask",18:"Moving through the four rooms and their prices",19:"Room page with photos and price",20:"One scroll walks you from your bed to the reef",21:"The walk from the hotel down to the reef",22:"Two phones on white stone, one with the logo and one with the walk to the reef",23:"A diver and fish under water",24:"Stay and Dive page",25:"Three routes to book became one request",26:"A booking request filled in step by step",27:"Booking page with a price beside every room and a form with nothing to pay",28:"Houses and palms on the shore in Dahab",29:"Built for the phone in a guest's hand",30:"The site scrolling on two phones",31:"Offers, About and Contact pages",32:"Four divers at the surface",33:"Old site and new site compared"}
HZ_VID={0,2,6,9,12,13,14,16,18,21,23,26,30}
def hz_board(i):
    k=f"{i:02d}"; w,h=HZ_SIZES[k]; a=HZ_ALT[i]
    if i in HZ_VID:
        return f'<video class="hz-v" muted loop playsinline preload="none" poster="/assets/horizon/{k}-poster.jpg" data-src="/assets/horizon/{k}.mp4" width="{w}" height="{h}" aria-label="{a}"></video>'
    return f'<img src="/assets/horizon/{k}.jpg" srcset="/assets/horizon/{k}-m.jpg 1200w, /assets/horizon/{k}.jpg 2400w" sizes="(max-width:1199.98px) 100vw, 1200px" width="{w}" height="{h}" alt="{a}" loading="{"eager" if i<2 else "lazy"}" decoding="async">'
HZ_CSS='''<style>
body{background:#141314}
.hz{max-width:1200px;margin:0 auto;padding:72px 0 0;color:#fff;font-family:"Bricolage Grotesque",system-ui,sans-serif}
.hz-logo{width:104px;height:104px;border-radius:16px;display:block;box-shadow:3px 3px 0 #D6F24E}
.hz-tags{display:flex;flex-wrap:wrap;gap:8px;margin:32px 0 20px}.hz-tags span{border:1px solid rgba(255,255,255,.45);border-radius:100px;padding:9px 16px;font-size:14px;font-weight:600;line-height:1.2}
.hz h1{font-size:48px;font-weight:800;line-height:1.1;margin:0 0 16px;letter-spacing:-.01em}.hz h1 em{font-style:normal;color:#D6F24E}
.hz-sub{font-size:18px;line-height:1.5;color:rgba(255,255,255,.7);max-width:760px;margin:0}
.hz-meta{display:grid;grid-template-columns:repeat(6,1fr);gap:24px;border-top:1px solid rgba(255,255,255,.15);margin-top:56px;padding-top:32px}
.hz-meta b{display:block;color:#D6F24E;font-size:14px;font-weight:700;text-transform:uppercase;margin-bottom:8px}.hz-meta span,.hz-be{font-size:18px;font-weight:600}.hz-be{color:#fff;text-decoration:underline;text-underline-offset:4px}.hz-be:hover{color:#D6F24E}.hz-meta a.hz-be[href]{display:inline-block!important}
.hz-boards{margin-top:48px;border-radius:24px;overflow:hidden;box-shadow:3px 3px 0 #4026E8;background:#000;line-height:0}
.hz-boards img,.hz-boards video{display:block;width:100%;height:auto}
.hz-end{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:24px;margin:56px 0 96px;padding:32px;border:1px solid rgba(255,255,255,.15);border-radius:24px}
.hz-cred{display:grid;grid-template-columns:repeat(4,auto);gap:12px 40px}.hz-cred b{display:block;color:#D6F24E;font-size:13px;font-weight:700;text-transform:uppercase;margin-bottom:4px}.hz-cred span{font-size:16px;font-weight:600}
.hz-live{display:inline-flex;align-items:center;gap:10px;background:#D6F24E;color:#141314;border-radius:100px;padding:16px 28px;font-weight:700;font-size:16px;text-decoration:none;box-shadow:3px 3px 0 #fff;transition:transform .2s,box-shadow .2s}.hz-live:hover{transform:translate(-2px,-2px);box-shadow:5px 5px 0 #fff}
.hz-live:focus-visible{outline:3px solid #fff;outline-offset:3px}
@media (max-width:1199.98px){.hz{padding:40px 20px 0}.hz h1{font-size:34px}.hz-sub{font-size:16px}.hz-meta{grid-template-columns:repeat(2,1fr);margin-top:36px;padding-top:24px}.hz-meta span,.hz-be{font-size:16px}.hz-boards{margin:32px -20px 0;border-radius:0;box-shadow:none}.hz-end{margin:40px 0 64px;padding:24px}.hz-cred{grid-template-columns:repeat(2,auto)}.hz-live{width:100%;justify-content:center}}
</style>'''
HZ_JS='''<script>(function(){var V=[].slice.call(document.querySelectorAll(".hz-v"));function still(){return document.documentElement.classList.contains("a11y-still")}
var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(!v.src){v.src=v.dataset.src}if(!still()){var p=v.play();if(p&&p.catch)p.catch(function(){})}}else if(!v.paused){v.pause()}})},{rootMargin:"300px 0px"});V.forEach(function(v){io.observe(v)})})()</script>'''
exec(open('hz_story.py').read())
exec(open('join_story.py').read())
EXPL={"horizon":"/assets/horizon/explore.jpg","join":"/assets/join/explore.jpg","hemaya":"8IUZwRqFWCFXKAZhDBFEG6CCJRQ.png","first-step":"qj45jjrdHnFrwpDPszssH3P6FMQ.png","ain":"ME1Towo2wwIAgZeU1o3y2GKBNLM.png","bookoo":"kMUsdWFkVsmtnszqKKRUWKabv8.png","dento-lab":"p0quVFPXZV9xaoJbmNPWyPOLuHI.png"}
def _ex(s): v=EXPL[s]; return v if v.startswith("/") else I+v+"?scale-down-to=1024"
def more(skip): return '<section class="jn-more" aria-label="More case studies"><h2>Keep <em>Exploring . . .</em></h2><div class="jn-mrow">'+"".join(f'<a class="jn-mc {p[1]}" href="/work/{p[0]}"><span class="im"><img src="{_ex(p[0])}" alt="" loading="lazy" decoding="async"></span><span class="rw"><b>{p[4]}</b><i aria-hidden="true">→</i></span></a>' for p in PROJECTS if p[0]!=skip)+'</div></section>'
_jn_more=more("join")
_hz_body=HZ_CSS+HZ_STORY_CSS+f'''<article class="hz"><img class="hz-logo" src="/assets/horizon/header-logo.png" alt="Horizon Dahab logo" width="67" height="52">
<div class="hz-tags"><span>Web Design</span><span>UX Audit</span><span>Hospitality</span></div>
<h1>Horizon Dahab <em>Hotel Website.</em></h1>
<p class="hz-sub">Horizon Dahab is a hotel and dive centre on the Red Sea. I audited its old website and redesigned it into a clear, booking-focused site that puts the rooms and the stay first.</p>
<div class="hz-meta"><div><b>Role</b><span>UI/UX Designer</span></div><div><b>Company</b><span>ReefStride</span></div><div><b>Duration</b><span>2 weeks</span></div><div><b>Client</b><span>Horizon Dahab</span></div><div><b>Year</b><span>2026</span></div><div><b>Behance</b><a class="hz-be" href="https://www.behance.net/gallery/260410317/Horizon-Dahab-Hotel-Website" target="_blank" rel="noopener">View case study ↗</a></div></div>
{HZ_STORY}
<div class="hz-end"><div class="hz-cred"><div><b>Client</b><span>Horizon Dahab</span></div><div><b>Location</b><span>Dahab, South Sinai</span></div><div><b>Company</b><span>ReefStride</span></div><div><b>Product designer</b><span>Usama Allam</span></div></div>
<a class="hz-live" href="https://horizondahab.com/" target="_blank" rel="noopener">Visit the live website<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7M8 7h9v9"/></svg><span class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)"> (opens in a new tab)</span></a></div>
</article>{more("horizon")}{cta()}'''+JN_MORE_CSS+HZ_JS+HZ_STORY_JS
import os; os.makedirs('work',exist_ok=True)
open('work/horizon.html','w').write(page("Horizon Dahab Hotel Website — Usama Allam","Work",_hz_body,"Horizon Dahab: a hotel and dive centre website in Dahab, audited and redesigned by Usama Allam, UI/UX Designer."))

_jn_body=HZ_CSS+HZ_STORY_CSS+JN_CSS+f'''<article class="hz"><img class="hz-logo" src="/assets/join/tile.svg" alt="JOIN Solutions logo" width="104" height="104">
<div class="hz-tags"><span>Web Design</span><span>UI Direction</span><span>Bilingual</span></div>
<h1>JOIN Solutions <em>Website.</em></h1>
<p class="hz-sub">JOIN connects talent, marketing and technology across Saudi Arabia, the Gulf and MENA. After a new brand and a bigger business, I set the UI direction for its new bilingual website.</p>
<div class="hz-meta jn-meta"><div><b>Role</b><span>UI UX Designer</span></div><div><b>Company</b><span>Tremoloo</span></div><div><b>Client</b><span>JOIN Solutions</span></div><div><b>Platforms</b><span>Web · Tablet · Mobile</span></div><div><b>Languages</b><span>Arabic · English</span></div><div><b>Year</b><span>2026</span></div><div><b>Website</b><a class="jn-site" href="https://join.sa/" target="_blank" rel="noopener">join.sa <em aria-hidden="true">↗</em><span class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)"> (opens in a new tab)</span></a></div></div>
{JN_STORY}
<div class="hz-end"><div class="hz-cred"><div><b>Client</b><span>JOIN Solutions</span></div><div><b>Company</b><span>Tremoloo</span></div><div><b>UI direction</b><span>Usama Allam</span></div></div>
<a class="hz-live" href="https://join.sa/" target="_blank" rel="noopener">Visit the live website<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7M8 7h9v9"/></svg><span class="sr-only" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)"> (opens in a new tab)</span></a></div>
<section class="jn-nda" aria-label="Confidential project"><div class="jn-tape a" aria-hidden="true"><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div></div>
<div class="jn-ndac"><small>Confidential</small><h3>The final screens are confidential.</h3><p>Everything here is recreated from the style guide.</p></div>
<div class="jn-tape b" aria-hidden="true"><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div><div><b>CONFIDENTIAL · UNDER NDA</b><i></i><b>🔒 LOCKED</b><i></i><b>RECREATED FROM THE STYLE GUIDE</b><i></i></div></div></section>
</article>{_jn_more}{cta()}'''+JN_JS+JN_MORE_CSS
open('work/join.html','w').write(page("JOIN Solutions Website — Usama Allam","Work",_jn_body,"JOIN Solutions: UI direction and research for a bilingual corporate website in Saudi Arabia, by Usama Allam."))

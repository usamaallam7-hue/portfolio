# JOIN Solutions case study (exec'd from build.py). Page uses the Horizon template (.hz / .hs-*);
# JOIN's own colours and type only appear inside the stages.
JN_MARK = '''<path d="M49.2771 62.6595L49.2883 62.643L40.7026 57.8425C39.1001 56.9482 37.8037 55.6644 36.9022 54.1557C36.0008 52.6469 35.4945 50.9023 35.4834 49.0863L35.3721 35.2059L35.6503 34.9316L48.4982 34.8328L48.7764 35.1072L48.921 53.3492C48.9266 54.3642 49.2104 55.3352 49.7167 56.1801C50.173 56.9427 50.8073 57.6011 51.5919 58.0894L51.9814 57.9851L73.0922 20.8537L73.5317 20.7988L82.8797 30.2518L82.9242 30.5755L61.0901 68.9413L60.7117 69.0456L49.2938 62.665L49.2771 62.6595Z"/>
<path d="M76.269 77.6041L66.5205 72.1562L66.4092 71.7557L71.9345 62.1436L72.4575 62.001L82.2061 67.4489L82.3174 67.8494L76.7921 77.4614L76.269 77.6041Z"/>
<path d="M112.871 45.218V71.1079C112.821 71.1957 112.776 71.2671 112.726 71.3493C110.328 72.7319 109.632 73.1269 107.234 74.4985H106.95L78.1665 58.4126L78.0273 58.1767V43.6215L78.4447 43.3856L110.923 61.5398V61.5014C110.818 57.842 109.321 54.3527 106.733 51.7302L95.9053 40.7795L95.9609 40.3516L107.045 33.9326L107.362 33.9546C110.84 36.6868 112.871 40.8344 112.871 45.2235V45.218Z"/>
<path d="M98.9605 77.0775L98.9494 77.0939L107.535 81.8945C109.138 82.7887 110.434 84.0725 111.335 85.5813C112.237 87.0955 112.743 88.8347 112.754 90.6507L112.866 104.531L112.587 104.805L99.7395 104.904L99.4613 104.63L99.3167 86.3878C99.3111 85.3728 99.0273 84.4017 98.521 83.5568C98.0647 82.7942 97.4304 82.1359 96.6458 81.6476L96.2563 81.7518L75.1455 118.883L74.7059 118.938L65.358 109.485L65.3135 109.162L87.1476 70.7956L87.526 70.6914L98.9439 77.072L98.9605 77.0775Z"/>
<path d="M37.3251 78.0921V78.1305C37.4253 81.7899 38.9221 85.2792 41.515 87.9017L52.3375 98.8524L52.2818 99.2803L41.1978 105.699L40.8807 105.677C37.403 102.951 35.3721 98.7975 35.3721 94.4084V68.5185C35.4221 68.4307 35.4667 68.3594 35.5167 68.2771C37.9149 66.9 38.616 66.4995 41.0087 65.1279H41.2924L70.0763 81.2138L70.2154 81.4497V96.005L69.7981 96.2409L37.3251 78.0866V78.0921Z"/>'''

def jn_sec(n, label, title, body):
    return f'<header class="hs-head"><span class="hs-k">{n} · {label}</span><h2>{title}</h2>{body}</header>'

JN_PRIMARY = ["#E6EDEC","#B0C8C5","#8AADA9","#558881","#347169","#014D43","#01463D","#013730","#012A25","#00201C"]
JN_SECOND = ["#FAFFF1","#F0FFD3","#E9FFBE","#E0FFA0","#D9FF8D","#D0FF71","#BDE867","#94B550","#728C3E","#576B2F"]
JN_BLACK = ["#E8E8E8","#B7B7B7","#949494","#646464","#454545","#171717","#151515","#101010","#0D0D0D","#0A0A0A"]
_steps = ["50","100","200","300","400","500","600","700","800","900"]
def _row(name, cols):
    return f'<div class="jn-pr"><span class="jn-pn">{name}</span><div class="jn-sw">' + "".join(
        f'<div class="jn-c" data-hex="{c}" style="--c:{c};--i:{i}"><i></i><b>{_steps[i]}</b><small>{c}</small></div>' for i, c in enumerate(cols)) + '</div></div>'

JN_BTN_STATES = ["Default", "Hover", "Active", "Focus", "Disabled"]
def _btns():
    cols = "".join(f'<div class="jn-bcol"><span class="jn-bk">{k}</span><span class="jn-b jn-b-{k.lower()} is-default">Book a call</span><span class="jn-bst"><b>Default</b></span></div>' for k in ["Primary", "Secondary", "Tertiary"])
    leg = "".join(f'<span data-s="{s.lower()}">{s}</span>' for s in JN_BTN_STATES)
    return f'<div class="jn-bx">{cols}</div><div class="jn-leg" aria-hidden="true"><i></i>{leg}</div>'

JN_IA = [("Home",None),("Solutions",0),("Industries",0),("Partnerships",0),("Insights",0),("Company",0),("Talent",1),("Marketing",1),("Tech",1),("About",5),("Our Work",5)]

JN_LOGO = '''<svg class="jn-logo" viewBox="0 0 270 140" aria-hidden="true"><path class="m" d="M49.2771 62.6595L49.2883 62.643L40.7026 57.8425C39.1001 56.9482 37.8037 55.6644 36.9022 54.1557C36.0008 52.6469 35.4945 50.9023 35.4834 49.0863L35.3721 35.2059L35.6503 34.9316L48.4982 34.8328L48.7764 35.1072L48.921 53.3492C48.9266 54.3642 49.2104 55.3352 49.7167 56.1801C50.173 56.9427 50.8073 57.6011 51.5919 58.0894L51.9814 57.9851L73.0922 20.8537L73.5317 20.7988L82.8797 30.2518L82.9242 30.5755L61.0901 68.9413L60.7117 69.0456L49.2938 62.665L49.2771 62.6595Z" fill="white"/><path class="m" d="M76.269 77.6041L66.5205 72.1562L66.4092 71.7557L71.9345 62.1436L72.4575 62.001L82.2061 67.4489L82.3174 67.8494L76.7921 77.4614L76.269 77.6041Z" fill="white"/><path class="m" d="M112.871 45.218V71.1079C112.821 71.1957 112.776 71.2671 112.726 71.3493C110.328 72.7319 109.632 73.1269 107.234 74.4985H106.95L78.1665 58.4126L78.0273 58.1767V43.6215L78.4447 43.3856L110.923 61.5398V61.5014C110.818 57.842 109.321 54.3527 106.733 51.7302L95.9053 40.7795L95.9609 40.3516L107.045 33.9326L107.362 33.9546C110.84 36.6868 112.871 40.8344 112.871 45.2235V45.218Z" fill="white"/><path class="m" d="M98.9605 77.0775L98.9494 77.0939L107.535 81.8945C109.138 82.7887 110.434 84.0725 111.335 85.5813C112.237 87.0955 112.743 88.8347 112.754 90.6507L112.866 104.531L112.587 104.805L99.7395 104.904L99.4613 104.63L99.3167 86.3878C99.3111 85.3728 99.0273 84.4017 98.521 83.5568C98.0647 82.7942 97.4304 82.1359 96.6458 81.6476L96.2563 81.7518L75.1455 118.883L74.7059 118.938L65.358 109.485L65.3135 109.162L87.1476 70.7956L87.526 70.6914L98.9439 77.072L98.9605 77.0775Z" fill="white"/><path class="m" d="M37.3251 78.0921V78.1305C37.4253 81.7899 38.9221 85.2792 41.515 87.9017L52.3375 98.8524L52.2818 99.2803L41.1978 105.699L40.8807 105.677C37.403 102.951 35.3721 98.7975 35.3721 94.4084V68.5185C35.4221 68.4307 35.4667 68.3594 35.5167 68.2771C37.9149 66.9 38.616 66.4995 41.0087 65.1279H41.2924L70.0763 81.2138L70.2154 81.4497V96.005L69.7981 96.2409L37.3251 78.0866V78.0921Z" fill="white"/><path class="w" d="M148.132 56.2896L150.775 53.1515C152.132 54.9839 153.779 55.9714 155.743 55.9714C158.32 55.9714 159.638 54.4572 159.638 51.4233V38.6676H150.736V34.8271H164.285V51.1819C164.285 56.9974 161.352 59.8503 155.849 59.8503C152.705 59.8503 149.845 58.5829 148.126 56.2896H148.132Z" fill="white"/><path class="w" d="M169.009 47.1664C169.009 39.8696 174.729 34.4766 182.485 34.4766C190.242 34.4766 195.962 39.8312 195.962 47.1664C195.962 54.5016 190.242 59.8563 182.485 59.8563C174.729 59.8563 169.009 54.4632 169.009 47.1664ZM191.277 47.1664C191.277 42.1245 187.521 38.498 182.485 38.498C177.45 38.498 173.694 42.13 173.694 47.1664C173.694 52.2029 177.45 55.8348 182.485 55.8348C187.521 55.8348 191.277 52.2029 191.277 47.1664Z" fill="white"/><path class="w" d="M200.892 34.8271H205.538V59.4991H200.892V34.8271Z" fill="white"/><path class="w" d="M234.528 34.8271V59.4991H230.705L216.906 42.7933V59.4991H212.293V34.8271H216.116L229.915 51.533V34.8271H234.528Z" fill="white"/><path class="w" d="M157.998 79.047C157.286 79.047 156.724 78.833 156.317 78.4106C155.911 77.9881 155.711 77.4011 155.711 76.6495C155.711 75.8978 155.911 75.3108 156.317 74.8884C156.724 74.4659 157.28 74.252 157.998 74.252C158.716 74.252 159.233 74.4714 159.623 74.9048C160.018 75.3382 160.212 75.9198 160.212 76.6495C160.212 77.3792 160.018 77.9607 159.623 78.3941C159.228 78.8275 158.688 79.047 157.998 79.047Z" fill="white"/><path class="w" d="M168.937 96.28C168.792 99.1 167.896 101.212 166.238 102.622C164.58 104.032 162.159 104.734 158.966 104.734H157.035C156.083 104.734 155.199 104.625 154.392 104.4C153.579 104.175 152.828 103.851 152.138 103.429C150.875 102.655 149.896 101.563 149.206 100.153C148.516 98.7434 148.171 97.1359 148.171 95.3254C148.171 93.9648 148.321 92.6042 148.616 91.2545C148.911 89.9049 149.334 88.665 149.885 87.5348H153.997C153.613 88.7089 153.318 89.9652 153.101 91.3039C152.884 92.6426 152.778 93.9703 152.778 95.287C152.778 97.0481 153.201 98.4416 154.047 99.4621C154.893 100.483 156.044 100.993 157.497 100.993H158.821C160.106 100.993 161.158 100.779 161.965 100.356C162.777 99.9339 163.384 99.2975 163.79 98.4526C164.196 97.6077 164.396 96.5872 164.396 95.3857V78.9268H168.937V92.5328H173.332C173.449 92.5328 173.511 92.5822 173.511 92.6755V96.0935C173.511 96.2142 173.449 96.269 173.332 96.269H168.937V96.28Z" fill="white"/><path class="w" d="M176.704 76.4737C175.514 76.4737 174.568 76.139 173.861 75.4697C173.16 74.8004 172.804 73.9006 172.804 72.7759C172.804 71.6512 173.154 70.7515 173.861 70.0821C174.562 69.4128 175.508 69.0781 176.704 69.0781C177.901 69.0781 178.83 69.4128 179.581 70.0821C180.332 70.7515 180.705 71.6402 180.705 72.743C180.705 73.8457 180.343 74.7455 179.614 75.4368C178.885 76.1281 177.917 76.4737 176.699 76.4737H176.704ZM176.704 74.4602C177.205 74.4602 177.617 74.3121 177.94 74.0213C178.262 73.725 178.424 73.3136 178.424 72.7704C178.424 72.2273 178.262 71.8432 177.94 71.536C177.617 71.2288 177.205 71.0752 176.704 71.0752C176.203 71.0752 175.792 71.2288 175.469 71.536C175.146 71.8432 174.985 72.2547 174.985 72.7704C174.985 73.2861 175.13 73.7305 175.413 74.0213C175.697 74.3176 176.126 74.4602 176.699 74.4602H176.704Z" fill="white"/><path class="w" d="M174.896 92.543C175.012 92.543 175.074 92.5924 175.074 92.6856V96.1036C175.074 96.2243 175.012 96.2792 174.896 96.2792H170.823C170.706 96.2792 170.645 96.2188 170.645 96.1036V92.6856C170.645 92.5924 170.706 92.543 170.823 92.543H174.896Z" fill="white"/><path class="w" d="M178.151 103.928C177.484 103.928 176.944 103.719 176.527 103.313C176.109 102.902 175.903 102.309 175.903 101.536C175.903 100.762 176.115 100.197 176.527 99.7747C176.944 99.3523 177.484 99.1383 178.151 99.1383C178.864 99.1383 179.42 99.3523 179.815 99.7747C180.21 100.197 180.405 100.784 180.405 101.536C180.405 102.287 180.204 102.902 179.798 103.313C179.392 103.725 178.847 103.928 178.157 103.928H178.151ZM184.261 103.928C183.571 103.928 183.02 103.714 182.614 103.291C182.208 102.869 182.007 102.282 182.007 101.53C182.007 100.779 182.208 100.219 182.614 99.7857C183.02 99.3523 183.565 99.1328 184.261 99.1328C184.956 99.1328 185.529 99.3523 185.925 99.7857C186.32 100.219 186.514 100.801 186.514 101.53C186.514 102.26 186.314 102.842 185.908 103.275C185.502 103.708 184.956 103.928 184.266 103.928H184.261Z" fill="white"/><path class="w" d="M174.539 96.2798C174.423 96.2798 174.361 96.2194 174.361 96.1042V92.6862C174.361 92.593 174.423 92.5436 174.539 92.5436H181.011V78.9375H185.623V96.2798H174.545H174.539Z" fill="white"/><path class="w" d="M198.343 104.74C196.863 104.74 195.556 104.603 194.41 104.334C193.263 104.065 192.167 103.62 191.121 103.011L192.98 99.6648C193.887 100.137 194.76 100.482 195.606 100.707C196.452 100.932 197.353 101.042 198.305 101.042C199.735 101.042 200.847 100.652 201.649 99.8788C202.444 99.1052 202.845 98.0573 202.845 96.7406V96.2798H199.306C196.758 96.2798 194.793 95.5775 193.425 94.1675C192.056 92.7576 191.371 90.7496 191.371 88.1381C191.371 86.1904 191.828 84.5281 192.746 83.151C193.664 81.7739 194.944 80.7315 196.591 80.0128C198.238 79.2941 200.107 78.9375 202.205 78.9375H207.385V96.6309C207.385 99.215 206.601 101.212 205.026 102.622C203.451 104.032 201.226 104.734 198.343 104.734V104.74ZM202.812 92.5436V82.6737H201.56C199.818 82.6737 198.466 83.1455 197.503 84.0837C196.541 85.0218 196.057 86.3386 196.057 88.0338C196.057 89.5865 196.39 90.7221 197.058 91.4518C197.726 92.1815 198.727 92.5436 200.063 92.5436H202.817H202.812ZM211.358 92.5436C211.475 92.5436 211.536 92.593 211.536 92.6862V96.1042C211.536 96.2249 211.475 96.2798 211.358 96.2798H204.887C204.765 96.2798 204.709 96.2194 204.709 96.1042V92.6862C204.709 92.593 204.77 92.5436 204.887 92.5436H211.358Z" fill="white"/><path class="w" d="M212.822 76.6494C212.154 76.6494 211.503 76.5452 210.874 76.3312C210.24 76.1172 209.639 75.8155 209.071 75.415L210.218 73.7581C210.718 74.0653 211.175 74.3013 211.592 74.4604C212.009 74.6249 212.399 74.7072 212.755 74.7072C213.066 74.7072 213.356 74.6908 213.628 74.6524C213.901 74.6195 214.135 74.5646 214.324 74.4933C213.634 73.5277 213.289 72.5676 213.289 71.602C213.289 70.6364 213.595 69.9561 214.202 69.4184C214.808 68.8808 215.604 68.6064 216.577 68.6064C217.551 68.6064 218.291 68.8753 218.864 69.4184C219.438 69.9616 219.721 70.6419 219.721 71.4648C219.721 71.8873 219.643 72.3042 219.488 72.7157C219.332 73.1272 219.087 73.5332 218.753 73.9337C218.108 74.7786 217.262 75.4424 216.216 75.9252C215.17 76.408 214.035 76.6494 212.822 76.6494ZM216.11 73.8294C216.655 73.5222 217.05 73.1656 217.29 72.7541C217.529 72.3426 217.646 71.9586 217.646 71.6075C217.646 71.2783 217.54 71.0149 217.323 70.8119C217.106 70.6144 216.833 70.5102 216.5 70.5102C216.166 70.5102 215.882 70.6144 215.643 70.8284C215.403 71.0424 215.287 71.3551 215.287 71.7775C215.287 72.0848 215.359 72.4085 215.504 72.7486C215.648 73.0888 215.849 73.4454 216.11 73.8239V73.8294Z" fill="white"/><path class="w" d="M217.468 92.543C217.584 92.543 217.646 92.5924 217.646 92.6856V96.1036C217.646 96.2243 217.584 96.2792 217.468 96.2792H210.996C210.88 96.2792 210.818 96.2188 210.818 96.1036V92.6856C210.818 92.5924 210.88 92.543 210.996 92.543H217.468Z" fill="white"/><path class="w" d="M224.368 104.701C223.678 104.701 223.127 104.487 222.721 104.065C222.315 103.642 222.114 103.055 222.114 102.304C222.114 101.552 222.309 100.993 222.704 100.559C223.099 100.126 223.65 99.9062 224.368 99.9062C225.086 99.9062 225.636 100.126 226.031 100.559C226.427 100.993 226.621 101.574 226.621 102.304C226.621 103.033 226.421 103.615 226.015 104.048C225.609 104.482 225.063 104.701 224.368 104.701Z" fill="white"/><path class="w" d="M215.47 96.2799C215.353 96.2799 215.292 96.2196 215.292 96.1044V92.6864C215.292 92.5712 215.353 92.5108 215.47 92.5108H230.199C229.748 92.1103 229.336 91.4465 228.963 90.5193C228.596 89.5921 228.279 88.4345 228.017 87.0464C227.778 85.8724 227.489 84.9452 227.144 84.2594C226.799 83.5791 226.343 83.0853 225.786 82.7781C225.224 82.4709 224.518 82.3172 223.661 82.3172C222.804 82.3172 222.019 82.427 221.229 82.6519C220.444 82.8768 219.621 83.2225 218.764 83.6943L217.262 80.3092C218.308 79.7003 219.426 79.2559 220.606 78.987C221.785 78.7182 223.054 78.5811 224.412 78.5811C225.08 78.5811 225.697 78.6249 226.27 78.7018C226.843 78.784 227.366 78.9322 227.845 79.1407C229.086 79.5851 230.054 80.3147 230.761 81.3242C231.462 82.3337 231.968 83.7547 232.28 85.5871C232.519 86.8325 232.764 87.9133 233.014 88.8295C233.265 89.7457 233.543 90.5083 233.854 91.1228C234.166 91.7318 234.5 92.2146 234.856 92.5657V96.269H215.481L215.47 96.2799Z" fill="white"/></svg>'''
JN_STORY = f'''
<figure class="hs-media hs-first jn-stage jn-hero" id="jn-hero" aria-label="The JOIN logo drawing itself"><div class="jn-hero-in">{JN_LOGO}</div></figure>

<section class="hs">{jn_sec("01", "The Brief", "A New Brand and a Bigger Business",
 "<p>JOIN Solutions connects talent, marketing and technology for companies in Saudi Arabia, the Gulf and MENA. After a new brand and a wider offer, the old website no longer matched the company.</p><p>The brief: a modern, premium and confident website, in Arabic and English, for web, tablet and mobile.</p>")}
<div class="hs-stats jn-stats">
<div><b data-n="2">2</b><span>languages, Arabic and English</span></div>
<div><b data-n="3">3</b><span>screen sizes, web to mobile</span></div>
<div><b data-n="3">3</b><span>lines of business</span></div>
</div>
<a class="jn-livec" href="https://join.sa/" target="_blank" rel="noopener"><span class="jn-live"><i class="jn-dot" aria-hidden="true"></i>Live on join.sa</span><span class="jn-visit">Visit the website</span></a></section>

<figure class="hs-media"><img src="/assets/join/hero.jpg" srcset="/assets/join/hero-m.jpg 1200w, /assets/join/hero.jpg 2400w" sizes="(max-width:1199.98px) 100vw, 1200px" width="2400" height="1350" alt="The new JOIN website on desktop and mobile" loading="lazy" decoding="async"></figure>

<section class="hs">{jn_sec("02", "The Team", "Six Streams on One Board",
 "<p>The team audited the old site, studied the market and competitors, rebuilt the information architecture, rewrote the copy and improved SEO, all tracked on Trello. My part was research, a little SEO and, above all, the UI direction.</p>")}
<figure class="hs-media jn-stage jn-board" id="jn-board" aria-label="Six work streams, each completed"><div class="jn-row" style="--i:0"><span class="n">01</span><span class="t">Audit</span><span class="ok" aria-hidden="true"></span></div><div class="jn-row" style="--i:1"><span class="n">02</span><span class="t">Market research &amp; competitive analysis</span><span class="ok" aria-hidden="true"></span></div><div class="jn-row" style="--i:2"><span class="n">03</span><span class="t">Information architecture</span><span class="ok" aria-hidden="true"></span></div><div class="jn-row" style="--i:3"><span class="n">04</span><span class="t">UX writing</span><span class="ok" aria-hidden="true"></span></div><div class="jn-row" style="--i:4"><span class="n">05</span><span class="t">SEO</span><span class="ok" aria-hidden="true"></span></div><div class="jn-row me" style="--i:5"><span class="n">06</span><span class="t">UI direction</span><span class="ok" aria-hidden="true"></span></div></figure></section>


<figure class="hs-media"><img src="/assets/join/wide.jpg" srcset="/assets/join/wide-m.jpg 1200w, /assets/join/wide.jpg 2400w" sizes="(max-width:1199.98px) 100vw, 1200px" width="2400" height="1500" alt="Pages from the new JOIN website: localisation, capabilities, beliefs and regional presence" loading="lazy" decoding="async"></figure>

<section class="hs">{jn_sec("03", "My Part", "From Brand to Website UI",
 "<p>The brand identity came to us ready. My job was the website’s UI direction: how that identity works on screen, so every page feels like JOIN in both languages and on every size. Everything below is recreated from the style guide.</p>")}
<div class="jn-sub"><h3>Colour</h3><p>The brand’s three ramps, from 50 to 900, plus its gradients, used for screens.</p></div>
<div class="hs-media jn-stage jn-pal" id="jn-pal">{_row("Primary", JN_PRIMARY)}{_row("Secondary", JN_SECOND)}{_row("Black", JN_BLACK)}<div class="jn-pr jn-gr"><span class="jn-pn">Gradients</span><div class="jn-gw"><div class="jn-c jn-gc2" data-hex="linear-gradient(90deg,#014E44,#85C700)" style="--g:linear-gradient(90deg,#014E44,#85C700);--i:0"><i></i><b>Linear</b><small>Linear</small></div><div class="jn-c jn-gc2" data-hex="linear-gradient(90deg,#014D43,#008876)" style="--g:linear-gradient(90deg,#014D43,#008876);--i:1"><i></i><b>Deep green</b><small>Linear</small></div><div class="jn-c jn-gc2" data-hex="linear-gradient(90deg,#FFFFFF,#85C700)" style="--g:linear-gradient(90deg,#FFFFFF,#85C700);--i:2"><i></i><b>Text light</b><small>Linear</small></div><div class="jn-c jn-gc2" data-hex="linear-gradient(90deg,#171717,#00502E)" style="--g:linear-gradient(90deg,#171717,#00502E);--i:3"><i></i><b>Text dark</b><small>Linear</small></div><div class="jn-c jn-gc2" data-hex="radial-gradient(circle at 50% 50%,#06E270,rgba(6,226,112,0) 70%),#012A25" style="--g:radial-gradient(circle at 50% 50%,#06E270,rgba(6,226,112,0) 70%),#012A25;--i:4"><i></i><b>Glow</b><small>Radial</small></div></div></div></div>
<div class="jn-sub"><h3>Buttons</h3><p>Three types and five states, all pills of the same size.</p></div>
<div class="hs-media jn-stage jn-bstage" id="jn-btns">{_btns()}</div>
<div class="jn-sub"><h3>Grid</h3><p>One system, three widths.</p></div>
<div class="hs-media jn-stage jn-grid" id="jn-grid">
<div class="jn-gt" role="tablist" aria-label="Breakpoint"><button type="button" role="tab" aria-selected="true" data-b="0">Desktop</button><button type="button" role="tab" aria-selected="false" data-b="1">Tablet</button><button type="button" role="tab" aria-selected="false" data-b="2">Mobile</button></div>
<div class="jn-gv"><div class="jn-gf"><div class="jn-gc">{"".join("<i></i>" for _ in range(12))}</div><div class="jn-an" aria-hidden="true"><span class="aw"><em><b class="a1">1440</b> width</em></span><span class="am"><b class="a3">120</b>margin</span><span class="amr"><b class="a3">120</b>margin</span><span class="ag"><b class="a4">24</b>gutter</span><span class="ac"><b class="a2">12</b> columns</span><span class="as"><b class="a5">104</b> between sections</span></div></div></div>
<div class="jn-gi" aria-live="polite" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)"><span><b class="jn-g1">1440</b> width</span><span><b class="jn-g2">12</b> columns</span><span><b class="jn-g3">120</b> margin</span><span><b class="jn-g4">24</b> gutter</span><span><b class="jn-g5">104</b> between sections</span></div>
</div></section>

<section class="hs">{jn_sec("04", "Bilingual by Design", "One Layout, Two Directions",
 "<p>Every component was built for Arabic and English from the start. The brand pairs Noto Kufi Arabic with Manrope on one scale, so each page mirrors itself instead of breaking.</p>")}
<figure class="hs-media jn-stage jn-tw" id="jn-tw" aria-label="A JOIN headline typed in Arabic, right to left in Noto Kufi Arabic, then erased and typed in English, left to right in Manrope">
<div class="jn-tw-top"><div class="jn-tg" role="group" aria-label="Language"><button type="button" aria-pressed="false" data-l="ar">AR</button><button type="button" aria-pressed="true" data-l="en">EN</button></div>
<p class="jn-tw-meta"><span class="f">Manrope</span><span>Bold 40</span><span class="d">LTR</span></p></div>
<div class="jn-tw-c" dir="ltr" lang="en"><p class="jn-tw-h"><span class="t">Develop Your Team, Reach Your Market</span><i class="cr" aria-hidden="true"></i></p>
<p class="jn-tw-b">Hiring and learning programmes that help your people grow with your business.</p>
<span class="jn-b jn-b-secondary jn-tw-btn">Explore JOIN Talent</span></div>
</figure></section>
'''

JN_CSS = r'''<style>
@font-face{font-family:JManrope;font-weight:200 800;font-display:swap;src:url(/assets/join/f-manrope.woff2) format("woff2")}
@font-face{font-family:JKufi;font-weight:100 900;font-display:swap;src:url(/assets/join/f-kufi.woff2) format("woff2");unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF}
@font-face{font-family:JKufi;font-weight:100 900;font-display:swap;src:url(/assets/join/f-kufi-latin.woff2) format("woff2");unicode-range:U+0000-00FF}
.jn-stage{position:relative;font-family:JManrope,system-ui,sans-serif;color:#fff}
.hz .jn-stage{border-radius:24px!important;box-shadow:3px 3px 0 #4026E8!important;overflow:hidden}
.hz .hs .jn-stage{margin-top:var(--tx)!important}.hz .hs .jn-sub+.jn-stage{margin-top:var(--md)!important}
.jn-replay{all:unset;cursor:pointer;position:absolute;right:20px;bottom:18px;font:600 13px "Bricolage Grotesque",system-ui,sans-serif;color:#fff;padding:8px 14px;border-radius:100px;border:1px solid rgba(255,255,255,.35);background:rgba(0,0,0,.25);z-index:3}
.jn-replay:hover{border-color:#D6F24E;color:#D6F24E}.jn-replay:focus-visible{outline:2px solid #D6F24E;outline-offset:3px}
/* hero */
.jn-hero{aspect-ratio:1200/560;background:radial-gradient(60% 70% at 82% 88%,rgba(208,255,113,.22) 0%,rgba(208,255,113,0) 70%),radial-gradient(70% 80% at 12% 8%,#558881 0%,rgba(85,136,129,0) 60%),linear-gradient(135deg,#347169 0%,#014D43 35%,#012A25 70%,#00201C 100%);display:flex;align-items:center;justify-content:center}
.jn-hero:before{content:"";position:absolute;inset:-20%;background:radial-gradient(35% 45% at 50% 50%,rgba(208,255,113,.16),rgba(208,255,113,0) 70%);animation:jnGlow 9s ease-in-out infinite alternate;pointer-events:none}
@keyframes jnGlow{0%{transform:translate(-22%,-12%)}100%{transform:translate(22%,14%)}}
.jn-hero-in{position:relative;display:flex;align-items:center;justify-content:center;width:100%}
.jn-logo{width:min(62%,620px);height:auto;overflow:visible}
.jn-logo .m{fill-opacity:0;stroke:#fff;stroke-width:.8;stroke-dasharray:var(--l,400);stroke-dashoffset:var(--l,400)}
.jn-hero.go .jn-logo .m{animation:jnDraw 1.4s cubic-bezier(.6,0,.2,1) forwards,jnFill .5s ease forwards;animation-delay:calc(var(--k)*.12s),calc(1.2s + var(--k)*.08s)}
@keyframes jnDraw{to{stroke-dashoffset:0}}@keyframes jnFill{to{fill-opacity:1;stroke-opacity:0}}
.jn-logo .w{opacity:0;transform:translateX(-10px)}.jn-hero.go .jn-logo .w{animation:jnIn .7s cubic-bezier(.2,.7,.2,1) 1.6s forwards}
@keyframes jnIn{to{opacity:1;transform:none}}
html.a11y-still .jn-hero:before{animation:none}@media (prefers-reduced-motion:reduce){.jn-hero:before{animation:none}}
/* stats */





@keyframes jnLive{0%,100%{opacity:1;box-shadow:0 0 0 0 rgba(20,19,20,.35)}50%{opacity:.55;box-shadow:0 0 0 7px rgba(20,19,20,0)}}
html.a11y-still .jn-dot{animation:none}@media (prefers-reduced-motion:reduce){.jn-dot{animation:none}}
@media (max-width:1199.98px){}
/* board */
.jn-board{background:radial-gradient(70% 90% at 100% 0%,rgba(208,255,113,.08),rgba(208,255,113,0) 60%),linear-gradient(160deg,#0F2A25,#0B1A17);padding:36px 40px;display:flex;flex-direction:column;gap:6px}
.jn-row{display:grid;grid-template-columns:44px minmax(0,1fr) auto 26px;align-items:center;gap:16px;padding:14px 4px;opacity:0;transform:translateY(12px);transition:opacity .5s ease,transform .5s ease;transition-delay:calc(var(--i)*90ms)}

.jn-board.go .jn-row{opacity:1;transform:none}
.jn-row .n{grid-column:1;font:600 13px JManrope,sans-serif;color:rgba(255,255,255,.4)}
.jn-row .t{grid-column:2;font:600 17px JManrope,sans-serif;color:#E6EDEC;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.jn-row em{grid-column:3;font:700 11px JManrope,sans-serif;font-style:normal;background:#D0FF71;color:#00201C;padding:4px 10px;border-radius:100px}
.jn-row .bar{grid-column:4;height:4px;border-radius:4px;background:rgba(255,255,255,.08);overflow:hidden}
.jn-row .bar u{display:block;height:100%;width:100%;background:#558881;transform:scaleX(0);transform-origin:left;transition:transform 1.1s cubic-bezier(.65,0,.25,1);transition-delay:calc(.3s + var(--i)*160ms)}
.jn-board.go .jn-row .bar u{transform:scaleX(1)}
.jn-row .ok{grid-column:4;width:22px;height:22px;border-radius:50%;background:#014D43 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 22 22'%3E%3Cpath d='M6.5 11.5l3 3 6-6.5' fill='none' stroke='%23D0FF71' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/22px no-repeat;opacity:0;transition:opacity .3s;transition-delay:calc(.5s + var(--i)*120ms)}
.jn-board.go .jn-row .ok{opacity:1}

.jn-row.me .bar u{background:#D0FF71}._x{background-color:#D0FF71;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 22 22'%3E%3Cpath d='M6.5 11.5l3 3 6-6.5' fill='none' stroke='%23014D43' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")}
html.a11y-still .jn-row,html.a11y-still .jn-row *{transition:none!important}
@media (prefers-reduced-motion:reduce){.jn-row,.jn-row *{transition:none!important}}
@media (max-width:1199.98px){.jn-board{padding:16px 18px}.jn-row{grid-template-columns:28px minmax(0,1fr) auto 22px;gap:10px;padding:12px 2px}.jn-row .t{font-size:14px;white-space:normal}}
.jn-gbar{position:absolute;left:0;right:0;bottom:0;height:3px;background:rgba(255,255,255,.06)}.jn-gbar i{display:block;height:100%;background:#D0FF71;transform:scaleX(0);transform-origin:left}.jn-gbar i.run{animation:jnTab 5s linear forwards}
@keyframes jnTab{from{transform:scaleX(0)}to{transform:scaleX(1)}}
/* bilingual typing */
.jn-tw{background:radial-gradient(60% 70% at 90% 100%,rgba(208,255,113,.14),rgba(208,255,113,0) 70%),linear-gradient(135deg,#1d4a43 0%,#014D43 35%,#012A25 75%,#00201C 100%);padding:28px;min-height:520px;display:flex;flex-direction:column}
.jn-tw-top{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
.jn-tw .jn-tg{background:rgba(255,255,255,.1)}.jn-tw .jn-tg button{color:rgba(255,255,255,.75)}.jn-tw .jn-tg button[aria-pressed=true]{background:#D0FF71;color:#00201C}
.jn-tw-meta{margin:0;display:flex;gap:8px;flex-wrap:wrap}
.jn-tw-meta span{font:600 13px JManrope,sans-serif;color:#E6EDEC;padding:6px 12px;border-radius:100px;border:1px solid rgba(255,255,255,.18);transition:background .3s,color .3s}
.jn-tw-meta .f{background:#D0FF71;color:#00201C;border-color:#D0FF71}
.jn-tw-c{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:32px 0 24px}
.jn-tw-h{margin:0;min-height:2.6em;display:flex;align-items:flex-end;justify-content:center;flex-wrap:wrap;font:700 clamp(30px,4.2vw,56px)/1.3 JManrope,sans-serif;color:#fff;max-width:16em}
.jn-tw-c[lang=ar] .jn-tw-h,.jn-tw-c[lang=ar] .jn-tw-b,.jn-tw-c[lang=ar] .jn-tw-btn{font-family:JKufi,sans-serif}
.jn-tw-h .cr{display:inline-block;width:3px;height:1em;background:#D0FF71;margin:0 4px;animation:jnBlink 1s steps(1) infinite}
@keyframes jnBlink{50%{opacity:0}}
.jn-tw-b{margin:20px 0 0;font:400 18px/1.6 JManrope,sans-serif;color:#B0C8C5;max-width:34em;opacity:0;transform:translateY(8px);transition:opacity .45s,transform .45s}
.jn-tw-btn{margin-top:32px;opacity:0;transform:translateY(8px);transition:opacity .45s .1s,transform .45s .1s}
.jn-tw.show .jn-tw-b,.jn-tw.show .jn-tw-btn{opacity:1;transform:none}
html.a11y-still .jn-tw-h .cr{animation:none}@media (prefers-reduced-motion:reduce){.jn-tw-h .cr{animation:none}.jn-tw-b,.jn-tw-btn{transition:none}}
@media (max-width:1199.98px){.jn-tw{padding:18px;min-height:440px}.jn-tw-b{font-size:15px}.jn-tw-meta span{font-size:11px;padding:5px 10px}}
/* ia */
.jn-ia{background:#0F1E1B;aspect-ratio:1200/600}
.jn-ia-l{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.jn-ia-l path{fill:none;stroke:rgba(208,255,113,.55);stroke-width:1.5;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1s ease .1s}
.jn-ia.done .jn-ia-l path{stroke-dashoffset:0}
.jn-ia-n{position:absolute;inset:0}
.jn-in{position:absolute;left:0;top:0;box-sizing:border-box;height:40px;padding:0 14px;border-radius:100px;display:flex;align-items:center;justify-content:center;font:700 14px JManrope,sans-serif;white-space:nowrap;background:#fff;color:#014D43;transition:transform 1.1s cubic-bezier(.65,0,.25,1),background .4s,color .4s}
.jn-in.home{background:#D0FF71;color:#00201C}.jn-in.l2{background:#014D43;color:#fff;border:1px solid #558881}.jn-in.l3{background:transparent;color:#E6EDEC;border:1px solid rgba(230,237,236,.4)}
/* sub headings */
.jn-sub{margin-top:var(--blk)}.jn-sub h3{font:800 24px/1.1 "Bricolage Grotesque",sans-serif;margin:0;color:#fff}.jn-sub p{margin:8px 0 0;font-size:18px;color:rgba(255,255,255,.7)}
/* palette */
.jn-pal{background:#0F1E1B;padding:28px;display:grid;gap:22px}
.jn-pr{display:grid;grid-template-columns:96px 1fr;gap:16px;align-items:center}.jn-pn{font:700 14px JManrope,sans-serif;color:rgba(255,255,255,.75)}
.jn-sw{display:grid;grid-template-columns:repeat(10,1fr);gap:8px}
.jn-c{display:flex;flex-direction:column;gap:4px;opacity:0;transform:translateY(10px);transition:opacity .45s ease,transform .45s ease;transition-delay:calc(var(--i)*55ms + var(--r,0)*160ms)}
.jn-pal.go .jn-c{opacity:1;transform:none}
.jn-c i{display:block;height:58px;border-radius:10px;background:var(--c);border:1px solid rgba(255,255,255,.08);}
.jn-c b{font:700 12px JManrope,sans-serif;color:#fff}.jn-c small{font:500 11px JManrope,sans-serif;color:rgba(255,255,255,.6)}
.jn-c:focus-visible{outline:2px solid #D6F24E;outline-offset:3px;border-radius:10px}
/* type */
.jn-type{background:#fff;color:#171717;padding:32px 36px}
.jn-tg{display:inline-flex;gap:4px;padding:4px;border-radius:100px;background:#E6EDEC;position:relative;z-index:2}
.jn-tg button{all:unset;cursor:pointer;font:800 13px JManrope,sans-serif;padding:8px 16px;border-radius:100px;color:#014D43}
.jn-tg button[aria-pressed=true]{background:#014D43;color:#fff}.jn-tg button:focus-visible{outline:2px solid #014D43;outline-offset:2px}
.jn-spec{display:grid;gap:22px;margin-top:24px;transition:opacity .25s}.jn-spec.fade{opacity:0}
.jn-spec small{display:block;font:600 12px JManrope,sans-serif;color:#558881;margin-bottom:6px;letter-spacing:.02em}
.jn-spec p{margin:0;color:#00201C}
.jn-t1 p{font:700 40px/1.2 JManrope,sans-serif;letter-spacing:-.03em}.jn-t2 p{font:800 32px/1.2 JManrope,sans-serif;color:#014D43}
.jn-t4 p{font:600 28px/1.4 JManrope,sans-serif}.jn-t6 p{font:400 18px/1.5 JManrope,sans-serif;color:#454545;max-width:760px}
.jn-type[dir=rtl] .jn-spec p{font-family:JKufi,sans-serif;letter-spacing:0}.jn-type[dir=rtl] .jn-t1 p{font-weight:800;line-height:1.3}.jn-type[dir=rtl] .jn-t2 p{font-weight:700;line-height:1.4}
.jn-type[dir=rtl] .jn-spec small{font-family:JManrope,sans-serif}
/* buttons */
.jn-bstage{background:#141314;border:1px solid rgba(255,255,255,.08);padding:44px 32px 32px}
.jn-bx{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.jn-bcol{display:flex;flex-direction:column;align-items:center;gap:14px}
.jn-bk{font:700 13px JManrope,sans-serif;color:rgba(255,255,255,.55);text-transform:uppercase;letter-spacing:.08em}
.jn-bcol .jn-b{pointer-events:none;font-size:16px;min-width:170px}
.jn-bst{height:22px;overflow:hidden;font:600 13px JManrope,sans-serif;color:#D6F24E}
.jn-bst b{display:block;font-weight:600;animation:jnUp .35s cubic-bezier(.2,.7,.2,1)}
@keyframes jnUp{from{transform:translateY(100%);opacity:0}to{transform:none;opacity:1}}
.jn-leg{position:relative;display:flex;justify-content:center;gap:4px;margin:36px auto 0;padding:4px;width:max-content;max-width:100%;border-radius:100px;background:#1f1e1f;border:1px solid rgba(255,255,255,.1)}
.jn-leg span{position:relative;z-index:1;font:600 13px "Bricolage Grotesque",system-ui,sans-serif;color:#fff;padding:7px 14px;transition:color .3s}
.jn-leg span.on{color:#141314}
.jn-leg i{position:absolute;top:4px;bottom:4px;left:0;width:0;border-radius:100px;background:#fff;transition:transform .45s cubic-bezier(.65,0,.25,1),width .45s cubic-bezier(.65,0,.25,1)}
.jn-b{display:inline-flex;align-items:center;justify-content:center;height:51px;box-sizing:border-box;padding:16px 24px;border-radius:100px;font:700 15px JManrope,sans-serif;white-space:nowrap;border:1.5px solid transparent;transition:background .3s,border-color .3s,color .3s,box-shadow .3s}
@media (max-width:1199.98px){.jn-bstage{padding:28px 16px 20px}.jn-bx{grid-template-columns:1fr;gap:18px}.jn-bcol{flex-direction:row;justify-content:space-between}.jn-bk{width:84px;font-size:11px}.jn-bcol .jn-b{min-width:0;font-size:14px;height:44px;padding:0 18px}.jn-bst{width:64px;text-align:right;font-size:12px}.jn-leg{margin-top:24px}.jn-leg span{padding:6px 8px;font-size:10px}}
.jn-b-primary{background:#014D43;color:#fff}.jn-b-primary.is-hover{background:#01463D;border-color:#558881}.jn-b-primary.is-active{background:#013730}.jn-b-primary.is-focus{border-color:#B0C8C5;box-shadow:0 0 0 3px #B0C8C5}.jn-b-primary.is-disabled{background:#E8E8E8;color:#949494}
.jn-b-secondary{background:#D0FF71;color:#00201C}.jn-b-secondary.is-hover{border-color:#F0FFD3;box-shadow:0 0 0 2px #F0FFD3}.jn-b-secondary.is-active{background:#94B550}.jn-b-secondary.is-focus{border-color:#347169;box-shadow:0 0 0 2px #347169}.jn-b-secondary.is-disabled{background:#E8E8E8;color:#949494}
.jn-b-tertiary{background:#fff;color:#014D43;border-color:#BDE867}.jn-b-tertiary.is-hover{background:#F0FFD3}.jn-b-tertiary.is-active{background:#E0FFA0}.jn-b-tertiary.is-focus{box-shadow:0 0 0 3px #B0C8C5}.jn-b-tertiary.is-disabled{background:#fff;border-color:#E8E8E8;color:#B7B7B7}
.jn-b-primary.is-default:hover{background:#01463D;border-color:#558881}.jn-b-secondary.is-default:hover{border-color:#F0FFD3}.jn-b-tertiary.is-default:hover{background:#F0FFD3}
/* grid */
.jn-grid{background:#0F1E1B;padding:32px 36px 40px}
.jn-gt{display:inline-flex;gap:4px;padding:4px;border-radius:100px;background:rgba(255,255,255,.08)}
.jn-gt button{all:unset;cursor:pointer;font:700 13px JManrope,sans-serif;padding:8px 16px;border-radius:100px;color:rgba(255,255,255,.75)}.jn-gt button[aria-selected=true]{background:#D0FF71;color:#00201C}.jn-gt button:focus-visible{outline:2px solid #D0FF71;outline-offset:2px}
.jn-gv{margin-top:28px;height:460px;display:flex;justify-content:center}
.jn-gf{position:relative;height:100%;width:100%;max-width:100%;border:1px solid rgba(255,255,255,.18);border-radius:12px;box-sizing:border-box;padding:0 var(--m,8.3%);transition:width 1.4s cubic-bezier(.45,0,.2,1),padding 1.4s cubic-bezier(.45,0,.2,1);background:rgba(255,255,255,.03)}
.jn-gc{height:100%;display:flex;gap:var(--g,1.7%);transition:gap 1.4s cubic-bezier(.45,0,.2,1)}
.jn-gc i{flex:1 1 0;min-width:0;background:rgba(208,255,113,.18);border-left:1px solid rgba(208,255,113,.45);border-right:1px solid rgba(208,255,113,.45);transition:flex-grow 1.4s cubic-bezier(.45,0,.2,1),opacity .9s,margin 1.4s}
.jn-gc i.off{flex-grow:0;opacity:0;margin-left:calc(var(--g,1.7%) * -1);border-width:0}
.jn-gi{display:flex;flex-wrap:wrap;gap:8px 24px;margin-top:18px;font:500 14px JManrope,sans-serif;color:rgba(255,255,255,.7)}.jn-gi b{color:#D0FF71;font-weight:800;margin-right:4px}
/* bilingual */
.jn-bi{background:linear-gradient(160deg,#014D43,#00201C);padding:32px;min-height:420px;box-sizing:border-box}
.jn-card{margin:28px auto 0;max-width:620px;background:#fff;border-radius:24px;padding:32px;color:#171717;transition:opacity .3s,transform .45s cubic-bezier(.2,.7,.2,1)}
.jn-card.out{opacity:0;transform:translateX(var(--dx,-24px))}
.jn-chip{display:inline-block;font:700 13px JManrope,sans-serif;background:#F0FFD3;color:#014D43;padding:6px 12px;border-radius:100px}
.jn-card h4{margin:16px 0 10px;font:800 30px/1.2 JManrope,sans-serif;color:#00201C;letter-spacing:-.02em}.jn-card p{margin:0 0 22px;font:400 17px/1.5 JManrope,sans-serif;color:#454545}
.jn-card[dir=rtl] h4,.jn-card[dir=rtl] p,.jn-card[dir=rtl] .jn-chip,.jn-card[dir=rtl] .jn-b{font-family:JKufi,sans-serif;letter-spacing:0}.jn-card[dir=rtl] h4{line-height:1.45}
.jn-bi .jn-tg{background:rgba(255,255,255,.12)}.jn-bi .jn-tg button{color:#fff}.jn-bi .jn-tg button[aria-pressed=true]{background:#D0FF71;color:#00201C}
/* keep exploring */
.jn-more{max-width:1200px;margin:var(--md,24px) auto var(--sec,144px);padding:0 20px;box-sizing:border-box}
.jn-more h2{margin:0 0 var(--head,56px);font:800 40px/1.1 "Bricolage Grotesque",system-ui,sans-serif;color:#fff}.jn-more h2 em{font-style:normal;color:#D6F24E}
.jn-mrow{display:flex;gap:24px;overflow-x:auto;margin:0 calc(50% - 50vw);padding:8px max(20px,calc(50vw - 600px)) 16px;scrollbar-width:none;cursor:grab;-webkit-overflow-scrolling:touch}.jn-mrow::-webkit-scrollbar{display:none}.jn-mrow.drag{cursor:grabbing}.jn-mrow.drag a{pointer-events:none}
.jn-mc{flex:0 0 440px;box-sizing:border-box;display:flex;flex-direction:column;gap:20px;padding:16px 16px 24px;border-radius:28px;background:#4026E8;box-shadow:8px 8px 0 #D6F24E;text-decoration:none;color:#fff;margin:0 8px 8px 0;transition:transform .25s,box-shadow .25s}
.jn-mc.lime{background:#D6F24E;box-shadow:8px 8px 0 #4026E8;color:#141314}
.jn-mc .im{display:block;aspect-ratio:1;border-radius:24px;overflow:hidden}
.jn-mc img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.jn-mc:hover img{transform:scale(1.04)}
.jn-mc .rw{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:0 8px}
.jn-mc b{font:800 22px/1.2 "Bricolage Grotesque",system-ui,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.jn-mc .tg{display:grid!important;grid-template-columns:1fr 1fr;gap:8px;padding:0 8px;margin-top:-4px}.jn-mc .tg span{display:flex;align-items:center;justify-content:center;height:34px;padding:0 10px;border:1.5px solid currentColor;border-radius:100px;font:600 14px "Bricolage Grotesque",system-ui,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.jn-mc .tg span:nth-child(3):last-child,.jn-mc .tg span:first-child:nth-last-child(2),.jn-mc .tg span:nth-child(2):last-child:not(:nth-child(3)){grid-column:span 2}.jn-mc .rw{justify-content:center;text-align:center}

.jn-mc:focus-visible{outline:2px solid #fff;outline-offset:4px}
@media (max-width:1199.98px){.jn-more h2{font-size:24px}.jn-mc{flex-basis:300px;padding:12px 12px 18px;gap:14px;border-radius:22px;box-shadow:6px 6px 0 #D6F24E}.jn-mc.lime{box-shadow:6px 6px 0 #4026E8}.jn-mc .im{border-radius:16px}.jn-mc b{font-size:17px}.jn-mc .tg span{height:30px;font-size:12px}}
/* grid labels */
.jn-an{position:absolute;inset:0;pointer-events:none;font:600 12px JManrope,sans-serif;color:#E6EDEC}
.jn-an>span{position:absolute;transition:opacity .5s ease,transform .5s ease}
.jn-gf.mv .jn-an>span{opacity:0}
.jn-an b{font-weight:800;color:#D0FF71}
.jn-an .aw{left:var(--m,8.3%);right:var(--m,8.3%);top:20px;height:16px;border-left:1px solid #D0FF71;border-right:1px solid #D0FF71;transition:left 1.4s cubic-bezier(.45,0,.2,1),right 1.4s cubic-bezier(.45,0,.2,1),opacity .5s}
.jn-an .aw:before{content:"";position:absolute;left:0;right:0;top:50%;border-top:1px dashed rgba(208,255,113,.7)}
.jn-an .aw em{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-style:normal;background:#0F1E1B;padding:0 10px;white-space:nowrap}
.jn-an .am,.jn-an .amr{top:50%;width:var(--m,8.3%);display:flex;flex-direction:row;align-items:center;justify-content:center;gap:6px;white-space:nowrap;writing-mode:vertical-rl;transform:translateY(-50%) rotate(180deg);transition:width 1.4s cubic-bezier(.45,0,.2,1),opacity .5s;font-size:11px;color:rgba(255,255,255,.7)}
.jn-an .am{left:0}.jn-an .amr{right:0}.jn-an .am b,.jn-an .amr b{font-size:14px}
.jn-an .ac{left:50%;top:50%;transform:translate(-50%,-50%);background:#0F1E1B;border:1px solid rgba(208,255,113,.5);border-radius:100px;padding:6px 14px;white-space:nowrap;font-size:13px}
.jn-an .ag{top:auto;bottom:56px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;font-size:11px;color:rgba(255,255,255,.7)}
.jn-an .ag:after{content:"";width:var(--gw,24px);height:6px;border:1px solid #D0FF71;border-top:0;margin-top:3px}
.jn-an .as{left:50%;bottom:18px;transform:translateX(-50%);width:max-content;max-width:90%;text-align:center;font-size:12px;color:rgba(255,255,255,.7)}
@media (max-width:1199.98px){.jn-gv{height:380px}.jn-an{font-size:10px}.jn-an .ac{font-size:11px;padding:4px 10px}.jn-an .am span,.jn-an .am,.jn-an .amr{font-size:9px}.jn-an .am b,.jn-an .amr b{font-size:11px}.jn-an .as{font-size:10px}}
@media (max-width:699.98px){.jn-sw .jn-c:not(:nth-child(1)):not(:nth-child(4)):not(:nth-child(6)):not(:nth-child(8)):not(:nth-child(10)){display:none}.jn-sw .jn-c small{display:none}.jn-pal{gap:14px!important}.jn-pr{gap:6px!important}.jn-gw{grid-template-columns:repeat(3,1fr)!important}.jn-gw .jn-c:nth-child(3),.jn-gw .jn-c:nth-child(4){display:none}.jn-gw .jn-c small{display:none}.jn-gc2:last-child{grid-column:auto!important}}
@media (max-width:699.98px){.jn-bcol .jn-bst{display:none}.jn-bcol{justify-content:space-between}.jn-bk{width:auto!important}.jn-bcol .jn-b{width:150px;justify-content:center}.jn-leg{width:100%!important;box-sizing:border-box;gap:0!important}.jn-leg span{flex:1;text-align:center;padding:7px 0!important;font-size:11px!important}}
/* live row */
.hz .jn-stats{grid-template-columns:repeat(3,1fr)!important}
.jn-livec{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:16px;padding:24px 28px;border:1px solid rgba(255,255,255,.14);border-radius:24px;background:#1a191a;text-decoration:none;color:#fff;transition:border-color .25s}
.jn-livec:hover{border-color:rgba(214,242,78,.6)}.jn-livec:focus-visible{outline:2px solid #D6F24E;outline-offset:4px}
.jn-live{display:flex;align-items:center;gap:14px;font:800 28px/1.2 "Bricolage Grotesque",system-ui,sans-serif;color:#fff}
.jn-dot{width:12px;height:12px;border-radius:50%;background:#D6F24E;flex:none;animation:jnLive 1.6s ease-in-out infinite}
@keyframes jnLive{0%,100%{opacity:1;box-shadow:0 0 0 0 rgba(214,242,78,.5)}50%{opacity:.6;box-shadow:0 0 0 8px rgba(214,242,78,0)}}
.jn-visit{flex:none;display:inline-flex;align-items:center;height:48px;padding:0 24px;border-radius:100px;background:#D6F24E;color:#141314;font:700 16px "Bricolage Grotesque",system-ui,sans-serif;white-space:nowrap;box-shadow:3px 3px 0 #4026E8;transition:transform .2s,box-shadow .2s}
.jn-livec:hover .jn-visit{transform:translate(-2px,-2px);box-shadow:5px 5px 0 #4026E8}
@media (max-width:1199.98px){.jn-livec{padding:18px 20px;border-radius:20px;margin-top:12px}.jn-live{font-size:22px;gap:10px}.jn-visit{height:42px;padding:0 18px;font-size:14px}}
@media (max-width:699.98px){.hz .jn-stats{gap:8px!important}.hz .jn-stats>div{padding:14px!important;border-radius:16px!important}.hz .jn-stats b{font-size:30px!important;margin-bottom:8px!important}.hz .jn-stats span{font-size:12px!important;line-height:1.35}.jn-live{font-size:18px}.jn-visit{height:38px;padding:0 14px;font-size:13px}}
@media (max-width:359.98px){.jn-livec{flex-direction:column;align-items:flex-start}}
/* meta */
@media (min-width:1200px){.hz .jn-meta{grid-template-columns:repeat(7,auto);justify-content:space-between;column-gap:32px}}
.jn-site{font-size:18px;font-weight:600;color:#fff;text-decoration:none;border-bottom:1.5px solid #D6F24E;padding-bottom:2px;transition:color .2s}
.jn-site em{font-style:normal;display:inline-block;color:#D6F24E;transition:transform .2s}.jn-site:hover{color:#D6F24E}.jn-site:hover em{transform:translate(2px,-2px)}
.jn-site:focus-visible{outline:2px solid #D6F24E;outline-offset:3px}
@media (max-width:1199.98px){.jn-site{font-size:15px}}
/* palette motion */
.jn-pal .jn-c i{position:relative;overflow:hidden}
.jn-pal .jn-c i{clip-path:inset(0 100% 0 0 round 10px);transition:clip-path .7s cubic-bezier(.65,0,.25,1);transition-delay:calc(var(--i)*60ms + var(--r,0)*180ms)}
.jn-pal.go .jn-c i{clip-path:inset(0 0 0 0 round 10px)}
.jn-pal .jn-c{transition:opacity .5s ease,transform .5s ease;transition-delay:calc(var(--i)*60ms + var(--r,0)*180ms)}
.jn-gw{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.jn-gc2 i{background:var(--g)!important;background-size:200% 100%!important}
.jn-pal.go .jn-gc2 i{animation:jnFlow 6s ease-in-out infinite alternate;animation-delay:calc(var(--i)*-1.1s)}
@keyframes jnFlow{0%{background-position:0% 50%}100%{background-position:100% 50%}}
.jn-gc2[style*="radial"] i{background-size:140% 140%!important}
html.a11y-still .jn-gc2 i{animation:none!important}html.a11y-still .jn-pal .jn-c i{clip-path:none;transition:none}@media (prefers-reduced-motion:reduce){.jn-gc2 i{animation:none!important}.jn-pal .jn-c i{clip-path:none;transition:none}}
@media (max-width:1199.98px){.jn-gw{grid-template-columns:repeat(2,1fr);gap:8px}.jn-gc2:last-child{grid-column:span 2}}
/* end */
.jn-nda{position:relative;margin:var(--sec) calc(50% - 50vw) 0;padding:170px 20px;overflow:hidden}
.jn-tape{position:absolute;left:-5%;width:110%;height:46px;background:#D6F24E;display:flex;align-items:center;overflow:hidden;box-shadow:0 6px 18px rgba(0,0,0,.35)}
.jn-tape.a{top:40px;transform:rotate(-2.5deg)}.jn-tape.b{bottom:40px;transform:rotate(2deg)}
.jn-tape div{display:flex;flex:none;align-items:center;gap:28px;padding-right:28px;animation:jnTape 26s linear infinite;white-space:nowrap}
.jn-tape.b div{animation-direction:reverse}
.jn-tape b{font:800 15px/1 "Bricolage Grotesque",system-ui,sans-serif;color:#141314;letter-spacing:.06em}
.jn-tape i{flex:none;width:140px;height:46px;background:repeating-linear-gradient(-55deg,#141314 0 14px,transparent 14px 32px)}
@keyframes jnTape{to{transform:translateX(-100%)}}
html.a11y-still .jn-tape div{animation:none}@media (prefers-reduced-motion:reduce){.jn-tape div{animation:none}}
.jn-ndac{position:relative;max-width:960px;margin:0 auto;text-align:center;border:1px solid rgba(255,255,255,.1);border-radius:32px;padding:72px 48px;background:#141314}
.jn-ndac small{display:block;font:700 14px "Bricolage Grotesque",system-ui,sans-serif;letter-spacing:.08em;color:#D6F24E;text-transform:uppercase}
.jn-ndac h3{margin:16px 0 0;font:800 36px/1.15 "Bricolage Grotesque",system-ui,sans-serif;color:#fff}
.jn-ndac p{margin:16px auto 0;max-width:36em;font-size:20px;line-height:1.6;color:rgba(255,255,255,.72)}
.jn-ndac a{display:inline-block;margin-top:22px;font:700 15px "Bricolage Grotesque",system-ui,sans-serif;color:#141314;background:#D6F24E;padding:12px 22px;border-radius:100px;text-decoration:none;box-shadow:3px 3px 0 #4026E8;transition:transform .2s,box-shadow .2s}
.jn-ndac a:hover{transform:translate(-2px,-2px);box-shadow:5px 5px 0 #4026E8}.jn-ndac a:focus-visible{outline:2px solid #fff;outline-offset:3px}
@media (max-width:1199.98px){.jn-nda{padding:120px 16px}.jn-tape{height:38px}.jn-tape i{height:38px;width:100px}.jn-tape b{font-size:12px}.jn-ndac{padding:40px 20px;border-radius:24px}.jn-ndac h3{font-size:24px}.jn-ndac p{font-size:16px}}
html.a11y-still .jn-logo .m{stroke-dashoffset:0;fill-opacity:1;stroke-opacity:0;animation:none!important}html.a11y-still .jn-logo .w{opacity:1;transform:none;animation:none!important}html.a11y-still .jn-c{opacity:1;transform:none;transition:none}
@media (prefers-reduced-motion:reduce){.jn-logo .m{stroke-dashoffset:0;fill-opacity:1;stroke-opacity:0;animation:none!important}.jn-logo .w{opacity:1;transform:none;animation:none!important}.jn-c{opacity:1;transform:none;transition:none}.jn-kc,.jn-in,.jn-gf,.jn-gc,.jn-gc i,.jn-card{transition:none!important}}
@media (max-width:1199.98px){.hz .jn-stage{border-radius:16px!important}
.jn-kc i{display:none}.jn-kc .st{display:inline-block;margin-left:auto;font:700 11px JManrope,sans-serif;padding:3px 8px;border-radius:100px;background:#E8E8E8;color:#454545;font-style:normal;transition:background .3s,color .3s}.jn-kc[data-s="1"] .st{background:#F0FFD3;color:#014D43}.jn-kc[data-s="2"] .st{background:#014D43;color:#D0FF71}.jn-kc.me .lead{margin-left:auto}.jn-kc.me .st{margin-left:6px}
.jn-kc{font-size:12px;padding:8px 10px}.jn-ia{aspect-ratio:auto;height:460px}.jn-in{height:34px;font-size:12px;padding:0 10px}
.jn-pal{padding:18px;gap:18px}.jn-pr{grid-template-columns:1fr;gap:8px}.jn-sw{grid-template-columns:repeat(5,1fr);gap:6px}.jn-c i{height:40px}
.jn-type{padding:22px 20px}.jn-t1 p{font-size:28px}.jn-t2 p{font-size:24px}.jn-t4 p{font-size:21px}.jn-t6 p{font-size:15px}
.jn-bstage{padding:20px}.jn-grid{padding:22px 18px 28px}.jn-gv{height:220px}.jn-gi{font-size:12px;gap:6px 14px}
.jn-bi{padding:20px;min-height:0}.jn-card{padding:22px;margin-top:20px}.jn-card h4{font-size:22px}.jn-card p{font-size:15px}
.jn-sub h3{font-size:20px}.jn-sub p{font-size:15px}}
</style>'''

JN_JS = r'''<script>(function(){
var still=function(){return document.documentElement.classList.contains("a11y-still")||matchMedia("(prefers-reduced-motion: reduce)").matches};
function onView(el,fn,th){if(!el)return;var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.disconnect();fn()}})},{threshold:th||.35});io.observe(el)}
/* counters */
document.querySelectorAll(".jn-stats b[data-n]").forEach(function(b){var t=+b.dataset.n;if(still())return;b.textContent="0";onView(b,function(){var s=0;function f(ts){if(!s)s=ts;var p=Math.min(1,(ts-s)/900);b.textContent=Math.round(t*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)},.5)});
/* hero */
var hero=document.getElementById("jn-hero");if(hero){hero.querySelectorAll(".jn-logo .m").forEach(function(p,k){p.style.setProperty("--l",Math.ceil(p.getTotalLength()+2));p.style.setProperty("--k",k)});
if(!still())onView(hero,function(){hero.classList.add("go");setInterval(function(){if(still()||document.hidden)return;hero.classList.remove("go");void hero.offsetWidth;hero.classList.add("go")},5400)},.3)}
/* board */
var bd=document.getElementById("jn-board");if(bd){if(still())bd.classList.add("go");else{var bio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)bd.classList.add("go");else if(e.boundingClientRect.top>0)bd.classList.remove("go")})},{threshold:.3});bio.observe(bd)}}
/* information architecture */
var ia=document.getElementById("jn-ia");if(ia){var N=[["Home",-1,"home"],["Solutions",0,"l2"],["Industries",0,"l2"],["Partnerships",0,"l2"],["Insights",0,"l2"],["Company",0,"l2"],["Talent",1,"l3"],["Marketing",1,"l3"],["Tech",1,"l3"],["About",5,"l3"],["Our Work",5,"l3"]];
var wrap=ia.querySelector(".jn-ia-n"),svg=ia.querySelector(".jn-ia-l"),ns=N.map(function(n){var d=document.createElement("div");d.className="jn-in "+n[2];d.textContent=n[0];wrap.appendChild(d);return d});
var R=N.map(function(_,i){var x=Math.sin(i*9.13+1.7)*43758.5453;return x-Math.floor(x)});var T=[];
function pos(){var W=ia.clientWidth,H=ia.clientHeight,mob=W<700,P=[];ns.forEach(function(e){e.style.width=""});
if(!mob){var w=Math.min(170,W/5-24),cw=w*.86;ns.forEach(function(e,i){e.style.width=(i>5?cw:w)+"px"});P[0]=[W/2-w/2,H*.08];[1,2,3,4,5].forEach(function(n,k){P[n]=[(k+.5)*W/5-w/2,H*.36]});
[6,7,8].forEach(function(n,k){P[n]=[P[1][0]+w-cw,H*.36+64+k*50]});[9,10].forEach(function(n,k){P[n]=[P[5][0]+w-cw,H*.36+64+k*50]});
var d="",hx=P[0][0]+w/2,hy=P[0][1]+40,my=(hy+P[1][1])/2;[1,2,3,4,5].forEach(function(n){d+="M"+hx+" "+hy+"V"+my+"H"+(P[n][0]+w/2)+"V"+P[n][1]});
[[1,[6,7,8]],[5,[9,10]]].forEach(function(g){var px=P[g[0]][0]+(w-cw)/2,py=P[g[0]][1]+40;g[1].forEach(function(n){d+="M"+px+" "+py+"V"+(P[n][1]+20)+"H"+P[n][0]})});
svg.setAttribute("viewBox","0 0 "+W+" "+H);svg.innerHTML='<path pathLength="1" d="'+d+'"/>'}
else{var cw=(W-40-10)/2,y0=24;ns.forEach(function(e){e.style.width=cw+"px"});P[0]=[20,y0];ns[0].style.width=(W-40)+"px";[1,2,3,4,5].forEach(function(n,k){P[n]=[20+(k%2)*(cw+10),y0+50+Math.floor(k/2)*44]});[6,7,8,9,10].forEach(function(n,k){P[n]=[20+(k%2)*(cw+10),y0+50+3*44+20+Math.floor(k/2)*44]});svg.innerHTML="";ia.style.height=(P[10][1]+34+70)+"px"}
T=P;return P}
function scatter(){var W=ia.clientWidth,H=ia.clientHeight;ns.forEach(function(e,i){var w=e.offsetWidth;e.style.transform="translate("+(R[i]*(W-w-40)+20)+"px,"+(((R[(i+3)%11])*(H-80))+20)+"px) rotate("+((R[(i+5)%11]-.5)*14)+"deg)"})}
function settle(){ns.forEach(function(e,i){e.style.transitionDelay=(i*60)+"ms";e.style.transform="translate("+T[i][0]+"px,"+T[i][1]+"px)"});setTimeout(function(){ia.classList.add("done")},1100+ns.length*60)}
function run(){ia.classList.remove("done");pos();ns.forEach(function(e){e.style.transitionDelay="0ms"});if(still()){settle();ia.classList.add("done");return}scatter();setTimeout(settle,700)}
pos();scatter();if(still())run();else onView(ia,run,.4);ia.querySelector(".jn-replay").addEventListener("click",run);addEventListener("resize",function(){pos();ns.forEach(function(e,i){e.style.transitionDelay="0ms";e.style.transform="translate("+T[i][0]+"px,"+T[i][1]+"px)"})})}
/* palette */
var pal=document.getElementById("jn-pal");if(pal){pal.querySelectorAll(".jn-pr").forEach(function(r,k){r.querySelectorAll(".jn-c").forEach(function(c){c.style.setProperty("--r",k)})});if(still())pal.classList.add("go");else{var pio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)pal.classList.add("go");else if(e.boundingClientRect.top>0)pal.classList.remove("go")})},{threshold:.25});pio.observe(pal)}}
/* language toggles */
function lang(root,target,fadeEl){var bs=root.querySelectorAll(".jn-tg button");bs.forEach(function(b){b.addEventListener("click",function(){var l=b.dataset.l;if(b.getAttribute("aria-pressed")==="true")return;bs.forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});swap(l)})});
function swap(l){var f=fadeEl||target;if(still()){apply(l);return}f.style.setProperty("--dx",l==="ar"?"24px":"-24px");f.classList.add(fadeEl?"fade":"out");setTimeout(function(){apply(l);f.classList.remove(fadeEl?"fade":"out")},260)}
function apply(l){target.setAttribute("dir",l==="ar"?"rtl":"ltr");target.setAttribute("lang",l);target.querySelectorAll("[data-en]").forEach(function(e){e.textContent=e.dataset[l]})}
return function(l){bs.forEach(function(x){x.setAttribute("aria-pressed",x.dataset.l===l?"true":"false")});swap(l)}}
var tw=document.getElementById("jn-tw");if(tw){var PH=[["طوّر فريقك، وصِل لسوقك","Develop Your Team, Reach Your Market"],["المواهب والتسويق والتقنية","Talent, Marketing and Tech"],["جوين","JOIN"]],
BODY={ar:"برامج توظيف وتعلّم تساعد فريقك على النمو مع أعمالك.",en:"Hiring and learning programmes that help your people grow with your business."},BTN={ar:"اكتشف جوين للمواهب",en:"Explore JOIN Talent"},
META={ar:["Noto Kufi Arabic","Bold 40","RTL"],en:["Manrope","Bold 40","LTR"]},
twc=tw.querySelector(".jn-tw-c"),twt=tw.querySelector(".jn-tw-h .t"),tbs=tw.querySelectorAll(".jn-tg button"),tms=tw.querySelectorAll(".jn-tw-meta span"),twl="en",twi=0,twTm,twGo=false;
function twSet(l){twl=l;twc.setAttribute("dir",l==="ar"?"rtl":"ltr");twc.setAttribute("lang",l);tbs.forEach(function(b){b.setAttribute("aria-pressed",b.dataset.l===l?"true":"false")});META[l].forEach(function(v,k){tms[k].textContent=v});tw.querySelector(".jn-tw-b").textContent=BODY[l];tw.querySelector(".jn-tw-btn").textContent=BTN[l]}
function twType(txt,cb){var ch=Array.from(txt),n=0;(function st(){twt.textContent=ch.slice(0,n).join("");if(n++<ch.length)twTm=setTimeout(st,55+Math.random()*45);else cb()})()}
function twErase(cb){var ch=Array.from(twt.textContent),n=ch.length;tw.classList.remove("show");(function st(){twt.textContent=ch.slice(0,n).join("");if(n-->0)twTm=setTimeout(st,22);else cb()})()}
function twShow(l){clearTimeout(twTm);twErase(function(){twSet(l);twType(PH[twi][l==="ar"?0:1],function(){tw.classList.add("show");twTm=setTimeout(function(){if(l==="en")twi=(twi+1)%PH.length;twShow(l==="ar"?"en":"ar")},2600)})})}
tbs.forEach(function(b){b.addEventListener("click",function(){if(still()){twSet(b.dataset.l);twt.textContent=PH[twi][b.dataset.l==="ar"?0:1];return}if(b.dataset.l!==twl||!twGo){twGo=true;twShow(b.dataset.l)}})});
if(still()){tw.classList.add("show")}else{twt.textContent="";onView(tw,function(){twGo=true;twShow("ar")},.45)}}
/* buttons */
var bx=document.getElementById("jn-btns");if(bx){var ST2=["default","hover","active","focus","disabled"],bb=[].slice.call(bx.querySelectorAll(".jn-bcol .jn-b")),lg=[].slice.call(bx.querySelectorAll(".jn-leg span")),pill=bx.querySelector(".jn-leg i"),bi2=0,btm,held=false,seen=false;
function bset(el,st){ST2.forEach(function(x){el.classList.remove("is-"+x)});el.classList.add("is-"+st);var lab=el.parentNode.querySelector(".jn-bst");var n=st.charAt(0).toUpperCase()+st.slice(1);if(lab.textContent!==n)lab.innerHTML="<b>"+n+"</b>"}
function leg(st){lg.forEach(function(x){x.classList.toggle("on",x.dataset.s===st)});var o=lg.filter(function(x){return x.dataset.s===st})[0];if(o){pill.style.width=o.offsetWidth+"px";pill.style.transform="translateX("+o.offsetLeft+"px)"}}
function all(i){bi2=i;bb.forEach(function(e){bset(e,ST2[i])});leg(ST2[i])}
function tick(){clearTimeout(btm);if(still()||held||!seen)return;btm=setTimeout(function(){all((bi2+1)%5);tick()},1500)}
all(0);addEventListener("resize",function(){leg(ST2[bi2])});onView(bx,function(){seen=true;tick()},.4)}
/* grid */
var gr=document.getElementById("jn-grid");if(gr){var B=[[1440,12,120,24,104],[744,8,40,24,48],[440,8,24,16,48]],gtb=gr.querySelectorAll(".jn-gt button"),gf=gr.querySelector(".jn-gf"),gi=gr.querySelectorAll(".jn-gc i");
function setB(k){var b=B[k];gtb.forEach(function(t,j){t.setAttribute("aria-selected",j===k?"true":"false");t.tabIndex=j===k?0:-1});var vw=gr.querySelector(".jn-gv").clientWidth,fr=(vw<600?[1,.8,.62]:[1,.62,.38])[k],fw=fr*vw;gf.style.width=(fr*100)+"%";
gf.style.setProperty("--m",(b[2]/b[0]*100).toFixed(2)+"%");gf.parentElement.style.setProperty("--g",(b[3]/b[0]*100*1.4).toFixed(2)+"%");gr.querySelector(".jn-gc").style.gap=(b[3]/(b[0]-2*b[2])*100).toFixed(2)+"%";gi.forEach(function(c,j){c.classList.toggle("off",j>=b[1])});
["g1","g2","g3","g4","g5"].forEach(function(c,j){gr.querySelector(".jn-"+c).textContent=b[j]});
gf.classList.add("mv");clearTimeout(gr._lt);gr._lt=setTimeout(function(){["a1","a2","a3","a4","a5"].forEach(function(c,j){gr.querySelectorAll(".jn-an ."+c).forEach(function(e){e.textContent=b[j]})});
var cs=[].filter.call(gr.querySelectorAll(".jn-gc i"),function(i){return !i.classList.contains("off")}),fr=gf.getBoundingClientRect(),c0=cs[0].getBoundingClientRect(),c1=cs[1].getBoundingClientRect(),ag=gr.querySelector(".jn-an .ag");
ag.style.left=((c0.right+c1.left)/2-fr.left)+"px";ag.style.setProperty("--gw",Math.max(6,c1.left-c0.right)+"px");gf.classList.remove("mv")},still()?0:1450)}
var gk=0,gt2,gon=false;function gRun(k){gk=k;setB(k);var gb=gr.querySelector(".jn-gbar i");if(!gb){var w=document.createElement("div");w.className="jn-gbar";w.setAttribute("aria-hidden","true");w.innerHTML="<i></i>";gr.appendChild(w);gb=w.firstChild}gb.classList.remove("run");clearTimeout(gt2);if(still()||!gon)return;void gb.offsetWidth;gb.classList.add("run");gt2=setTimeout(function(){gRun((gk+1)%3)},5000)}
gr.addEventListener("mouseenter",function(){gon=false;gRun(gk)});gr.addEventListener("mouseleave",function(){gon=true;gRun(gk)});onView(gr,function(){gon=!gr.matches(":hover");gRun(0)},.4);
gtb.forEach(function(t,k){t.addEventListener("click",function(){gRun(k)});t.addEventListener("keydown",function(e){var d=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(d){e.preventDefault();var n=(k+d+3)%3;gRun(n);gtb[n].focus()}})});setB(0);addEventListener("resize",function(){var k=[].findIndex.call(gtb,function(t){return t.getAttribute("aria-selected")==="true"});setB(k)})}
})()</script>'''

JN_MORE_CSS_OLD='<style>'+'/* keep exploring */\n.jn-more{max-width:1200px;margin:var(--md,24px) auto var(--sec,144px);padding:0 20px;box-sizing:border-box}\n.jn-more h2{margin:0 0 var(--head,56px);font:800 40px/1.1 "Bricolage Grotesque",system-ui,sans-serif;color:#fff}.jn-more h2 em{font-style:normal;color:#D6F24E}\n.jn-mrow{display:flex;gap:24px;overflow-x:auto;margin:0 calc(50% - 50vw);padding:8px max(20px,calc(50vw - 600px)) 16px;scrollbar-width:none;cursor:grab;-webkit-overflow-scrolling:touch}.jn-mrow::-webkit-scrollbar{display:none}.jn-mrow.drag{cursor:grabbing}.jn-mrow.drag a{pointer-events:none}\n.jn-mc{flex:0 0 min(380px,78vw);text-decoration:none;color:#fff;display:flex;flex-direction:column;gap:6px}\n.jn-mc .im{display:block;aspect-ratio:1;border-radius:24px;padding:10px;box-sizing:border-box;background:#4026E8;transition:transform .3s}\n.jn-mc.lime .im{background:#D6F24E}\n.jn-mc img{width:100%;height:100%;object-fit:cover;border-radius:16px;display:block}\n.jn-mc:hover .im{transform:translateY(-4px)}.jn-mc:focus-visible{outline:2px solid #D6F24E;outline-offset:4px;border-radius:24px}\n.jn-mc b{margin-top:10px;font:700 18px "Bricolage Grotesque",system-ui,sans-serif}.jn-mc small{font-size:14px;color:rgba(255,255,255,.6)}\n@media (max-width:1199.98px){.jn-more h2{font-size:24px}.jn-mc{flex-basis:300px;padding:12px 12px 18px;gap:14px;border-radius:22px;box-shadow:6px 6px 0 #D6F24E}.jn-mc.lime{box-shadow:6px 6px 0 #4026E8}.jn-mc .im{border-radius:16px}.jn-mc b,.jn-mc i{font-size:17px}}\n'+'</style>'

JN_MORE_CSS='<style>'+'/* keep exploring */\n.jn-more{max-width:1200px;margin:var(--md,24px) auto var(--sec,144px);padding:0 20px;box-sizing:border-box}\n.jn-more h2{margin:0 0 var(--head,56px);font:800 40px/1.1 "Bricolage Grotesque",system-ui,sans-serif;color:#fff}.jn-more h2 em{font-style:normal;color:#D6F24E}\n.jn-mrow{display:flex;gap:24px;overflow-x:auto;margin:0 calc(50% - 50vw);padding:8px max(20px,calc(50vw - 600px)) 16px;scrollbar-width:none;cursor:grab;-webkit-overflow-scrolling:touch}.jn-mrow::-webkit-scrollbar{display:none}.jn-mrow.drag{cursor:grabbing}.jn-mrow.drag a{pointer-events:none}\n.jn-mc{flex:0 0 440px;box-sizing:border-box;display:flex;flex-direction:column;gap:20px;padding:16px 16px 24px;border-radius:28px;background:#4026E8;box-shadow:8px 8px 0 #D6F24E;text-decoration:none;color:#fff;margin:0 8px 8px 0;transition:transform .25s,box-shadow .25s}\n.jn-mc.lime{background:#D6F24E;box-shadow:8px 8px 0 #4026E8;color:#141314}\n.jn-mc .im{display:block;aspect-ratio:1;border-radius:24px;overflow:hidden}\n.jn-mc img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s cubic-bezier(.2,.7,.2,1)}\n.jn-mc:hover img{transform:scale(1.04)}\n.jn-mc .rw{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:0 8px}\n.jn-mc b{font:800 22px/1.2 "Bricolage Grotesque",system-ui,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n.jn-mc .tg{display:grid!important;grid-template-columns:1fr 1fr;gap:8px;padding:0 8px;margin-top:-4px}.jn-mc .tg span{display:flex;align-items:center;justify-content:center;height:34px;padding:0 10px;border:1.5px solid currentColor;border-radius:100px;font:600 14px "Bricolage Grotesque",system-ui,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.jn-mc .tg span:nth-child(3):last-child,.jn-mc .tg span:first-child:nth-last-child(2),.jn-mc .tg span:nth-child(2):last-child:not(:nth-child(3)){grid-column:span 2}.jn-mc .rw{justify-content:center;text-align:center}\n\n.jn-mc:focus-visible{outline:2px solid #fff;outline-offset:4px}\n@media (max-width:1199.98px){.jn-more h2{font-size:24px}.jn-mc{flex-basis:300px;padding:12px 12px 18px;gap:14px;border-radius:22px;box-shadow:6px 6px 0 #D6F24E}.jn-mc.lime{box-shadow:6px 6px 0 #4026E8}.jn-mc .im{border-radius:16px}.jn-mc b{font-size:17px}.jn-mc .tg span{height:30px;font-size:12px}}\n/* grid labels */\n.jn-an{position:absolute;inset:0;pointer-events:none;font:600 12px JManrope,sans-serif;color:#E6EDEC}\n.jn-an>span{position:absolute;transition:opacity .5s ease,transform .5s ease}\n.jn-gf.mv .jn-an>span{opacity:0}\n.jn-an b{font-weight:800;color:#D0FF71}\n.jn-an .aw{left:var(--m,8.3%);right:var(--m,8.3%);top:20px;height:16px;border-left:1px solid #D0FF71;border-right:1px solid #D0FF71;transition:left 1.4s cubic-bezier(.45,0,.2,1),right 1.4s cubic-bezier(.45,0,.2,1),opacity .5s}\n.jn-an .aw:before{content:"";position:absolute;left:0;right:0;top:50%;border-top:1px dashed rgba(208,255,113,.7)}\n.jn-an .aw em{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-style:normal;background:#0F1E1B;padding:0 10px;white-space:nowrap}\n.jn-an .am,.jn-an .amr{top:50%;width:var(--m,8.3%);display:flex;flex-direction:row;align-items:center;justify-content:center;gap:6px;white-space:nowrap;writing-mode:vertical-rl;transform:translateY(-50%) rotate(180deg);transition:width 1.4s cubic-bezier(.45,0,.2,1),opacity .5s;font-size:11px;color:rgba(255,255,255,.7)}\n.jn-an .am{left:0}.jn-an .amr{right:0}.jn-an .am b,.jn-an .amr b{font-size:14px}\n.jn-an .ac{left:50%;top:50%;transform:translate(-50%,-50%);background:#0F1E1B;border:1px solid rgba(208,255,113,.5);border-radius:100px;padding:6px 14px;white-space:nowrap;font-size:13px}\n.jn-an .ag{top:auto;bottom:56px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;font-size:11px;color:rgba(255,255,255,.7)}\n.jn-an .ag:after{content:"";width:var(--gw,24px);height:6px;border:1px solid #D0FF71;border-top:0;margin-top:3px}\n.jn-an .as{left:50%;bottom:18px;transform:translateX(-50%);width:max-content;max-width:90%;text-align:center;font-size:12px;color:rgba(255,255,255,.7)}\n@media (max-width:1199.98px){.jn-gv{height:380px}.jn-an{font-size:10px}.jn-an .ac{font-size:11px;padding:4px 10px}.jn-an .am span,.jn-an .am,.jn-an .amr{font-size:9px}.jn-an .am b,.jn-an .amr b{font-size:11px}.jn-an .as{font-size:10px}}\n@media (max-width:699.98px){.jn-sw .jn-c:not(:nth-child(1)):not(:nth-child(4)):not(:nth-child(6)):not(:nth-child(8)):not(:nth-child(10)){display:none}.jn-sw .jn-c small{display:none}.jn-pal{gap:14px!important}.jn-pr{gap:6px!important}.jn-gw{grid-template-columns:repeat(3,1fr)!important}.jn-gw .jn-c:nth-child(3),.jn-gw .jn-c:nth-child(4){display:none}.jn-gw .jn-c small{display:none}.jn-gc2:last-child{grid-column:auto!important}}\n@media (max-width:699.98px){.jn-bcol .jn-bst{display:none}.jn-bcol{justify-content:space-between}.jn-bk{width:auto!important}.jn-bcol .jn-b{width:150px;justify-content:center}.jn-leg{width:100%!important;box-sizing:border-box;gap:0!important}.jn-leg span{flex:1;text-align:center;padding:7px 0!important;font-size:11px!important}}\n/* live row */\n.hz .jn-stats{grid-template-columns:repeat(3,1fr)!important}\n.jn-livec{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:16px;padding:24px 28px;border:1px solid rgba(255,255,255,.14);border-radius:24px;background:#1a191a;text-decoration:none;color:#fff;transition:border-color .25s}\n.jn-livec:hover{border-color:rgba(214,242,78,.6)}.jn-livec:focus-visible{outline:2px solid #D6F24E;outline-offset:4px}\n.jn-live{display:flex;align-items:center;gap:14px;font:800 28px/1.2 "Bricolage Grotesque",system-ui,sans-serif;color:#fff}\n.jn-dot{width:12px;height:12px;border-radius:50%;background:#D6F24E;flex:none;animation:jnLive 1.6s ease-in-out infinite}\n@keyframes jnLive{0%,100%{opacity:1;box-shadow:0 0 0 0 rgba(214,242,78,.5)}50%{opacity:.6;box-shadow:0 0 0 8px rgba(214,242,78,0)}}\n.jn-visit{flex:none;display:inline-flex;align-items:center;height:48px;padding:0 24px;border-radius:100px;background:#D6F24E;color:#141314;font:700 16px "Bricolage Grotesque",system-ui,sans-serif;white-space:nowrap;box-shadow:3px 3px 0 #4026E8;transition:transform .2s,box-shadow .2s}\n.jn-livec:hover .jn-visit{transform:translate(-2px,-2px);box-shadow:5px 5px 0 #4026E8}\n@media (max-width:1199.98px){.jn-livec{padding:18px 20px;border-radius:20px;margin-top:12px}.jn-live{font-size:22px;gap:10px}.jn-visit{height:42px;padding:0 18px;font-size:14px}}\n@media (max-width:699.98px){.hz .jn-stats{gap:8px!important}.hz .jn-stats>div{padding:14px!important;border-radius:16px!important}.hz .jn-stats b{font-size:30px!important;margin-bottom:8px!important}.hz .jn-stats span{font-size:12px!important;line-height:1.35}.jn-live{font-size:18px}.jn-visit{height:38px;padding:0 14px;font-size:13px}}\n@media (max-width:359.98px){.jn-livec{flex-direction:column;align-items:flex-start}}\n'+'</style>'+'<script>'+'(function(){document.querySelectorAll(".jn-mrow").forEach(function(r){var kids=[].slice.call(r.children);kids.forEach(function(k){var c=k.cloneNode(true);c.setAttribute("aria-hidden","true");c.tabIndex=-1;r.appendChild(c)});\nvar still=function(){return document.documentElement.classList.contains("a11y-still")||matchMedia("(prefers-reduced-motion: reduce)").matches},hold=false,pos=0,last=0,dn=false,sx=0,sl=0,moved=0;\nfunction half(){return r.scrollWidth/2}\nfunction step(t){var dt=last?Math.min(48,t-last):16;last=t;if(!hold&&!dn&&!still()){pos+=dt*.04;if(pos>=half())pos-=half();r.scrollLeft=pos}else{pos=r.scrollLeft;if(pos>=half())pos-=half(),r.scrollLeft=pos}requestAnimationFrame(step)}\nr.addEventListener("mouseenter",function(){hold=true});r.addEventListener("mouseleave",function(){hold=false;dn=false;r.classList.remove("drag")});\nr.addEventListener("focusin",function(){hold=true});r.addEventListener("focusout",function(){hold=false});\nr.addEventListener("touchstart",function(){hold=true},{passive:true});r.addEventListener("touchend",function(){setTimeout(function(){hold=false},1500)});\nr.addEventListener("pointerdown",function(e){if(e.pointerType!=="mouse")return;dn=true;moved=0;sx=e.clientX;sl=r.scrollLeft});\naddEventListener("pointermove",function(e){if(!dn)return;var d=e.clientX-sx;if(Math.abs(d)>4){moved=1;r.classList.add("drag")}var v=sl-d;if(v<0)v+=half();if(v>=half())v-=half();r.scrollLeft=v});\naddEventListener("pointerup",function(){if(!dn)return;dn=false;setTimeout(function(){r.classList.remove("drag")},0)});\nr.addEventListener("click",function(e){if(moved){e.preventDefault();e.stopPropagation();moved=0}},true);\nr.addEventListener("dragstart",function(e){e.preventDefault()});\nrequestAnimationFrame(step)})})();'+'</script>'

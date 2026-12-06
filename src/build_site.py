#!/usr/bin/env python3
"""Generate the slide-style website into /workspace/concierge-site (run from anywhere)."""
import os, json, html
ROOT = '/workspace/concierge-site'
SITE = 'https://288676788queen-afk.github.io'
WA = 'https://wa.me/8619864078328'
EMAIL = 'queenli0901@outlook.com'
DISC = 'Professional travel, business and medical-visit assistance only. No dating or personal companionship services.'

SLIDES = [  # slug, menu label, short label
    ('', 'Home', 'Home'),
    ('about', 'About me', 'About'),
    ('travel', 'Travel reception', 'Travel'),
    ('chimelong', 'Chimelong attractions', 'Chimelong'),
    ('medical', 'Medical visits', 'Medical'),
    ('food', 'Cantonese morning tea', 'Yum cha'),
    ('business', 'Business & sourcing', 'Business'),
    ('cities', 'Three cities', 'Cities'),
    ('how-it-works', 'How it works', 'How it works'),
    ('pricing', 'Pricing & FAQ', 'Pricing'),
    ('contact', 'Contact', 'Contact'),
]
def url(slug): return '/' if slug == '' else f'/{slug}/'

CREDITS = ('Photos from Wikimedia Commons, resized and compressed for web: '
 '<a href="https://commons.wikimedia.org/wiki/File:Overlook_Hong_Kong_Island_north_coast,_Victoria_Harbour_and_Kowloon_from_middle_section_of_Lugard_Road_at_daytime_(enlarged_version_and_better_contrast,_revised).jpg">Victoria Harbour in daylight from Lugard Road by Exploringlife</a> (CC BY-SA 4.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:On_Victoria_Harbour._Hong_Kong._(29698588556).jpg">Star Ferry on Victoria Harbour by Bernard Spragg</a> (CC0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Skyline_and_Victoria_Harbour_at_dusk,_view_from_Victoria_Peak,_Hong_Kong,_China_-_%E9%A6%99%E6%B8%AF%EF%BC%8C%E4%B8%AD%E5%9B%BD_(16215094838).jpg">Victoria Harbour at dusk from the Peak by Romain Pontida</a> (CC BY-SA 2.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Canton_Tower_at_Night_20230722.jpg">Canton Tower by Tim Wu</a> (CC BY-SA 4.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Night_of_Civic_Center_Shenzhen_from_Lianhua_Mountain.jpg">Shenzhen Civic Center by Sparktour</a> (CC BY-SA 4.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Dim_Sum_Breakfast.jpg">Dim sum steamer table by afterdog</a> (CC0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Ha_Gow_(Cantonese_Shrimp_Dumplings).jpeg">Har gow by ZhengZhou</a> (CC BY-SA 4.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:04_Siu_Mai_-_East_Harbor_Seafood_Palace.jpg">Siu mai by jasonlam</a> (CC BY-SA 2.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:07_Char_Siu_Bao_-_Steamed_Pork_Buns_-_East_Harbor_Seafood_Palace.jpg">Char siu bao by jasonlam</a> (CC BY-SA 2.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:A_Rice_noodles_roll_from_Fat_Kee_Congee_and_Rice_Noodle_Rolls.jpg">Cheung fun by Peachyeung316</a> (CC BY-SA 4.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Two_Egg_Tarts_CC_02_HK.jpg">Egg tarts by CCheungimm</a> (CC BY-SA 3.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Simple_one_person_of_Yum_Cha_in_the_Chinese_Restaurant_at_Tsuen_Wan.jpg">Morning-tea teapot by Peachyeung316</a> (CC BY-SA 4.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Star_ferry_Day_star.jpg">Star Ferry pier by Thehistorianisaac</a> (CC0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Aerial_View,_Canton_Fair_Complex_20230701-A.jpg">Canton Fair Complex aerial view by Tim Wu</a> (CC BY-SA 4.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:2023_Stetoskop.jpg">Stethoscope still life by Jacek Halicki</a> (CC BY-SA 4.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:Asian_Elephant_at_Chimelong_Safari_Park,_Guangzhou.jpg">Asian elephant at Chimelong Safari Park by Haiqal08</a> (CC BY-SA 4.0) · '
 '<a href="https://commons.wikimedia.org/wiki/File:2025_Chimelong_International_Circus_06.jpg">Chimelong International Circus by Renek78</a> (CC0). '
 'Each photograph is used under the licence named beside it.')

def esc(s): return html.escape(s, quote=True)

def picture(name, alt, cls='', eager=False, w=1600, h=900, pos=None):
    style = f' style="object-position:{pos}"' if pos else ''
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><source srcset="/img/{name}.webp" type="image/webp">'
            f'<img src="/img/{name}.jpg" alt="{esc(alt)}" width="{w}" height="{h}" {load}{style}></picture>')

def head(title, desc, slug, og_img, extra_ld=''):
    canon = SITE + url(slug)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0d6e56">
<!-- Google Search Console HTML-tag verification: replace the line below with the tag Google gives you -->
<!-- <meta name="google-site-verification" content="PASTE_CODE_HERE"> -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="Queen Li – Local Guide &amp; Interpreter">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230b1020'/%3E%3Ctext x='32' y='43' font-family='Georgia,serif' font-size='34' text-anchor='middle' fill='%23c9a45c'%3EQ%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="/style.css">
<script>document.documentElement.classList.add('js')</script>
{extra_ld}</head>
'''

def header():
    links = ''.join(f'<a href="{url(s)}">{esc(l)}</a>' for s, l, _ in SLIDES)
    return f'''<header class="nav">
  <a class="brand" href="/" aria-label="Queen Li – home"><span class="mark">Q</span><span class="brand-t">Queen Li</span></a>
  <div class="nav-r">
    <a class="btn btn-sm btn-wa" href="{WA}">WhatsApp</a>
    <details class="menu"><summary aria-label="Menu"><span></span><span></span><span></span></summary>
      <nav class="menu-panel" aria-label="All slides">{links}</nav></details>
  </div>
</header>
'''

def slidebar(i):
    n = len(SLIDES)
    prev_s, nxt_s = SLIDES[(i - 1) % n], SLIDES[(i + 1) % n]
    dots = ''.join(f'<a href="{url(s)}" class="dot{" on" if k == i else ""}" aria-label="{esc(l)}"{" aria-current=\"page\"" if k == i else ""}></a>' for k, (s, l, _) in enumerate(SLIDES))
    return f'''<div class="slidebar">
  <a class="sb-prev" href="{url(prev_s[0])}" rel="prev"><span>←</span> {esc(prev_s[2])}</a>
  <div class="dots">{dots}</div>
  <a class="sb-next" href="{url(nxt_s[0])}" rel="next">Next: {esc(nxt_s[2])} <span>→</span></a>
</div>'''

RATE = '<p class="rate-badge"><a href="/pricing/">US$288 / day · approx. 8 hours</a></p>'

def ctas(extra=''):
    return f'<div class="cta"><a class="btn btn-wa" href="{WA}">Message me on WhatsApp</a>{extra}</div>'

def bullets(items):
    return '<ul class="bullets">' + ''.join(
        f'<li><span class="bn">{k+1:02d}</span><div><b>{esc(a)}</b><span>{esc(b)}</span></div></li>' for k, (a, b) in enumerate(items)) + '</ul>'

def footer():
    return f'''<footer>
  <p class="fname">Queen Li · Local guide, interpreter &amp; business assistant</p>
  <p class="fname2">Guangzhou · Shenzhen · Hong Kong</p>
  <p class="small"><strong>{DISC}</strong> An independent service – not a travel agency, medical provider or legal adviser.</p>
  <p class="small"><a href="{WA}">WhatsApp +86 198 6407 8328</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <p class="small credits">{CREDITS}</p>
</footer>
'''

JS = '''<script>
(function(){
  var b=document.body,p=b.dataset.prev,n=b.dataset.next,x=null,y=null;
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.add('ready');
  window.addEventListener('pageshow',function(e){if(e.persisted){document.documentElement.classList.add('ready');document.documentElement.classList.remove('leaving');}});
  document.addEventListener('keydown',function(e){if(e.altKey||e.ctrlKey||e.metaKey)return;
    if(e.key==='ArrowRight'&&n)go(n);if(e.key==='ArrowLeft'&&p)go(p);});
  document.addEventListener('touchstart',function(e){var s=e.target.closest&&e.target.closest('.slide');if(!s||e.target.closest('.menu')||e.target.closest('a')){x=null;return;}x=e.touches[0].clientX;y=e.touches[0].clientY;},{passive:true});
  document.addEventListener('touchend',function(e){if(x===null)return;var dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;x=null;
    if(Math.abs(dx)>80&&Math.abs(dx)>2*Math.abs(dy)){if(dx<0&&n)go(n);else if(dx>0&&p)go(p);}},{passive:true});
  document.addEventListener('click',function(e){
    var m=document.querySelector('.menu');if(m&&m.open&&!e.target.closest('.menu'))m.open=false;
    var a=e.target.closest('a');if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||a.target==='_blank')return;
    var href=a.getAttribute('href');if(!href||href.charAt(0)==='#'||href.indexOf('mailto:')===0||href.indexOf('tel:')===0)return;
    if(href.indexOf('wa.me')!==-1||href.indexOf('http')===0&&href.indexOf(location.host)===-1)return;
    if(a.origin&&a.origin!==location.origin)return;
    go(a.href);e.preventDefault();
  });
  function go(href){
    if(reduce){location.href=href;return;}
    document.documentElement.classList.remove('ready');
    document.documentElement.classList.add('leaving');
    setTimeout(function(){location.href=href;},280);
  }
  if(!reduce){
    var els=document.querySelectorAll('.slide-inner > *:not(.slidebar), .below .wrap > *');
    els.forEach(function(el,i){el.classList.add('reveal');el.style.transitionDelay=(Math.min(i,8)*70)+'ms';});
    var io=new IntersectionObserver(function(ents){ents.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}});},{threshold:0.08,rootMargin:'0px 0px -6% 0px'});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el);});
  }
})();
</script>'''


def slide(i, kind, bg, bg_alt, pos, shade, inner, hint=True, bg_html=None):
    """Full-screen slide wrapper. inner = html inside .slide-inner"""
    n = len(SLIDES)
    prev_u = url(SLIDES[(i - 1) % n][0]); next_u = url(SLIDES[(i + 1) % n][0])
    if bg_html is not None:
        bgpic = bg_html
    else:
        bgpic = picture(bg, bg_alt, eager=True, pos=pos, w=1600, h=900) if bg else ''
    return f'''<section class="slide {kind} {shade}" aria-label="Slide {i+1} of {n}">
  <div class="slide-bg">{bgpic}</div><div class="slide-shade"></div>
  <div class="slide-inner">
    <p class="count"><b>{i+1:02d}</b> / {n:02d}</p>
    {RATE if i else ''}
{inner}
    {slidebar(i)}
  </div>
</section>
'''

def page(i, title, desc, og_img, slide_html, below_html='', ld='', bg_name=None):
    slug = SLIDES[i][0]; n = len(SLIDES)
    prev_u = url(SLIDES[(i - 1) % n][0]); next_u = url(SLIDES[(i + 1) % n][0])
    crumb = ''
    if slug:
        crumb = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": SLIDES[i][1], "item": SITE + url(slug)}]}) + '</script>\n'
    out = head(title, desc, slug, og_img, ld + crumb)
    out += f'<body data-prev="{prev_u}" data-next="{next_u}">\n' + header() + '<main>\n' + slide_html + below_html + '</main>\n' + footer() + '<a class="wa-float" href="' + WA + '" aria-label="Chat on WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H10l-5 4v-4H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/></svg></a>\n' + JS + '\n</body>\n</html>\n'
    d = os.path.join(ROOT, slug) if slug else ROOT
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)

def below(title, inner, cls=''):
    return f'<section class="below {cls}"><div class="wrap">{inner}</div></section>\n'

def note(txt): return f'<p class="note">{txt}</p>'

LD_HOME = '<script type="application/ld+json">' + json.dumps({
  "@context": "https://schema.org", "@type": "ProfessionalService",
  "name": "Queen Li – Local Guide, Interpreter & Business Assistant",
  "url": SITE + "/", "image": SITE + "/img/og.jpg",
  "description": "China travel and hospital visit assistance in Guangzhou, Shenzhen and Hong Kong: sightseeing, China medical travel support for registration, appointments and interpreting only (no medical treatment), and help finding factories and suppliers in China.",
  "serviceType": ["China travel guide", "China hospital visit assistance", "China medical travel support (registration, appointments and interpreting only)", "Local guide in Guangzhou, Shenzhen and Hong Kong", "Guangzhou hospital appointment assistance", "Shenzhen hospital appointment assistance", "Hong Kong hospital appointment assistance", "Sourcing and factory visit assistance in China", "English, Cantonese and Mandarin interpreting"],
  "keywords": "China hospital, China travel, China medical travel, hospital in China for foreigners, Guangzhou hospital, Shenzhen hospital appointment, Hong Kong hospital appointment, international patients, China travel guide, find factories in China, find suppliers in China, interpreter",
  "founder": {"@type": "Person", "name": "Queen Li"}, "email": "mailto:" + EMAIL, "telephone": "+86 198 6407 8328",
  "knowsLanguage": ["yue", "zh", "en"],
  "areaServed": [{"@type": "City", "name": "Guangzhou"}, {"@type": "City", "name": "Shenzhen"}, {"@type": "AdministrativeArea", "name": "Hong Kong"}, {"@type": "AdministrativeArea", "name": "Guangdong"}],
  "priceRange": "US$288 per day",
  "makesOffer": {"@type": "Offer", "name": "Full-day local guide and interpreter service (up to about 8 hours)", "price": "288", "priceCurrency": "USD", "url": SITE + "/pricing/"}
}, ensure_ascii=False) + '</script>\n'

# ---------- 1 Home / cover
chips = ''.join(f'<a class="chip" href="{url(s)}">{esc(l)}</a>' for s, l, _ in SLIDES if s in ('travel','chimelong','medical','food','business','pricing'))
inner = f'''    <p class="eyebrow">China travel guide &nbsp;·&nbsp; Medical visits &nbsp;·&nbsp; Sourcing</p>
    <p class="rate-badge cover-rate"><a href="/pricing/">US$288 / day · approx. 8 hours</a></p>
    <h1>China travel and hospital visit assistance in Guangzhou, Shenzhen &amp; Hong&nbsp;Kong</h1>
    <p class="lead">Local guide &nbsp;·&nbsp; Interpreter &nbsp;·&nbsp; Business assistant</p>
    <p class="langs">Native Cantonese · Fluent Mandarin · Professional English</p>
    <div class="cta">
      <a class="btn" href="/food/">Cantonese Morning Tea</a>
      <a class="btn btn-wa" href="{WA}">WhatsApp</a>
      <a class="btn btn-ghost" href="/about/">Begin the introduction</a>
    </div>
    <div class="chips" aria-label="Jump to a slide">{chips}</div>'''
hero_bg = (
    '<div class="hero-slides" aria-hidden="true">'
    + '<div class="hs">' + picture('hk-harbour-day', "China travel: Victoria Harbour and the Hong Kong and Kowloon skylines in daylight, seen from Lugard Road on Victoria Peak", eager=True, pos='50% 40%', w=1800, h=1350) + '</div>'
    + '<div class="hs">' + picture('hk-harbour-ferry', "China travel: the Star Ferry crossing Victoria Harbour in Hong Kong in daylight, with the skyline behind", eager=True, pos='50% center', w=1800, h=1230) + '</div>'
    + '<div class="hs">' + picture('hk-harbour-dusk', "China travel: Victoria Harbour and the Hong Kong skyline at blue hour, seen from Victoria Peak", eager=True, pos='50% 45%', w=1800, h=906) + '</div>'
    + '</div>'
    + '<p class="hero-caps" aria-hidden="true"><span>Victoria Harbour · daylight</span><span>Star Ferry on the harbour</span><span>Victoria Harbour · dusk</span></p>'
)
s = slide(0, 'cover', None, '', None, 'shade-cover', inner, bg_html=hero_bg)
b = below('', f'''<p class="eyebrow dark">Welcome</p><h2>China travel, hospital visits and China medical travel support</h2>
<p class="big">I am a born-and-raised Cantonese from Guangdong and work as a local guide, interpreter and business assistant for overseas visitors.</p>
<p class="sub">I assist with China travel in Guangzhou, Shenzhen and Hong Kong; with hospital visits, including China medical travel support limited to registration, appointments, accompaniment and interpreting — I provide no medical treatment; and with finding factories and suppliers in China. Browse the pages in order, or go directly to the service you need.</p>
<div class="tiles">''' + ''.join(
    f'<a class="tile" href="{url(sl)}"><span>{k+1:02d}</span><b>{esc(lb)}</b></a>' for k, (sl, lb, _) in enumerate(SLIDES) if sl) + '</div>')
page(0, 'China Hospital & Travel Guide | Guangzhou, Shenzhen, Hong Kong',
     'China travel and hospital visit assistance in Guangzhou, Shenzhen and Hong Kong, including China medical travel support for registration, appointments and interpreting only — no medical treatment is provided. Sightseeing, factory and supplier visits. US$288 per day.',
     'og.jpg', s, b, LD_HOME)

# ---------- 2 About
inner = f'''    <p class="eyebrow">About me</p>
    <h1>Born and raised in Guangdong.</h1>
    <p class="lead serif-i">Local knowledge you can rely on.</p>
    <p class="text">I know Guangzhou, Shenzhen and Hong Kong inside out – the streets, the transport, the food, the hospitals, the markets and the factory areas – so that you can travel with ease and accomplish what you came to do.</p>
    <div class="chips static"><span class="chip">Streets</span><span class="chip">Transport</span><span class="chip">Food</span><span class="chip">Hospitals</span><span class="chip">Markets</span><span class="chip">Factory areas</span></div>
    <div class="langcards"><div><b>Native</b><span>Cantonese</span></div><div><b>Fluent</b><span>Mandarin</span></div><div><b>Professional</b><span>English</span></div></div>
    {ctas()}'''
s = slide(1, 'std', 'guangzhou', 'Canton Tower and the Zhujiang New Town skyline in Guangzhou at night, beside the Pearl River', '50% center', 'shade-left', inner)
page(1, 'About Queen Li | Born-and-Raised Cantonese Local Guide in Guangzhou, Shenzhen & Hong Kong',
     'Queen Li is a born-and-raised Cantonese from Guangdong who knows Guangzhou, Shenzhen and Hong Kong inside out. Native Cantonese, fluent Mandarin, professional English.',
     'guangzhou.jpg', s)

# ---------- 3 Travel
inner = f'''    <p class="eyebrow">Service &nbsp;·&nbsp; Travel reception</p>
    <h1>China travel with a local guide in Guangzhou, Shenzhen &amp; Hong&nbsp;Kong</h1>
    <p class="lead">I receive visitors, arrange sightseeing and assist with local transport, in Cantonese, Mandarin and English.</p>
    {bullets([("Meeting you on arrival","At the airport, station or your hotel"),
              ("Sightseeing plans","Sensible routes and the places worth your time"),
              ("Transport","Metro, trains, taxis and cross-border travel"),
              ("Local advice","Customs, dining and practical matters")])}
    {ctas('<a class="btn btn-ghost" href="/chimelong/">Chimelong parks →</a>')}'''
s = slide(2, 'std', 'hk-harbour-ferry', "China travel in Hong Kong: the Star Ferry crossing Victoria Harbour in daylight, with the skyline behind", '50% center', 'shade-bottom', inner)
b = below('', '''<p class="eyebrow dark">Ideas for your days</p><h2>Places we can include</h2>
<p class="sub">These are examples only. The programme is arranged around your interests and available time.</p>
<div class="three">
<div><h3>Guangzhou</h3><ul><li>Canton Tower &amp; Zhujiang New Town</li><li>Shamian Island</li><li>Chen Clan Ancestral Hall</li><li>Yuexiu Park</li><li><a href="/chimelong/">Chimelong Safari Park &amp; International Circus</a></li></ul></div>
<div><h3>Shenzhen</h3><ul><li>Civic Center &amp; Futian</li><li>Shenzhen Bay</li><li>Dafen Oil Painting Village</li></ul></div>
<div><h3>Hong Kong</h3><ul><li>Victoria Peak</li><li>Star Ferry &amp; Victoria Harbour</li><li>Tian Tan Buddha, Lantau</li></ul></div>
</div>''' + note('Transport, tickets, meals and entry fees are paid separately. See <a href="/pricing/">Pricing</a>.'))
page(2, 'China Travel Guide: Local Guide & Sightseeing in Guangzhou, Shenzhen and Hong Kong | Queen Li',
     'Plan China travel with a Cantonese local guide: reception on arrival, sightseeing, transport assistance and local advice in Guangzhou, Shenzhen and Hong Kong. US$288 per day.',
     'hk-harbour-ferry.jpg', s, b)


# ---------- Chimelong (inserted after Travel)
inner = f'''    <p class="eyebrow">Guangzhou &nbsp;·&nbsp; Chimelong attractions</p>
    <h1>Chimelong Safari Park &amp; International Circus</h1>
    <p class="lead">Two well-known attractions in Guangzhou's Panyu district. I can assist with ticket booking and accompany you on the day.</p>
    {bullets([("Chimelong Safari Park 长隆野生动物世界","A large wildlife park in Guangzhou's Panyu district"),
              ("Chimelong International Circus 长隆国际大马戏","A large-scale circus performance at Chimelong Resort"),
              ("Ticket booking","I can assist with booking; prices are set by Chimelong and checked together with you"),
              ("Accompaniment","Travel to the park, orientation and interpreting on the day")])}
    {ctas('<a class="btn btn-ghost" href="#more">More details ↓</a>')}'''
s = slide(3, 'std', 'chimelong-safari', 'An Asian elephant standing in the shade at Chimelong Safari Park in Guangzhou, with trees behind', '40% center', 'shade-bottom', inner)
b = below('', '''<p class="eyebrow dark" id="more">Plan your visit</p><h2>A day at Chimelong</h2>
<div class="two">
<div><h3>Chimelong Safari Park 长隆野生动物世界</h3><p>A wildlife park in Panyu, Guangzhou, where you can see animals from around the world. The site is extensive; a full day and comfortable footwear are recommended.</p></div>
<div><h3>Chimelong International Circus 长隆国际大马戏</h3><p>A large-scale circus performance with acrobats, lighting and music, held at Chimelong Resort. Showtimes vary; I will confirm them with you in advance.</p>
<div class="shot">''' + picture('chimelong-circus', 'The stage at the Chimelong International Circus lit up with lights and fountains while the audience watches', w=1400, h=788) + '''</div></div>
</div>
<p class="sub">Chimelong Resort is served by Hanxi Changlong metro station in Panyu. I can plan the route with you and meet you there.</p>''' + note('Ticket prices, opening hours and showtimes are set by Chimelong and can change – I assist you in checking current information and booking, and can accompany you if you wish. Tickets, transport and meals are paid separately. See <a href="/pricing/">Pricing</a>. Not affiliated with Chimelong.'))
page(3, 'Chimelong Safari Park & Chimelong International Circus, Guangzhou | Ticket Booking Assistance | Queen Li',
     'Visiting Chimelong Safari Park (长隆野生动物世界) and Chimelong International Circus (长隆国际大马戏) in Guangzhou? A local guide can assist with ticket booking, travel to Panyu and interpreting.',
     'chimelong-safari.jpg', s, b)

# ---------- 4 Medical
inner = f'''    <p class="eyebrow">Service &nbsp;·&nbsp; Medical visit assistance</p>
    <h1>Hospital visits in China for international patients</h1>
    <p class="lead">China medical travel support at a Guangzhou hospital, a Shenzhen hospital appointment or a Hong Kong hospital appointment: I accompany you to register, see the doctor and interpret. I assist with registration, appointments and interpreting only, and provide no medical treatment.</p>
    {bullets([("Accompaniment","To the hospital or clinic, in all three cities"),
              ("Registration &amp; appointments".replace('&amp;','&'),"Arranged with you from start to finish"),
              ("Talking with doctors","Interpreting between English, Cantonese and Mandarin"),
              ("Hospitals used to international patients","25 officially designated in Guangdong, 17 in Guangzhou")])}
    <p class="note on-slide">China medical travel support is limited to registration, appointments, accompaniment and interpreting. I am not a doctor, I provide no medical treatment, and I do not give medical advice.</p>
    {ctas('<a class="btn btn-ghost" href="#more">How it works ↓</a>')}'''
s = slide(4, 'std medical-bg', 'medical', 'Stethoscope on a plain background, illustrating hospital visit assistance in China for international patients. No hospital is shown or implied.', '50% center', 'medical-bg', inner)
b = below('', '''<p class="eyebrow dark" id="more">What to expect</p><h2>A hospital appointment in China, step by step</h2>
<ol class="steps">
<li><span>1</span><h3>Tell me what you need</h3><p>The city, when you would like to go, and the hospital or department if you know it. I will help you find a suitable hospital or international clinic.</p></li>
<li><span>2</span><h3>Registration &amp; appointment</h3><p>I arrange registration and booking with you, so that you do not need to manage the registration counter alone.</p></li>
<li><span>3</span><h3>See the doctor</h3><p>I accompany you and interpret between English, Cantonese and Mandarin during the consultation and any tests.</p></li>
</ol>
<div class="facts-box"><h3>Good to know</h3>
<ul><li>Guangdong's health authorities have officially designated <b>25 hospitals</b> as pilot providers of international medical services, <b>17 of them in Guangzhou</b> (<a href="https://www.gd.gov.cn/zwgk/zdlyxxgkzl/ylws/content/post_4875453.html">Guangdong government, March 2026</a>; <a href="https://www.gz.gov.cn/guangzhouinternational/home/citynews/content/post_10837085.html">Guangzhou government</a>). Hong Kong also has well-established hospitals and clinics used to international patients.</li>
<li>At the pilot hospitals, international medical services are for self-paying patients or those with international commercial insurance (Guangdong government). Hospital fees are paid by you directly to the hospital.</li>
<li>Emergency: call <b>120</b> (ambulance, mainland China) or <b>999</b> (Hong Kong).</li></ul></div>''' + note('China medical travel support covers registration, appointments, accompaniment and interpreting only. I provide no medical treatment and do not give medical advice. All medical decisions are between you and your doctor.'))
page(4, 'China Medical Travel & Hospital Visits | Guangzhou, Shenzhen, Hong Kong',
     'China medical travel and hospital visit assistance for international patients: Guangzhou, Shenzhen and Hong Kong hospital registration, appointments, accompaniment and interpreting only. No medical treatment is provided, and this is not medical advice.',
     'medical.jpg', s, b)

# ---------- 5 Food
inner = f'''    <p class="eyebrow">Service &nbsp;·&nbsp; Cantonese morning tea</p>
    <h1>Cantonese morning tea (yum cha) in Guangzhou &amp; Hong&nbsp;Kong</h1>
    <p class="lead">Yum cha (飲茶) is the traditional Cantonese morning tea meal. I will accompany you to an authentic restaurant, assist with ordering and explain each dish.</p>
    {bullets([("Har gow 蝦餃","Shrimp dumplings with a thin, translucent wrapper"),
              ("Siu mai 燒賣","Open-topped pork and shrimp dumplings"),
              ("Char siu bao 叉燒包","Steamed buns filled with barbecue pork"),
              ("Cheung fun 腸粉","Steamed rice noodle rolls"),
              ("Egg tarts 蛋撻","Crisp pastry with a smooth egg custard"),
              ("Tea 茶","Pu-erh, oolong or jasmine, refilled throughout")])}
    {ctas('<a class="btn btn-ghost" href="#etiquette">Tea etiquette ↓</a>')}'''
s = slide(5, 'std', 'yumcha', 'Cantonese morning tea (yum cha): a table of bamboo steamer baskets with dim sum', '50% 28%', 'food-bg', inner)
b = below('', f'''<p class="eyebrow dark" id="menu">The table</p>
<h2>A formal introduction to yum cha</h2>
<p class="big">Yum cha is how Guangdong starts the day: a pot of tea, small plates to share, and unhurried conversation. Dishes arrive throughout the meal. I will help you choose, order and understand what is served.</p>
<div class="dishes">
<div>{picture('dish-hargow', 'Har gow: shrimp dumplings in a thin, translucent wrapper, arranged in a bamboo steamer', w=800, h=600)}<h3>Har gow 蝦餃</h3><p>Shrimp dumplings in a thin, translucent wheat-starch wrapper. A classic test of a kitchen\'s skill.</p></div>
<div>{picture('dish-siumai', 'Siu mai: open-topped pork and shrimp dumplings in a bamboo steamer', w=640, h=480)}<h3>Siu mai 燒賣</h3><p>Open-topped dumplings of minced pork and shrimp, often finished with a small piece of roe or carrot.</p></div>
<div>{picture('dish-charsiubao', 'Char siu bao: steamed buns filled with Cantonese barbecue pork, in a bamboo steamer', w=640, h=480)}<h3>Char siu bao 叉燒包</h3><p>Soft steamed buns filled with Cantonese barbecue pork in a slightly sweet sauce.</p></div>
<div>{picture('dish-cheungfun', 'Cheung fun: steamed rice noodle rolls dressed with soy sauce on a plate', w=800, h=600)}<h3>Cheung fun 腸粉</h3><p>Steamed rice noodle rolls, typically filled with shrimp, beef or fried dough, and dressed with a light soy sauce.</p></div>
<div>{picture('dish-eggtart', 'Hong Kong egg tarts: two crisp pastry shells filled with smooth egg custard', w=704, h=808)}<h3>Egg tarts 蛋撻</h3><p>A crisp pastry shell with a smooth, lightly sweet egg custard. Often taken towards the end of the meal.</p></div>
<div>{picture('yumcha-tea', 'A teapot and cups on a Cantonese morning tea table', w=1200, h=900)}<h3>Tea 茶</h3><p>Pu-erh, oolong or jasmine are the usual choices. The pot is kept on the table and refilled throughout.</p></div>
</div>
<p class="eyebrow dark" id="etiquette">Customs at the table</p>
<h2>Tea etiquette</h2>
<div class="three">
<div><h3>Pouring for others</h3><p>It is customary to pour tea for others at the table before filling one's own cup.</p></div>
<div><h3>Finger-tapping 叩指禮</h3><p>When someone pours tea for you, tap two fingers lightly on the table. The gesture is a quiet form of thanks and is traditionally said to represent a bow.</p></div>
<div><h3>Requesting a refill</h3><p>Lift the lid of the teapot slightly, or rest it ajar, to indicate that the pot is empty and a refill is required.</p></div>
</div>
<p class="sub" style="margin-top:28px">Beyond morning tea, I can also accompany you for roast goose, wonton noodles, congee, street snacks and visits to local markets, according to your preferences.</p>''' + note('Meals are paid separately. See <a href="/pricing/">Pricing</a>. No restaurants are named or endorsed on this site.'))
page(5, 'Cantonese Morning Tea (Yum Cha) in Guangzhou & Hong Kong | Local Food Guide | Queen Li',
     'Cantonese morning tea (yum cha) in Guangzhou and Hong Kong with a local guide: har gow, siu mai, char siu bao, cheung fun, egg tarts and tea etiquette, including the finger-tapping custom.',
     'yumcha.jpg', s, b)

# ---------- 6 Business
inner = f'''    <p class="eyebrow">Service &nbsp;·&nbsp; Business trips &amp; sourcing</p>
    <h1>Find factories and suppliers in China</h1>
    <p class="lead">Finding and contacting manufacturers, visiting factories and supporting negotiations, with interpreting at every step.</p>
    {bullets([("Suppliers &amp; factories".replace('&amp;','&'),"Finding and contacting manufacturers for your product"),
              ("Factory visits","Travel to the factory, inspection of the production floor and interpreting on site"),
              ("Canton Fair","Accompaniment through the halls in Guangzhou"),
              ("Samples, negotiation &amp; interpreting".replace('&amp;','&'),"Support in meetings, between English, Mandarin and Cantonese")])}
    {ctas('<a class="btn btn-ghost" href="#more">How I work ↓</a>')}'''
s = slide(6, 'std', 'cantonfair', 'Find suppliers in China: aerial view of the Canton Fair Complex in Pazhou, Guangzhou, beside the Pearl River', '50% center', 'shade-bottom', inner)
b = below('', '''<p class="eyebrow dark" id="more">How I work with you</p><h2>From brief to factory floor</h2>
<ol class="steps four">
<li><span>1</span><h3>Your brief</h3><p>Tell me the product, quantities and requirements.</p></li>
<li><span>2</span><h3>Find &amp; contact</h3><p>I search for suitable manufacturers and contact them for you in Chinese.</p></li>
<li><span>3</span><h3>Visit</h3><p>I arrange factory visits, go with you and interpret on site.</p></li>
<li><span>4</span><h3>Samples &amp; talks</h3><p>I help with sample requests, comparing quotes and negotiation.</p></li>
</ol>
<p class="sub">The Canton Fair is held in Guangzhou's Pazhou district. I can accompany you through the halls, assist you in reaching relevant exhibitors and interpret.</p>''' + note('I am your assistant and interpreter, not the factory or a guarantor. Prices, quality and contracts are agreed directly between you and the supplier. No supplier is named or endorsed on this site.'))
page(6, 'Find Factories & Suppliers in China: Sourcing, Factory Visits & Canton Fair Assistance | Queen Li',
     'Business assistant and interpreter for sourcing in China: finding and contacting factories and suppliers, factory visits in Guangzhou and Shenzhen, Canton Fair accompaniment, samples and negotiation support.',
     'cantonfair.jpg', s, b)

# ---------- 7 Cities
def cpanel(name, pic, alt, text, pos):
    return f'<figure>{picture(pic, alt, pos=pos, w=1200, h=800)}<figcaption><b>{name}</b><span>{text}</span></figcaption></figure>'
inner = f'''    <p class="eyebrow">Where I work</p>
    <h1>Three cities, one local guide</h1>
    <div class="panels">
      {cpanel('Guangzhou','guangzhou','Canton Tower and the Zhujiang New Town skyline in Guangzhou at night','Canton Tower, Zhujiang New Town and the home of yum cha','50% center')}
      {cpanel('Shenzhen','shenzhen','Shenzhen Civic Center in Futian lit up at night','Futian business district, tech and manufacturing','50% center')}
      {cpanel('Hong Kong','hk-harbour-day','Victoria Harbour and the Hong Kong and Kowloon skylines in daylight, seen from Lugard Road','Victoria Harbour, an international hub','50% 40%')}
    </div>
    {ctas()}'''
s = slide(7, 'cities', None, '', None, 'shade-none', inner)
page(7, 'Guangzhou, Shenzhen & Hong Kong Local Guide | Three Cities, One Guide | Queen Li',
     'One local guide across Guangzhou, Shenzhen and Hong Kong: Canton Tower and Zhujiang New Town, Futian and the Civic Center, Victoria Harbour. China travel with a Cantonese guide.',
     'hk-harbour.jpg'.replace('hk-harbour.jpg', 'og.jpg'), s)

# ---------- 8 How it works
inner = f'''    <p class="eyebrow">How it works</p>
    <h1>Three simple steps</h1>
    <ol class="steps big">
      <li><span>1</span><h3>Message me</h3><p>On WhatsApp or email with your travel days, city and what you need.</p></li>
      <li><span>2</span><h3>Confirm</h3><p>We agree on the plan and the price before you arrive.</p></li>
      <li><span>3</span><h3>Meet</h3><p>We meet at the agreed place and time, and begin.</p></li>
    </ol>
    {ctas()}'''
s = slide(8, 'std', 'shenzhen', 'Shenzhen Civic Center in Futian lit up at night, with the Futian skyline behind', '50% center', 'shade-heavy', inner)
page(8, 'How It Works | Message, Confirm, Meet | Queen Li Local Guide',
     'Message Queen Li on WhatsApp or email with your travel days, city and needs, confirm the plan and price, then meet. Nothing is booked until you are happy.',
     'shenzhen.jpg', s)

# ---------- 9 Pricing
inner = f'''    <p class="eyebrow">Pricing</p>
    <h1>One clear day rate</h1>
    <div class="pricegrid">
      <div class="price-card"><div class="amount"><sup>US$</sup>288<small>per day</small></div><p class="gold">Typically up to about 8 hours</p></div>
      <div class="inc"><h3>Included</h3><p>Local guide, interpreter and business assistant for the day</p><h3>Paid separately</h3><p>Transport, tickets, meals and entry fees – at cost</p></div>
    </div>
    <p class="note on-slide strong">{DISC}</p>
    {ctas('<a class="btn btn-ghost" href="#faq">FAQ ↓</a>')}'''
s = slide(9, 'std', 'hk-harbour-day', "Hong Kong's Victoria Harbour skyline in daylight, seen from Lugard Road", '50% 40%', 'shade-bottom', inner)
faq = [
 ("What kind of service is this?", f"{DISC} It is local guiding, interpreting and on-the-ground help for visitors, business travellers and patients."),
 ("Which areas do you cover?", "Guangzhou, Shenzhen and Hong Kong. If your plans include nearby cities in the Pearl River Delta, please message me to discuss."),
 ("Which languages do you speak?", "Native Cantonese, fluent Mandarin and professional English. I can interpret between all three."),
 ("How and when do I pay?", "Payment is arranged with you once the plan and price are confirmed. There is no online booking or payment on this website."),
 ("What is included in the daily rate?", "My time (typically up to about 8 hours), guiding, interpretation and coordination. Transport, tickets, meals and entry fees are not included and are paid at cost."),
 ("Can you give medical advice?", "No. I am not a doctor. I can go with you to the hospital, handle registration and appointments and interpret for you, but all medical decisions are between you and your doctor."),
 ("Can you guarantee business results?", "No. I can contact suppliers and factories, arrange visits and support negotiations and interpretation, but pricing, quality and deals are agreed directly between you and the supplier."),
]
b = below('', '<p class="eyebrow dark" id="faq">Good to know</p><h2>Frequently asked questions</h2>' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq), 'faq')
ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False) + '</script>\n'
page(9, 'Pricing & FAQ | US$288 per Day Local Guide in Guangzhou, Shenzhen & Hong Kong | Queen Li',
     'One clear day rate of US$288 (typically up to about 8 hours). Transport, tickets, meals and entry fees are paid separately. Answers to common questions.',
     'og.jpg', s, b, ld)

# ---------- 10 Contact
inner = f'''    <p class="eyebrow">Get in touch</p>
    <h1>Tell me about your plans</h1>
    <div class="contacts">
      <a href="{WA}"><span>WhatsApp</span><b>+86 198 6407 8328</b></a>
      <a href="mailto:{EMAIL}"><span>Email</span><b>{EMAIL}</b></a>
    </div>
    <p class="text">Send your travel days, the city and your requirements. I will reply with a proposed plan and price.</p>
    {ctas()}'''
s = slide(10, 'std', 'guangzhou', 'Canton Tower and the Zhujiang New Town skyline in Guangzhou at night', '50% center', 'shade-heavy', inner)
page(10, 'Contact Queen Li | WhatsApp & Email | Local Guide in Guangzhou, Shenzhen & Hong Kong',
     'Contact Queen Li on WhatsApp +86 198 6407 8328 or queenli0901@outlook.com with your travel days, city and what you need.',
     'guangzhou.jpg', s)

# ---------- sitemap, robots
urls = ''.join(f'  <url>\n    <loc>{SITE}{url(s)}</loc>\n    <lastmod>2026-12-06</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{"1.0" if s=="" else "0.8"}</priority>\n  </url>\n' for s, _, _ in SLIDES)
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
print('built', len(SLIDES), 'pages')

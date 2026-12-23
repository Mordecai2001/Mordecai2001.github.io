"""Render the four candidate styles from content.py.

Run from anywhere: python build_styles.py
Writes a-classic.html, b-editorial.html, c-showcase.html, d-timeline.html next to this file.
"""
import os
import shutil
from content import (ME, PROFILE, BIO, INTERESTS, NEWS, NEWS_VISIBLE, PUBS, TEACHING,
                     EXPERIENCE, EDUCATION, SERVICE, UPDATED,
                     AFFILIATION, LOCATION, BIO_ACADEMIC, TALKS, CV_FILE, HOSTED)

HERE = os.path.dirname(os.path.abspath(__file__))
P = PROFILE
PUBLISHED = [p for p in PUBS if p["kind"] in ("conf", "preprint")]
REVIEW = [p for p in PUBS if p["kind"] == "review"]


def authors(p, me_tag="strong"):
    return ", ".join(f"<{me_tag}>{a}</{me_tag}>" if a == ME else a for a in p["authors"])


def links(p, sep=" / ", cls=""):
    c = f' class="{cls}"' if cls else ""
    return sep.join(f'<a{c} href="{u}">{l}</a>' for l, u in p.get("links", []))


def bio():
    return "\n".join(f"<p>{b}</p>" for b in BIO)


DESCRIPTION = (f"{ME} is a PhD student in Computer Science at the University of Iowa working on "
               "combinatorial optimization and approximation guarantees for greedy algorithms.")

SEO = f"""<meta name="author" content="{ME}">
<meta property="og:title" content="{ME}">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:type" content="profile">
<meta property="og:image" content="../assets/photo.jpg">
<script type="application/ld+json">
{{"@context": "https://schema.org", "@type": "Person", "name": "{ME}", "jobTitle": "PhD Student",
 "affiliation": {{"@type": "CollegeOrUniversity", "name": "University of Iowa"}},
 "sameAs": [{", ".join(f'"{u}"' for l, u in PROFILE["links"] if u.startswith("http"))}]}}
</script>"""


def head(title, fonts, css):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{DESCRIPTION}">
{SEO}
<link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<style>{css}</style>
</head>
"""


# ---------------------------------------------------------------------------
# A. Classic: the Jon Barron layout most ML researchers use.
# ---------------------------------------------------------------------------

CSS_A = """
:root { --ink:#1d1d1d; --muted:#555; --link:#1772d0; --hover:#f09228; --hl:#fff6d5; --rule:#e5e5e5; --bg:#fff; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink); font-family:Lato, Verdana, Helvetica, sans-serif; font-size:15.5px; line-height:1.55; }
a { color:var(--link); text-decoration:none; }
a:hover { color:var(--hover); }
.wrap { max-width:860px; margin:0 auto; padding:40px 20px 60px; }
.intro { display:grid; grid-template-columns:minmax(0,1fr) 210px; gap:36px; align-items:center; padding-bottom:12px; }
h1 { font-weight:400; font-size:2.4rem; text-align:center; margin:0 0 14px; letter-spacing:.01em; }
.intro p { margin:0 0 12px; }
.linkrow { text-align:center; margin-top:16px !important; }
.linkrow a { margin:0 2px; }
.photo { width:210px; height:210px; border-radius:50%; object-fit:cover; }
h2 { font-weight:400; font-size:1.55rem; margin:34px 0 8px; }
.lead { margin:0 0 14px; }
.hl-chip { background:var(--hl); padding:1px 5px; }
.pub { display:grid; grid-template-columns:200px minmax(0,1fr); gap:22px; padding:16px 10px; align-items:center; }
.pub.featured { background:var(--hl); }
.thumb { width:200px; height:132px; background:#fff; border:1px solid var(--rule); display:flex; align-items:center; justify-content:center; overflow:hidden; }
.thumb img { max-width:100%; max-height:100%; object-fit:contain; }
.thumb.blank { color:#aaa; font-size:.8rem; letter-spacing:.06em; text-transform:uppercase; }
.ptitle { font-weight:700; font-size:1.02rem; }
.meta { margin:3px 0; }
.venue { font-style:italic; }
.award { color:#b23c17; font-weight:700; }
.tldr { margin:6px 0 0; color:var(--muted); }
.rev-h { font-weight:700; font-size:1rem; margin:18px 10px 6px; }
.rev { margin:0 10px; padding-left:18px; }
.rev li { margin:3px 0; }
ul.news { padding-left:0; list-style:none; margin:0; }
ul.news li { padding:3px 0; }
ul.news b { display:inline-block; width:82px; font-weight:700; }
.cols { display:grid; grid-template-columns:1fr 1fr; gap:28px; }
.cols ul { padding-left:18px; margin:0; }
.cols li { margin:4px 0; }
.small { color:var(--muted); font-size:.92rem; }
footer { text-align:right; color:#999; font-size:.82rem; margin-top:40px; }
@media (max-width:700px) {
  .intro { grid-template-columns:1fr; }
  .photo { order:-1; margin:0 auto; width:160px; height:160px; }
  .pub, .cols { grid-template-columns:1fr; }
  .thumb { width:100%; height:180px; }
}
"""


def style_a():
    rows = []
    for p in PUBLISHED:
        award = f'<br><span class="award">{p["award"]}</span>' if p.get("award") else ""
        lk = links(p)
        rows.append(f"""
<div class="pub{' featured' if p.get('featured') else ''}">
  {f'<div class="thumb"><img src="{p["thumb"]}" alt=""></div>' if p.get('thumb') else '<div class="thumb blank">paper</div>'}
  <div>
    <a class="ptitle" href="{(p['links'] or [('', '#')])[0][1]}">{p['title']}</a>
    <div class="meta">{authors(p)}</div>
    <div class="meta"><span class="venue">{p['venue_full']}</span>{award}</div>
    {f'<div class="meta">{lk}</div>' if lk else ''}
    <p class="tldr">{p['tldr']}</p>
  </div>
</div>""")
    review = "".join(f"<li>{p['title']}</li>" for p in REVIEW)
    rows.append(f'<h3 class="rev-h">Under review</h3><ul class="rev">{review}</ul>')
    news = "\n".join(f"<li><b>{d}</b>{t}</li>" for d, _, t in NEWS[:NEWS_VISIBLE + 2])
    teach = "\n".join(f"<li><strong>{t['title']}</strong>, {t['org']}, {t['when']}.</li>" for t in TEACHING)
    serv = "\n".join(f"<li>{s}</li>" for s in SERVICE)
    linkrow = " &nbsp;/&nbsp; ".join(f'<a href="{u}">{l}</a>' for l, u in P["links"])
    return head(ME, "family=Lato:ital,wght@0,400;0,700;1,400", CSS_A) + f"""<body>
<div class="wrap">
  <div class="intro">
    <div>
      <h1>{ME}</h1>
      {bio()}
      <p class="linkrow">{linkrow}</p>
    </div>
    <img class="photo" src="{P['photo']}" alt="Portrait of {ME}">
  </div>

  <h2>Research</h2>
  <p class="lead">I work on machine learning and approximation algorithms for public health, mostly
  disease surveillance and forecasting on networks. Representative papers are <span class="hl-chip">highlighted</span>.</p>
  {''.join(rows)}

  <h2>News</h2>
  <ul class="news">{news}</ul>

  <div class="cols">
    <div><h2>Teaching</h2><ul>{teach}</ul></div>
    <div><h2>Service and Honors</h2><ul>{serv}</ul></div>
  </div>

  <footer>Layout after <a href="https://jonbarron.info/">Jon Barron</a>. Updated {UPDATED}.</footer>
</div>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# B. Editorial: a typeset page with margin labels, no thumbnails.
# ---------------------------------------------------------------------------

CSS_B = """
:root { --paper:#f6f3ec; --ink:#1c1a17; --muted:#6b655b; --rule:#d9d2c3; --accent:#8c1c13; }
* { box-sizing:border-box; }
body { margin:0; background:var(--paper); color:var(--ink); font-family:Newsreader, Georgia, serif; font-size:19px; line-height:1.6; font-optical-sizing:auto; }
a { color:inherit; text-decoration:underline; text-decoration-color:var(--accent); text-decoration-thickness:1px; text-underline-offset:3px; }
a:hover { color:var(--accent); }
.page { max-width:1040px; margin:0 auto; padding:72px 40px 64px; }
.mast { display:grid; grid-template-columns:200px minmax(0,1fr) 150px; gap:40px; align-items:end; border-bottom:1px solid var(--ink); padding-bottom:28px; }
.kicker { font-family:Inter, sans-serif; font-size:.68rem; letter-spacing:.16em; text-transform:uppercase; color:var(--muted); line-height:1.7; }
h1 { font-weight:500; font-size:4.1rem; line-height:.98; letter-spacing:-.025em; margin:0; }
.mast img { width:150px; height:190px; object-fit:cover; filter:grayscale(1) contrast(1.05); }
.lede { display:grid; grid-template-columns:200px minmax(0,1fr); gap:40px; margin:36px 0 10px; }
.lede p { font-size:1.65rem; line-height:1.35; font-style:italic; margin:0; max-width:24em; }
.contact { font-family:Inter, sans-serif; font-size:.78rem; letter-spacing:.04em; line-height:2; }
.contact a { text-decoration:none; display:block; }
.contact a:hover { color:var(--accent); }
.row { display:grid; grid-template-columns:200px minmax(0,1fr); gap:40px; padding:30px 0; border-top:1px solid var(--rule); }
.label { font-family:Inter, sans-serif; font-size:.7rem; font-weight:600; letter-spacing:.16em; text-transform:uppercase; color:var(--accent); margin:6px 0 0; }
.body p { margin:0 0 14px; max-width:36em; }
.body p:last-child { margin-bottom:0; }
dl { display:grid; grid-template-columns:96px minmax(0,1fr); gap:6px 18px; margin:0; }
dt { font-family:Inter, sans-serif; font-size:.74rem; color:var(--muted); padding-top:6px; font-variant-numeric:tabular-nums; }
dd { margin:0; }
ol.pubs { list-style:none; padding:0; margin:0; counter-reset:pub; }
ol.pubs li { position:relative; padding:0 0 20px 0; }
.ptitle { font-size:1.1rem; font-weight:600; line-height:1.35; }
.by { color:var(--muted); font-size:.95rem; }
.by b { color:var(--ink); font-weight:600; }
.where { font-style:italic; font-size:.95rem; color:var(--muted); }
.pl { font-family:Inter, sans-serif; font-size:.72rem; letter-spacing:.08em; text-transform:uppercase; }
.pl a { text-decoration:none; color:var(--accent); margin-right:14px; }
.pl .award { color:var(--ink); background:#ead9a6; padding:1px 7px; }
.sub { font-family:Inter, sans-serif; font-size:.68rem; letter-spacing:.14em; text-transform:uppercase; color:var(--muted); margin:6px 0 14px; }
.sub:not(:first-child) { margin-top:22px; }
.two { display:grid; grid-template-columns:1fr 1fr; gap:28px; }
.item { margin-bottom:14px; }
.item .when { font-family:Inter, sans-serif; font-size:.74rem; color:var(--muted); }
ul.plain { margin:0; padding:0; list-style:none; }
ul.plain li { margin:0 0 6px; }
footer { border-top:1px solid var(--ink); margin-top:20px; padding-top:14px; font-family:Inter, sans-serif; font-size:.72rem; color:var(--muted); letter-spacing:.04em; display:flex; justify-content:space-between; }
@media (max-width:820px) {
  body { font-size:17.5px; }
  .page { padding:40px 18px; }
  .mast, .lede, .row { grid-template-columns:1fr; gap:14px; }
  .mast img { width:110px; height:140px; order:-1; }
  h1 { font-size:2.8rem; }
  .lede p { font-size:1.35rem; }
  .two { grid-template-columns:1fr; }
}
"""


def style_b():
    pubs = []
    for p in PUBLISHED:
        lk = "".join(f'<a href="{u}">{l}</a>' for l, u in p["links"])
        aw = f'<span class="award">{p["award"]}</span>' if p.get("award") else ""
        pubs.append(f"""<li><div class="ptitle">{p['title']}</div>
<div class="by">{authors(p, 'b')}</div>
<div class="where">{p['venue_full']}.</div>
<div class="pl">{lk}{aw}</div></li>""")
    review = "".join(f'<li><div class="ptitle">{p["title"]}</div><div class="where">Under review.</div></li>' for p in REVIEW)
    news = "".join(f"<dt>{d}</dt><dd>{t}</dd>" for d, _, t in NEWS[:NEWS_VISIBLE + 2])
    items = lambda xs: "".join(f'<div class="item"><div><strong>{x["title"]}</strong>, {x["org"]}</div><div class="when">{x["when"]}</div></div>' for x in xs)
    contact = "".join(f'<a href="{u}">{l}</a>' for l, u in P["links"])
    return head(ME, "family=Inter:wght@400;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400", CSS_B) + f"""<body>
<main class="page">
  <header class="mast">
    <div class="kicker">PhD Student<br>Computer Science<br>University of Iowa</div>
    <h1>Rares-Mihail<br>Neagu</h1>
    <img src="{P['photo']}" alt="Portrait of {ME}">
  </header>

  <div class="lede">
    <div class="contact">{contact}</div>
    <p>{P['statement']}</p>
  </div>

  <section class="row"><h2 class="label">About</h2><div class="body">{bio()}</div></section>
  <section class="row"><h2 class="label">News</h2><div class="body"><dl>{news}</dl></div></section>
  <section class="row"><h2 class="label">Publications</h2><div class="body">
    <div class="sub">Papers and preprints</div><ol class="pubs">{''.join(pubs)}</ol>
    <div class="sub">Under review</div><ol class="pubs">{review}</ol>
  </div></section>
  <section class="row"><h2 class="label">Teaching and Experience</h2><div class="body two">
    <div><div class="sub">Teaching</div>{items(TEACHING)}</div>
    <div><div class="sub">Research positions</div>{items(EXPERIENCE)}</div>
  </div></section>
  <section class="row"><h2 class="label">Education and Service</h2><div class="body two">
    <div>{items(EDUCATION)}</div>
    <div><ul class="plain">{''.join(f'<li>{s}</li>' for s in SERVICE)}</ul></div>
  </div></section>

  <footer><span>rneagu [at] uiowa [dot] edu</span><span>Updated {UPDATED}</span></footer>
</main>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# C. Showcase: hero statement plus figure cards, like a modern lab page.
# ---------------------------------------------------------------------------

CSS_C = """
:root { --bg:#ffffff; --soft:#f4f6f5; --ink:#0f1714; --muted:#5a6661; --rule:#e3e8e6; --accent:#0d7a66; --accent-ink:#ffffff; --tint:#e3f3ef; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink); font-family:Inter, system-ui, sans-serif; font-size:16.5px; line-height:1.6; }
a { color:var(--accent); text-decoration:none; }
a:hover { text-decoration:underline; }
.bar { position:sticky; top:0; z-index:5; background:rgba(255,255,255,.88); backdrop-filter:blur(10px); border-bottom:1px solid var(--rule); }
.bar-in { max-width:1120px; margin:0 auto; padding:14px 24px; display:flex; align-items:center; justify-content:space-between; gap:20px; }
.mark { font-family:"Space Grotesk", Inter, sans-serif; font-weight:700; color:var(--ink); letter-spacing:-.01em; }
.bar nav { display:flex; gap:22px; font-size:.9rem; }
.bar nav a { color:var(--muted); }
.bar nav a:hover { color:var(--ink); text-decoration:none; }
.wrap { max-width:1120px; margin:0 auto; padding:0 24px; }
.hero { display:grid; grid-template-columns:minmax(0,1.5fr) minmax(0,1fr); gap:56px; align-items:center; padding:72px 0 64px; }
.eyebrow { display:inline-flex; gap:8px; align-items:center; font-size:.8rem; font-weight:600; color:var(--accent); background:var(--tint); padding:5px 12px; border-radius:999px; }
.hero h1 { font-family:"Space Grotesk", Inter, sans-serif; font-weight:600; font-size:3.35rem; line-height:1.06; letter-spacing:-.03em; margin:20px 0 20px; }
.hero .who { font-size:1.1rem; color:var(--muted); margin:0 0 26px; max-width:34em; }
.hero .who b { color:var(--ink); }
.btns { display:flex; flex-wrap:wrap; gap:10px; }
.btn { display:inline-block; padding:9px 16px; border-radius:10px; font-size:.9rem; font-weight:600; border:1px solid var(--rule); color:var(--ink); }
.btn.primary { background:var(--ink); color:#fff; border-color:var(--ink); }
.btn:hover { text-decoration:none; border-color:var(--ink); }
.portrait { width:100%; max-width:380px; aspect-ratio:1/1; object-fit:cover; border-radius:28px; justify-self:end; box-shadow:0 30px 60px -30px rgba(15,23,20,.45); }
section { padding:56px 0; border-top:1px solid var(--rule); }
.sec-head { display:flex; align-items:baseline; justify-content:space-between; margin-bottom:26px; }
h2 { font-family:"Space Grotesk", Inter, sans-serif; font-size:1.9rem; font-weight:600; letter-spacing:-.02em; margin:0; }
.sec-head span { color:var(--muted); font-size:.9rem; }
.cards { display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:22px; }
.card { border:1px solid var(--rule); border-radius:18px; overflow:hidden; background:#fff; display:flex; flex-direction:column; transition:transform .15s ease, box-shadow .15s ease; }
.card:hover { transform:translateY(-3px); box-shadow:0 18px 40px -24px rgba(15,23,20,.35); }
.card .fig { aspect-ratio:16/10; background:#fff; display:flex; align-items:center; justify-content:center; padding:14px; border-bottom:1px solid var(--rule); }
.card .fig img { max-width:100%; max-height:100%; object-fit:contain; }
.card .txt { padding:18px 20px 20px; display:flex; flex-direction:column; gap:8px; flex:1; }
.tag { align-self:flex-start; font-size:.72rem; font-weight:700; letter-spacing:.04em; color:var(--accent); background:var(--tint); border-radius:6px; padding:2px 8px; }
.card h3 { font-family:"Space Grotesk", Inter, sans-serif; font-size:1.12rem; line-height:1.3; margin:0; letter-spacing:-.01em; }
.card p { margin:0; color:var(--muted); font-size:.93rem; }
.card .lk { margin-top:auto; padding-top:6px; font-size:.88rem; font-weight:600; display:flex; gap:16px; }
.split { display:grid; grid-template-columns:minmax(0,1.3fr) minmax(0,1fr); gap:48px; }
.about p { margin:0 0 14px; }
.chips { display:flex; flex-wrap:wrap; gap:8px; margin-top:6px; }
.chip { font-size:.82rem; padding:5px 12px; border-radius:999px; background:var(--soft); border:1px solid var(--rule); }
.news { list-style:none; padding:0; margin:0; }
.news li { display:grid; grid-template-columns:78px minmax(0,1fr); gap:12px; padding:10px 0; border-bottom:1px solid var(--rule); font-size:.95rem; }
.news li:last-child { border-bottom:0; }
.news .d { font-size:.78rem; font-weight:600; color:var(--muted); padding-top:3px; }
.plist { list-style:none; margin:0; padding:0; }
.plist li { display:grid; grid-template-columns:110px minmax(0,1fr); gap:20px; padding:14px 0; border-bottom:1px solid var(--rule); }
.plist .v { font-size:.78rem; font-weight:700; color:var(--accent); padding-top:3px; }
.plist .t { font-weight:600; }
.plist .a { color:var(--muted); font-size:.92rem; }
.plist .a b { color:var(--ink); font-weight:600; }
.plist .l { font-size:.85rem; font-weight:600; display:flex; gap:14px; margin-top:2px; }
.award { color:#9a5b00; }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:22px; }
.panel { background:var(--soft); border-radius:18px; padding:24px 26px; }
.panel h3 { font-family:"Space Grotesk", Inter, sans-serif; font-size:1.1rem; margin:0 0 14px; }
.entry { margin-bottom:14px; }
.entry:last-child { margin-bottom:0; }
.entry .w { font-size:.8rem; color:var(--muted); }
.entry p { margin:2px 0 0; font-size:.92rem; color:var(--muted); }
footer { border-top:1px solid var(--rule); padding:26px 0 40px; color:var(--muted); font-size:.85rem; display:flex; justify-content:space-between; gap:16px; flex-wrap:wrap; }
@media (max-width:900px) {
  .bar nav { display:none; }
  .hero { grid-template-columns:1fr; gap:28px; padding:40px 0; }
  .portrait { justify-self:start; max-width:200px; border-radius:22px; order:-1; }
  .hero h1 { font-size:2.3rem; }
  .cards, .split, .grid2 { grid-template-columns:1fr; }
  .plist li { grid-template-columns:1fr; gap:4px; }
  .wrap, .bar-in { padding-left:16px; padding-right:16px; }
}
"""


def style_c():
    featured = [p for p in PUBLISHED if p["key"] in ("cikm", "kdd", "ccwc")]
    cards = "".join(f"""<article class="card">
  <div class="fig">{f'<img src="{p["thumb"]}" alt="">' if p.get('thumb') else ''}</div>
  <div class="txt">
    <span class="tag">{p['venue']}</span>
    <h3>{p['title']}</h3>
    <p>{p['tldr']}</p>
    <div class="lk">{links(p, sep='')}</div>
  </div>
</article>""" for p in featured)
    plist = "".join(f"""<li><span class="v">{p['venue']}</span><div>
<div class="t">{p['title']}</div><div class="a">{authors(p, 'b')}</div>
<div class="l">{links(p, sep='')}{f'<span class="award">{p["award"]}</span>' if p.get('award') else ''}</div></div></li>""" for p in PUBLISHED)
    plist += "".join(f'<li><span class="v" style="color:var(--muted)">In review</span><div><div class="t">{p["title"]}</div></div></li>' for p in REVIEW)
    news = "".join(f'<li><span class="d">{d}</span><span>{t}</span></li>' for d, _, t in NEWS[:NEWS_VISIBLE])
    entries = lambda xs: "".join(f'<div class="entry"><strong>{x["title"]}</strong>, {x["org"]}<div class="w">{x["when"]}</div><p>{x["text"]}</p></div>' for x in xs)
    btns = "".join(f'<a class="btn{" primary" if i == 0 else ""}" href="{u}">{l}</a>' for i, (l, u) in enumerate(P["links"]))
    return head(ME, "family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700", CSS_C) + f"""<body>
<header class="bar"><div class="bar-in">
  <span class="mark">{ME}</span>
  <nav><a href="#research">Research</a><a href="#about">About</a><a href="#publications">Publications</a><a href="#teaching">Teaching</a></nav>
</div></header>

<div class="wrap">
  <div class="hero">
    <div>
      <span class="eyebrow">PhD Student, University of Iowa</span>
      <h1>{P['statement']}</h1>
      <p class="who"><b>{ME}</b> works on machine learning and optimization for public health in the
      <a href="{P['group'][1]}">Computational Epidemiology Group</a>, advised by <a href="{P['advisor'][1]}">Dr. Bijaya Adhikari</a>.</p>
      <div class="btns">{btns}</div>
    </div>
    <img class="portrait" src="{P['photo']}" alt="Portrait of {ME}">
  </div>

  <section id="research">
    <div class="sec-head"><h2>Selected research</h2><span>Full list below</span></div>
    <div class="cards">{cards}</div>
  </section>

  <section id="about" class="split">
    <div class="about"><h2 style="margin-bottom:18px">About</h2>{bio()}
      <div class="chips">{''.join(f'<span class="chip">{i}</span>' for i in INTERESTS)}</div>
    </div>
    <div><h2 style="margin-bottom:10px">News</h2><ul class="news">{news}</ul></div>
  </section>

  <section id="publications">
    <div class="sec-head"><h2>Publications</h2><a href="{P['links'][1][1]}">Google Scholar</a></div>
    <ul class="plist">{plist}</ul>
  </section>

  <section id="teaching">
    <div class="grid2">
      <div class="panel"><h3>Teaching</h3>{entries(TEACHING)}</div>
      <div class="panel"><h3>Research positions</h3>{entries(EXPERIENCE)}</div>
      <div class="panel"><h3>Education</h3>{entries(EDUCATION)}</div>
      <div class="panel"><h3>Service and honors</h3>{''.join(f'<div class="entry">{s}</div>' for s in SERVICE)}</div>
    </div>
  </section>

  <footer><span>rneagu [at] uiowa [dot] edu</span><span>Updated {UPDATED}</span></footer>
</div>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# D. Timeline: one dated column of everything, dark, after Karpathy's page.
# ---------------------------------------------------------------------------

CSS_D = """
:root { --bg:#0c0f14; --panel:#131820; --ink:#e7e9ee; --muted:#8d96a5; --rule:#222a35; --gold:#ffcd00; --gold-dim:rgba(255,205,0,.14); }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink); font-family:Inter, system-ui, sans-serif; font-size:16px; line-height:1.6; }
a { color:var(--gold); text-decoration:none; }
a:hover { text-decoration:underline; }
.mono { font-family:"JetBrains Mono", ui-monospace, monospace; }
.wrap { max-width:820px; margin:0 auto; padding:64px 24px 56px; }
.top { display:grid; grid-template-columns:120px minmax(0,1fr); gap:28px; align-items:center; }
.top img { width:120px; height:120px; border-radius:50%; object-fit:cover; border:2px solid var(--gold); }
h1 { font-size:2.1rem; font-weight:700; letter-spacing:-.02em; margin:0 0 4px; }
.top .sub { color:var(--muted); margin:0 0 12px; }
.top .lk { display:flex; flex-wrap:wrap; gap:8px 16px; font-size:.82rem; }
.statement { margin:38px 0 8px; font-size:1.3rem; line-height:1.5; font-weight:500; }
.statement em { font-style:normal; color:var(--gold); }
.bio { color:#c4c9d2; }
.bio p { margin:0 0 12px; }
.bio a { color:var(--ink); border-bottom:1px solid var(--gold); }
.bio a:hover { text-decoration:none; color:var(--gold); }
.chips { list-style:none; padding:0; margin:18px 0 0; display:flex; flex-wrap:wrap; gap:8px; }
.chips li { font-size:.74rem; color:var(--ink); background:var(--gold-dim); border:1px solid rgba(255,205,0,.28); border-radius:999px; padding:3px 11px; }
h2 { font-size:.78rem; font-weight:600; letter-spacing:.16em; text-transform:uppercase; color:var(--muted); margin:52px 0 18px; }
.tl { position:relative; margin:0; padding:0; list-style:none; }
.tl::before { content:""; position:absolute; left:92px; top:6px; bottom:6px; width:1px; background:var(--rule); }
.yr { display:grid; grid-template-columns:92px minmax(0,1fr); }
.yr > .y { font-size:1.05rem; color:var(--gold); padding-top:12px; }
.ev { position:relative; padding:12px 0 12px 30px; display:grid; grid-template-columns:minmax(0,1fr) auto; gap:18px; align-items:start; }
.ev::before { content:""; position:absolute; left:-4px; top:21px; width:9px; height:9px; border-radius:50%; background:var(--bg); border:2px solid var(--muted); }
.ev.paper::before, .ev.award::before { border-color:var(--gold); background:var(--gold); }
.ev .k { font-size:.68rem; letter-spacing:.12em; text-transform:uppercase; color:var(--muted); }
.ev.paper .k, .ev.award .k { color:var(--gold); }
.ev .t { font-weight:600; line-height:1.4; }
.ev .a { color:var(--muted); font-size:.9rem; }
.ev .a b { color:var(--ink); font-weight:600; }
.ev .x { color:#c4c9d2; font-size:.92rem; margin-top:3px; }
.ev .l { display:flex; gap:14px; font-size:.78rem; margin-top:6px; }
.ev img { width:150px; height:96px; object-fit:contain; background:#fff; border-radius:8px; padding:4px; }
.ev .when { font-size:.72rem; color:var(--muted); }
.grid { display:grid; grid-template-columns:1fr 1fr; gap:16px; }
.box { background:var(--panel); border:1px solid var(--rule); border-radius:12px; padding:18px 20px; }
.box .t { font-weight:600; }
.box p { margin:2px 0 0; color:var(--muted); font-size:.9rem; }
footer { margin-top:48px; padding-top:16px; border-top:1px solid var(--rule); color:var(--muted); font-size:.75rem; display:flex; justify-content:space-between; }
@media (max-width:700px) {
  .wrap { padding:40px 16px; }
  .top { grid-template-columns:1fr; gap:16px; }
  .tl::before { left:56px; }
  .yr { grid-template-columns:56px minmax(0,1fr); }
  .ev { grid-template-columns:1fr; padding-left:22px; }
  .ev img { width:100%; height:140px; }
  .grid { grid-template-columns:1fr; }
}
"""


def timeline_events():
    ev = []
    for p in PUBLISHED:
        lk = links(p, sep="")
        aw = f' <span style="color:var(--gold)">{p["award"]}</span>' if p.get("award") else ""
        ev.append((p["date"], "award" if p.get("award") else "paper", p["venue"] + (" · best paper" if p.get("award") else ""),
                   f'<div class="t">{p["title"]}</div><div class="a">{authors(p, "b")}</div>'
                   f'<div class="x">{p["tldr"]}{aw}</div><div class="l mono">{lk}</div>', p["thumb"]))
    ev.append(("2026-10", "paper", "Under review",
               '<div class="t">Three manuscripts under review</div><div class="x">'
               + "<br>".join(p["title"] for p in REVIEW) + "</div>", None))
    ev.append(("2026-11", "talk", "Talk", '<div class="t">Presenting at CIKM 2026, Rome</div>', None))
    for t in TEACHING:
        ev.append((t["start"], "role", "Teaching", f'<div class="t">{t["title"]}, {t["org"]}</div><div class="x">{t["text"]}</div>', None))
    for e in EXPERIENCE:
        ev.append((e["start"], "role", "Research", f'<div class="t">{e["title"]}, {e["org"]}</div><div class="x">{e["text"]}</div>', None))
    ev.append(("2025-08", "role", "Education", '<div class="t">Started the Ph.D. in Computer Science, University of Iowa</div>', None))
    ev.append(("2025-05", "role", "Education", '<div class="t">B.S. in Computer Science, North Central College, summa cum laude</div>', None))
    ev.append(("2021-08", "role", "Education", '<div class="t">Started at North Central College</div>', None))
    ev.sort(key=lambda e: e[0], reverse=True)
    return ev


def style_d():
    by_year = {}
    for e in timeline_events():
        by_year.setdefault(e[0][:4], []).append(e)
    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    blocks = []
    for y in sorted(by_year, reverse=True):
        evs = "".join(f"""<div class="ev {kind}"><div>
<div class="k mono">{months[int(d[5:7]) - 1]} · {label}</div>{body}</div>{f'<img src="{img}" alt="">' if img else ''}</div>"""
                      for d, kind, label, body, img in by_year[y])
        blocks.append(f'<li class="yr"><span class="y mono">{y}</span><div>{evs}</div></li>')
    lk = "".join(f'<a class="mono" href="{u}">{l.lower()}</a>' for l, u in P["links"])
    return head(ME, "family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500", CSS_D) + f"""<body>
<div class="wrap">
  <div class="top">
    <img src="{P['photo']}" alt="Portrait of {ME}">
    <div>
      <h1>{ME}</h1>
      <p class="sub">PhD Student in Computer Science, University of Iowa</p>
      <div class="lk">{lk}</div>
    </div>
  </div>
  <p class="statement">{P['statement_html']}</p>
  <div class="bio">{bio()}</div>
  <ul class="chips mono">{''.join(f'<li>{i}</li>' for i in INTERESTS)}</ul>

  <h2 class="mono">Timeline</h2>
  <ul class="tl">{''.join(blocks)}</ul>

  <h2 class="mono">Service and honors</h2>
  <div class="grid">{''.join(f'<div class="box"><div class="t">{s}</div></div>' for s in SERVICE)}</div>

  <footer class="mono"><span>rneagu [at] uiowa [dot] edu</span><span>updated {UPDATED.lower()}</span></footer>
</div>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# E. Academic (dark): the AcademicPages layout of Jeff Keithley's site
#    (jeffkeithley.github.io), in dark mode. Three pages plus a CV link.
#    User's pick, 2026-12-18. This is the live site.
# ---------------------------------------------------------------------------

CSS_E = """
:root { --bg:#17181b; --panel:#1d1f23; --rule:#2c2f35; --text:#c7cbd2; --head:#eceef1;
        --muted:#959ba4; --link:#6cc3dc; --link-h:#a3dcec; --nav:#a9aeb6; }
* { box-sizing:border-box; }
html { font-size:16px; }
body { margin:0; background:var(--bg); color:var(--text); display:flex; flex-direction:column; min-height:100vh;
       font-family:-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", "Lucida Grande", Arial, sans-serif;
       line-height:1.55; -webkit-font-smoothing:antialiased; }
a { color:var(--link); text-decoration:underline; text-underline-offset:2px; }
a:hover { color:var(--link-h); }
.masthead { border-bottom:1px solid var(--rule); background:var(--bg); position:sticky; top:0; z-index:5; }
.masthead nav { max-width:1280px; margin:0 auto; padding:1.05rem 2.5rem; display:flex; flex-wrap:wrap; align-items:baseline; gap:.4rem 2.1rem; }
.masthead a { color:var(--nav); text-decoration:none; font-size:1rem; }
.masthead a.site { color:var(--head); font-weight:700; margin-right:1.4rem; }
.masthead a:hover, .masthead a.on { color:var(--head); }
.page { flex:1; width:100%; max-width:1280px; margin:0 auto; padding:2.1rem 2.5rem 4rem; display:flex; gap:4.2rem; }
.sidebar { flex:0 0 190px; font-size:.78rem; color:var(--muted); }
.sidebar img { width:128px; height:128px; border-radius:50%; object-fit:cover; padding:4px; border:1px solid var(--rule); display:block; }
.sidebar .name { color:var(--head); font-weight:700; font-size:1rem; margin:.85rem 0 .35rem; }
.sidebar .aff { line-height:1.45; margin:0 0 1rem; }
.sidebar ul { list-style:none; margin:0; padding:0; }
.sidebar li { margin:.42rem 0; display:flex; align-items:center; gap:.5rem; }
.sidebar li i { width:14px; text-align:center; color:var(--muted); }
.sidebar a { color:var(--muted); text-decoration:none; }
.sidebar a:hover { color:var(--head); }
main { flex:1; min-width:0; max-width:780px; }
h1 { color:var(--head); font-size:1.65rem; line-height:1.25; margin:.1rem 0 .7rem; }
h2 { color:var(--head); font-size:1.4rem; margin:.4rem 0 .6rem; }
main p { margin:0 0 1rem; }
.bio { font-size:1.02rem; }
.item { margin:0 0 1.9rem; }
.item h2 { font-size:1.18rem; margin:0 0 .45rem; }
.item h2 a { color:var(--link); }
.item p { margin:.2rem 0 .55rem; }
.item .au { color:var(--muted); font-size:.93rem; }
.item .award { color:#e7c46a; font-weight:600; }
.item .date { color:var(--muted); font-size:.93rem; margin:0; }
.sub { color:var(--head); font-size:1.05rem; margin:2.2rem 0 1.1rem; padding-bottom:.35rem; border-bottom:1px solid var(--rule); }
footer { background:var(--panel); border-top:1px solid var(--rule); color:var(--muted); font-size:.75rem; }
footer > div { max-width:1280px; margin:0 auto; padding:1.6rem 2.5rem 2rem; }
footer .follow { font-weight:700; letter-spacing:.04em; text-transform:uppercase; margin-bottom:.7rem; }
footer .follow a { color:var(--muted); text-decoration:none; margin-left:1rem; }
footer .follow a:hover { color:var(--head); }
@media (max-width: 900px) {
  .masthead nav { padding:.9rem 1.25rem; gap:.4rem 1.4rem; }
  footer > div { padding:1.4rem 1.25rem 1.8rem; }
  .page { flex-direction:column; gap:1.4rem; padding:1.3rem 1.25rem 3rem; }
  .sidebar { flex:none; display:grid; grid-template-columns:56px 1fr; column-gap:.9rem; align-items:center; }
  .sidebar img { width:56px; height:56px; padding:2px; grid-row:span 2; }
  .sidebar .name { margin:0; }
  .sidebar .aff { margin:0; }
  .sidebar ul { grid-column:1 / -1; display:flex; flex-wrap:wrap; gap:.2rem 1.1rem; margin-top:.7rem; }
}
"""


def head_e(title, prefix):
    seo = SEO.replace("../assets/", prefix + "assets/")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>{title}</title>
<meta name="description" content="{DESCRIPTION}">
{seo}
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
<style>{CSS_E}</style>
</head>
"""


def sidebar_e(prefix):
    icon = {"Email": "fa-solid fa-envelope", "Scholar": "fa-solid fa-graduation-cap",
            "GitHub": "fa-brands fa-github", "ORCID": "fa-brands fa-orcid", "LinkedIn": "fa-brands fa-linkedin"}
    label = {"Scholar": "Google Scholar"}
    order = ["Email", "LinkedIn", "Scholar", "GitHub", "ORCID"]
    by = dict(P["links"])
    items = "".join(f'<li><i class="{icon[k]}" aria-hidden="true"></i><a href="{by[k]}">{label.get(k, k)}</a></li>'
                    for k in order if k in by)
    return f"""<aside class="sidebar">
  <img src="{prefix}assets/photo.jpg" alt="Portrait of {ME}">
  <div class="name">{ME}</div>
  <p class="aff">{AFFILIATION}</p>
  <ul>
    <li><i class="fa-solid fa-location-dot" aria-hidden="true"></i><span>{LOCATION}</span></li>
    {items}
  </ul>
</aside>"""


def page_e(title, active, prefix, body):
    nav = [("Publications", "publications/"), ("Talks", "talks/"), ("CV", CV_FILE)]
    navh = "".join(f'<a href="{prefix}{u}"{" class=\"on\"" if l == active else ""}>{l}</a>' for l, u in nav)
    follow = "".join(f'<a href="{u}">{l}</a>' for l, u in P["links"] if l in ("Scholar", "GitHub", "LinkedIn"))
    return head_e(title, prefix) + f"""<body>
<header class="masthead"><nav><a class="site" href="{prefix or './'}">{ME}</a>{navh}</nav></header>
<div class="page">
{sidebar_e(prefix)}
<main>
{body}
</main>
</div>
<footer><div>
  <div class="follow">Follow:{follow}</div>
  <div>&copy; 2026 {ME}. Last updated December 2026.</div>
</div></footer>
</body>
</html>
"""


def pub_item_e(p):
    first = (p.get("links") or [("", "")])[0][1]
    title = f'<a href="{first}">{p["title"]}</a>' if first else p["title"]
    aw = f' <span class="award">{p["award"]}.</span>' if p.get("award") else ""
    if p["kind"] == "review":
        where = "<p>Under review.</p>"
    elif p.get("to_appear"):
        where = f'<p>To appear in <em>{p["venue_full"]}</em>, {p["year"]}.{aw}</p>'
    elif p["kind"] == "preprint":
        where = f'<p>Preprint, <em>{p["venue_full"]}</em>, {p["year"]}</p>'
    else:
        where = f'<p>Published in <em>{p["venue_full"]}</em>, {p["year"]}.{aw}</p>'
    lk = " &middot; ".join(f'{l} <a href="{u}">here</a>' for l, u in p.get("links", []))
    return f"""<article class="item">
  <h2>{title}</h2>
  <p class="au">{authors(p)}</p>
  {where}
  {f'<p>{lk}</p>' if lk else ''}
</article>"""


def site_e():
    """Return {relative path: html} for the live site."""
    about = page_e(f"About {ME} - {ME}", "", "", f"""<h1>About {ME}</h1>
<h2>Bio</h2>
<p class="bio">{BIO_ACADEMIC}</p>""")
    # A section heading appears only when its list is not empty (no paper is under review
    # since the AAMAS paper was accepted in December 2026).
    def section(name, kind):
        items = [p for p in PUBS if p["kind"] == kind]
        return f'<h2 class="sub">{name}</h2>' + "".join(pub_item_e(p) for p in items) if items else ""
    pubs_html = ("".join(pub_item_e(p) for p in PUBS if p["kind"] == "conf")
                 + section("Preprints", "preprint") + section("Under review", "review"))
    pubs = page_e(f"Publications - {ME}", "Publications", "../", f"<h1>Publications</h1>\n{pubs_html}")
    talks_html = "".join(f"""<article class="item">
  <h2><a href="{u}">{t}</a></h2>
  <p class="date">{d}</p>
  <p>{kind}</p>
  {f'<p>{desc}</p>' if desc else ''}
</article>""" for t, u, d, kind, desc in TALKS)
    talks = page_e(f"Talks and presentations - {ME}", "Talks", "../", f"<h1>Talks and presentations</h1>\n{talks_html}")
    return {"index.html": about, "publications/index.html": pubs, "talks/index.html": talks}


if __name__ == "__main__":
    for name, fn in [("a-classic", style_a), ("b-editorial", style_b), ("c-showcase", style_c), ("d-timeline", style_d)]:
        with open(os.path.join(HERE, name + ".html"), "w", encoding="utf-8") as f:
            f.write(fn())
        print("wrote", name + ".html")
    # The live site is style E, academic dark (user's pick, 2026-12-18; it replaced the
    # timeline style picked 2026-11-03). It is served from the folder above.
    root = os.path.join(HERE, "..")
    for rel, html in site_e().items():
        path = os.path.join(root, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote ../" + rel)
    # The public CV is built in cv/full_cv (cv_public.tex) and copied here.
    cv_src = os.path.normpath(os.path.join(HERE, "..", "..", "cv", "full_cv", "cv_public.pdf"))
    if os.path.exists(cv_src):
        os.makedirs(os.path.join(root, "files"), exist_ok=True)
        shutil.copyfile(cv_src, os.path.join(root, CV_FILE))
        print("copied public CV to ../" + CV_FILE)
    else:
        print("WARNING: no public CV at", cv_src)
    # Papers with no public copy elsewhere are served from files/papers/.
    phd = os.path.normpath(os.path.join(HERE, "..", ".."))
    for src, served in HOSTED:
        src_path = os.path.join(phd, src)
        if os.path.exists(src_path):
            os.makedirs(os.path.dirname(os.path.join(root, served)), exist_ok=True)
            shutil.copyfile(src_path, os.path.join(root, served))
            print("copied", src, "to ../" + served)
        else:
            print("WARNING: hosted paper missing:", src_path)

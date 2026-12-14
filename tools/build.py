"""Génère index.html, carte.html et confidentialite.html à partir de data/menu.json.

Usage : python tools/build.py
Pour changer un prix ou un plat : modifier data/menu.json puis relancer ce script.
"""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data/menu.json").read_text(encoding="utf-8"))
SITE = "https://merveilles-de-chine.onrender.com"

PHONE = "01 45 69 51 61"
TEL = "tel:+33145695161"
ADDRESS = "2 avenue du Maréchal de Lattre de Tassigny"
CITY = "94440 Villecresnes"
MAPS = "https://maps.app.goo.gl/XT6tvj67gV193KpM7"
MAP_EMBED = "https://www.google.com/maps?q=Les+Merveilles+de+Chine,+2+Avenue+du+Mar%C3%A9chal+de+Lattre+de+Tassigny,+94440+Villecresnes&amp;output=embed"

ITEMS = {i[0]: i for s in DATA["sections"] for i in s["items"]}
COUNT = len(ITEMS)

# ------------------------------------------------------------------ icônes
ICONS = {
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "menu": '<line x1="4" x2="20" y1="7" y2="7"/><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="17" y2="17"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "bag": '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/>',
    "truck": '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.62L18.3 9.38a1 1 0 0 0-.78-.38H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
    "chair": '<path d="M3 11h18"/><path d="M5 11V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v6"/><path d="M5 11v10"/><path d="M19 11v10"/><path d="M8 15h8"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
}
CHILI = ('<svg class="chili" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M15.6 3.2c.5-.6 1.4-.4 1.6.3.2.6.7 1.1 1.3 1.3 1.6.6 2.6 2.4 2.1 4.2-1.6 6.3-7.6 11.4-14.7 11.9-1.6.1-2.6-1.7-1.6-3 1-1.2 2.6-1.6 4-2.4 2.6-1.4 4.2-4 4.6-6.9.1-.9.7-1.6 1.6-1.9.4-.1.8-.4 1-.8.3-.9.1-1.8.1-2.7z"/>'
         '<path fill="none" stroke="#1f5a48" stroke-width="1.8" stroke-linecap="round" d="M17.4 4.4c.6-1 1.6-1.6 2.8-1.6"/></svg>')


def icon(name):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


# Logo : le pavillon du restaurant, toit de pagode vert, auvent rouge, balustrade blanche
LOGO = '<span class="seal" aria-hidden="true">龍</span>'


def pagoda(x, y, s, color):
    """Silhouette de pagode à cinq toits, comme sur les fonds de la carte imprimée."""
    parts = [f'<g transform="translate({x} {y}) scale({s})" fill="{color}">', '<rect x="-1" y="-74" width="2" height="10"/>']
    yy = -64
    for i in range(5):
        w = 12 + i * 4
        parts.append(f'<path d="M{-w} {yy + 8} Q0 {yy - 2} {w} {yy + 8} L{w - 4} {yy + 6} H{-w + 4} Z"/>')
        parts.append(f'<rect x="{-w + 6}" y="{yy + 6}" width="{2 * w - 12}" height="7"/>')
        yy += 13
    parts.append('</g>')
    return "".join(parts)


def mountains(front, layers=("#ece0c8", "#e2d3b6", "#d8c7a6"), pag="#c4b08c", birds=True):
    """Montagnes à l'encre, en couches, avec une pagode et des oiseaux."""
    l1, l2, l3 = layers
    b = ('<g fill="none" stroke="#b9a684" stroke-width="2" stroke-linecap="round">'
         '<path d="M250 52q8-7 16 0q8-7 16 0"/><path d="M296 38q6-5 12 0q6-5 12 0"/><path d="M226 70q5-4 10 0q5-4 10 0"/></g>') if birds else ""
    return f"""<svg class="mountains" viewBox="0 0 1440 240" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false">
{b}
<path d="M0 150C90 120 150 70 230 96s120 54 200 30 140-80 230-60 130 70 220 52 150-90 250-70 120 60 210 44 80-20 100-24V240H0z" fill="{l1}"/>
{pagoda(1168, 150, 1.05, pag)}
<path d="M0 178c120-30 210-62 330-34s150 40 250 22 170-66 300-40 160 54 280 40 190-40 280-24V240H0z" fill="{l2}"/>
<path d="M0 206c160-24 300-40 470-16s250 22 380 6 240-38 380-20 150 18 210 14V240H0z" fill="{l3}"/>
<path d="M0 226c220-14 460-22 720-10s520 12 720 0V240H0z" fill="{front}"/>
</svg>"""


SAME_AS = [
    MAPS,
    "https://www.eat-list.fr/villecresnes-94440/restaurant-chinois-10/les-merveilles-de-chine-22619",
    "https://restoranking.fr/r/les-merveilles-de-chine_163975",
    "https://wanderlog.com/place/details/3629261/les-merveilles-de-chine",
]


def price_num(p):
    return p.replace(",", ".")


def menu_schema():
    """Carte complète en Menu / MenuSection / MenuItem, pour Google et les moteurs IA."""
    secs = [{"@type": "MenuSection", "name": "Spécialités",
             "hasMenuItem": [{"@type": "MenuItem", "name": f'{x["code"]} {x["name"]}', "description": x["text"],
                              "offers": {"@type": "Offer", "price": x["price"] + ".00", "priceCurrency": "EUR"}} for x in DATA["specials"]]},
            {"@type": "MenuSection", "name": "Menus",
             "hasMenuItem": [{"@type": "MenuItem", "name": f'{m["code"]} {m["name"]}',
                              "description": "Entrée, plat, accompagnement et dessert au choix",
                              "offers": {"@type": "Offer", "price": m["price"] + ".00", "priceCurrency": "EUR"}} for m in DATA["menus"]]}]
    for sec in DATA["sections"]:
        secs.append({"@type": "MenuSection", "name": sec["title"], "hasMenuItem": [
            {"@type": "MenuItem", "name": f"{i[0]} {i[1]}",
             "offers": {"@type": "Offer", "price": price_num(i[3]), "priceCurrency": "EUR"}} for i in sec["items"]]})
    return {"@type": "Menu", "name": "La carte des Merveilles de Chine", "url": SITE + "/carte.html", "inLanguage": "fr", "hasMenuSection": secs}


def restaurant_schema(full_menu=False):
    return {
        "@context": "https://schema.org", "@type": "Restaurant", "@id": SITE + "/#restaurant", "name": "Les Merveilles de Chine",
        "description": "Restaurant chinois et thaï à Villecresnes : bouchées vapeur, plats sur plaque chauffante, fruits de mer, canard laqué pékinois en trois services et fondues. Sur place, à emporter et en livraison.",
        "image": [SITE + "/assets/img/koi-1920.webp", SITE + "/assets/img/plats/canard.webp"],
        "logo": SITE + "/assets/img/favicon.svg",
        "servesCuisine": ["Chinoise", "Thaïlandaise"], "priceRange": "€€", "currenciesAccepted": "EUR",
        "paymentAccepted": "Carte bancaire, espèces, tickets restaurant", "telephone": "+33145695161",
        "url": SITE + "/", "acceptsReservations": True, "sameAs": SAME_AS,
        "hasMenu": menu_schema() if full_menu else SITE + "/carte.html",
        "areaServed": ["Villecresnes", "Mandres-les-Roses", "Marolles-en-Brie", "Santeny"],
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in ("Terrasse", "Climatisation", "Vente à emporter", "Livraison")],
        "address": {"@type": "PostalAddress", "streetAddress": ADDRESS, "postalCode": "94440", "addressLocality": "Villecresnes", "addressCountry": "FR"},
        "geo": {"@type": "GeoCoordinates", "latitude": 48.7278844, "longitude": 2.5366183},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": o, "closes": c}
                                      for o, c in (("11:45", "14:30"), ("18:30", "22:30"))],
    }


def head(title, desc, path, schema=None, image="assets/img/koi-1920.webp", robots="index, follow"):
    schemas = schema if isinstance(schema, list) else ([schema] if schema else [])
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in schemas)
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#1f5a48">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}/{path}">
<meta property="og:site_name" content="Les Merveilles de Chine">
<meta property="og:image" content="{SITE}/{image}">
<meta property="og:locale" content="fr_FR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/lilitaone-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/karla-400-700-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/fonts.css">
<link rel="stylesheet" href="assets/css/styles.css">
{ld}</head>
<body>
<a class="skip" href="#main">Aller au contenu</a>
"""


def header(active):
    def link(label, href, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    home = "" if active == "home" else "index.html"
    return f"""<div class="topbar">
  <div class="wrap">
    <p class="status" data-status style="margin:0"><span class="status__dot" aria-hidden="true"></span><span class="status__text">Ouvert du mardi au dimanche, midi et soir</span></p>
    <p style="margin:0">Réservation et commande : <a href="{TEL}">{PHONE}</a></p>
  </div>
</div>
<header class="header">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Les Merveilles de Chine, retour à l'accueil">
      {LOGO}
      <span><span class="logo__name">Les Merveilles de Chine</span><span class="logo__sub">Restaurant chinois et thaï à Villecresnes</span></span>
    </a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu">{icon('menu')}</button>
    <nav id="nav" class="nav" aria-label="Navigation principale">
      {link('Accueil', 'index.html', 'home')}
      {link('La carte', 'carte.html', 'carte')}
      <a href="carte.html#menus">Menus</a>
      <a href="{home}#commander">À emporter</a>
      <a href="{home}#infos">Infos</a>
      <a class="btn" href="{TEL}">{icon('phone')}Appeler</a>
    </nav>
  </div>
</header>
"""


def footer():
    return f"""<footer class="footer">
  {mountains('#1f5a48', layers=('#e7dac0', '#3a7562', '#2a6653'), pag='#c9b38c', birds=False).replace('class="mountains"', 'class="mountains" style="background:var(--paper)"')}
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="logo" href="index.html">{LOGO}<span><span class="logo__name">Les Merveilles de Chine</span><span class="logo__sub">Restaurant chinois et thaï à Villecresnes</span></span></a>
        <p>Sur place, à emporter et en livraison. Réservation conseillée pour le canard laqué et les fondues.</p>
      </div>
      <div>
        <h2>Nous trouver</h2>
        <ul>
          <li>{ADDRESS}</li>
          <li>{CITY}</li>
          <li><a href="{MAPS}" target="_blank" rel="noopener">Itinéraire</a></li>
          <li><a href="{TEL}">{PHONE}</a></li>
        </ul>
      </div>
      <div>
        <h2>Horaires</h2>
        <ul>
          <li>Du mardi au dimanche</li>
          <li>Midi : 11h45 à 14h30</li>
          <li>Soir : 18h30 à 22h30</li>
          <li>Fermé le lundi</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Les Merveilles de Chine</span>
      <span><a href="carte.html">La carte</a> · <a href="confidentialite.html">Confidentialité</a> · <button class="link-btn" type="button" data-consent-reset>Gérer les cookies</button></span>
    </div>
  </div>
</footer>
<div class="mobile-bar">
  <a class="btn btn--bronze" href="carte.html">{icon('book')}La carte</a>
  <a class="btn" href="{TEL}">{icon('phone')}Appeler</a>
</div>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""


def plate(name, alt, size=408, cls="", lazy=True):
    load = ' loading="lazy" decoding="async"' if lazy else ""
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="assets/img/plats/{name}.webp" alt="{e(alt)}" width="{size}" height="{size}"{load}>'


def wide(name, alt, w, h, lazy=True):
    load = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<img src="assets/img/plats/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}"{load}>'


WAVE = '<svg viewBox="0 0 400 34" preserveAspectRatio="none" aria-hidden="true"><path d="M0 18C60 0 120 30 200 16S330 2 400 20V34H0z" fill="currentColor"/></svg>'


def menu_sheet(m):
    body = "".join(
        f'<h4>{e(k)}</h4><ul>' + "".join(
            (f'<li><b>{e(x.split(" ", 1)[0])}</b>{e(x.split(" ", 1)[1])}</li>' if x.split(" ", 1)[0] in ITEMS else f"<li>{e(x)}</li>")
            for x in v) + "</ul>"
        for k, v in m["courses"])
    pic = {"hargow": ("Raviolis aux crevettes en panier vapeur", 784, 245), "shumai": ("Bouchées aux crevettes à la vapeur", 759, 285)}[m["photo"]]
    return f"""<article class="menu-sheet reveal">
  <div class="menu-sheet__photo">{wide(m['photo'], pic[0], pic[1], pic[2])}{WAVE}</div>
  <div class="menu-sheet__head"><p class="plaque" style="margin:0"><span>{m['code']}</span><span>{e(m['name'])}</span><span>{m['price']},00 €</span></p></div>
  <div class="menu-sheet__body">{body}</div>
</article>"""


def table_card(s):
    pics = {"fondue": ("Légumes, champignons et fruits de mer de la fondue", 784, 262), "langouste": ("Deux queues de langouste", 799, 389), "canard": ("Canard laqué pékinois entier", 779, 419)}
    alt, w, h = pics[s["photo"]]
    per = f'<span>{e(s["per"])}</span>' if s["per"] else "<span>réservation conseillée</span>"
    return f"""<article class="table-card reveal">
  {wide(s['photo'], alt, w, h)}
  <div class="table-card__body">
    <p class="plaque plaque--sm" style="align-self:flex-start;margin:0 0 .4rem">{s['code']}</p>
    <h3>{e(s['name'])}</h3>
    <p>{e(s['text'])}</p>
    <div class="table-card__price"><strong>{s['price']},00 €</strong>{per}</div>
  </div>
</article>"""


HOURS = """<table class="hours">
  <caption class="sr-only">Horaires d'ouverture</caption>
  <tr data-day="1"><th scope="row">Lundi</th><td>Fermé</td></tr>
  <tr data-day="2,3,4,5,6,0"><th scope="row">Du mardi au dimanche</th><td>11h45 à 14h30<br>18h30 à 22h30</td></tr>
</table>"""


# ------------------------------------------------------------------ accueil
def build_index():
    featured = ["V7", "17", "1C", "N4B", "50", "23", "33", "F1"]
    dishes = []
    for code in featured:
        c, name, en, price, *o = ITEMS[code]
        dishes.append(f"""<a class="dish reveal" href="carte.html#{code}">
  <div class="dish__img">{plate((o[0]['photo']), name)}<span class="plaque plaque--sm">{c}</span></div>
  <h3>{e(name)}</h3>
  <span class="dish__price">{price} €</span>
</a>""")
    s1 = DATA["specials"][0]
    others = DATA["specials"][1:]

    html = head(
        "Restaurant chinois à Villecresnes | Les Merveilles de Chine",
        "Restaurant chinois et thaï à Villecresnes : vapeurs, plaques chauffantes, canard laqué pékinois. Sur place, à emporter ou en livraison. 01 45 69 51 61.",
        "",
        schema=restaurant_schema(),
    ) + header("home") + f"""
<main id="main">
  <section class="hero hero--koi" aria-labelledby="titre">
    <img class="hero__bg" src="assets/img/koi-1920.webp" srcset="assets/img/koi-960.webp 960w, assets/img/koi-1920.webp 1920w" sizes="100vw" alt="Carpes koï orange, blanches et dorées dans le bassin du restaurant Les Merveilles de Chine" width="1920" height="1280" fetchpriority="high">
    <div class="wrap">
      <div class="hero__text">
        <p class="hero__kicker">Restaurant chinois et thaï à Villecresnes</p>
        <h1 id="titre">Les Merveilles <span class="tilt">de Chine</span></h1>
        <p class="lead">Bouchées vapeur, plats servis grésillants sur plaque chauffante, fruits de mer au wok et canard laqué pékinois en trois services. À déguster dans notre pavillon, à emporter ou en livraison.</p>
        <div class="hero__actions">
          <a class="btn btn--lg" href="carte.html">{icon('book')}Voir la carte</a>
          <a class="btn btn--light btn--lg" href="{TEL}">{icon('phone')}{PHONE}</a>
        </div>
        <ul class="hero__facts">
          <li>{icon('chair')}Sur place et terrasse</li>
          <li>{icon('bag')}À emporter</li>
          <li>{icon('truck')}Livraison</li>
        </ul>
      </div>
      <p class="burst burst--hero"><span>Canard laqué<strong>75 €</strong>pour 2</span></p>
    </div>
    {mountains('#f4e8d0', layers=('rgba(244,232,208,.35)', 'rgba(244,232,208,.6)', 'rgba(244,232,208,.85)'), pag='rgba(244,232,208,.5)', birds=False)}
  </section>


  <div class="ribbons" aria-hidden="true">
    <div class="ribbon ribbon--b"><div class="ribbon__track"><span>Villecresnes</span><i></i><span>Sur place</span><i></i><span>À emporter</span><i></i><span>Livraison</span><i></i><span>Terrasse</span><i></i><span>Du mardi au dimanche</span><i></i><span>Villecresnes</span><i></i><span>Sur place</span><i></i><span>À emporter</span><i></i><span>Livraison</span><i></i><span>Terrasse</span><i></i><span>Du mardi au dimanche</span><i></i><span>Villecresnes</span><i></i><span>Sur place</span><i></i><span>À emporter</span><i></i><span>Livraison</span><i></i><span>Terrasse</span><i></i><span>Du mardi au dimanche</span><i></i></div></div>
    <div class="ribbon ribbon--a"><div class="ribbon__track"><span>Vapeurs</span><i></i><span>Canard laqué</span><i></i><span>Plaques chauffantes</span><i></i><span>Pad thaï</span><i></i><span>Tom yum</span><i></i><span>Fondues</span><i></i><span>Gambas</span><i></i><span>Nems</span><i></i><span>Bobun</span><i></i><span>Vapeurs</span><i></i><span>Canard laqué</span><i></i><span>Plaques chauffantes</span><i></i><span>Pad thaï</span><i></i><span>Tom yum</span><i></i><span>Fondues</span><i></i><span>Gambas</span><i></i><span>Nems</span><i></i><span>Bobun</span><i></i><span>Vapeurs</span><i></i><span>Canard laqué</span><i></i><span>Plaques chauffantes</span><i></i><span>Pad thaï</span><i></i><span>Tom yum</span><i></i><span>Fondues</span><i></i><span>Gambas</span><i></i><span>Nems</span><i></i><span>Bobun</span><i></i></div></div>
  </div>
  <section id="commander" class="section" aria-labelledby="commander-titre">
    <div class="wrap panel-red">
      <div class="section-head center reveal">
        <h2 id="commander-titre" class="section-title">Commander à emporter</h2>
        <p class="lead">Chaque plat de la carte a son numéro. Notez-le, appelez, c'est prêt.</p>
      </div>
      <ol class="steps">
        <li class="step reveal"><h3>Choisissez</h3><p>Parcourez <a href="carte.html">la carte</a> et notez les numéros des plats qui vous font envie.</p><span class="code-sample" aria-hidden="true"><span>V7</span><span>43</span><span>F23</span></span></li>
        <li class="step reveal"><h3>Appelez</h3><p>Passez commande au <a href="{TEL}">{PHONE}</a> pendant nos heures d'ouverture, midi et soir.</p></li>
        <li class="step reveal"><h3>Régalez-vous</h3><p>Retirez votre commande au restaurant, ou faites-vous livrer à Villecresnes, Mandres-les-Roses, Marolles-en-Brie ou Santeny (dès 30 €).</p></li>
      </ol>
    </div>
  </section>

  <section class="section" aria-labelledby="plats-titre">
    <div class="wrap">
      <div class="section-head center reveal">
        <h2 id="plats-titre" class="section-title">Les plats qu'on commande le plus</h2>
        <span class="burst burst--spin" aria-hidden="true"><span>Miam</span></span>
        <p class="lead">Un aperçu de la carte, du panier vapeur au bœuf tigre qui pleure.</p>
      </div>
      <div class="dishes-grid">
        {''.join(dishes)}
      </div>
      <div class="more"><a class="btn btn--bronze btn--lg" href="carte.html">{icon('book')}Toute la carte, {COUNT} plats</a></div>
    </div>
  </section>

  <section class="section section--tint" aria-labelledby="canard-titre">
    <div class="echo" aria-hidden="true"><span>Canard laqué</span><span>Canard laqué</span><span>Canard laqué</span></div>
    <div class="wrap">
      <div class="duck">
        <div class="duck__img reveal">{wide('canard', 'Canard laqué pékinois entier, peau brillante et dorée', 779, 419)}</div>
        <div class="reveal">
          <p class="plaque plaque--sm" style="margin:0 0 1rem">S1</p>
          <h2 id="canard-titre">Le canard laqué pékinois, en trois services</h2>
          <p>Servi à l'origine à la cour impériale des Ming, le canard est tranché en fines lamelles pour allier chair tendre et peau croustillante.</p>
          <div class="price-line"><strong>75,00 €</strong><span>le demi canard, pour 2 personnes</span></div>
          <ol class="services">
            <li><b>1</b><span>Le canard tranché, roulé dans une crêpe de blé avec sauce barbecue, poireau, concombre et carotte.</span></li>
            <li><b>2</b><span>Le canard sauté à la sauce de votre choix (gingembre et ciboulette, basilic, saté ou citronnelle), avec nouilles aux légumes, riz cantonais ou riz rouge.</span></li>
            <li><b>3</b><span>Le bouillon de canard.</span></li>
          </ol>
          <a class="btn btn--lg" href="{TEL}">{icon('phone')}Réserver le canard</a>
          <p class="note" style="margin-top:.8rem">Réservation conseillée.</p>
        </div>
      </div>
      <div class="tables">
        {''.join(table_card(s) for s in others)}
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="menus-titre">
    <div class="wrap">
      <div class="section-head center reveal">
        <h2 id="menus-titre" class="section-title">Nos menus</h2>
        <p class="lead">Une entrée, un plat, un accompagnement et un dessert, au choix.</p>
      </div>
      <div class="menus">
        {''.join(menu_sheet(m) for m in DATA['menus'])}
      </div>
    </div>
  </section>

  <section class="section section--tint" aria-labelledby="maison-titre">
    <div class="wrap maison">
      <div class="moon reveal"><img src="assets/img/koi-960.webp" alt="Carpes koï orange, blanches et dorées dans l'eau verte du bassin" width="960" height="640" loading="lazy" decoding="async"></div>
      <div class="reveal">
        <h2 id="maison-titre" class="section-title">Un pavillon, un bassin de koï</h2>
        <p class="lead">On nous reconnaît de loin, avenue du Maréchal de Lattre de Tassigny : un pavillon coiffé d'un toit de pagode vert, un auvent rouge et une terrasse bordée de balustres blancs, gardée par deux lions.</p>
        <p>À l'intérieur, les carpes koï nagent dans leur bassin, les tables sont dressées de nappes blanches et la salle reste calme, pour un déjeuner rapide comme pour un dîner en famille.</p>
        <ul class="facts">
          <li><b>Terrasse</b><span>aux beaux jours</span></li>
          <li><b>Salle climatisée</b><span>accessible aux personnes à mobilité réduite</span></li>
          <li><b>Paiement</b><span>CB, espèces, tickets restaurant</span></li>
          <li><b>Livraison</b><span>dès 30 € dans quatre communes</span></li>
        </ul>
      </div>
    </div>
  </section>

  <section id="questions" class="section section--tint" aria-labelledby="faq-titre">
    <div class="wrap faq">
      <div class="section-head center reveal">
        <h2 id="faq-titre" class="section-title">Vos questions</h2>
      </div>
      <div class="faq__list">
        {''.join(f'<div class="faq__item reveal"><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q, a in FAQ)}
      </div>
    </div>
  </section>

  <section id="infos" class="section" aria-labelledby="infos-titre">
    <div class="wrap">
      <div class="section-head center reveal">
        <h2 id="infos-titre" class="section-title">Infos pratiques</h2>
      </div>
      <div class="infos">
        <div>
          <div class="info-card reveal">
            <h3>{icon('clock')}Horaires</h3>
            {HOURS}
          </div>
          <div class="info-card reveal">
            <h3>{icon('phone')}Réservation et commande</h3>
            <a class="phone-big" href="{TEL}">{PHONE}</a>
            <p class="small" style="margin:.5rem 0 0">Par téléphone, aux heures d'ouverture.</p>
          </div>
          <div class="info-card reveal">
            <h3>{icon('pin')}Adresse</h3>
            <p style="margin-bottom:.9rem">{ADDRESS}<br>{CITY}</p>
            <ul class="chips"><li>Terrasse</li><li>Accès PMR</li><li>À emporter</li><li>Livraison</li></ul>
          </div>
        </div>
        <div class="map reveal" data-map data-src="{MAP_EMBED}">
          <div class="map__consent">
            <h3>Plan d'accès</h3>
            <p>Le plan est fourni par Google Maps. En l'affichant, vous acceptez que Google dépose des cookies et reçoive des données de navigation, comme votre adresse IP. Rien n'est chargé tant que vous n'avez pas accepté.</p>
            <p><a href="https://policies.google.com/privacy?hl=fr" target="_blank" rel="noopener">Politique de confidentialité de Google</a></p>
            <div class="map__actions">
              <button class="btn" type="button" data-map-accept>Accepter et afficher le plan</button>
              <a class="btn btn--line" href="{MAPS}" target="_blank" rel="noopener">Ouvrir dans Google Maps</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</main>
""" + footer()
    (ROOT / "index.html").write_text(html, encoding="utf-8")


FAQ = [
    ("Le restaurant est-il ouvert le lundi ?",
     "Non, Les Merveilles de Chine sont fermées le lundi. Le restaurant est ouvert du mardi au dimanche, le midi de 11h45 à 14h30 et le soir de 18h30 à 22h30."),
    ("Comment commander à emporter ?",
     f"Choisissez vos plats sur la carte, notez leurs numéros et appelez le {PHONE} pendant les heures d'ouverture. Vous retirez ensuite la commande au restaurant, {ADDRESS} à Villecresnes."),
    ("Livrez-vous à domicile ?",
     "Oui, à Villecresnes, Mandres-les-Roses, Marolles-en-Brie et Santeny, à partir de 30 € de commande."),
    ("Faut-il réserver pour le canard laqué pékinois ?",
     "La réservation est conseillée. Le demi canard laqué pékinois est servi en trois services pour deux personnes, au prix de 75 €. Les fondues (79 € et 89 € pour deux) se réservent aussi à l'avance."),
    ("Quels sont les prix ?",
     "Les plats de la carte vont de 3 € (riz nature) à 23 € (gambas sautées au jaune d'œuf de cane). Deux menus complets coûtent 30 € (menu conseillé) et 33 € (menu du chef), boissons non comprises."),
    ("Quels moyens de paiement acceptez-vous ?",
     "La carte bancaire, les espèces et les tickets restaurant."),
]


def faq_schema():
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}


def build_404():
    html = head("Page introuvable | Les Merveilles de Chine", "Cette page n'existe pas. Retrouvez la carte et les infos du restaurant.", "404.html", robots="noindex") + header("404") + f"""
<main id="main" class="section center">
  <div class="wrap" style="max-width:640px">
    <h1 class="section-title">Page introuvable</h1>
    <p class="lead">Cette page n'existe pas ou a changé d'adresse.</p>
    <div class="hero__actions" style="justify-content:center">
      <a class="btn btn--lg" href="carte.html">{icon('book')}Voir la carte</a>
      <a class="btn btn--line btn--lg" href="index.html">Accueil</a>
    </div>
  </div>
</main>
""" + footer()
    (ROOT / "404.html").write_text(html.replace('href="index.html"', 'href="/"').replace('href="carte.html', 'href="/carte.html').replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/'), encoding="utf-8")


def build_seo_files():
    import datetime
    today = datetime.date.today().isoformat()
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    urls = [("", "1.0"), ("carte.html", "0.9")]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE}/{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n" for u, p in urls)
        + "</urlset>\n", encoding="utf-8")
    lines = [
        "# Les Merveilles de Chine",
        "",
        "> Restaurant chinois et thaï à Villecresnes (94440, Val-de-Marne). Sur place, à emporter et en livraison.",
        "",
        f"- Adresse : {ADDRESS}, {CITY}",
        f"- Téléphone (réservation et commande) : {PHONE}",
        "- Horaires : du mardi au dimanche, de 11h45 à 14h30 et de 18h30 à 22h30. Fermé le lundi.",
        "- Livraison : Villecresnes, Mandres-les-Roses, Marolles-en-Brie, Santeny, dès 30 € de commande.",
        "- Paiement : carte bancaire, espèces, tickets restaurant.",
        "",
        "## Pages",
        "",
        f"- [Accueil]({SITE}/) : présentation, commande à emporter, plats phares, canard laqué, menus, questions fréquentes, infos pratiques",
        f"- [La carte]({SITE}/carte.html) : {COUNT} plats numérotés avec leurs prix, spécialités et menus",
        "",
        "## Spécialités",
        "",
    ] + [f'- {x["code"]} {x["name"]} : {x["price"]} € {x["per"]}'.rstrip() for x in DATA["specials"]] + [
        "",
        "## Menus",
        "",
    ] + [f'- {m["code"]} {m["name"]} : {m["price"]} €' for m in DATA["menus"]] + [""]
    for sec in DATA["sections"]:
        lines += [f"## {sec['title']}", ""] + [f"- {i[0]} {i[1]} : {i[3]} €" for i in sec["items"]] + [""]
    (ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


# ------------------------------------------------------------------ carte
def row(item):
    code, name, en, price, *o = item
    spicy = f'{CHILI}<span class="sr-only">(épicé)</span>' if o and o[0].get("spicy") else ""
    return (f'<li class="row" id="{code}" data-code="{code}"><span class="row__code">{code}</span>'
            f'<span class="row__name">{e(name)} {spicy}<span class="row__en" lang="en">{e(en)}</span></span>'
            f'<span class="row__price">{price} €</span></li>')


def build_carte():
    tabs = "".join(f'<a href="#{s["id"]}">{e(s["title"])}</a>' for s in DATA["sections"])
    tabs = '<a href="#specialites">Spécialités</a><a href="#menus">Menus</a>' + tabs
    sections = []
    for s in DATA["sections"]:
        photos = [i for i in s["items"] if len(i) > 4 and i[4].get("photo")]
        figs = "".join(f'<figure>{plate(i[4]["photo"], i[1], size=408)}<figcaption><b>{i[0]}</b>{e(i[1])}</figcaption></figure>' for i in photos)
        sections.append(f"""<section id="{s['id']}" class="carte-section" data-filterable aria-labelledby="h-{s['id']}">
  <div class="wrap">
    <div class="carte-section__head">
      <div class="plaque"><h2 id="h-{s['id']}" class="section-title section-title--on-plaque">{e(s['title'])}</h2></div>
      <p class="en" lang="en">{e(s['en'])}</p>
    </div>
    <div class="carte-photos" aria-hidden="true">{figs}</div>
    <ul class="list">{''.join(row(i) for i in s['items'])}</ul>
  </div>
</section>""")

    html = head(
        "Carte et prix | Les Merveilles de Chine, Villecresnes",
        f"La carte des Merveilles de Chine à Villecresnes : {COUNT} plats avec leurs prix, canard laqué, fondues, pad thaï, plaques chauffantes et menus à 30 et 33 €.",
        "carte.html",
        schema=restaurant_schema(full_menu=True),
        image="assets/img/plats/canard.webp",
    ) + header("carte") + f"""
<main id="main">
  <section class="carte-hero" aria-labelledby="carte-titre">
    <div class="wrap">
      <h1 id="carte-titre">La carte <span class="carte-hero__sub">du restaurant chinois Les Merveilles de Chine</span></h1>
      <p class="lead">{COUNT} plats, quatre grandes spécialités et deux menus. Prix nets, en euros.</p>
      <p class="how">Pour commander, notez le numéro en rouge et appelez le <a href="{TEL}"><b>{PHONE}</b></a></p>
    </div>
    {mountains('#fbf4e6', layers=('#efe3cb', '#e8dac0', '#f4e8d0'), birds=False)}
  </section>

  <nav class="carte-nav" aria-label="Rubriques de la carte">
    <div class="wrap">
      <div class="tabs">{tabs}</div>
      <div class="search" role="search">
        {icon('search')}
        <label class="sr-only" for="search">Rechercher un plat ou un numéro</label>
        <input id="search" type="search" placeholder="Un plat ou un numéro, ex. 43" autocomplete="off">
      </div>
    </div>
  </nav>

  <div class="wrap">
    <p class="legend"><span>{CHILI} Épicé</span><span>Les plats « sur plaque chauffante » arrivent grésillants à table.</span><span id="search-status" role="status" aria-live="polite"></span></p>
  </div>

  <section id="specialites" class="carte-section" data-hide-on-search aria-labelledby="h-specialites">
    <div class="wrap">
      <div class="carte-section__head">
        <div class="plaque"><h2 id="h-specialites" class="section-title section-title--on-plaque">Nos spécialités</h2></div>
        <p class="en">Réservation conseillée</p>
      </div>
      <div class="specials">{''.join(table_card(s) for s in DATA['specials'])}</div>
    </div>
  </section>

  <section id="menus" class="carte-section" data-hide-on-search aria-labelledby="h-menus">
    <div class="wrap">
      <div class="carte-section__head">
        <div class="plaque"><h2 id="h-menus" class="section-title section-title--on-plaque">Nos menus</h2></div>
        <p class="en">Entrée, plat, accompagnement et dessert au choix</p>
      </div>
      <div class="menus" style="max-width:980px;margin-inline:auto">{''.join(menu_sheet(m) for m in DATA['menus'])}</div>
    </div>
  </section>

  {''.join(sections)}
  <p class="empty wrap" hidden>Aucun plat ne correspond. Essayez « canard », « basilic » ou un numéro comme « F23 ».</p>

  <div class="wrap footnote">
    <p>Prix nets en euros, service compris, boissons non comprises. Photos non contractuelles. Merci de nous signaler toute allergie ou restriction alimentaire : la liste des 14 allergènes principaux est disponible au restaurant. L'abus d'alcool est dangereux pour la santé, à consommer avec modération.</p>
  </div>
</main>
""" + footer()
    (ROOT / "carte.html").write_text(html, encoding="utf-8")


def build_privacy():
    html = head("Confidentialité | Les Merveilles de Chine", "Cookies, données personnelles et Google Maps sur le site des Merveilles de Chine.", "confidentialite.html", robots="noindex, follow") + header("privacy") + f"""
<main id="main" class="section">
  <div class="wrap" style="max-width:780px">
    <h1 class="section-title">Confidentialité</h1>
    <p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. Les polices de caractères et les images sont hébergées sur le site lui-même.</p>
    <h2 style="font-size:1.4rem;color:var(--bronze);margin-top:2rem">Google Maps</h2>
    <p>Le plan d'accès de la page d'accueil est fourni par Google Maps. Il n'est chargé que si vous cliquez sur « Accepter et afficher le plan ». Google peut alors déposer des cookies et recevoir votre adresse IP, selon sa <a href="https://policies.google.com/privacy?hl=fr" target="_blank" rel="noopener">politique de confidentialité</a>.</p>
    <p>Votre choix est enregistré dans votre navigateur (stockage local, sans cookie). Vous pouvez le retirer à tout moment :</p>
    <p><button class="btn btn--line" type="button" data-consent-reset>Retirer mon accord pour Google Maps</button></p>
    <h2 style="font-size:1.4rem;color:var(--bronze);margin-top:2rem">Photos</h2>
    <p>Les photos de plats sont celles de la carte du restaurant. Photos non contractuelles.</p>
  </div>
</main>
""" + footer()
    (ROOT / "confidentialite.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build_index()
    build_carte()
    build_privacy()
    build_404()
    build_seo_files()
    print(f"OK: {COUNT} plats, {len(DATA['specials'])} spécialités, {len(DATA['menus'])} menus")

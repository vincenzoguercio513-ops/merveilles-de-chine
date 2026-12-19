"""Génère les pages du site à partir de data/menu.json.

Usage : python tools/build.py
Pour changer un prix ou un plat : modifier data/menu.json puis relancer ce script.
Pages produites : index.html, carte.html, confidentialite.html, 404.html,
plus robots.txt, sitemap.xml et llms.txt.
"""
import datetime
import hashlib
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def ver(rel):
    """Empreinte du fichier, ajoutée à l'URL pour que chaque mise à jour soit rechargée tout de suite."""
    return rel + "?v=" + hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]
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

SEAL = '<span class="seal" aria-hidden="true">龍</span>'
CHILI = ('<svg class="chili" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M15.6 3.2c.5-.6 1.4-.4 1.6.3.2.6.7 1.1 1.3 1.3 1.6.6 2.6 2.4 2.1 4.2-1.6 6.3-7.6 11.4-14.7 11.9-1.6.1-2.6-1.7-1.6-3 1-1.2 2.6-1.6 4-2.4 2.6-1.4 4.2-4 4.6-6.9.1-.9.7-1.6 1.6-1.9.4-.1.8-.4 1-.8.3-.9.1-1.8.1-2.7z"/></svg>')
BURGER = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true" focusable="false"><line x1="4" x2="20" y1="9" y2="9"/><line x1="4" x2="20" y1="15" y2="15"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true" focusable="false"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>'

PICS = {
    "canard": ("Canard laqué pékinois entier, peau brillante et dorée", 779, 419),
    "fondue": ("Légumes, champignons et fruits de mer de la fondue", 784, 262),
    "langouste": ("Deux queues de langouste", 799, 389),
    "hargow": ("Raviolis aux crevettes en panier vapeur", 784, 245),
    "shumai": ("Bouchées aux crevettes à la vapeur", 759, 285),
}


def plate(name, alt, lazy=True):
    load = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<img src="assets/img/plats/{name}.webp" alt="{e(alt)}" width="408" height="408"{load}>'


def wide(name, lazy=True):
    alt, w, h = PICS[name]
    load = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<img src="assets/img/plats/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}"{load}>'


# ------------------------------------------------------------------ données structurées
SAME_AS = [
    MAPS,
    "https://www.eat-list.fr/villecresnes-94440/restaurant-chinois-10/les-merveilles-de-chine-22619",
    "https://restoranking.fr/r/les-merveilles-de-chine_163975",
    "https://wanderlog.com/place/details/3629261/les-merveilles-de-chine",
]


def menu_schema():
    """Carte complète en Menu / MenuSection / MenuItem, pour Google et les moteurs IA."""
    offer = lambda p: {"@type": "Offer", "price": p, "priceCurrency": "EUR"}
    secs = [{"@type": "MenuSection", "name": "Spécialités", "hasMenuItem": [
                {"@type": "MenuItem", "name": f'{x["code"]} {x["name"]}', "description": x["text"], "offers": offer(x["price"] + ".00")}
                for x in DATA["specials"]]},
            {"@type": "MenuSection", "name": "Menus", "hasMenuItem": [
                {"@type": "MenuItem", "name": f'{m["code"]} {m["name"]}', "description": "Entrée, plat, accompagnement et dessert au choix", "offers": offer(m["price"] + ".00")}
                for m in DATA["menus"]]}]
    for sec in DATA["sections"]:
        secs.append({"@type": "MenuSection", "name": sec["title"], "hasMenuItem": [
            {"@type": "MenuItem", "name": f"{i[0]} {i[1]}", "offers": offer(i[3].replace(",", "."))} for i in sec["items"]]})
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


# ------------------------------------------------------------------ gabarit commun
def head(title, desc, path, schema=None, image="assets/img/koi-1920.webp", robots="index, follow", page=""):
    ld = f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n' if schema else ""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#111110">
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
<link rel="preload" href="assets/fonts/youngserif-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/karla-400-700-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ver('assets/css/fonts.css')}">
<link rel="stylesheet" href="{ver('assets/css/styles.css')}">
{ld}</head>
<body class="{page}">
<a class="skip" href="#main">Aller au contenu</a>
"""


def header(active):
    home = "" if active == "home" else "index.html"
    def link(label, href, key=None):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<header class="header">
  <a class="brand" href="index.html" aria-label="Les Merveilles de Chine, accueil">{SEAL}<span>Les Merveilles<br>de Chine</span></a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu">{BURGER}</button>
  <nav id="nav" class="nav" aria-label="Navigation principale">
    {link('Accueil', 'index.html', 'home')}
    {link('La carte', 'carte.html', 'carte')}
    <a href="{home}#menus">Menus</a>
    <a href="{home}#commander">À emporter</a>
    <a href="{home}#infos">Infos</a>
    <a class="nav__call" href="{TEL}">Appeler, {PHONE}</a>
  </nav>
  <a class="header__call" href="{TEL}">Réserver<span>{PHONE}</span></a>
</header>
"""


def footer():
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <p class="footer__line">Merci, et à très vite<br>au pavillon.</p>
      <div class="footer__cols">
        <ul>
          <li><a href="index.html">Accueil</a></li>
          <li><a href="carte.html">La carte</a></li>
          <li><a href="carte.html#menus">Menus</a></li>
          <li><a href="index.html#infos">Infos</a></li>
        </ul>
        <ul>
          <li>{ADDRESS}</li>
          <li>{CITY}</li>
          <li><a href="{TEL}">{PHONE}</a></li>
          <li><a href="{MAPS}" target="_blank" rel="noopener">Itinéraire</a></li>
        </ul>
        <ul>
          <li>Du mardi au dimanche</li>
          <li>11h45 à 14h30</li>
          <li>18h30 à 22h30</li>
          <li>Fermé le lundi</li>
        </ul>
      </div>
    </div>
    <div class="footer__legal">
      <span>© <span data-year>2026</span> Les Merveilles de Chine</span>
      <span><a href="confidentialite.html">Confidentialité</a><button class="link-btn" type="button" data-consent-reset>Gérer les cookies</button></span>
    </div>
  </div>
  <p class="footer__mark" aria-hidden="true" lang="zh">龍</p>
</footer>
<div class="mobile-bar">
  <a class="btn btn--line" href="carte.html">La carte</a>
  <a class="btn btn--red" href="{TEL}">Appeler</a>
</div>
<script src="{ver('assets/js/main.js')}" defer></script>
</body>
</html>
"""


def sechead(kanji, hid, title, sub=""):
    """Titre de section centré, avec idéogrammes en filigrane."""
    p = f'<p>{e(sub)}</p>' if sub else ""
    return f'<div class="sechead reveal"><span class="ghost" aria-hidden="true" lang="zh">{kanji}</span><h2 id="{hid}">{e(title)}</h2>{p}</div>'


def split(label, body, cls=""):
    """Rangée en deux colonnes : un petit intitulé à gauche, le contenu à droite."""
    return f'<div class="split {cls} reveal"><p class="split__label">{label}</p><div class="split__body">{body}</div></div>'


def special_card(s, big=False):
    per = e(s["per"]) if s["per"] else "réservation conseillée"
    return f"""<article class="shot{' shot--big' if big else ''} reveal">
  <div class="shot__media">{wide(s['photo'])}</div>
  <div class="shot__caption"><h3>{e(s['name'])}</h3><p>{s['price']},00 € <span>{per}</span></p></div>
  <p class="shot__text">{e(s['text'])}</p>
</article>"""


def menu_block(m):
    courses = "".join(
        f'<div class="menu__course"><h4>{e(k.replace(" au choix", ""))}</h4><ul>' + "".join(
            (f'<li><b>{e(x.split(" ", 1)[0])}</b> {e(x.split(" ", 1)[1])}</li>' if x.split(" ", 1)[0] in ITEMS else f"<li>{e(x)}</li>")
            for x in v) + "</ul></div>"
        for k, v in m["courses"])
    return f"""<article class="menu reveal">
  <header class="menu__head"><p class="menu__price">{m['price']} €</p><h3>{e(m['name'])}</h3><p class="menu__code">{m['code']}</p></header>
  {courses}
</article>"""


HOURS = """<table class="hours">
  <caption class="sr-only">Horaires d'ouverture</caption>
  <tr data-day="1"><th scope="row">Lundi</th><td>Fermé</td></tr>
  <tr data-day="2,3,4,5,6,0"><th scope="row">Mardi au dimanche</th><td>11h45 à 14h30<br>18h30 à 22h30</td></tr>
</table>"""


# ------------------------------------------------------------------ accueil
def build_index():
    featured = ["V7", "17", "1C", "N4B", "50", "23", "33", "F1"]
    short = {"V7": "Vapeurs", "17": "Raviolis", "1C": "Potage coco", "N4B": "Pad thaï", "50": "Canard", "23": "Travers", "33": "Bœuf tigre", "F1": "Crevettes"}
    tiles = []
    for code in featured:
        c, name, en, price, *o = ITEMS[code]
        tiles.append(f"""<a class="tile reveal" href="carte.html#{code}">
  <div class="tile__media">{plate(o[0]['photo'], name)}</div>
  <p class="tile__meta"><span><b>{c}</b> {e(name)}</span><span>{price} €</span></p>
</a>""")
    strip = "".join(f'<a href="carte.html#{s["id"]}">{e(s["title"])}<span>{len(s["items"])}</span></a>' for s in DATA["sections"])
    s1 = DATA["specials"][0]

    html = head(
        "Restaurant chinois à Villecresnes | Les Merveilles de Chine",
        "Restaurant chinois et thaï à Villecresnes : vapeurs, plaques chauffantes, canard laqué pékinois. Sur place, à emporter ou en livraison. 01 45 69 51 61.",
        "", schema=restaurant_schema(), page="page-home",
    ) + header("home") + f"""
<main id="main">
  <section class="hero" aria-labelledby="titre">
    <div class="hero__text">
      <h1 id="titre" class="hero__title">Les Merveilles de Chine</h1>
      <p class="hero__lead">Bouchées vapeur, plats servis grésillants sur plaque chauffante, fruits de mer et canard laqué pékinois. Cuisine chinoise et thaïe à Villecresnes, sur place, à emporter ou en livraison.</p>
      <p class="status" data-status><span class="status__dot" aria-hidden="true"></span><span class="status__text">Ouvert du mardi au dimanche</span></p>
      <div class="hero__cta">
        <a class="btn btn--red" href="{TEL}">Réserver une table</a>
        <a class="btn btn--line" href="carte.html">Voir la carte</a>
      </div>
    </div>
    <div class="cols">
      <a class="col col--koi" href="#maison-titre"><img src="assets/img/koi-960.webp" srcset="assets/img/koi-960.webp 960w, assets/img/koi-1920.webp 1920w" sizes="(max-width: 900px) 100vw, 40vw" alt="Carpes koï orange, blanches et dorées dans le bassin du restaurant" width="960" height="640" fetchpriority="high"><span class="col__label">Le bassin<br>aux koï</span><span class="btn btn--red btn--sm col__btn">Découvrir</span></a>
      <a class="col" href="carte.html#viandes">{plate('23', 'Travers de porc façon King Do', lazy=False)}<span class="col__label">Viandes</span><span class="btn btn--red btn--sm col__btn">La carte</span></a>
      <a class="col" href="carte.html#suggestions">{plate('n4b', 'Pad thaï au bœuf', lazy=False)}<span class="col__label">Suggestions</span><span class="btn btn--red btn--sm col__btn">La carte</span></a>
      <a class="col" href="carte.html#mer">{plate('f1', 'Crevettes au sel et poivre', lazy=False)}<span class="col__label">Fruits de mer</span><span class="btn btn--red btn--sm col__btn">La carte</span></a>
    </div>
  </section>

  <section class="section" aria-labelledby="plats-titre">
    <div class="wrap">
      {sechead('人气菜', 'plats-titre', "Les plats qu'on commande le plus")}
      <div class="wheel" data-wheel>
        <div class="wheel__ring">
          <div class="wheel__plate">{''.join(f'<img src="assets/img/plats/{ITEMS[c][4]["photo"]}.webp" alt="{e(ITEMS[c][1])}" width="408" height="408" loading="lazy" decoding="async" data-i="{n}"{"" if n == 0 else " hidden"}>' for n, c in enumerate(featured))}</div>
          <ul class="wheel__names" role="tablist" aria-label="Plats">{''.join(f'<li style="--a:{n * 45}deg"><button type="button" role="tab" data-i="{n}" aria-selected="{"true" if n == 0 else "false"}">{e(short[c])}</button></li>' for n, c in enumerate(featured))}</ul>
        </div>
        <div class="wheel__info" aria-live="polite">{''.join(f'<div class="wheel__item" data-i="{n}"{"" if n == 0 else " hidden"}><p class="wheel__code">{c}</p><h3>{e(ITEMS[c][1])}</h3><p class="wheel__en" lang="en">{e(ITEMS[c][2])}</p><p class="wheel__price">{ITEMS[c][3]} €</p><a class="btn btn--red" href="carte.html#{c}">Voir sur la carte</a></div>' for n, c in enumerate(featured))}</div>
      </div>
    </div>
  </section>

  <nav class="chips-band" aria-label="Rubriques de la carte">
    <div class="wrap chips">{strip}</div>
  </nav>

  <section class="section" aria-labelledby="canard-titre">
    <div class="wrap">
      {sechead('北京烤鸭', 'canard-titre', 'Le canard laqué pékinois')}
      <div class="duck">
        <div class="duck__head reveal">
          <p class="duck__price">75 €<span>pour 2</span></p>
          <p class="duck__lead">Notre spécialité : un demi canard à partager à deux, servi en trois services. Pensez à le commander en réservant votre table.</p>
          <p><a class="btn btn--red" href="{TEL}">Réserver le canard</a></p>
        </div>
        <ol class="steps reveal">
          <li><b>Les crêpes</b><span>Le canard tranché, roulé dans une crêpe de blé avec sauce barbecue, poireau, concombre et carotte.</span></li>
          <li><b>Le sauté</b><span>Le reste du canard, sauté au gingembre et ciboulette, au basilic, au saté ou à la citronnelle, avec nouilles, riz cantonais ou riz rouge.</span></li>
          <li><b>Le bouillon</b><span>Un bol de bouillon de canard pour finir.</span></li>
        </ol>
      </div>
      <div class="dishes">
        <article class="dish reveal">
          <div class="dish__media"><img src="assets/img/plats/fondue.webp" alt="Légumes, champignons et fruits de mer de la fondue" width="784" height="262" loading="lazy" decoding="async"></div>
          <p class="tag">Pour deux</p>
          <h3>Les fondues</h3>
          <p>À partager, avec légumes et vermicelles.</p>
          <ul class="dish__list"><li><span>S2 Royale aux fruits de mer</span><b>89 €</b></li><li><span>S3 Variée, mer et viandes</span><b>79 €</b></li></ul>
        </article>
        <article class="dish reveal">
          <div class="dish__media"><img src="assets/img/plats/langouste.webp" alt="Deux queues de langouste" width="799" height="389" loading="lazy" decoding="async"></div>
          <p class="tag">Sur réservation</p>
          <h3>La queue de langouste</h3>
          <p>Sautée au sel et poivre, ou au gingembre et à la ciboulette.</p>
          <ul class="dish__list"><li><span>S4 Queue de langouste sautée</span><b>49 €</b></li></ul>
        </article>
      </div>
    </div>
  </section>

  <section class="section collage" aria-labelledby="maison-titre">
    <div class="collage__pics" aria-hidden="true">
      <img class="p1" src="assets/img/koi-960.webp" alt="" width="960" height="640" loading="lazy" decoding="async">
      <img class="p2" src="assets/img/plats/17.webp" alt="" width="408" height="408" loading="lazy" decoding="async">
      <img class="p3" src="assets/img/plats/v7.webp" alt="" width="408" height="408" loading="lazy" decoding="async">
      <img class="p4" src="assets/img/plats/shumai.webp" alt="" width="759" height="285" loading="lazy" decoding="async">
      <img class="p5" src="assets/img/plats/33.webp" alt="" width="408" height="408" loading="lazy" decoding="async">
    </div>
    <div class="wrap collage__text reveal">
      <span class="ghost" aria-hidden="true" lang="zh">锦鲤</span>
      <h2 id="maison-titre">Un pavillon au toit vert, au bord d'un bassin de carpes koï</h2>
      <p>Le pavillon se repère de loin sur l'avenue, avec son toit de pagode, son auvent rouge et ses deux lions à l'entrée.</p>
      <ul class="facts">
        <li><b>Terrasse</b> aux beaux jours</li>
        <li><b>Salle climatisée</b> et accessible</li>
        <li><b>Paiement</b> CB, espèces, tickets restaurant</li>
        <li><b>Livraison</b> dès 30 €</li>
      </ul>
    </div>
  </section>

  <section id="menus" class="section" aria-labelledby="menus-titre">
    <div class="wrap">
      {sechead('套餐', 'menus-titre', 'Deux menus complets', "Une entrée, un plat, un accompagnement et un dessert, à choisir dans chaque liste.")}
      <div class="menus">{''.join(menu_block(m) for m in DATA['menus'])}</div>
    </div>
  </section>

  <section id="commander" class="order" aria-labelledby="commander-titre">
    <div class="wrap order__inner">
      <div class="order__head reveal">
        <span class="ghost ghost--light" aria-hidden="true" lang="zh">外卖</span>
        <h2 id="commander-titre">Envie de manger chez vous ?</h2>
        <a class="order__phone" href="{TEL}">{PHONE}</a>
        <p>Un appel suffit, le midi comme le soir, du mardi au dimanche.</p>
      </div>
      <div class="order__ways">
        <div class="reveal"><h3>À emporter</h3><p>Donnez les numéros des plats lus sur <a href="carte.html">la carte</a>, puis passez prendre votre commande au restaurant.</p></div>
        <div class="reveal"><h3>En livraison</h3><p>À Villecresnes, Mandres-les-Roses, Marolles-en-Brie et Santeny, dès 30 € de commande.</p></div>
      </div>
    </div>
  </section>

  <section id="questions" class="section" aria-labelledby="faq-titre">
    <div class="wrap faq">
      {sechead('问答', 'faq-titre', 'Vos questions')}
      <div class="faq__list">{''.join(f'<details class="qa"><summary>{e(q)}<span class="qa__icon" aria-hidden="true"></span></summary><p>{e(a)}</p></details>' for q, a in FAQ)}</div>
    </div>
  </section>

  <section id="infos" class="section section--panel" aria-labelledby="infos-titre">
    <div class="wrap">
      {sechead('地址', 'infos-titre', 'Infos pratiques')}
      <div class="info-cards">
        <div class="info-card">
          <h3>Horaires</h3>
          {HOURS}
        </div>
        <div class="info-card">
          <h3>Réserver, commander</h3>
          <p><a class="info-card__phone" href="{TEL}">{PHONE}</a></p>
          <p>Par téléphone, aux heures d'ouverture.</p>
        </div>
        <div class="info-card">
          <h3>Adresse</h3>
          <p class="info-card__big">2 avenue du Maréchal<br>de Lattre de Tassigny</p>
          <p>{CITY}</p>
          <p><a class="textlink" href="{MAPS}" target="_blank" rel="noopener">Itinéraire</a></p>
        </div>
      </div>
      <div class="map" data-map data-src="{MAP_EMBED}">
        <div class="map__consent">
          <h3>Plan d'accès</h3>
          <p>Le plan est fourni par Google Maps. En l'affichant, vous acceptez que Google dépose des cookies et reçoive des données de navigation, comme votre adresse IP. Rien n'est chargé tant que vous n'avez pas accepté.</p>
          <p><a href="https://policies.google.com/privacy?hl=fr" target="_blank" rel="noopener">Politique de confidentialité de Google</a></p>
          <div class="map__actions">
            <button class="btn btn--red" type="button" data-map-accept>Accepter et afficher le plan</button>
            <a class="btn btn--line" href="{MAPS}" target="_blank" rel="noopener">Ouvrir dans Google Maps</a>
          </div>
        </div>
      </div>
    </div>
  </section>
</main>
""" + footer()
    (ROOT / "index.html").write_text(html, encoding="utf-8")


# ------------------------------------------------------------------ carte
def row(item):
    code, name, en, price, *o = item
    spicy = f' {CHILI}<span class="sr-only">(épicé)</span>' if o and o[0].get("spicy") else ""
    return (f'<li class="row" id="{code}" data-code="{code}"><span class="row__code">{code}</span>'
            f'<span class="row__name">{e(name)}{spicy}<span class="row__en" lang="en">{e(en)}</span></span>'
            f'<span class="row__price">{price} €</span></li>')


def build_carte():
    tabs = f'<a href="#specialites">Spécialités<span>{len(DATA["specials"])}</span></a><a href="#menus">Menus<span>{len(DATA["menus"])}</span></a>' + "".join(f'<a href="#{s["id"]}">{e(s["title"])}<span>{len(s["items"])}</span></a>' for s in DATA["sections"])
    sections = []
    for s in DATA["sections"]:
        photos = [i for i in s["items"] if len(i) > 4 and i[4].get("photo")]
        figs = "".join(f'<figure>{plate(i[4]["photo"], i[1])}<figcaption><b>{i[0]}</b> {e(i[1])}</figcaption></figure>' for i in photos)
        sections.append(f"""<section id="{s['id']}" class="carte-section" data-filterable aria-labelledby="h-{s['id']}">
  <div class="wrap">
    <div class="rowhead"><h2 id="h-{s['id']}">{e(s['title'])}</h2><p class="rowhead__aside" lang="en">{e(s['en'])}, {len(s['items'])} plats</p></div>
    <div class="carte-photos" aria-hidden="true">{figs}</div>
    <ul class="list">{''.join(row(i) for i in s['items'])}</ul>
  </div>
</section>""")

    html = head(
        "Carte et prix | Les Merveilles de Chine, Villecresnes",
        f"La carte des Merveilles de Chine à Villecresnes : {COUNT} plats avec leurs prix, canard laqué, fondues, pad thaï, plaques chauffantes et menus à 30 et 33 €.",
        "carte.html", schema=restaurant_schema(full_menu=True), image="assets/img/plats/canard.webp", page="page-carte",
    ) + header("carte") + f"""
<main id="main">
  <section class="carte-hero" aria-labelledby="carte-titre">
    <div class="wrap">
      <span class="ghost" aria-hidden="true" lang="zh">菜单</span>
      <h1 id="carte-titre">La carte</h1>
      <p class="carte-hero__lead">{COUNT} plats, quatre spécialités et deux menus. Prix nets. Pour commander, notez le numéro en rouge et appelez le <a href="{TEL}">{PHONE}</a>.</p>
    </div>
  </section>

  <nav class="carte-nav" aria-label="Rubriques de la carte">
    <div class="wrap carte-nav__inner">
      <div class="tabs">{tabs}</div>
      <div class="search" role="search">
        {SEARCH}
        <label class="sr-only" for="search">Rechercher un plat ou un numéro</label>
        <input id="search" type="search" placeholder="Un plat ou un numéro" autocomplete="off">
      </div>
    </div>
  </nav>

  <div class="carte-body">
    <div class="wrap">
      <p class="legend"><span>{CHILI} Épicé</span><span>« Sur plaque chauffante » : servi grésillant à table.</span><span id="search-status" role="status" aria-live="polite"></span></p>
    </div>

    <section id="specialites" class="carte-section" data-hide-on-search aria-labelledby="h-specialites">
      <div class="wrap">
        <div class="rowhead"><h2 id="h-specialites">Nos spécialités</h2><p class="rowhead__aside">Réservation conseillée</p></div>
        <div class="shots shots--two">{''.join(special_card(s) for s in DATA['specials'])}</div>
      </div>
    </section>

    <section id="menus" class="carte-section" data-hide-on-search aria-labelledby="h-menus">
      <div class="wrap">
        <div class="rowhead"><h2 id="h-menus">Nos menus</h2><p class="rowhead__aside">Entrée, plat, accompagnement et dessert au choix</p></div>
        <div class="menus">{''.join(menu_block(m) for m in DATA['menus'])}</div>
      </div>
    </section>

    {''.join(sections)}
    <p class="empty wrap" hidden>Aucun plat ne correspond. Essayez « canard », « basilic » ou un numéro comme « F23 ».</p>

    <div class="wrap footnote">
      <p>Prix nets en euros, service compris, boissons non comprises. Photos non contractuelles. Merci de nous signaler toute allergie ou restriction alimentaire : la liste des 14 allergènes principaux est disponible au restaurant. L'abus d'alcool est dangereux pour la santé, à consommer avec modération.</p>
    </div>
  </div>
</main>
""" + footer()
    (ROOT / "carte.html").write_text(html, encoding="utf-8")


# ------------------------------------------------------------------ pages annexes
def build_privacy():
    html = head("Confidentialité | Les Merveilles de Chine", "Cookies, données personnelles et Google Maps sur le site des Merveilles de Chine.",
                "confidentialite.html", robots="noindex, follow", page="page-plain") + header("privacy") + """
<main id="main" class="section plain">
  <div class="wrap">
    <h1>Confidentialité</h1>
    """ + split("Cookies.", "<p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. Les polices de caractères et les images sont hébergées sur le site lui-même.</p>") + """
    """ + split("Google Maps.", """<p>Le plan d'accès de la page d'accueil est fourni par Google Maps. Il n'est chargé que si vous cliquez sur « Accepter et afficher le plan ». Google peut alors déposer des cookies et recevoir votre adresse IP, selon sa <a href="https://policies.google.com/privacy?hl=fr" target="_blank" rel="noopener">politique de confidentialité</a>.</p>
      <p>Votre choix n'est pas enregistré : il ne vaut que pour la page affichée. À chaque nouvelle visite, le plan reste masqué tant que vous n'avez pas cliqué de nouveau.</p>""") + """
    """ + split("Photos.", "<p>Les photos de plats sont celles de la carte du restaurant. Photos non contractuelles.</p>") + """
  </div>
</main>
""" + footer()
    (ROOT / "confidentialite.html").write_text(html, encoding="utf-8")


def build_404():
    html = head("Page introuvable | Les Merveilles de Chine", "Cette page n'existe pas. Retrouvez la carte et les infos du restaurant.", "404.html",
                robots="noindex", page="page-plain") + header("404") + """
<main id="main" class="section notfound">
  <div class="wrap">
    <span class="ghost" aria-hidden="true" lang="zh">迷路</span>
    <h1>Page introuvable</h1>
    """ + split("Erreur 404.", """<p class="big">Cette page n'existe pas ou a changé d'adresse.</p>
      <p><a class="btn btn--red" href="carte.html">Voir la carte</a> <a class="btn btn--line" href="index.html">Accueil</a></p>""") + """
  </div>
</main>
""" + footer()
    for a, b in (('href="index.html', 'href="/index.html'), ('href="carte.html', 'href="/carte.html'), ('href="confidentialite.html', 'href="/confidentialite.html'),
                 ('href="assets/', 'href="/assets/'), ('src="assets/', 'src="/assets/'), ('href="#', 'href="/index.html#')):
        html = html.replace(a, b)
    (ROOT / "404.html").write_text(html, encoding="utf-8")


def build_seo_files():
    today = datetime.date.today().isoformat()
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    urls = [("", "1.0"), ("carte.html", "0.9")]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE}/{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n" for u, p in urls)
        + "</urlset>\n", encoding="utf-8")
    lines = [
        "# Les Merveilles de Chine", "",
        "> Restaurant chinois et thaï à Villecresnes (94440, Val-de-Marne). Sur place, à emporter et en livraison.", "",
        f"- Adresse : {ADDRESS}, {CITY}",
        f"- Téléphone (réservation et commande) : {PHONE}",
        "- Horaires : du mardi au dimanche, de 11h45 à 14h30 et de 18h30 à 22h30. Fermé le lundi.",
        "- Livraison : Villecresnes, Mandres-les-Roses, Marolles-en-Brie, Santeny, dès 30 € de commande.",
        "- Paiement : carte bancaire, espèces, tickets restaurant.", "",
        "## Pages", "",
        f"- [Accueil]({SITE}/) : présentation, commande à emporter, plats phares, canard laqué, menus, questions fréquentes, infos pratiques",
        f"- [La carte]({SITE}/carte.html) : {COUNT} plats numérotés avec leurs prix, spécialités et menus", "",
        "## Spécialités", "",
    ] + [f'- {x["code"]} {x["name"]} : {x["price"]} € {x["per"]}'.rstrip() for x in DATA["specials"]] + ["", "## Menus", ""] \
      + [f'- {m["code"]} {m["name"]} : {m["price"]} €' for m in DATA["menus"]] + [""]
    for sec in DATA["sections"]:
        lines += [f"## {sec['title']}", ""] + [f"- {i[0]} {i[1]} : {i[3]} €" for i in sec["items"]] + [""]
    (ROOT / "llms.txt").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    build_index()
    build_carte()
    build_privacy()
    build_404()
    build_seo_files()
    print(f"OK: {COUNT} plats, {len(DATA['specials'])} spécialités, {len(DATA['menus'])} menus")

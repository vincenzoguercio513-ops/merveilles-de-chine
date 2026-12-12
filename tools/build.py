"""Génère index.html et carte.html à partir de data/menu.json.

Usage : python tools/build.py
Pour modifier un prix ou un plat, éditez data/menu.json puis relancez ce script.
"""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data/menu.json").read_text(encoding="utf-8"))
CREDITS = json.loads((ROOT / "assets/credits.json").read_text(encoding="utf-8"))

PHONE = "01 45 69 51 61"
TEL = "tel:+33145695161"
ADDRESS = "2 avenue du Maréchal de Lattre de Tassigny"
CITY = "94440 Villecresnes"
MAPS = "https://maps.app.goo.gl/XT6tvj67gV193KpM7"
DISHES_COUNT = sum(len(s["items"]) for s in DATA["sections"])

I = {
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "flame": '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.07-2.14-.22-4.05 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.15.43-2.29 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>',
    "pot": '<path d="M2 12h20"/><path d="M20 12v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8"/><path d="m4 8 16-4"/><path d="m8.86 6.78-.45-1.81a2 2 0 0 1 1.45-2.43l1.94-.48a2 2 0 0 1 2.43 1.46l.45 1.8"/>',
    "star": '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
    "menu": '<line x1="4" x2="20" y1="7" y2="7"/><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="17" y2="17"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "steam": '<path d="M17.7 7.7a2.5 2.5 0 1 1 1.8 4.3H2"/><path d="M9.6 4.6A2 2 0 1 1 11 8H2"/><path d="M12.6 19.4A2 2 0 1 0 14 16H2"/>',
    "bag": '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
    "smile": '<circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2"/><line x1="9" x2="9.01" y1="9" y2="9"/><line x1="15" x2="15.01" y1="9" y2="9"/>',
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "print": '<polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect width="12" height="8" x="6" y="14"/>',
}


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{I[name]}</svg>')


def img(name, alt, cls="", w=900, h=600, lazy=True, sizes="(max-width: 760px) 100vw, 50vw"):
    c = f' class="{cls}"' if cls else ""
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img{c} src="assets/img/{name}.webp" alt="{e(alt)}" width="{w}" height="{h}"{load}>'


def head(title, desc, canonical):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0f1d1a">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="restaurant">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="assets/img/koi-1920.webp">
<meta property="og:locale" content="fr_FR">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/playfair-normal-400-600-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/karla-normal-400-700-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/fonts.css">
<link rel="stylesheet" href="assets/css/styles.css">
<script type="application/ld+json">
{json.dumps({
    "@context": "https://schema.org", "@type": "Restaurant", "name": "Les Merveilles de Chine",
    "servesCuisine": ["Chinoise", "Thaïlandaise"], "priceRange": "€€", "telephone": "+33145695161",
    "address": {"@type": "PostalAddress", "streetAddress": ADDRESS, "postalCode": "94440", "addressLocality": "Villecresnes", "addressCountry": "FR"},
    "hasMenu": "carte.html", "acceptsReservations": "True",
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": o, "closes": c} for o, c in (("11:45", "14:30"), ("18:30", "22:30"))],
}, ensure_ascii=False)}
</script>
</head>
<body>
<a class="skip-link" href="#main">Aller au contenu</a>
"""


def header(active, solid=False):
    home = "" if active == "home" else "index.html"
    links = [("La maison", f"{home}#maison"), ("Signatures", f"{home}#signatures"), ("Menus", "carte.html#menus"), ("Infos", f"{home}#infos")]
    nav = "".join(f'<a href="{h}">{t}</a>' for t, h in links)
    carte_cur = ' aria-current="page"' if active == "carte" else ""
    return f"""<header class="site-header{' site-header--solid' if solid else ''}">
  <div class="container">
    <a class="brand" href="index.html" aria-label="Les Merveilles de Chine, accueil">
      <span class="seal brush" aria-hidden="true">龍</span>
      <span class="brand__name">Les Merveilles de Chine<small>Villecresnes</small></span>
    </a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu">{icon('menu')}</button>
    <nav id="nav" class="nav" aria-label="Navigation principale">
      {nav}
      <div class="nav__cta">
        <a class="btn btn--gold" href="carte.html"{carte_cur}>{icon('book')}La carte</a>
        <a class="btn" href="{TEL}">{icon('phone')}Réserver</a>
      </div>
    </nav>
  </div>
</header>
"""


HOURS = f"""<table class="hours">
  <caption class="sr-only">Horaires d'ouverture</caption>
  <tbody>
    <tr data-day="1"><th scope="row">Lundi</th><td>Fermé</td></tr>
    <tr data-day="2,3,4,5,6,0"><th scope="row">Du mardi au dimanche</th><td>11h45 à 14h30, puis 18h30 à 22h30</td></tr>
  </tbody>
</table>"""


def footer():
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a class="brand" href="index.html"><span class="seal brush" aria-hidden="true">龍</span><span class="brand__name">Les Merveilles de Chine<small>Villecresnes</small></span></a>
        <p>Cuisine chinoise et thaïlandaise, bouchées vapeur, plats sur fonte et canard laqué pékinois. Sur place, à emporter et en livraison.</p>
      </div>
      <div>
        <h4>Nous trouver</h4>
        <ul>
          <li>{ADDRESS}<br>{CITY}</li>
          <li><a href="{MAPS}" target="_blank" rel="noopener">Itinéraire Google Maps</a></li>
          <li><a href="{TEL}">{PHONE}</a></li>
        </ul>
      </div>
      <div>
        <h4>Horaires</h4>
        <ul>
          <li>Du mardi au dimanche</li>
          <li>Midi : 11h45 à 14h30</li>
          <li>Soir : 18h30 à 22h30</li>
          <li>Fermé le lundi</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Les Merveilles de Chine. Tous droits réservés.</span>
      <span><a href="carte.html">La carte</a> · <a href="credits.html">Confidentialité et crédits</a> · <button class="link-btn" type="button" data-consent-reset>Gérer les cookies</button></span>
    </div>
  </div>
</footer>
<div class="mobile-bar" aria-label="Actions rapides">
  <a class="btn btn--gold" href="carte.html">{icon('book')}La carte</a>
  <a class="btn" href="{TEL}">{icon('phone')}Appeler</a>
</div>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""


def menu_card(m, teaser=False):
    feat = " menu-card--featured" if m.get("featured") else ""
    per = f'<small>{e(m["per"])}</small>' if m.get("per") else ""
    dl = "".join(
        f'<div><dt>{e(k)}</dt><dd><ul>{"".join(f"<li>{e(x)}</li>" for x in v)}</ul></dd></div>' for k, v in m["courses"]
    )
    tag = "a" if teaser else "article"
    href = ' href="carte.html#menus"' if teaser else ""
    return f"""<{tag} class="menu-card{feat} reveal"{href}>
  <span class="menu-card__tag">{e(m['tag'])}</span>
  <h3>{e(m['name'])}</h3>
  <p class="menu-card__price">{m['price']}<sup>€</sup>{per}</p>
  <dl>{dl}</dl>
</{tag}>"""


# --------------------------------------------------------------------- index
def build_index():
    sig = [
        ("dish--xl", "canard-laque", "Canard laqué pékinois en crêpe de riz", "Canard laqué pékinois", "Servi en trois services, à partager à deux.", "59,90 €", "Signature", 800, 600),
        ("dish--tall", "nouilles", "Nouilles sautées au wok", "Nouilles sautées du chef", "Crevettes, bœuf et poulet, saisis au wok.", "8,00 €", None, 900, 1200),
        ("", "dimsum", "Raviolis aux crevettes dans un panier vapeur", "Assortiment à la vapeur", "Raviolis, bouchées et boules de cristal.", "5,50 €", None, 900, 600),
        ("", "homard-maison", "Homard au sel et poivre servi par la maison", "Homard sel & poivre", "Ou à la vapeur, selon votre envie.", "29,00 €", "Photo maison", 563, 334),
        ("", "boeuf-fonte", "Bœuf grésillant sur plat en fonte", "Bœuf citronnelle sur fonte", "Servi grésillant à table. Épicé.", "11,00 €", None, 900, 600),
    ]
    cards = []
    for i, (cls, im, alt, t, d, p, chip, w, h) in enumerate(sig):
        chip_html = f'<span class="chip">{icon("star")}{chip}</span>' if chip else ""
        cards.append(f"""<article class="dish {cls} reveal reveal-d{i % 3}">
  {img(im, alt, w=w, h=h, sizes="(max-width: 960px) 100vw, 60vw")}
  <div class="dish__body"><div>{chip_html}<h3>{t}</h3><p>{d}</p></div><span class="price-tag">{p}</span></div>
</article>""")
    teaser_menus = [m for m in DATA["menus"] if m["name"] in ("Menu Conseillé", "Menu du Chef", "Menu Thaï Fruits de mer", "Menu Gastronomique")]

    html = head(
        "Les Merveilles de Chine, restaurant chinois et thaï à Villecresnes",
        "Restaurant chinois et thaïlandais à Villecresnes : bouchées vapeur, plats sur fonte, fruits de mer et canard laqué pékinois. Ouvert du mardi au dimanche. Réservation au 01 45 69 51 61.",
        "https://merveilles-de-chine.onrender.com/",
    ) + header("home") + f"""
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="hero__media">
      <img src="assets/img/koi-1920.webp" srcset="assets/img/koi-960.webp 960w, assets/img/koi-1920.webp 1920w" sizes="100vw" alt="" width="1920" height="1280" fetchpriority="high">
    </div>
    <div class="container hero__inner">
      <div class="hero__copy">
        <p class="status" data-status role="status"><span class="status__dot" aria-hidden="true"></span><span class="status__text">Ouvert du mardi au dimanche, midi et soir</span></p>
        <h1 id="hero-title" class="display">Cuisine chinoise et thaïlandaise à Villecresnes</h1>
        <p class="hero__lead">Bouchées vapeur cuites minute, plats grésillants sur fonte, Saint-Jacques au wok et canard laqué pékinois en trois services. Une salle calme et climatisée, pour le déjeuner comme pour le dîner.</p>
        <div class="hero__actions">
          <a class="btn btn--gold btn--lg" href="carte.html">{icon('book')}Découvrir la carte</a>
          <a class="btn btn--ghost btn--lg" href="{TEL}">{icon('phone')}Réserver · {PHONE}</a>
        </div>
      </div>
      <p class="hero__vertical brush" aria-hidden="true">中華美味</p>
    </div>
  </section>

  <section id="maison" class="section" aria-labelledby="maison-title">
    <div class="container maison">
      <div class="maison__media reveal">
        {img('dimsum', 'Raviolis aux crevettes translucides dans un panier vapeur en bambou', 'photo-main', 900, 600)}
        {img('soupe-maison', 'Soupe de raviolis maison à la ciboulette, servie dans un bol blanc', 'photo-inset', 516, 292)}
        <span class="seal seal-big brush" aria-hidden="true">龍</span>
      </div>
      <div class="reveal reveal-d1">
        <h2 id="maison-title" class="h2">Une cuisine de tradition, généreuse et parfumée</h2>
        <p class="lead">Aux Merveilles de Chine, la carte voyage de Canton à Pékin et jusqu'en Thaïlande : vapeur délicate, wok ardent, basilic et citronnelle. Une adresse familiale où l'on vient pour la fraîcheur des plats et la gentillesse du service.</p>
        <ul class="pillars">
          <li><div><h3>La vapeur, notre fierté</h3><p>Raviolis aux crevettes, boules de cristal, bouchées pékinoises : nos clients les citent en premier.</p></div></li>
          <li><div><h3>Le grésillement de la fonte</h3><p>Bœuf, canard, gambas ou Saint-Jacques arrivent à table encore crépitants sur leur plat en fonte.</p></div></li>
          <li><div><h3>Une touche de Thaïlande</h3><p>Basilic thaï, citronnelle, soupe et salade relevées : deux menus thaï dédiés.</p></div></li>
        </ul>
      </div>
    </div>
  </section>

  <section id="signatures" class="section section--sepia" aria-labelledby="sig-title">
    <div class="container">
      <div class="section-head reveal">
        <div>
          <h2 id="sig-title" class="h2">Les plats qu'on vient chercher</h2>
          <p class="lead">Une sélection de la carte, des bouchées vapeur aux grandes pièces à partager.</p>
        </div>
        <a class="btn btn--ghost-dark" href="carte.html">Voir toute la carte</a>
      </div>
      <div class="bento">
        {''.join(cards)}
      </div>
      <p class="small-note" style="margin-top:1rem">Photos d'illustration, sauf mention « photo maison ».</p>
    </div>
  </section>

  <section id="canard" class="section section--dark" aria-labelledby="canard-title">
    <div class="container ritual">
      <div class="reveal">
        {img('canard', 'Canard laqué pékinois découpé, peau dorée et brillante', 'ritual__img', 900, 676)}
      </div>
      <div class="reveal reveal-d1">
        <h2 id="canard-title" class="h2">Le canard laqué pékinois en trois services</h2>
        <p class="lead">Un plat de fête, préparé pour deux, qui se déguste en trois temps.</p>
        <ol class="steps">
          <li><div><h3>La peau croustillante</h3><p>Roulée dans de fines crêpes de riz avec ciboulette et sauce caramélisée.</p></div></li>
          <li><div><h3>La chair sautée</h3><p>Saisie au wok avec du gingembre, accompagnée de nouilles sautées aux légumes.</p></div></li>
          <li><div><h3>Le consommé</h3><p>Un bouillon de canard pour clore le repas en douceur.</p></div></li>
        </ol>
        <div class="ritual__price">
          <span class="amount">59 €<small>la ½ pièce, pour 2</small></span>
          <span class="amount">78 €<small>en menu complet, pour 2</small></span>
        </div>
        <p style="margin-top:1.75rem"><a class="btn btn--gold" href="{TEL}">{icon('phone')}Le réserver par téléphone</a></p>
      </div>
    </div>
  </section>

  <section id="menus" class="section" aria-labelledby="menus-title">
    <div class="container">
      <div class="section-head reveal">
        <div>
          <h2 id="menus-title" class="h2">Sept menus, de 24 à 78 €</h2>
          <p class="lead">Entrée, plat, accompagnement et dessert. Menu conseillé, menu du chef, menus thaï, gastronomique au homard ou festin de canard laqué.</p>
        </div>
        <a class="btn" href="carte.html#menus">{icon('book')}Détail des menus</a>
      </div>
      <div class="menus menus--teaser">
        {''.join(menu_card(m, teaser=True) for m in teaser_menus)}
      </div>
    </div>
  </section>

  <section class="section section--dark" aria-labelledby="praise-title">
    <div class="container">
      <div class="section-head reveal">
        <div>
          <h2 id="praise-title" class="h2">Ce que nos clients disent le plus souvent</h2>
        </div>
      </div>
      <div class="praise">
        <div class="praise__item reveal"><h3>Des plats frais</h3><p>Une cuisine savoureuse et de qualité, avec une mention spéciale pour la vapeur.</p></div>
        <div class="praise__item reveal reveal-d1"><h3>Un service souriant</h3><p>Une équipe aimable et attentionnée, du premier accueil au dessert.</p></div>
        <div class="praise__item reveal reveal-d2"><h3>Une salle calme</h3><p>Un cadre reposant pour un déjeuner rapide comme pour un dîner qui prend son temps.</p></div>
        <div class="praise__item reveal reveal-d3"><h3>Idéal en famille</h3><p>Beaucoup de choix, des plats à partager et un bon rapport qualité-prix.</p></div>
      </div>
    </div>
  </section>

  <section id="infos" class="section section--sepia" aria-labelledby="infos-title">
    <div class="container">
      <div class="section-head reveal">
        <div>
          <h2 id="infos-title" class="h2">Infos pratiques</h2>
        </div>
      </div>
      <div class="infos">
        <div class="reveal">
          <div class="info-block">
            <h3>{icon('clock')}Horaires</h3>
            {HOURS}
          </div>
          <div class="info-block">
            <h3>{icon('pin')}Adresse</h3>
            <address>{ADDRESS}<br>{CITY}</address>
            <a class="btn btn--ghost-dark" href="{MAPS}" target="_blank" rel="noopener">Itinéraire</a>
          </div>
          <div class="info-block">
            <h3>{icon('phone')}Réservation</h3>
            <a class="phone-big" href="{TEL}">{PHONE}</a>
            <p class="small-note" style="margin-top:.75rem">Réservation par téléphone uniquement.</p>
          </div>
          <div class="info-block">
            <h3>{icon('bag')}Services</h3>
            <ul class="tags">
              <li>Sur place</li><li>À emporter</li><li>Livraison</li><li>Terrasse</li><li>Climatisation</li><li>CB, espèces, Tickets Restaurant</li>
            </ul>
            <p class="small-note" style="margin-top:.85rem">Livraison à Villecresnes, Mandres-les-Roses, Marolles-en-Brie et Santeny (minimum 30 €).</p>
          </div>
        </div>
        <div class="map reveal reveal-d1" data-map data-src="https://www.google.com/maps?q=Les+Merveilles+de+Chine,+2+Avenue+du+Mar%C3%A9chal+de+Lattre+de+Tassigny,+94440+Villecresnes&amp;output=embed">
          <div class="map__consent">
            <p class="map__title">Plan d'accès</p>
            <p>Le plan est fourni par Google Maps. En l'affichant, vous acceptez que Google dépose des cookies et reçoive des données de navigation, comme votre adresse IP. Rien n'est chargé tant que vous n'avez pas accepté.</p>
            <p class="map__links"><a href="https://policies.google.com/privacy?hl=fr" target="_blank" rel="noopener">Politique de confidentialité de Google</a></p>
            <div class="map__actions">
              <button class="btn" type="button" data-map-accept>Accepter et afficher le plan</button>
              <a class="btn btn--ghost-dark" href="{MAPS}" target="_blank" rel="noopener">Ouvrir dans Google Maps</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</main>
""" + footer()
    (ROOT / "index.html").write_text(html, encoding="utf-8")


# --------------------------------------------------------------------- carte
def dish_row(item):
    name, price, *opt = item
    o = opt[0] if opt else {}
    icons = ""
    if o.get("star"):
        icons += f'<span class="ic ic--star" title="Recommandé">{icon("star")}<span class="sr-only">Recommandé</span></span>'
    if o.get("spicy"):
        icons += f'<span class="ic ic--spicy" title="Épicé">{icon("flame")}<span class="sr-only">Épicé</span></span>'
    if o.get("iron"):
        icons += f'<span class="ic ic--iron" title="Servi sur plat en fonte">{icon("pot")}<span class="sr-only">Servi sur plat en fonte</span></span>'
    photo = o.get("photo")
    thumb = (f'<img class="dish-row__thumb" src="assets/img/{photo}.webp" alt="" width="64" height="64" loading="lazy" decoding="async">'
             if photo else '<span class="dish-row__thumb--empty"></span>')
    cls = "dish-row" + (" has-photo" if photo else "") + (" is-star" if o.get("star") else "")
    return f"""<li class="{cls}">{thumb}<div class="dish-row__name"><span class="t">{e(name)}</span><span class="dish-row__icons">{icons}</span><span class="leader" aria-hidden="true"></span></div><span class="dish-row__price">{price} €</span></li>"""


def build_carte():
    alts = {
        "dimsum": "Raviolis aux crevettes en panier vapeur", "soupe-maison": "Soupe de raviolis maison",
        "nems": "Assiette de nêms croustillants", "boeuf-fonte": "Bœuf sauté servi sur plat en fonte",
        "canard": "Canard laqué découpé", "trois-delices-maison": "Trois délices aux ananas, photo maison",
        "homard-maison": "Homard au sel et poivre, photo maison", "riz-cantonais": "Riz cantonais aux crevettes",
    }
    chips = "".join(f'<a href="#{s["id"]}"><span class="brush" aria-hidden="true">{s["zh"]}</span>{e(s["title"])}</a>' for s in DATA["sections"])
    chips += '<a href="#menus"><span class="brush" aria-hidden="true">宴</span>Menus</a><a href="#vins"><span class="brush" aria-hidden="true">酒</span>Vins</a>'

    sections = []
    for s in DATA["sections"]:
        sections.append(f"""<section id="{s['id']}" class="carte-section" data-filterable aria-labelledby="h-{s['id']}">
  <div class="container carte-section__grid">
    <div class="carte-section__aside">
      <p class="carte-section__zh" aria-hidden="true">{s['zh']}</p>
      <h2 id="h-{s['id']}">{e(s['title'])}</h2>
      <p>{e(s['intro'])}</p>
      {img(s['photo'], alts.get(s['photo'], s['title']), w=900, h=600)}
    </div>
    <ul class="dishes">
      {''.join(dish_row(i) for i in s['items'])}
    </ul>
  </div>
</section>""")

    wine_dots = {"Vins blancs": "#e8d79a", "Vins rosés": "#eaa59a", "Vins rouges": "#7a1f2b"}
    wines = []
    for w in DATA["wines"]:
        regions = "".join(
            f'<h4>{e(r)}</h4><table><thead><tr><th class="sr-only">Vin</th><th>75 cl</th><th>37 cl</th></tr></thead><tbody>'
            + "".join(f'<tr><td>{e(n)}</td><td class="p">{a} €</td><td class="p">{(b + " €") if b else ""}</td></tr>' for n, a, b in lst)
            + "</tbody></table>" for r, lst in w["regions"])
        wines.append(f'<article class="wine-card reveal"><h3><i style="background:{wine_dots[w["title"]]}" aria-hidden="true"></i>{w["title"]}</h3>{regions}</article>')

    html = head(
        "La carte des Merveilles de Chine, Villecresnes",
        f"La carte complète des Merveilles de Chine : {DISHES_COUNT} plats, cuisine à la vapeur, soupes, nêms, viandes et volailles, fruits de mer, spécialités du chef, menus de 24 € à 78 € et carte des vins.",
        "https://merveilles-de-chine.onrender.com/carte.html",
    ) + header("carte", solid=True) + f"""
<main id="main">
  <section class="page-hero" aria-labelledby="carte-title">
    <div class="page-hero__bg">{img('koi-960', '', w=960, h=640, lazy=False)}</div>
    <div class="container page-hero__inner">
      <div>
        <p class="page-hero__meta">{DISHES_COUNT} plats, 7 menus et une carte des vins</p>
        <h1 id="carte-title" class="display">La carte</h1>
        <p class="lead">De la vapeur au wok, de Canton à Bangkok. Prix nets, service compris.</p>
        <div class="hero__actions" style="margin-top:1.75rem">
          <a class="btn btn--gold" href="#menus">{icon('star')}Voir les menus</a>
          <a class="btn btn--ghost" href="{TEL}">{icon('phone')}Commander · {PHONE}</a>
        </div>
      </div>
      <p class="page-hero__zh" aria-hidden="true">菜單</p>
    </div>
  </section>

  <nav class="carte-nav" aria-label="Rubriques de la carte">
    <div class="container carte-nav__inner">
      <div class="carte-nav__chips">{chips}</div>
      <div class="search" role="search">
        {icon('search')}
        <label class="sr-only" for="search">Rechercher un plat</label>
        <input id="search" type="search" placeholder="Rechercher un plat…" autocomplete="off">
      </div>
    </div>
  </nav>

  <div class="container">
    <div class="legend" aria-label="Légende">
      <span><span class="ic ic--star">{icon('star')}</span>Recommandé</span>
      <span><span class="ic ic--spicy">{icon('flame')}</span>Épicé</span>
      <span><span class="ic ic--iron">{icon('pot')}</span>Servi grésillant sur plat en fonte</span>
      <span id="search-status" role="status" aria-live="polite"></span>
    </div>
  </div>

  {''.join(sections)}
  <p class="no-result container" hidden>Aucun plat ne correspond à votre recherche. Essayez « canard », « vapeur » ou « basilic ».</p>

  <section id="menus" class="section section--sepia" data-hide-on-search aria-labelledby="h-menus">
    <div class="container">
      <div class="section-head">
        <div>
          <h2 id="h-menus" class="h2">Nos menus</h2>
          <p class="lead">Chaque menu comprend entrée, plat, accompagnement et dessert.</p>
        </div>
      </div>
      <div class="menus">
        {''.join(menu_card(m) for m in DATA['menus'])}
      </div>
    </div>
  </section>

  <section id="vins" class="section" data-hide-on-search aria-labelledby="h-vins">
    <div class="container">
      <div class="section-head">
        <div>
          <h2 id="h-vins" class="h2">La carte des vins</h2>
          <p class="lead">Une sélection d'appellations françaises, en bouteille ou en demi-bouteille.</p>
        </div>
      </div>
      <div class="wines">{''.join(wines)}</div>
    </div>
  </section>

  <div class="container carte-footnote">
    <p>Prix en euros, taxes et service compris. Photos d'illustration non contractuelles, sauf mention « photo maison ». Liste des allergènes disponible sur demande auprès de l'équipe. L'abus d'alcool est dangereux pour la santé, à consommer avec modération.</p>
  </div>
</main>
""" + footer()
    (ROOT / "carte.html").write_text(html, encoding="utf-8")


def build_credits():
    rows = "".join(
        f'<li><strong>{e(c["file"])}</strong> : « {e(c["title"].removeprefix("File:"))} », {e(c["artist"]) or "auteur inconnu"}, '
        f'licence {e(c["lic"])}, <a href="{e(c["page"])}" target="_blank" rel="noopener">Wikimedia Commons</a>. Image redimensionnée.</li>'
        for c in CREDITS)
    html = head("Confidentialité et crédits photos, Les Merveilles de Chine", "Crédits et licences des photographies du site.", "https://merveilles-de-chine.onrender.com/credits.html") \
        + header("credits", solid=True) + f"""
<main id="main" class="section" style="padding-top:calc(var(--header-h) + 4rem)">
  <div class="container" style="max-width:860px">
    <h1 class="h2">Confidentialité</h1>
    <p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. Les polices de caractères sont hébergées sur le site lui-même.</p>
    <p>Le plan d'accès de la page d'accueil est fourni par Google Maps. Il n'est chargé que si vous cliquez sur « Accepter et afficher le plan ». Google peut alors déposer des cookies et recevoir votre adresse IP, selon sa <a href="https://policies.google.com/privacy?hl=fr" target="_blank" rel="noopener">politique de confidentialité</a>. Votre choix est enregistré dans votre navigateur (stockage local, sans cookie) et vous pouvez le retirer à tout moment :</p>
    <p><button class="btn btn--ghost-dark" type="button" data-consent-reset>Retirer mon accord pour Google Maps</button></p>
    <h2 class="h2" style="margin-top:3rem">Crédits photos</h2>
    <p>Les photos « maison » (homard, soupe de raviolis, trois délices) et la photo des carpes koï proviennent du restaurant. Les autres photos sont des illustrations sous licence libre :</p>
    <ul style="display:grid;gap:.6rem;padding-left:1.2rem">{rows}</ul>
  </div>
</main>
""" + footer()
    (ROOT / "credits.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build_index()
    build_carte()
    build_credits()
    print(f"OK: {DISHES_COUNT} plats, {len(DATA['menus'])} menus")

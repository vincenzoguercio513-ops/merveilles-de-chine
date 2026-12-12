# Les Merveilles de Chine — site vitrine

Site statique (HTML/CSS/JS, sans dépendance) du restaurant chinois & thaï **Les Merveilles de Chine**, 2 avenue du Maréchal de Lattre de Tassigny, 94440 Villecresnes.

- `index.html` — accueil : la maison, signatures, rituel du canard laqué, menus, infos pratiques
- `carte.html` — la carte complète (109 plats, 7 menus, vins) avec navigation par rubrique et recherche
- `data/menu.json` — **source unique** des plats et des prix

## Modifier un prix ou un plat
1. Éditer `data/menu.json`
2. Lancer `python tools/build.py` (régénère `index.html`, `carte.html`, `credits.html`)
3. Commit + push : Render redéploie automatiquement.

## Déploiement
Hébergé sur Render (Static Site, plan gratuit) — voir `render.yaml`.

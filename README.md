# Les Merveilles de Chine, site vitrine

Site statique (HTML/CSS/JS, sans dépendance) du restaurant chinois & thaï **Les Merveilles de Chine**, 2 avenue du Maréchal de Lattre de Tassigny, 94440 Villecresnes.

- `index.html` : accueil, commande à emporter en 3 étapes, plats phares, canard laqué, fondues, menus, la maison, infos pratiques
- `carte.html` : la carte complète (138 plats numérotés, 4 spécialités, menus M30 et M33) avec onglets par rubrique et recherche
- `data/menu.json` : **source unique** des plats et des prix

## Modifier un prix ou un plat
1. Éditer `data/menu.json`
2. Lancer `python tools/build.py` (régénère `index.html`, `carte.html`, `confidentialite.html`)
3. Commit + push : Render redéploie automatiquement.

## Déploiement
Hébergé sur Render (Static Site, plan gratuit), voir `render.yaml`.

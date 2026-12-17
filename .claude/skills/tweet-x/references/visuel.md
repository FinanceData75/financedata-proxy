# Fabriquer le visuel d'un post

Le visuel est une page HTML (un SVG dessiné en JavaScript) qu'on photographie avec Playwright. Modèles : `dataviz-nvidia-mm200/index.html` (indicateur et précédents), `dataviz-hermes/index.html` (chute depuis un record, logo centré), `dataviz-euro-dollar/index.html` (actif sans logo).

## Étapes
1. **Nouveau dossier** à la racine : `dataviz-<sujet>/` avec `assets/` (police `inter-display-latin-var.woff2`, logo de l'entreprise, `data.js`).
2. **Données** : Yahoo Finance, `query1.finance.yahoo.com/v8/finance/chart/<TICKER>?interval=1wk` (ou `1d`). Calculer l'indicateur sur les clôtures et écrire `window.NV = [[date, cours, indicateur], …]` dans `assets/data.js`. Retirer la ligne en double de la semaine en cours que Yahoo renvoie parfois.
3. **Logo** : Pinterest (`python3 .claude/skills/tweet-x/scripts/pin.py "<marque> logo png transparent"`, images en `i.pinimg.com/originals`), le paquet npm `simple-icons` (Hermès y est, pas LVMH ni Safran) ou un fichier déjà dans le dépôt. Jamais d'image générée par IA. Avec PIL : recadrer sur le logo, puis rendre le blanc transparent (pixels au-dessus de ~240 sur R, G et B → alpha 0).
4. **Copier `index.html`** du modèle et changer : le filtre de dates, l'échelle (`lo`, `hi`, log ou linéaire), les repères (`[10, 100]`), les années, les points entourés (`ring`), les hausses en vert (`seg`), les chiffres (`tag` + `link`), le prix en en-tête et la source.
5. **Exporter** : aperçu avec `node .claude/skills/tweet-x/scripts/capture.js dataviz-<sujet> x insta`, puis la version livrée en HD avec `node .claude/skills/tweet-x/scripts/capture-hd.js dataviz-<sujet>` (4096×3072 et 2160×2700).
6. **Regarder chaque PNG** avant de l'envoyer : rien ne doit se chevaucher, le texte doit rester dans les marges.

## Les formats (objet `P` dans la page)
| Clé `?f=` | Taille | Usage |
|---|---|---|
| `q` | 1600×1200 (4:3) | X : le format par défaut |
| *(aucune)* | 1080×1350 (4:5) | Instagram, Facebook |
| `x` | 1200×675 (16:9) | X, si on le demande |
| `c` | 800×800 | carré |

Chaque format a ses marges, tailles de police, épaisseurs de trait et décalages d'étiquettes dans `P`. Pour un nouveau format, partir du plus proche et ajuster, puis vérifier à l'œil.

## La DA (couleurs des reels)
- Navy `#0b1f44` pour le titre, le prix et l'axe ; gris `#6b7280` pour le sous-titre ; repères `#9aa1ad`.
- Cours grisé `#b9bfc9` ; indicateur orange `#ffab00` (étiquette `#c47c00`).
- Vert `#02BB92` (chiffres en `#00a37f` pour le contraste), rouge `#ff1744`.
- Source en gris très clair `#c4c9d1`.

# Fabriquer le visuel d'un post

Le visuel est une page HTML (du SVG et des `div` dessinés en JavaScript) qu'on photographie avec Playwright.

## Les modèles à copier

On part toujours du modèle le plus proche : copier tout le dossier, puis changer les données, le titre et la source.

| Sujet | Modèle | Ce qu'il montre |
|---|---|---|
| Une action qui s'envole | `dataviz-kri-kri/` | Logo centré au-dessus, courbe rebasée avec aire, +121 % au bout |
| Une action contre son indice | `dataviz-gtt/` | Logo centré au-dessus, deux courbes rebasées : GTT en vert, CAC 40 en gris |
| Un classement | `dataviz-sp500-2026/` | Barres horizontales carrées, logo + nom au-dessus de chaque barre |
| Des gains et des pertes, une valeur hors norme | `dataviz-constructeurs/` | Barres divergentes autour de zéro, barre Ferrari coupée |
| Un bilan ou un sondage | `dataviz-placements-2026/` | Lignes numérotées, chiffres verts ou rouges |
| Meilleures et pires d'un indice | `dataviz-cac40-2026/` | Deux colonnes avec logos |
| Un indicateur et ses précédents | `dataviz-nvidia-mm200/` | Cours grisé, moyenne en orange, points entourés |
| Une chute depuis un record | `dataviz-hermes/` | Baisse en rouge, « plus bas depuis X ans » |
| Un taux, un actif sans logo | `dataviz-taux-france/`, `dataviz-euro-dollar/` | Courbe simple |

Les cinq premiers partagent `assets/common.js` : formats, couleurs, thème clair (sombre avec `?t=s`), `head(titre, sous-titre)`, `foot(source)`, et les aides `div`, `el`, `svg`, `fr` (milliers), `pc` (pourcentage).

## Étapes

1. **Copier le dossier du modèle** en `dataviz-<sujet>/` (garder `assets/common.js`, la police `inter-display-latin-var.woff2`, `logo-financedata-blanc.png` et `logo-financedata-bleu.png`).
2. **Données** : Yahoo Finance, `query1.finance.yahoo.com/v8/finance/chart/<TICKER>?range=1y&interval=1d` (ou `1wk`), User-Agent générique `Mozilla/5.0`. Écrire `window.X = [[date, cours], …]` dans `assets/data.js`. Retirer la ligne en double de la semaine en cours que Yahoo renvoie parfois, et s'arrêter à la dernière clôture citée dans le post.
3. **Logos** dans `assets/logos/` :
   - Pinterest : `python3 .claude/skills/tweet-x/scripts/pin.py "<marque> logo png transparent"`, images en `i.pinimg.com/originals` ;
   - npm `simple-icons` (`npm pack simple-icons@<version>` ; les vieilles versions ont plus de marques, la 9.21.0 a Mercedes et Sandisk) ;
   - un logo déjà dans le dépôt.
   Jamais d'image générée par IA. Avec PIL : rendre le blanc transparent, puis recadrer sur le logo. En version sombre, les `.svg` de `assets/logos/` (et `micron.png`) passent en blanc automatiquement ; un logo qui doit garder sa couleur reste en `.png`. Un logo blanc sur fond de couleur va dans une pastille de sa couleur (Stellantis).
4. **Adapter `index.html`** : titre, sous-titre, données, échelle, étiquettes, source.
5. **Aperçu** : `node .claude/skills/tweet-x/scripts/capture.js dataviz-<sujet> x insta` → `visuel-x.png` (1600×1200) et `visuel-insta.png` (1080×1350). Regarder les deux avec Read : rien ne se chevauche, le titre tient sur une ligne, la source ne touche pas le logo FinanceData.
6. **HD** : `node .claude/skills/tweet-x/scripts/capture-hd.js dataviz-<sujet>` → `visuel-x-hd.png` (4096×3072) et `visuel-insta-hd.png` (2160×2700). Supprimer les aperçus, envoyer les HD.

## Les formats

| Clé `?f=` | Taille | Usage |
|---|---|---|
| `q` | 1600×1200 (4:3) | X : le format par défaut |
| *(aucune)* | 1080×1350 (4:5) | Instagram, Facebook |

`?t=s` donne la version fond sombre bleu.

## La DA claire (par défaut)

Navy `#0b1f44` pour le titre et l'axe, gris `#6b7280` pour le sous-titre, repères `#9aa1ad`, vert `#02BB92` (chiffres `#00a37f`), rouge `#ff1744` (chiffres `#d50f35`), source `#c4c9d1`, logo FinanceData bleu. Barres : dégradé du vert clair `#7ee3c8` au vert `#00a37f`, **carrées, sans fond gris derrière**.

## La DA sombre (`?t=s`, essayée puis abandonnée par l'utilisateur)

- Fond `#05070d` avec deux halos bleus (`rgba(22,64,200,.26)` en bas à gauche, `.12` en haut à droite) et une grille blanche à 2,8 %.
- Titre et chiffres principaux en blanc ; sous-titre `#8a93a8` ; repères `#7d879c` ; source `#4f586c`.
- Vert `#00D964` (chiffres `#00E36A`), rouge `#ff4d6a`, orange `#ffab00`, gris d'un indice de comparaison `#9aa3b5`.
- Barres : dégradé du vert sombre `#0b6b43` au vert vif ; pertes du rouge vif au rouge sombre `#7a1a2b`. **Carrées, sans fond gris derrière.**
- Logo FinanceData blanc en bas à droite.

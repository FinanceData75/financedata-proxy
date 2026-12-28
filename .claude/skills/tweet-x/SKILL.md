---
name: tweet-x
description: Écrit un post X (Twitter) viral FinanceData et fabrique son visuel (graphique, classement en barres, tableau) sur fond blanc, exporté en HD (4096×3072 pour X, 2160×2700 pour Instagram). Titre choc qui arrête le scroll et donne envie de liker ou partager, faits chiffrés qui apportent de la vraie valeur, emojis bien placés, question directe au public, $TICKER, moins de 280 caractères, plus la réponse à poster dessous (nuance et mention AMF). À utiliser quand l'utilisateur demande un tweet, un post X ou Twitter, un post viral, des idées de tweets, un visuel ou une data-viz à poster sur X, Instagram ou Facebook, ou dit « fais le texte du post », « fais le visuel », « un tweet sur <action> », « titre punchy ».
argument-hint: "<sujet ou actu> [actif] [visuel existant]"
---

# Post X viral FinanceData

On fabrique un post qui **arrête le scroll**, **apporte une vraie info** et **donne envie de liker, partager ou répondre**. Le public : des particuliers qui investissent, pas forcément experts. Le but : être reconnu comme l'expert qui sort les chiffres que personne n'a.

À lire avant d'écrire :
- [references/titres.md](references/titres.md) : **les formules de titres choc** et ce que l'utilisateur a refusé. Le plus important.
- [references/visuel.md](references/visuel.md) : comment fabriquer le visuel, les modèles à copier, la DA sombre.
- [references/exemple-nvidia.md](references/exemple-nvidia.md) et [references/exemple-hermes.md](references/exemple-hermes.md) : deux posts complets avec l'historique des corrections.

## Ce qu'on livre

1. **Le post**, dans un bloc de code (copie en un clic), 280 caractères maximum, vérifiés avec `python3 .claude/skills/tweet-x/scripts/compte.py post.txt`.
2. **Deux autres titres** à tester, chacun dans son bloc.
3. **La réponse à poster juste dessous** : la nuance qui rend le post crédible, puis « Ceci n'est pas un conseil en investissement. »
4. **Le visuel** en HD (X 4096×3072, Instagram 2160×2700), regardé avec Read puis envoyé avec SendUserFile.
5. **`dataviz-<sujet>/post-x.md`** : le post, les titres, la réponse et la vérification de chaque chiffre (date, source, valeur exacte).
6. En deux ou trois lignes : ce qui est à revérifier avant de poster (un cours qui a bougé, un chiffre approximatif).

Tout en français, en vouvoyant les lecteurs. Commit et push à la fin.

## Choisir un sujet qui peut devenir viral

Un bon sujet coche au moins deux cases :
- **Un contraste qui surprend** : un yaourt qui fait +121 %, Ferrari qui gagne 40 fois plus que Volkswagen par voiture.
- **Un chiffre que personne n'a calculé** : bénéfice par voiture, gain en euros plutôt qu'en dollars. C'est ce qui fait l'expert.
- **Un classement** : top 5, meilleurs et pires, qui a gagné en 2026. On veut savoir qui est dedans.
- **Une question qui oblige à se positionner** : « Vous avez 10 000 € à placer, vous les mettez où ? ».
- **Une pépite peu connue**, de préférence française.
- **Une actu du jour** : chute record, rebond sur un niveau historique, résultat, dégradation d'analyste.

Si on manque d'idées, propose 5 sujets variés à l'utilisateur avant de produire.

## Le titre : la moitié du travail

Le titre est **la première ligne du post et le titre du visuel** (sans l'emoji). Méthode dans [references/titres.md](references/titres.md) : écrire au moins 5 titres avec des formules différentes, les noter, garder le meilleur. En bref :
- un sujet connu de tous ou une image simple (un yaourt, Ferrari) ;
- un chiffre concret et rond (« 117 000 € », « +121 % ») ;
- un verbe fort (« gagne », « a écrasé », « s'effondre ») ;
- une émotion (surprise, envie, peur, fierté) ;
- 8 mots maximum, zéro jargon, 100 % vrai.

## Le corps du post

```
<emoji> <Titre choc>

<Le chiffre qui prouve, en une ligne>

<Le pourquoi, en une accroche courte> <emoji>
<emoji> <Fait chiffré 1>
<emoji> <Fait chiffré 2>
<emoji> <Fait chiffré 3>

<Question directe aux lecteurs> $TICKER
```

Exemple validé (Kri Kri, 239 caractères) :
```
🥛 Un yaourt grec a fait +121 % en Bourse cette année.

Kri Kri : de 19 € à 42 € en moins d'un an.

Son secret ? L'export 🚀
📈 Ventes 2025 : +28 %
🌍 Yaourt vendu à l'étranger : +46 %
🇬🇧 Royaume-Uni : +63 %

Vous la connaissiez ? $KRI
```

Les règles :
- **Chaque ligne apporte un chiffre ou une explication.** Une ligne sans info est coupée.
- **Le pourquoi** est ce qui fait la valeur : pourquoi ça monte, comment elle gagne autant, ce que les autres ne voient pas.
- **Une comparaison** rend le chiffre parlant : « Ferrari vend 13 640 voitures par an. Volkswagen, près de 9 millions. » ou « +148 % en 5 ans (CAC 40 : +15 %) ».
- **Les emojis** : un en tête, puis un par ligne de chiffres comme puce. Un 🤯 ou 👀 peut ponctuer le fait le plus fort. Pas plus.
- **Des phrases courtes**, une idée par ligne, une ligne vide entre les blocs.
- **La fin** : un payoff puissant, de forme variée (avis tranché, conclusion forte, règle, phrase qui fait réfléchir, question). Pas toujours une question : voir `posts-quotidiens/ATELIER.md`. Quand c'est une question, elle inclut le lecteur et appelle une réponse facile : « Vous la connaissiez ? », « Lequel vous surprend le plus ? », « Vous les mettez où ? 👇 ». Sur X, les réponses comptent plus que les likes.
- **Le $TICKER** à la fin (cashtag). Pas de hashtags, pas de lien dans le post, pas de lettres en gras Unicode.
- **Jamais** « achetez », « c'est le moment », ni promesse de gain.

## La réponse sous le post

```
Attention : <la nuance chiffrée : contre-exemple, charge exceptionnelle, volatilité, hors dividendes>.

Ceci n'est pas un conseil en investissement.
```
Elle répond d'avance aux contradicteurs. Exemples : « Renault et Stellantis sont plombés par des charges exceptionnelles (9,3 Md€ liés à Nissan, 25,4 Md€) », « Moderna partait de très bas (−90 % depuis 2021) ».

## Le visuel

Détails et modèles dans [references/visuel.md](references/visuel.md). Les règles qui viennent des retours de l'utilisateur :
- **Fond blanc par défaut**, la DA des reels (`assets/common.js`). Le fond sombre bleu existe (`?t=s`) mais l'utilisateur préfère le clair.
- **Le titre du visuel = le titre du post**, sans emoji. Un sous-titre gris qui dit ce que montre le graphique. **Rien d'autre sous le sous-titre** : pas de chiffres clés, pas de ventes, pas de marge (ils vont dans le post).
- **Graphique d'une action : le logo de l'entreprise centré, juste sous le sous-titre, au-dessus du graphique** (comme Hermès, Kri Kri, GTT). Pas de logo au bout de la courbe.
- **Un seul message par visuel.** Le sujet seul, sans concurrent ajouté, sauf si la comparaison est le sujet (GTT contre le CAC 40).
- **Le bon graphique** :
  - une évolution → une courbe avec l'aire, le chiffre final en gros au bout ;
  - une action contre son marché → deux courbes rebasées à 0 %, le sujet en vert, l'indice en gris ;
  - un classement → **barres horizontales carrées**, logo + nom au-dessus, chiffre au bout ;
  - des gains et des pertes → **barres divergentes** autour d'un axe zéro, vert à droite, rouge à gauche ;
  - une valeur hors norme → barre **coupée** par une diagonale (Ferrari) ;
  - un sondage ou un bilan → lignes numérotées, chiffres en vert ou rouge.
- **Barres carrées, jamais arrondies, et sans fond grisé derrière.**
- **Les logos** sur Pinterest (`scripts/pin.py`), npm `simple-icons` ou dans le dépôt. **Jamais d'image générée par IA.** En version sombre (`?t=s`), les logos monochromes passent en blanc automatiquement.
- **La source** en tout petit en bas à gauche, le logo FinanceData en bas à droite. Elle ne doit pas toucher le logo : la raccourcir en version Instagram.

## Vérifier avant de livrer

- Chaque chiffre se recalcule sur les données (Yahoo Finance : `query1.finance.yahoo.com/v8/finance/chart/<TICKER>`), en disant si c'est une clôture et de quel jour.
- Un rapport d'entreprise (ventes, bénéfice, marge) se vérifie par recherche web sur la source officielle, avec la période (exercice décalé : Toyota finit en mars).
- Les mots forts (« la plupart », « record », « pire depuis ») se prouvent, sinon on les retire ou on prévient l'utilisateur.
- Le titre et le post disent la même chose que le visuel (même chiffre, même date).
- Les caractères sont comptés avec `compte.py` (emojis et € comptent double).

## Conseils de publication à rappeler

- Poster l'image sans lien, puis la réponse tout de suite.
- Répondre aux premiers commentaires dans l'heure.
- Viser un moment où les marchés sont suivis, par exemple vers 15h30 à l'ouverture de Wall Street.

## Ce qu'on sait / ce qu'on teste

**Retours de l'utilisateur (décembre 2026) :**
- Titres « punchy », « choc », qui donnent envie de liker ou partager. Un emoji pour attirer l'œil ou clarifier.
- Il faut apporter de la valeur : le pourquoi, des chiffres qu'on ne trouve pas ailleurs.
- Les faits s'écrivent en toutes lettres (« 2019 → ×9,7 » n'est pas clair).
- La fin s'adresse directement aux gens.
- Visuels : fond blanc (le sombre a été essayé puis abandonné), logo centré au-dessus du graphique d'une action, minimalistes, rien sous le sous-titre, barres carrées sans fond gris, pas de concurrent ajouté au visuel.
- Export en qualité maximale. Pas d'image IA.

**À tester :** titre en question contre titre en affirmation ; question fermée (« Vous la connaissiez ? ») contre question ouverte (« Vous les mettez où ? ») ; post avec ou sans comparaison à un concurrent connu.

Après chaque post, demande à l'utilisateur les impressions, les réponses et les reposts au bout de 24 h, puis mets à jour cette section et [references/titres.md](references/titres.md).

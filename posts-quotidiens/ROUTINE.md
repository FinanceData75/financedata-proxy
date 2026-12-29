# Les 5 posts du jour (X et Facebook)

**La livraison et le choix des sujets sont décrits dans `ATELIER.md`, qui prime** (depuis le 28/12/2026) : pas de brouillon Buffer créé par la routine, heures 8h, 9h, 15h, 16h, 18h.

Suivie chaque matin par la tâche planifiée. But : 5 posts prêts dans Buffer **en brouillon**, que l'utilisateur relit et valide.
**Ne jamais publier ni programmer directement** (`saveToDraft: true` partout), sauf si l'utilisateur change cette ligne.

Style, titres et ton : `.claude/skills/tweet-x/SKILL.md` et `references/titres.md`, à lire en premier. Ce fichier-ci prime pour la livraison
(pas de dossier `dataviz-…`, pas de commit, pas de version Instagram, sauf demande : `format: "insta"` sur le post donne un <id>-insta.png vertical).

## Le but : une analyse de pro, avec une conviction

Demande de l'utilisateur : donner de l'alpha à des investisseurs particuliers, les faire gagner ou leur éviter de perdre. Il a refusé les constats (« X a perdu 60 % »)
et les leçons générales (« diversifiez », « un prix bas n'est pas une bonne affaire ») : « bullshit ». Chaque post défend **une thèse qu'on pourrait contredire** :

1. **La position**, claire : « on préfère Nvidia à AMD », « on passe notre tour », « trop tôt », « le dossier qu'on préfère dans le pétrole ».
2. **La preuve** : 2 ou 3 chiffres qui font la décision, pas la performance seule. Prix payé (PER sur bénéfices attendus), révisions des bénéfices, croissance, marge,
   trésorerie, dette et échéances, rendement et sa couverture. Dire ce que le prix suppose déjà.
3. **Ce que le marché ne voit pas ou voit mal** : c'est là qu'est l'alpha.
4. **Ce qui nous donnerait tort** : le risque ou le chiffre précis, dans le post ou dans la réponse.

Test : un lecteur pro peut-il répondre « non, parce que… » ? Sinon, ce n'est pas une thèse. Varier : au moins une idée positive et une mise en garde par jour.
Calculer le PER soi-même : dernière clôture ÷ bénéfice par action attendu, avec l'exercice et la source (deux sources concordantes, sinon le signaler dans `verif`).
Les convictions sont des propositions : l'utilisateur les valide avant publication. Une opinion argumentée, oui ; « achetez », « vendez » ou une promesse de gain, non.
Si l'utilisateur ou FinanceData détient la valeur, ou si l'entreprise est un partenaire, le post doit le dire : poser la question dans le résumé. Champ `utile` : la thèse en une phrase.

### Le visuel aussi doit être utile

Une courbe de cours seule n'apprend rien. Un bon graphique **répond à une question que l'investisseur se pose** et peut changer sa décision, sans lire le post.
Au moins 2 visuels sur 3 montrent un **calcul maison**, pas un cours brut :

- **Est-ce cher ?** PER comparés entre concurrents, ou face à la croissance attendue.
- **Que s'est-il passé les autres fois ?** Issue de tous les cas passés, échecs compris, jamais les seuls bons exemples.
- **Combien de temps ?** Années pour récupérer une perte, durée de détention et part de placements gagnants.
- **Est-ce solide ?** Trésorerie contre dette à rembourser, dividende contre trésorerie générée.
- **Idée reçue testée** : acheter au plus haut, rallye de Noël, « ça a déjà trop baissé ».

Dire « part des placements gagnants depuis 1950 », pas « vos chances de gagner ». Si le calcul ne montre rien de net ou est biaisé (entreprises disparues absentes), changer de sujet.

### Les formats que l'utilisateur veut (prioritaires)

Des filtres qui sortent des **noms**, pas des leçons générales sur l'investissement. Chaque jour, au moins 3 posts parmi :

- **Filtre chiffré** : PEG < 1, ventes, révisions, dette. Dire combien d'actions testées et combien passent.
- **Le piège** : une action qui semble peu chère mais dont les bénéfices sont révisés en baisse.
- **À suivre / à éviter** : lecture du graphique (MM50, MM200, record, RSI), avec le critère affiché.
- **Achats d'initiés** : qui, combien, à quel prix, et le cours depuis.
- **Statistique testée** sur tout l'historique d'un indice.

```bash
python3 posts-quotidiens/tendance.py t.json 2026-12-21   # dernière clôture
python3 posts-quotidiens/valorisation.py t.json v.json   # prévisions, révisions, dette
python3 posts-quotidiens/filtre.py t.json v.json         # PEG et tendance croisés
python3 posts-quotidiens/inities.py                      # achats d'initiés US, 30 jours
```

### Le modèle visuel : TrendSpider (demande de l'utilisateur, avec Rand Group)

Au moins 1 ou 2 visuels par jour au type `annote`. Style validé par l'utilisateur : **fond blanc, minimaliste, une simple ligne (jamais de chandeliers)**, bleu nuit et gris, et **une seule couleur vive réservée au point le plus important** (`cle: 1`, un seul par visuel). Pas de grille.
Couleur vive (`accent`) : `"rouge"` pour un danger ou une alerte, bleu (par défaut) pour une opportunité. Jamais les deux sur un visuel. Comparer des entreprises : types `ferrari` et `carte` (fin d’ATELIER.md), pas ce modèle. Autres classements : même type avec `lignes` (`nom`, `valeur`, `cle: 1` pour LA ligne à voir), le reste en gris. Barres épaisses et serrées, angles droits (peu d'espace entre elles, réglé dans le modèle).

**Titre du visuel** : catchy, 7 mots maximum, une image forte ou une tension, jamais une description. « Nike : les analystes ont sorti la hache », « 141 actions testées, 13 survivantes », « La ligne que Nvidia ne doit pas casser ». Le sous-titre explique la donnée en clair.
**Première ligne du tweet** : elle doit arrêter le scroll seule. Un chiffre choc, un contraste ou un mystère (« Palantir plonge de 31 %. Lui, il achète pour 122 M$. »). Écrire 5 accroches, garder la meilleure. Elle ne répète pas le titre du visuel.
Aussi fort que possible, mais vrai : chaque mot de l'accroche doit résister à un contradicteur qui a les données (vérifier « a tenu », « jamais », « seulement »).

Texte : l'accroche dit ce qui vient de se passer, puis les précédents chiffrés, le niveau qui invalide, un payoff court (voir `ATELIER.md`). On s'inspire de la recette, jamais de leurs images ni de leurs textes.
**Ton naturel** (demande de l'utilisateur, 23/12/2026) : écrire comme un investisseur qui parle à ses abonnés, avec « on » (jamais « je » ni « nous »). Des phrases complètes qui s'enchaînent, pas une pile de mini-lignes ni de « label : chiffre ». Une seule idée et 2 ou 3 chiffres maximum, expliqués en mots simples. Un avis assumé, une question qu'on poserait à l'oral. Pas de « Pour nous, … Et vous ? » à chaque post.
X refuse la lecture automatique : pour Rand Group, travailler à partir des captures fournies par l'utilisateur, ne pas inventer leur style.

```bash
python3 posts-quotidiens/configurations.py t.json            # configurations rares
python3 posts-quotidiens/precedents.py NVDA w nvda.json 2026-12-21   # données + tous les précédents
```

**Logo obligatoire** quand le visuel parle d'une entreprise ou d'un actif : **en couleur, avec le nom, centré** entre le sous-titre et le graphique, proche des deux mais aéré (réglé dans le modèle). `logo` : fichier de `assets/logos/couleur/` ; `nom` : le nom affiché à côté. Si le logo contient déjà le nom (fichiers `couleur/*-nom.*`), ne pas mettre `nom`. **Toujours préférer le logo officiel complet, symbole et lettrage de la marque** ; à défaut, demander le fichier à l'utilisateur plutôt que d'écrire le nom dans notre police. Nike : `couleur/nike-nom.png` (lettrage recomposé, à remplacer par le fichier officiel dès qu'on l'a). `logoEchelle` (1,5 environ) pour les logos sur deux étages. Marques officiellement noires (Nike, Palantir, Apple, Uber) : rester en noir, ne pas inventer de couleur. Logo manquant : `logo.js`.

Visuel `annote` : `titre`, `sousTitre`, `data` (sortie de precedents.py), `depuis`, `log`, `mois: 1` (axe en mois), `mm` (libellé de la moyenne), `legendeA` et `legendeDy` (sa position), `rsi` (libellé), `unite`, `accent`, `source`, `sourceCourte`,
`annotations` : `date`, `texte` (2 lignes), `cle: 1` pour le point vif, `prix` ou `rsi: 1`, `dx`, `dy`, `signe: "croix"` (échec) ou `"coche"` (réussite) à la place du point, décalé de la courbe avec `sx`, `sy` pour ne pas la cacher. Un signe OU un texte sur un même point, jamais les deux. Montrer aussi les précédents ratés, dans le visuel ou la réponse.

**Une seule couleur par graphique, pâle puis vive à partir du pic** (choix de l'utilisateur, 24/12/2026 : deux couleurs « ça ne va pas », tout gris non plus). `accent: "#couleur vive"` = couleur de la marque ou de l'actif (Salesforce `#00a1e0`, Atlassian `#1868db`, Rheinmetall rouge `#ff1f3d`, Hermès `#f37021`, or `#f5a300`, indice `#1f5eff`), et `colorie: [{de, a: "pic", couleur: "#teinte pâle", force: .22}, {de: "pic", force: .65}]`. Annotations simples en texte : le record (date et prix) et le cours actuel. Jamais de flèches de mesure, de pointillés ni de gros pourcentage posé sur le graphique. Comparaison de 2 valeurs : `series: [{nom, data, couleur, simple: 1}]`, celle qui compte en vif avec dégradé, l'autre en simple ligne pâle de la même teinte (`simple: 1`). Seules les croix restent rouges. Données quotidiennes quand on annote un record.

**Bord droit et euro** (demande de l'utilisateur, 24/12/2026) : `prixDessous: 1` aligne la fin de la courbe sur la fin du logo FinanceData et place le cours actuel sous le point. Jamais d'espace avant € (« 1 207€ »), y compris dans les textes d'annotation.

**Action contre indice** : `series` avec `mise: 10000` (affiche des euros), `ans: 1` (années en bas) ; l'action en vert (`#12b76a`) si elle gagne, l'indice en gris avec `simple: 1`. Même base des deux côtés : hors dividendes pour les deux.

**Performances annuelles** : `annees: [["2000", -10.14], …]` donne une barre par année, verte en hausse (`#12b76a`), rouge en baisse. Écrire « en % » dans le sous-titre (pas de % sur les barres, ils se chevauchent). `decimales: 1` pour les petites variations. Classement : `plus: 1` affiche le signe +.

**Un seul point mis en avant par visuel** : la zone coloriée doit raconter le tweet (ex. or : 2011 à 2020, les 9 ans d'attente). `periode` et `chute` (flèches) existent encore mais ne plus les utiliser : l'utilisateur ne veut pas de flèches.

**Titre du visuel : on comprend exactement de quoi on parle, sans lire le tweet** (demande de l'utilisateur, 24/12/2026) : nom de l'actif + ce qui lui arrive, avec le chiffre clé si possible (« Salesforce a perdu 58 % depuis son record »). Et catchy : un mot fort, un contraste ou une question (« L'IA massacre Salesforce : −58 % », « Atlassian s'écroule, son patron achète »), jamais une phrase plate. Pas de formule mystérieuse (« L'or a déjà fait le coup », « L'idole est tombée »). Le sous-titre donne la raison ou la période.

Pièges : un PEG très bas vient souvent d'un rebond (bénéfice de départ écrasé) ou d'un pic de cycle (Micron). Vérifier chaque achat d'initié cité dans le dépôt SEC : OpenInsider contient des saisies fausses.
« On évite » est un avis argumenté ; jamais « vendez ».

## Le lot

- **3 posts au moins avec visuel** (graphique maison) et **2 au plus avec une belle photo**.
- Cinq sujets et cinq formules de titre différents. Au moins un sujet français, un sujet d'actualité (moins de 48 h) et un contraste entre marques connues
  (Ferrari contre Volkswagen : 44 000 impressions ; Hermès : 31 000 ; les valeurs peu connues : environ 600). Pas plus de deux chutes par jour.
- Heures (Paris) : 08:30 photo, 11:30 visuel, 13:30 photo, 15:45 visuel, 18:30 visuel. Le sujet le plus fort va à 15:45. Le week-end, sujets intemporels.

## Étapes

Travailler dans `L=<scratchpad>/lot`, hors du dépôt.

1. **Déjà traité** : Buffer `get_account`, `list_channels`, puis `list_posts` (30 derniers jours, envoyés, programmés et brouillons). Ne pas reprendre un sujet
   des 14 derniers jours. S'il y a déjà des brouillons du jour créés par cette routine, s'arrêter et le dire.
2. **Radar** : `python3 posts-quotidiens/radar.py $L/radar.json`, plus 2 ou 3 recherches web sur l'actualité (vérifier l'année des articles).
   `^TNX` est un taux : citer son niveau, jamais sa variation en %.
3. **Choisir 5 sujets**, écrire 5 titres par sujet, garder le meilleur.
4. **Données** : `python3 posts-quotidiens/cours.py <TICKER> <début> $L/x.json [--hebdo] [--eur]` écrit la série et affiche les repères à citer. Comparer des sommes en euros : `--eur`.
5. **Photos** : `python3 posts-quotidiens/photos.py "<requête en anglais>" $L/p1`, regarder `planche.jpg`, puis
   `python3 posts-quotidiens/photos.py --prendre $L/p1 <n°> $L/<id>.jpg`. Essayer 2 ou 3 requêtes. Il faut une photo spectaculaire, nette, en rapport direct avec le texte.
   Écarter : ce qui ressemble à une image IA ou 3D, les filigranes, les banques d'images clichés, une personne reconnaissable associée à une mauvaise nouvelle.
   Jamais de photo prise sur Google, Pinterest ou un site de presse (droits d'auteur). Si `credit` n'est pas vide, l'ajouter à la fin du post, sur X et Facebook.
6. **Écrire `$L/posts.json`** (format ci-dessous), puis `node posts-quotidiens/rendu.js $L/posts.json`.
7. **Contrôler** : `python3 posts-quotidiens/controle.py $L/posts.json`, regarder chaque image avec Read (rien ne se chevauche, logo lisible) et recalculer chaque chiffre.
8. **Buffer** : pour chaque image, `upload_asset` avec `file` puis `curl --fail-with-body -X PUT --data-binary @image "<url>"`. Puis `create_post` avec
   `saveToDraft: true`, `mode: customScheduled`, `dueAt` à l'heure du post, `schedulingType: automatic`, `assets: [{image: {id, metadata: {altText}}}]` :
   - canal `twitter` : le texte `x`, image `<id>-x.png` ou la photo ;
   - canal `facebook` : le texte `facebook`, la même image `<id>-x.png` ou la photo, `metadata.facebook.type: "post"`.
     S'il n'y a pas de canal `facebook`, le dire et donner les textes Facebook dans le résumé.
   Ne jamais écrire sur les canaux LinkedIn et Instagram.
9. **Résumé** en français : les 5 posts (heure, texte, réponse à poster sous le tweet), les sources, ce qui est à revérifier, et le rappel que tout attend la validation dans Buffer.

## Exactitude

- Un chiffre qui n'est pas vérifié ne sort pas. Cours : seulement des clôtures, avec leur date. Résultats d'entreprise : communiqué officiel ou deux sources concordantes.
- « Record », « plus bas depuis », « jamais » : seulement si le radar ou une source le prouve (l'historique du radar fait 10 ans).
- Moins de 5 sujets solides : livrer moins de posts et le dire, plutôt que de remplir.
- Jamais de conseil d'achat ou de vente, ni de rumeur. Jamais d'image générée par IA.
- Si un outil ou un site est bloqué, ne pas contourner : livrer ce qui est prêt et dire ce qui bloque.

## Format de `posts.json`

```json
{"date": "2026-12-22", "posts": [
  {"id": "2-amd", "heure": "11:30", "x": "…", "facebook": "…", "reponse": "…", "alt": "…", "verif": "…", "utile": "…",
   "visuel": {"type": "courbe", "titre": "AMD a écrasé Nvidia en 2026", "sousTitre": "Performance en Bourse depuis le 1er janvier", "logo": "amd.svg", "logoEchelle": 0.75, "unite": "%",
     "series": [{"nom": "AMD", "data": "amd.json", "couleur": "vert"}, {"nom": "Nvidia", "data": "nvda.json", "couleur": "gris"}],
     "reperes": [{"date": "2026-10-06", "texte": "Record", "couleur": "navy"}],
     "source": "Clôtures du … au …, hors dividendes · Source : Yahoo Finance", "sourceCourte": "…"}},
  {"id": "4-noel", "heure": "08:30", "x": "…", "facebook": "…", "reponse": "…", "alt": "…", "verif": "…", "utile": "…", "photo": "4-noel.jpg"}]}
```

- `x` : 280 caractères au plus, un seul $TICKER, ni lien ni hashtag. `facebook` : le même sujet raconté en plus long, avec le pourquoi, et la mention « Ceci n'est pas un conseil en investissement. »
- `courbe` : `unite` « % » rebase à 0, sinon « € » ou « $ ». La première série est le sujet. Couleurs : `vert`, `rouge`, `gris`, `navy`.
- `barres` : `lignes: [{"nom", "logo", "valeur", "couleur": "rouge", "etiquette"}]`, 4 à 9 lignes triées, `unite`, `decimales`, `sansSigne` (% sans le +), couleur `gris` pour le point de comparaison, `reference: {"valeur", "texte"}`. Des valeurs positives et négatives donnent des barres divergentes.
- Logos : `assets/logos/`. Pour en ajouter : `npm pack simple-icons@9.21.0`, puis `node posts-quotidiens/logo.js <dossier icons> nike puma`.

**Trouver un logo** : page `https://companieslogo.com/<nom-de-l-entreprise>/logo/`, prendre le fichier `<TICKER>_BIG` (logo complet avec le nom, version pour fond clair, sans `.D`), l'enregistrer dans `assets/logos/couleur/<nom>-nom.png`.

**Accroche** (demande de l'utilisateur, 28/12/2026) : la première ligne fait 5 à 7 mots, seule sur sa ligne, avec un verbe fort. Les chiffres viennent ensuite.

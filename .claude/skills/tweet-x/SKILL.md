---
name: tweet-x
description: Écrit un post X (Twitter) FinanceData qui fait réagir, et son visuel de graphique dans la DA des reels. Titre en première ligne, faits écrits en toutes lettres, question directe au public, $TICKER, moins de 280 caractères, plus la réponse à poster dessous (contre-exemple et mention AMF). À utiliser quand l'utilisateur demande un tweet, un post X ou Twitter, un thread, un visuel ou une data-viz à poster sur X, ou dit « fais le texte du post ». Fonctionne aussi pour Facebook et Instagram en changeant le format du visuel.
argument-hint: "<sujet ou actu> [actif] [visuel existant]"
---

# Post X FinanceData

On écrit un post X court qui arrête le scroll, se comprend sans rien connaître à la bourse et pousse les gens à répondre. Le modèle est le post Nvidia du 16 décembre 2026, avec son historique de corrections, dans [references/exemple-nvidia.md](references/exemple-nvidia.md). Lis-le avant d'écrire.

Ces règles viennent des retours de l'utilisateur sur ce premier post. Ce sont de bonnes hypothèses, pas des lois : après chaque publication, demande les chiffres (impressions, réponses, reposts) et mets à jour « Ce qu'on sait / ce qu'on teste ».

## Ce qu'on livre

1. **Le post**, dans un bloc de code pour qu'il se copie d'un clic, sous les 280 caractères.
2. **Deux autres titres** à tester, chacun dans son bloc.
3. **La réponse à poster juste dessous** : le contre-exemple qui rend le post crédible, puis « Ceci n'est pas un conseil en investissement. »
4. **Le visuel** au format 4:3 (1600×1200), voir plus bas. Si l'utilisateur en a déjà un, on écrit le texte pour qu'il réponde à l'image.
5. En deux ou trois lignes : ce qui est à revérifier avant de poster (un cours qui bouge, une semaine pas finie).

Tout en français, en vouvoyant les lecteurs.

## La structure du post

```
🚨 <Titre : l'actif + un fait intrigant, sans jargon>

<Le contexte en une phrase : rareté ou précédent chiffré>

<Fait 1, écrit en toutes lettres, avec l'année et la durée>
<Fait 2, pareil>

<Question directe aux lecteurs, qui les inclut> $TICKER
```

### Le titre (première ligne)
- C'est elle qui décide de tout : on y met **l'actif connu de tous** et **une promesse ou une tension** qu'on ne résout pas tout de suite.
- Modèles qui ont plu : « 🚨 Nvidia est sur LA ligne qui l'a fait exploser 2 fois », « Nvidia : rebond historique ou début de la chute ? », « Ce niveau a déjà fait ×11 sur Nvidia. Elle vient d'y revenir. »
- **On dit que c'est historique plutôt que d'expliquer l'indicateur.** L'utilisateur a refusé « le prix moyen de ses 4 dernières années » : ça ralentit, et le graphique montre déjà la ligne.
- Un seul emoji au maximum, en tête (🚨, 👀). Pas de MAJUSCULES sur toute la ligne : un mot en capitales (« LA ligne ») suffit.

### Le corps
- **Les faits s'écrivent en toutes lettres.** « 2019 → ×9,7 » a été jugé pas clair. On écrit « En 2019, l'action a été multipliée par 9,7 en 2 ans et demi. »
- Chaque fait porte une année, un chiffre et une durée. La durée évite de laisser croire à un gain rapide.
- Des phrases courtes, une idée par ligne, une ligne vide entre les blocs.
- « Rare » se prouve par un compte : « elle ne l'avait touchée que 2 fois en 7 ans ».

### La fin
- **Une question qui parle aux gens et les inclut** : « Et vous, vous croyez au rebond cette fois ? ». C'est ce qui fait répondre, et sur X les réponses comptent plus que les likes.
- « Vous avez du Nvidia en portefeuille ? Vous gardez ou vous lâchez ? » fait plus réagir mais touche à une décision d'investissement : à garder pour les cas où la réponse AMF est bien postée dessous.
- Le **$TICKER** (cashtag) va à la fin : il fait apparaître le post dans les recherches sur l'action. Pas de hashtags.

### Ce qu'on évite
- Les liens dans le post (X les montre moins) : le lien va en réponse si besoin.
- Les « lettres en gras » Unicode : X et les moteurs de recherche les lisent mal.
- Le jargon (moyenne mobile, RSI, PER…) dans le titre. Il peut apparaître dans la réponse ou sur l'image.
- « Achetez », « c'est le moment », toute promesse de gain.

## La réponse sous le post

```
Attention, ça ne marche pas à tous les coups : <contre-exemple chiffré, avec l'année>.

Ceci n'est pas un conseil en investissement.
```
Elle répond d'avance aux contradicteurs et évite le biais du survivant (on ne montre pas que ce qui a marché).

## Le visuel

Même DA que les reels : minimaliste, on ne fait ressortir que ce qui compte. Le modèle est [dataviz-nvidia-mm200/index.html](../../../dataviz-nvidia-mm200/index.html) ; la méthode est détaillée dans [references/visuel.md](references/visuel.md).

- **En-tête :** logo de l'entreprise, puis le nom en très gros, avec **le prix à droite sur la même ligne, même couleur (navy)**. Sous-titre gris : ce que montre le graphique.
- **Graphique :** le cours **grisé**, l'indicateur en couleur (orange pour une moyenne), avec une étiquette courte posée sur la courbe (« moyenne 200 semaines »).
- **Ce qui ressort :** les moments clés entourés (vert pour ce qui a marché, rouge pour aujourd'hui), la hausse qui suit en vert, et **seulement les chiffres** (« ×9,7 », « ×11 ») reliés à la courbe par un trait fin vertical. Sur le point actuel, juste un « ? » rouge.
- **Rien d'autre :** pas de dates en sous-titre des notes, pas de phrase explicative. La source en gris très clair tout en bas.
- **Formats :** X → 4:3, 1600×1200 (c'est le format des graphiques des comptes finance qui marchent sur X, et X l'affiche en entier). Instagram / Facebook → 1080×1350. Autres : 1200×675 et 800×800 si on les demande.

Export : `node .claude/skills/tweet-x/scripts/capture.js <dossier> x insta` (Chromium et Playwright sont déjà installés).

## Vérifier avant de livrer
- Chaque chiffre se recalcule sur les données (Yahoo Finance, `query1.finance.yahoo.com/v8/finance/chart/<TICKER>`), en disant si c'est une clôture ou un cours en séance.
- Un indicateur hebdomadaire se juge à la clôture du vendredi : si la semaine n'est pas finie, on le signale à l'utilisateur.
- Le multiplicateur se mesure du point de contact au plus haut suivant, et on donne la période. Si un autre contenu (un reel) a donné un chiffre différent sur une autre période, on le dit.
- On compte les caractères (280 maximum sans X Premium).

## Conseils de publication à rappeler
- Poster l'image, sans lien, puis la réponse tout de suite.
- Répondre aux premiers commentaires dans l'heure.
- Viser un moment où les marchés sont suivis, par exemple vers 15h30 à l'ouverture de Wall Street.

## Ce qu'on sait / ce qu'on teste

**Retours de l'utilisateur (post Nvidia, décembre 2026) :**
- Le titre doit être « très catchy » et donner envie de réagir.
- Dire « historique » plutôt qu'expliquer l'indicateur.
- Les flèches et symboles seuls (« 2019 → ×9,7 ») ne sont pas assez clairs.
- La fin doit s'adresser directement aux gens.
- Visuel : minimaliste comme les vidéos, quelques annotations reliées par des traits, prix à côté du nom.

**À tester :** titre en question (« rebond ou chute ? ») contre titre en affirmation (« LA ligne qui l'a fait exploser ») ; question « vous croyez au rebond ? » contre « vous gardez ou vous lâchez ? ».

Après chaque post, demande à l'utilisateur les impressions, les réponses et les reposts au bout de 24 h, puis mets à jour cette section.

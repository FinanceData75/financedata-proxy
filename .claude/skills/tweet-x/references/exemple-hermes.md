# Exemple : le post Hermès (17 décembre 2026)

Dossier : `dataviz-hermes/` (page `index.html`, post et vérification dans `post-x.md`).

## Le post (269 caractères comptés comme X)
```
🚨 Hermès : la chute sans fin

L'action a perdu 59 % depuis son record de 2025, sa pire chute depuis au moins 26 ans.

À 1 165 €, elle est à son plus bas depuis 4 ans.
Et Barclays conseille d'alléger, avec un objectif à 1 090 €.

Et vous, le plus dur est passé ? $RMS
```

## Pourquoi il est construit comme ça
- **Titre** : la marque connue + une tension en trois mots (« la chute sans fin »). Pas de chiffre dans le titre : il arrive dès la ligne suivante.
- **Ligne 2** : l'ampleur (−59 %) et la rareté (« pire chute depuis au moins 26 ans », « au moins » parce que les données Yahoo démarrent en 2000).
- **Ligne 3** : un repère simple (« plus bas depuis 4 ans ») puis **l'actu qui justifie de poster aujourd'hui** : la dégradation de Barclays, traduite (« Underweight » → « alléger ») avec l'objectif de cours.
- **Question** : « le plus dur est passé ? » fait répondre sans pousser à acheter ou vendre.

## La réponse sous le post
```
Attention, Hermès a déjà su rebondir : en 2022, l'action avait perdu 42 % en 7 mois, puis retrouvé son record 7 mois plus tard. Rien ne dit que ça se reproduira.

Ceci n'est pas un conseil en investissement.
```
Le contre-exemple va ici dans l'autre sens (un rebond passé) : il équilibre un post négatif, et « Rien ne dit que ça se reproduira » évite la promesse.

## Le visuel
- Titre « Hermès : la chute sans fin », sous-titre gris, **logo Hermès centré sous le sous-titre**.
- Cours hebdomadaire en navy ; à partir du record du 14/02/2025, la chute en rouge avec l'étiquette « −59 % ».
- Ligne pointillée grise « Plus bas depuis 4 ans » au niveau de la clôture du 18/07/2022.
- Anneau rouge sur le dernier point (1 165 €).
- Source en gris très clair `#c4c9d1`.
- Réglages des formats dans `P` : `q` (X) T 380, B 1040, source 1124, logo 44 px à 262 ; Instagram titre 72, T 370, B 1180, source 1290, logo 38 px à 240.
- Exports livrés : `visuel-x-hd.png` (4096×3072) et `visuel-insta-hd.png` (2160×2700) via `scripts/capture-hd.js`.

## Les vérifications faites
- Record 2 839 € (clôture du 14/02/2025) → 1 165 € = −59,0 %.
- Baisses précédentes calculées sur tout l'historique : −44,9 % (2008-2009), −42,1 % (2021-2022).
- Dernière clôture aussi basse : 1 139,50 € le 18/07/2022.
- Barclays (14/12/2026) : Equal Weight → Underweight, objectif 1 570 € → 1 090 €.

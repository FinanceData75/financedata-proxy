---
name: mouvement
description: Règles de mouvement des reels FinanceData (vitesses, caméra, coupes, images figées), tirées de mesures sur de vrais montages professionnels et adaptées à la charte minimaliste. À lire avant d'animer ou de corriger un reel, un graphique animé ou un générique, ou quand l'utilisateur dit que l'animation est plate, molle, figée ou « fait IA ».
---

# Mouvement FinanceData

Source : [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) (Tejash Makwana, Apache-2.0), 53 moments pros mesurés image par image. On prend les vitesses et les règles de coupe, **pas** le style : la charte FinanceData et les retours de l'utilisateur passent toujours avant.

Code prêt à copier : `reel-bilan-2026/assets/mouvement.js` (`window.MVT`) et les fonctions `cam`, `photo`, `pop` de `reel-bilan-2026/index.html`.

## Ce que l'utilisateur veut (30 décembre 2026, prioritaire sur tout le reste)
La version « motionmaxxing » du bilan 2026 a été refusée : il préférait le mouvement d'avant, plus calme. Il a demandé :
- **Un rendu cinématographique** : plans filmés plein écran, étalonnés tous pareil (`reel-bilan-2026/plans.sh`), texte blanc posé dessus.
- **Une vraie chronologie** : dans un récit daté, une frise qui défile et indique la date (voir « la frise » dans `reel-bilan-2026/index.html`).
- **Jamais deux couleurs sur une courbe animée.** Une courbe garde sa couleur, même si elle monte puis baisse.
- **Alterner graphiques animés et compteurs**, sans faire que l'un ou que l'autre (4 graphiques sur 100 s pour le bilan 2026). Entre les deux : le nom de la valeur et un compteur sur un plan filmé (`compte`).
- **Fond des graphiques** (`fond`) : blanc pour ouvrir, puis bleu FinanceData. Le quadrillage se devine à peine (opacité 4 à 5 %, carreaux de 90 px). Le bleu a de la profondeur : lumière au centre qui dérive lentement, bords presque noirs. Sous une courbe, l'aire est posée sur une base sombre pour que le rouge ne vire pas au violet.
- **Aucun texte superflu à l'écran** : pas de source, de sous-titre ni de légende. Le nom de la valeur, le chiffre, et c'est tout. Les sources vont dans la description. Seule mention gardée : « Ceci n'est pas un conseil en investissement. »
- **Graphiques** : titre (ou logo) aligné à gauche, échelle de prix à gauche avec lignes fines, mois en bas.
- **Pas d'angles arrondis** : drapeaux, sous-titres, cartes et surlignage à angles droits. Seule exception : le bouton « S'abonner » et l'avatar Instagram.
- **Pourcentages collés** à l'écran et dans les sous-titres : « 24% », sans espace.
- **Pays et zones** : le drapeau remplace le nom (`assets/drapeaux/`). Plans filmés soignés (monuments, coucher de soleil), jamais des immeubles de bureaux la nuit.
- **Newsletter** : la vraie édition sur une page blanche à angles droits (pas de téléphone arrondi), on défile jusqu'à la phrase, elle se surligne et le reste s'estompe. Jamais une carte blanche avec une citation.
- **Écran de fin** : logo, « financedatafr », bouton « S'abonner » arrondi comme sur Instagram. Pas de slogan.
- Mouvement calme : `pop` (26 px, 0,45 s, `power3.out`), coupes franches, zoom lent sur les photos. Pas de caméra qui accélère dans les coupes, pas de chiffre qui grossit.

Les règles ci-dessous ne servent que si elles ne contredisent pas cette liste.

## Les règles
1. **Arriver en freinant, partir en accélérant.** Entrée 0,4 s avec `pose` ; élément fort de la scène avec `claque` ; sortie 0,2 s avec `fuit`. Pas de rebond.
2. **On arrive en bougeant, pas en fondu.** L'opacité n'est qu'une aide de 0,14 s ; le décalage (44 px) ou l'échelle porte l'arrivée.
3. **Couper dans le mouvement.** La caméra accélère un peu (×1,05) juste avant la coupe, et la scène suivante arrive de ×1,07 à ×1. Pas sur la toute première image (la miniature).
4. **Jamais d'image figée.** Une avance lente et linéaire (≤ 4 %) vers le point qui compte. Les photos dérivent à vitesse constante, jamais en `sine.inOut`.
5. **Les courbes partent vite et se posent** (`glisse`) ; la fin tombe toujours sur le mot dit.
6. **Une seule emphase par scène** : le chiffre clé grossit de 7 % quand la courbe s'arrête, pas plus.

## Garde-fous
- Les sous-titres ne bougent pas avec la caméra. Les sources et mentions AMF restent, même si l'outil les signale comme « habillage ».
- Garder les chiffres à 40 px du bord au moins, caméra comprise.
- Ne pas décaler un instant sur lequel un son est calé (générique : bloc « financière » à +1,67 s).
- Pas d'image IA, pas de texture ni d'effet ajouté pour « remplir ».

## Vérifier
`python3 scripts/look.py video.mp4 --out dossier --expect <durée>` (dans une copie du dépôt) : noter « mean frame-to-frame luma change » et la liste `still`. Repère humain 6,8 (4,4 à 9,8) : c'est une question, pas un but, car nos graphiques sur fond clair sont plus calmes par nature.

# Reel pédagogique · Les vagues d'Elliott (18 décembre 2026)

Voix Hugo (ElevenLabs, eleven_v4), 71,47 s après coupe des pauses, −16 LUFS. Texte validé par l'utilisateur.

## Voix off

Voir `audio/texte-tts.txt`.

## Vérification

| Chiffre | Valeur et source |
|---|---|
| 88 ans | *The Wave Principle*, août 1938 (Elliott et Charles J. Collins) |
| Comptable, 75 ans de données | Ralph Nelson Elliott (1871-1948), comptable ; au début des années 1930, il étudie environ 75 ans de cours (Wikipedia) |
| Les 3 règles | Règles classiques : la 2 ne retrace jamais plus de 100 % de la 1, la 3 n'est jamais la plus courte des vagues 1, 3 et 5, la 4 ne chevauche pas la 1 |
| Prechter, juillet 2010 | Dow Jones sous 1 000 points en 5 à 6 ans (New York Times, The Week) ; fourchette de 1 000 à 3 000 points chez Reuters |
| 10 000 en 2010 | Clôture du 02/07/2010 : 9 686 ; fin juillet : 10 466 (Yahoo Finance, ^DJI) |
| 18 000 en 2016 | Fin juillet 2016 : 18 432 |
| 49 000 aujourd'hui | 48 974 à la clôture du 17/12/2026 |

## Images

- `nyse-1930.jpg` (Berenice Abbott, Wall Street), `ticker-tape.jpg`, `foule-wall-street.jpg` : Pinterest, photos d'archive réelles
- `trader-ecrans.jpg` : repris du reel Hermès
- Aucun portrait d'Elliott trouvé (Pinterest, Wikimedia) : la carte d'ouverture montre un employé de bourse des années 1930 (pas Elliott), avec la mention « Photo d'archive ». À remplacer par `assets/img/ticker-tape.jpg` si une vraie photo est fournie.
- `logo-fd-story.jpg` : logo FinanceData fourni par l'utilisateur, dans la bulle de story du CTA
- Prévision de Prechter : tracé illustratif (pont brownien à graine fixe) de 10 466 à 1 000 points entre juillet 2010 et juillet 2016, signalé dans la source à l'écran

## v2 (retours utilisateur)
Début plus dynamique (carte photo qui glisse, « 1938 »), moins de texte à l'écran, courbe rouge naturelle pour la prévision, CTA seulement sur « abonnez-vous » (70,85 s), vidéo de 73,2 s.

## Rendu

```
npx -y hyperframes@0.8.137 render -o renders/raw.mp4 .
ffmpeg -i renders/raw.mp4 -i assets/voix.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af apad -t 73.2 reel-elliott-final.mp4
```

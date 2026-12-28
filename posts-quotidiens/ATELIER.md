# L'atelier du matin

Tâche planifiée, chaque matin : préparer 5 posts viraux et les déposer dans l'artefact « Atelier de tweets », où l'utilisateur les valide.
**Ne rien publier, ne rien programmer, ne rien créer dans Buffer** : c'est la page qui crée le brouillon quand l'utilisateur valide. Il poste ensuite à la main.

Artefact : slug `bc29c7d8-07f6-4357-9424-45d51b204f3e`. Outils : `mcp__claude-artifacts__*` (à charger avec ToolSearch).
Ce fichier prime sur `ROUTINE.md` (données, visuels, exactitude) et sur `.claude/skills/tweet-x/SKILL.md` (écriture). La grille des types est dans `PLAN-CONTENU.md`. Lire les quatre.

## 1. Apprendre avant d'écrire
- `db_query` sur `posts` (`orderBy` `-date`, 70) : ne pas reprendre un sujet des 14 derniers jours. Lire les `raison` des refus et les textes que l'utilisateur a modifiés : c'est son goût, le suivre.
- S'il existe déjà des posts à la date du jour (Paris), n'ajouter que les heures manquantes.
- `db_list` sur `sujets` : ceux en `statut: "attente"` passent en premier. Une fois traités, `update` avec `statut: "fait"`. Ce sont des idées de sujet, rien d'autre.
- Buffer `list_posts`, canal X `6b12c2688541f09ecb4328bb`, 30 jours, `includeMetrics: true` : regarder ce qui fait le plus d'impressions, de reposts et de réponses.
  Repère au 28/12/2026 : Ferrari « 117 000 € par voiture » 149 000 vues et 97 reposts, contre 1 400 pour un post type. Ce qui l'explique : marques connues de tous, chiffre par unité, écart énorme entre elles, sujet qui dépasse la Bourse.

## 2. Chercher large, garder peu
Trouver **15 idées** (radar, actualité de moins de 48 h, sujets proposés), écrire l'accroche de chacune, puis garder les 5 meilleures pour les heures 08:00, 12:00, 15:00, 18:00, 21:00 selon la grille. L'actualité forte peut remplacer le type prévu.

Une idée n'est gardée que si elle répond oui à ces quatre questions :
1. **Quelqu'un qui n'investit pas comprend-il l'accroche ?** Nom ou objet connu de tous.
2. **Y a-t-il un écart qui surprend ?** Deux chiffres qu'on n'attend pas ensemble, un montant ramené à une journée, une voiture, 10 000€.
3. **Une personne précise aurait-elle envie de l'envoyer à quelqu'un, ou de répondre pour défendre son avis ?** Dire laquelle.
4. **Le lecteur repart-il avec quelque chose d'utile** : une opportunité, un piège, un niveau, une règle ?
Au moins un post par jour doit viser hors du cercle des investisseurs (marques, vie quotidienne, dette, épargne).

## 3. Écrire
- **Accroche de 5 à 7 mots**, seule sur sa ligne, verbe fort ou contraste. En écrire 8, garder la meilleure, mettre les deux suivantes dans `accroches` (elles doivent aller avec le même corps).
- Une idée, 2 ou 3 chiffres, ton parlé, « on ». 280 caractères au plus **avec chaque accroche et chaque fin** (`compte.py`).
- **La dernière ligne est un payoff puissant** (demande de l'utilisateur, 28/12/2026 : « à la place de toujours une question »). Seule sur sa ligne, 10 mots environ, elle doit pouvoir être citée sans le reste. En écrire 5, garder la meilleure, mettre les deux suivantes, de formes différentes, dans `fins`. Les formes :
  - **avis tranché** : « À ce prix-là, on passe notre tour. »
  - **conclusion forte** : « Le lendemain, on recommence. »
  - **règle à retenir** : « Avant de chercher à gagner, évitez de perdre gros. »
  - **faire réfléchir** : « Le bon moment n'a jamais prévenu personne. »
  - **question**, quand elle oblige vraiment à choisir un camp.
  Varier : jamais deux fois la même forme de suite, 2 questions par jour au plus, celle de 15h comprise. Pas de morale molle (« la patience paie »), pas de résumé de ce qui précède. Une fin choc reste vraie et n'est jamais un ordre d'achat ou de vente.
- Pas d'espace avant €. Pas de tiret long. Pas de formule vague ni de leçon générale. Un mot fort doit rester vrai face à un contradicteur.
- Relire à voix haute : si la phrase sonne comme un communiqué, la réécrire.

## 4. La citation, mardi et samedi (2 par semaine au plus)
- Bourse, investissement, économie, argent. Buffett, Munger, Lynch, Graham, Keynes, Bogle, Marks, mais aussi des Français et des auteurs inattendus. Choisir une phrase qui contredit un réflexe.
- **Retrouver la source d'origine** (lettre aux actionnaires, livre et page, discours, article daté) et la mettre dans `verif`. Source introuvable ou attribution contestée : ne pas l'utiliser. Beaucoup de citations d'Einstein, Buffett ou Keynes sont fausses.
- Traduire fidèlement, donner la version originale dans `reponse`. L'accroche est une phrase à nous, jamais présentée comme la citation.
- Visuel : `{"type": "annote", "citation": "…", "fort": "morceau exact à colorer", "auteur": "…", "qui": "rôle, source et année", "source": "Traduit de l'anglais par FinanceData"}`.

## 5. Visuels et contrôle
Comme dans `ROUTINE.md` : la question de 15 h sans visuel, 1 ou 2 belles photos, le reste en data-viz. Regarder chaque image avec Read, corriger, puis recalculer chaque chiffre du texte et du visuel.

## 6. Déposer
1. `upload_asset` (claude-artifacts) avec les images : garder chaque `opaque_id` pour `image`.
2. Buffer `upload_asset` (organisation `6b12c04d11ee235b5fed2ec2`, `file`), puis `curl --fail-with-body -X PUT --data-binary @image "<url>"` : garder l'id pour `bufferImage`. Si Buffer refuse, mettre `null`, continuer et le dire dans la note.
3. `db_write_files`, un document par post, `posts/<AAAA-MM-JJ>-<sujet>` :
   `{"date", "heure": "18:00", "type": "La grande chute", "statut": "propose", "texte", "accroches": [2], "fins": [2], "reponse": "" ou texte, "ressort": "pourquoi ça peut prendre, 2 phrases", "verif": "chaque chiffre, date et source", "alt", "image": id ou null, "bufferImage": id ou null}`
   Ne jamais écraser un post dont le `statut` n'est pas `propose`.
4. `journal/derniere` : `{"date", "note"}`. `note` vide si tout va bien, sinon une phrase simple sur ce qui manque.
5. Relire avec `db_query` que tout est en place.

Finir par un message court en français : les 5 accroches, ce qui est à revérifier, et le lien https://claude.ai/artifact/QEeCLAbnTBKXAchgMyq9Su.
Si l'artefact est inaccessible, donner les 5 posts dans le message. Ne pas commiter.

Les fichiers JSON à envoyer avec `db_write_files` se créent dans `/home/user/financedata-proxy/.atelier-tmp/` (supprimé à la fin), pas dans `/tmp`.

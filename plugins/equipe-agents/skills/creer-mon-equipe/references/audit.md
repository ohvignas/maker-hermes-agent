# L'audit avant de créer

Les réglages exacts, avec leur valeur par défaut, sont dans [hermes/securite.md](hermes/securite.md). Les versions et les failles connues sont dans [hermes/versions.md](hermes/versions.md), vérifiées le 16/12/2026 : regarde s'il y a plus récent.

Les erreurs et les attaques déjà vues ailleurs sont dans [communaute/failles-et-incidents.md](communaute/failles-et-incidents.md) et [communaute/bonnes-pratiques.md](communaute/bonnes-pratiques.md).

Passe les 18 points, un par un. Pour chacun : regarde toi-même si tu peux, sinon pose la question. Écris `statut` et `preuve` dans `equipe.json`.

- `ok` : avec ce qui le prouve. « Lu dans la liste des outils de l'agent le 12/03 ».
- `à régler` : dans tous les autres cas, « je crois que oui » compris. La carte l'affiche en jaune.
- Le point ne s'applique pas : `ok`, avec la raison comme preuve. « Les agents tournent sur mon ordinateur, il n'y a pas de serveur ».

| Clé | Bloc | Quoi regarder |
|---|---|---|
| `droits` | securite | La vraie liste des actions de chaque connecteur. On garde seulement celles dont une tâche a besoin, par une liste d'actions permises. |
| `actions-risquees` | securite | Envoyer, publier, payer, supprimer : l'action n'existe pas pour l'agent, ou elle demande un accord à chaque fois. Une phrase dans sa consigne ne suffit pas. |
| `cles` | securite | Les clés sont dans le fichier `.env` de l'agent, sur le serveur. Jamais dans un message, un skill ou la carte. |
| `verrou` | securite | Un deuxième contrôle bloque toute action hors de la liste, même si les réglages changent. Pendant l'audit : la liste est choisie. La preuve sur l'agent réel vient au palier 3 de la mise en service. |
| `telephone-et-comptes` | securite | L'application du téléphone et les comptes connectés à Hermes ouvrent d'autres accès que les connecteurs : contacts, position, agenda, e-mails. Chacun est coupé ou justifié par une tâche. |
| `donnees-sensibles` | securite | Santé, papiers d'identité, numéros, coordonnées : l'agent n'y a pas accès, ou il sait quoi masquer. |
| `ordres-caches` | securite | Un e-mail peut dire « oublie tes règles ». Pour chaque agent : lit-il des textes reçus, voit-il des données privées, peut-il agir ? Trois oui : on retire un pouvoir, on le sépare, ou chaque action attend un accord. Une consigne ne suffit pas, et la réponse de l'agent sur sa propre sécurité n'est pas une preuve. Suis [messages-pieges.md](messages-pieges.md). |
| `outils-generaux` | securite | Terminal, code et navigateur sont coupés pour l'agent s'il n'en a pas besoin. Sinon il contourne la liste des actions permises : un terminal peut aussi lire les fichiers et les clés d'un autre agent installé au même endroit. Deux agents séparés dans Hermes ne sont pas protégés l'un de l'autre. |
| `sauvegarde` | serveur | Une copie récente de Hermes, gardée ailleurs, et quelqu'un sait la remettre. Elle contient les agents d'aujourd'hui et tous les dossiers, pas seulement les réglages. |
| `acces-serveur` | serveur | On se connecte au serveur avec une clé, pas avec un mot de passe. Les pages de Hermes demandent un mot de passe et sont en HTTPS. |
| `version` | serveur | La version de Hermes est la dernière stable (`hermes update --check`), et la personne sait faire la mise à jour après une sauvegarde. |
| `doublons` | serveur | Un ancien agent, une automatisation ou un outil d'e-mail fait déjà ce travail : on choisit qui continue. |
| `arret` | serveur | La personne sait mettre l'agent et ses horaires en pause. Faites-le une fois ensemble. |
| `contact` | serveur | Où arrive la question de l'agent, et comment elle y répond. Seulement quand il a besoin d'elle. |
| `cout` | serveur | Le modèle choisi, le nombre de passages par jour, et une limite de dépense chez le fournisseur. |
| `infos-a-jour` | infos | Chaque info de l'étape 5 a été ouverte, et elle est juste. |
| `textes-valides` | textes | La personne a relu chaque modèle de message, en entier. |
| `loi` | textes | Elle a le droit d'utiliser ces données et d'écrire à ces personnes. Tu n'es pas juriste : un doute reste `à régler`, avec la question exacte à poser à un professionnel. |

Ajoute les points propres au projet, avec ta propre clé.

Les réglages de l'agent n'existent pas encore pendant l'audit. Pour `droits`, `actions-risquees` et `outils-generaux`, la preuve est la liste exacte des actions permises, choisie et relue. La création la met en place, puis la vérifie sur l'agent réel avant le premier test.

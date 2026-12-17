# Les questions de chaque étape

Ce sont des points de départ. Adapte les mots au métier de la personne. Une question par message.

## Étape 1 · Les tâches

But : vider sa tête. On ne parle pas encore d'agents.

1. Pars de la réflexion et montre les tâches qu'elle a déjà citées. « Qu'est-ce que tu aimerais ne plus faire toi-même, en plus de ça ? » Avec ses mots, propose un titre (`projet`) et un résultat voulu (`but`).
2. « Raconte-moi ta dernière journée de travail : tu as fait quoi, du matin au soir ? » Note chaque tâche avec un verbe : « répondre aux demandes de devis ».
3. « Qu'est-ce que tu oublies, ou que tu fais en retard ? »
4. Elle répond par un métier (« un community manager ») : « Cette personne ferait quoi en premier, lundi matin ? »
5. Range les tâches en 2 à 5 groupes et montre-les. « Il manque quelque chose ? »
6. Propose le tri, puis demande si elle est d'accord :
   - **agent :** ça revient souvent, ça se vérifie, et une erreur se rattrape.
   - **moi :** décider, s'engager, parler à quelqu'un, payer, signer, envoyer au début.

Le travail de son métier que personne ne fera à sa place (réparer une fuite, couper les cheveux) ne va pas dans la liste.

Beaucoup de tâches : garde toutes les idées, mais demande laquelle commencer.

## Étape 2 · L'équipe

1. Propose un regroupement : les tâches qui utilisent les mêmes outils et le même savoir vont au même agent. **Un seul agent suffit souvent.** On en ajoute un quand le métier, les droits ou les horaires sont vraiment différents.
2. « Tu l'appellerais comment ? » Un nom de métier est plus clair qu'un prénom.
3. Pour chaque agent, une mission en une phrase : ce qu'il fait, et pour quel résultat.
4. « Qu'est-ce que tu veux toujours décider toi-même ? » Remplit `je_decide`.
5. Le chemin : « Un nouveau client écrit. Il se passe quoi, dans l'ordre ? » Donne 3 à 8 étapes, chacune faite par un agent ou par elle.
6. Deux agents : « Comment le deuxième sait que c'est son tour ? » Il faut un seul endroit commun, pas deux mémoires.

## Étape 3 · Chaque agent

Un agent à la fois.

1. **Outils :** « Où est-ce que cet agent doit lire ? Où doit-il écrire ? » Par défaut, en lecture. L'écriture se justifie par une tâche.
   - Si tu as accès aux outils de la personne, lis la liste des vraies actions. Sinon demande le nom exact de l'outil.
   - Une action « envoyer » existe : propose « préparer un brouillon » à la place.
   - Un outil ou un skill tout fait existe peut-être : regarde [communaute/skills-a-connaitre.md](communaute/skills-a-connaitre.md), puis vérifie qu'il est toujours à jour.
   - « Il s'ouvre à quelle adresse, et comment tu te connectes ? » Note l'adresse du connecteur dans `connexion`, jamais la clé. Elle ne sait pas : cherche dans la doc officielle de l'outil. Toujours inconnu : `a_voir` avec `bloque: true`.
2. **Skills :** un skill est une recette pour une tâche. Un skill par tâche importante, avec un nom en minuscules et des tirets.
3. **Fichiers :** `SOUL.md` (son identité), puis les modèles de textes et les listes dont il a besoin.
4. **Quand :** « Tous les jours à une heure, ou quand tu lui demandes ? » Au début : seulement à la demande, ou peu de passages.
5. **Il demande avant :** « Dans quels cas tu veux qu'il s'arrête et te pose la question ? »
6. **Messages reçus :** « Est-ce qu'il lit des textes écrits par d'autres ? » Oui : explique le piège avec [messages-pieges.md](messages-pieges.md), puis réponds aux trois questions de sa partie 1.
7. **Jamais :** propose au moins : envoyer sans accord, supprimer, payer, inventer une info.

## Étape 4 · Le schéma complet

1. « Qu'est-ce qui lance le travail ? » Un message, une heure, une demande.
2. « Donne-moi les situations différentes que tu rencontres. » Pour chacune :
   - comment la reconnaître, avec une preuve qui se lit
   - quand agir
   - quoi faire, et qui : l'agent seul, l'agent prépare et elle valide, ou elle s'en occupe
   - la suite, avec une date ou une fin. Une date à retenir : « Il la note où ? » Cet endroit devient un outil ou un fichier
3. Cherche les cas oubliés : pas de réponse, réponse « non », info introuvable, deux infos différentes, quelqu'un d'autre a déjà répondu, un outil ne marche plus.
4. « Quand est-ce qu'il doit s'arrêter pour de bon ? » La demande de ne plus être contacté est toujours dedans quand on écrit à des gens.
5. **Le vrai cas :** demande un cas récent, sans nom de famille ni numéro. Suis le schéma avec elle, case par case, et montre le résultat. Ça bloque : corrige le schéma. Ça passe : écris le cas en une phrase sans donnée personnelle dans `cas_reel_teste`.
6. Un message à écrire : partez d'un texte qu'elle a déjà envoyé et qui a marché. Garde-le dans `modele`. Chaque cas où l'agent écrit a son modèle, relance comprise.

## Étape 5 · Les infos

1. Relis l'étape 4 et fais la liste de toutes les infos que l'agent utilise : prix, dates, clients, règles, modèles, réponses fréquentes.
2. Pour chacune : « Elle est où, à jour, aujourd'hui ? » **Un seul endroit par info.** Elle est à deux endroits : choisis avec elle celui qui gagne.
3. Elle n'est nulle part : « On la met où ? » Un document ou un tableau simple suffit.
4. « Qui la met à jour quand elle change ? »
   Puis vérifie que l'agent peut la lire : `lu_avec` est le nom exact d'un outil ou d'un fichier de l'étape 3, ou `la demande` si l'info arrive avec le message. Aucun ne convient : il manque un outil, en lecture. Retourne à l'étape 3 avec elle.
5. Ouvre l'endroit si tu peux, et vérifie que l'info y est. `ok` si c'est vu, `à vérifier` sinon.
6. L'agent lit l'info à cet endroit à chaque fois. On ne recopie pas un prix dans sa consigne.

## Étape 6 · L'audit

Suis [audit.md](audit.md).

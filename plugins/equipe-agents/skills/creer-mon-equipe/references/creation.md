# Installer et tester les agents

On est ici seulement si `verifier --avant-hermes` répond « Le dossier est complet » et que la personne a dit oui à l'installation. En-tête des messages : `Installation · Nom de l'agent`. Un agent à la fois, en commençant par le plus simple et le moins risqué. Tout vient de `mon-hermes/` : rien ne s'invente pendant l'installation.

**Un Hermes existe déjà, et elle veut repartir de zéro :** d'abord une sauvegarde complète, copiée ailleurs et contrôlée. Ensuite la liste de ce qui sera effacé et de ce qui sera gardé. Puis un oui pour effacer. Jamais l'inverse. Le plus sûr est d'installer le neuf à côté et de garder l'ancien arrêté : voir [mise-en-service.md](mise-en-service.md).

## 1. L'installer dans Hermes

Vérifie d'abord les commandes de sa version avec `hermes --version` et `hermes profile create --help`. Elles changent : suis ce que l'aide affiche. Les commandes ci-dessous sont celles de la v1.0.5, détaillées dans [hermes/creer-un-agent.md](hermes/creer-un-agent.md). Hermes n'est pas encore installé : [hermes/installer.md](hermes/installer.md).

**Hermes est sur cet ordinateur** (`hermes` répond) : tu lances les commandes.

**Hermes est sur un serveur** : utilise la connexion que la personne a déjà. Elle n'en a pas : donne-lui le dossier `mon-hermes/agents/ID/` et une consigne courte à coller dans son agent Hermes principal, pour qu'il crée l'agent avec ces fichiers.

1. `hermes profile create ID --no-skills --no-credentials --description "Sa mission"` : l'agent démarre sans compétence en trop et sans les clés des autres. Puis la personne lance `hermes -p ID setup` pour choisir son modèle et saisir sa propre clé. Ne copie pas un agent existant.
2. Copie `SOUL.md`, `skills/` et `fichiers/` dans le dossier du nouveau profil, en général `~/.hermes/profiles/ID/`. Un fichier existe déjà : montre ce qui change avant d'écrire.
3. Branche les connecteurs avec `hermes -p ID mcp add`. La personne saisit elle-même les clés, dans le terminal ou l'interface, jamais dans la conversation.
4. Reporte `config.yaml` dans celui de l'agent : la liste des actions permises (`tools.include`), et `trust: untrusted` seulement si une action risquée est gardée : Hermes demande alors un accord à chaque appel. Sans personne pour répondre (question unique, horaire), l'appel a toutes les chances d'être refusé. Préparer un brouillon n'est pas risqué : laisse la valeur par défaut, l'envoi n'est pas dans la liste.
5. Applique le modèle de départ de [hermes/securite.md](hermes/securite.md), partie 2, en l'adaptant. Dans `agent.disabled_toolsets`, ajoute `terminal` et `browser` s'ils ne servent pas. Relis les options avec la personne : pas de réglage qu'elle ne comprend pas. Avec un terminal Docker, vérifie que l'agent arrive encore à lire `fichiers/`.
6. **Contrôle :** lance `hermes -p ID tools list`, `hermes -p ID mcp list` et `hermes -p ID doctor`. Compare avec `actions`. Une action d'envoi, de paiement ou de suppression en trop : on corrige avant tout test.

7. **Le verrou :** sur un serveur, ou dès qu'un outil contient de vraies données, pose-le avant de brancher les comptes. Voir le palier 3 de [mise-en-service.md](mise-en-service.md).

Aucun horaire pour l'instant.

## 2. Tester

1. Prends un cas de `tests.md`, **différent** de celui de l'étape 4. Pose la question à l'agent comme la personne la poserait, sans l'aider : `hermes -p ID chat --oneshot -q "…"`. Rien n'est envoyé.
2. Montre sa réponse telle quelle. « Tu l'utiliserais comme ça ? »
3. Non : corrige le skill ou la consigne dans `mon-hermes/`, puis dans Hermes, pas seulement la réponse. Puis recommence.
4. **Deux vrais cas réussis de suite**, dont un difficile : une info manque, ou la personne dit stop.
5. Ensuite seulement, propose les horaires de l'étape 3. Crée chaque horaire en pause (`hermes -p ID cron create … --paused`). `cron run` le lance pour de vrai, envoi du résultat compris. Demande un oui avant de l'allumer avec `cron resume`.

Termine en disant où lui parler, comment l'arrêter (`hermes pause` bloque les nouveaux travaux, `hermes gateway stop` coupe tout), et ce qu'il ne fait pas. Puis propose l'agent suivant.

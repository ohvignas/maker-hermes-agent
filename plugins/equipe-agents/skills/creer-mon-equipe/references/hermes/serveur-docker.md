# Remplacer un Hermes sur un serveur Docker

Relevé le 17 décembre 2026 pendant une vraie installation, sur Hermes 1.0.5. **Vu** = constaté. **Supposé** = pas essayé. Ces commandes sont réécrites avec des noms génériques : adapte-les, relis-les, et lance-les une par une. Dans l'image utilisée, `HERMES_HOME` était `/home/hermes/.hermes` ; avec la commande officielle c'est `/opt/data`. Regarde `docker inspect CONTENEUR` avant tout.

## 1. Sauvegarder

Arrête Hermes quelques minutes entre deux horaires : ses bases de données ne doivent pas bouger pendant la copie.

```bash
umask 077
docker compose stop -t 90 SERVICE
tar --numeric-owner --xattrs --acls -cf DOSSIER/home.tar -C HOME_HOTE/.. _data
docker compose start SERVICE
(cd DOSSIER && sha256sum *.tar > SHA256SUMS)
```

- Dans un script, prévois que Hermes redémarre même si la copie échoue.
- Archive aussi les autres volumes, même ceux sans nom (`docker inspect`), les fichiers compose, les clés et le numéro des versions.
- Copie le tout hors du serveur, chiffré. Sur un Mac, une image disque chiffrée dont le mot de passe est créé et gardé dans le trousseau, sans l'afficher.
- Contrôle la **copie** : elle s'ouvre, les empreintes sont les mêmes, les bases se lisent (`PRAGMA integrity_check`).

## 2. Installer à côté

1. Donne de **nouveaux noms** à tous les volumes. Si le programme lui-même est dans un volume, il en faut un neuf par version : changer seulement l'image garde l'ancien code (vu).
2. Garde les anciens volumes avec un conteneur jamais démarré :
   `docker create --name hermes-ancien-garde -v ANCIEN_HOME:/garde/home nginx:alpine true`
3. Écris le retour en arrière dans un fichier, puis arrête l'ancien avec `docker compose stop`.
4. `docker compose create --no-build`, remplis le nouveau dossier, fais accepter le verrou sans réseau, puis `docker compose up -d --no-build`.
5. Copie seulement les clés utiles à chaque profil, par un script qui affiche leur nom, jamais leur valeur. Fichiers `.env` en droits 600.

**Interdits :** `docker compose down -v`, `docker volume prune`, deux Hermes sur le même dossier ou les mêmes comptes.

**Contrôle :** version, pages ouvertes, API sans clé refusée (401), bons volumes montés, droits des `.env`.

## 3. Profils et comptes

```bash
hermes profile create AGENT --no-credentials --no-skills --no-alias
```

- Les connexions des serveurs MCP se refont pour chaque profil (vu).
- Un compte Nous connecté sur le profil principal rend ses applications visibles dans les autres profils (vu). Coupe-les là où elles ne servent pas.
- Hermes peut travailler avec un **compte invité**. Dans `auth.json`, `auth_method` vaut alors `anonymous`. Ne montre pas le reste de ce fichier.
- Se connecter à la page web ou à l'application ne change pas le compte des agents (vu). La commande est `hermes auth upgrade --no-browser` : la personne ouvre le lien et valide elle-même.
- Le vrai compte peut apporter d'autres applications, comme un paiement ou des documents, et celles de l'invité ne suivent pas toujours (vu). Refais la preuve des refus aussitôt.

## 4. Horaires

```bash
hermes -p AGENT cron create --name NOM --provider FOURNISSEUR --model MODELE \
  --timezone Europe/Paris --deliver local --paused --paused-reason "À valider" \
  --skill SKILL "0 9 * * 1-5" "CONSIGNE"
hermes -p AGENT cron edit ID --script depuis-quand.py
hermes -p AGENT cron edit ID --deliver push
```

- `cron edit` garde la pause, l'heure, les skills et la consigne (vu).
- Le script va dans le dossier `scripts/` du profil. D'après l'aide de Hermes, sa sortie s'ajoute à la consigne : à vérifier au premier passage.
- `cron run` fait un vrai passage, avec ses écritures et son message. Pour essayer une notification : un horaire temporaire sans outil, puis `cron remove`.
- `[SILENT]` exactement : `cron runs ID` affiche « nothing sent » (vu).

## 5. Application du téléphone

1. Installe l'application depuis le lien du site officiel de Hermes. D'autres éditeurs utilisent le même nom.
2. Connecte-la au serveur, puis active les notifications dans **ses** réglages et accepte sur le téléphone. Sans cette étape, rien n'est relié (vu).
3. Laisse « Device Access » désactivé.
4. Un essai par agent avec `--deliver push`, et la personne dit ce qu'elle a reçu. Le journal peut écrire « UNVERIFIED » alors que la notification est arrivée (vu).

## 6. Réponses trop longues

Un agent sans l'outil fichier ne peut pas lire une réponse rangée dans un fichier. Regarde les options de l'outil avec `tool_describe`, mesure la taille des réponses sans afficher leur contenu, puis écris la limite dans le skill. Dans notre cas, 5 éléments par page passaient, 20 non. Compte une fois à part et compare.

## 7. Autres surprises

- Des extensions de messagerie peuvent être actives d'office : `plugins.disabled` (vu avec `google`, `qqbot`, `weixin`).
- Pour choisir le modèle d'un sous-agent, le champ s'appelle `option`. Un mauvais nom prend la route par défaut sans prévenir (vu).
- Après une connexion faite dans l'interface, relis la configuration : elle a pu changer.

## Pas encore prouvé

Une restauration complète, un vrai retour en arrière et une mise à jour depuis cette installation. Dis-le à la personne, et propose d'essayer la restauration sur une autre machine.

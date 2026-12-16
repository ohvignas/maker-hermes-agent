# Bonnes pratiques de la communauté Hermes Agent

Vérifié le 16 décembre 2026. Dernière version stable ce jour-là : **v1.0.5** (16/12/2026).

Public visé : une petite entreprise sur un VPS avec Docker, et des débutants.

**Comment lire ce document**

- **Fort** : problème reproduit ou confirmé par le code, ou plusieurs sources solides qui concordent.
- **Moyen** : au moins deux sources, mais des mesures limitées ou un contexte un peu différent du nôtre.
- **Faible** : une seule source, ou une déduction. À tester avant de l'appliquer.
- « Code v1.0.5 » veut dire que nous avons lu le fichier à cette version : [config_defaults.py](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/hermes_cli/config_defaults.py).
- Nous n'avons rien installé ni testé. Nous n'avons pas pu lire Reddit (voir la fin).

## L'essentiel en 10 lignes

1. Utiliser au minimum la v1.0.1, et de préférence la dernière version stable.
2. Ne jamais publier les ports 9119, 8642 ou 2375 sur Internet.
3. Une liste d'utilisateurs autorisés **et** une liste d'administrateurs sur chaque messagerie.
4. Un seul conteneur gateway par dossier de données.
5. Garder les données sur le disque Linux du VPS ou dans un volume Docker.
6. Sauvegarder hors du VPS, puis tester la restauration.
7. Couper la mise à jour automatique des plugins si on veut relire avant.
8. Mettre un plafond de dépense chez le fournisseur du modèle.
9. Ouvrir une nouvelle conversation (`/new`) à chaque nouveau sujet.
10. Pour une simple surveillance, utiliser un script sans modèle.

## 1. Versions et mises à jour

### Choisir une version précise, puis la mettre à jour exprès

- **Conseil** : écrire un numéro de version dans le fichier Compose, pas `latest`. Tester la nouvelle version sur une copie. Éviter Watchtower pour Hermes.
- **Pourquoi** : le 8 octobre, une image mise à jour par Watchtower a perdu ses serveurs MCP au redémarrage suivant, sans alerte claire. De la v0.22.3 à la v0.23.5, une installation Docker neuve pouvait aussi redémarrer en boucle.
- **Versions** : v0.21.6 (MCP, ticket fermé le 30/11/2026) ; v0.22.3 à v0.23.5 (boucle, ticket fermé le 30/11/2026).
- **Sources** : [#136015](https://github.com/NousResearch/hermes-agent/issues/136015), [#142743](https://github.com/NousResearch/hermes-agent/issues/142743), [guide Gekkode](https://www.gekkode.com/en/intelligence-artificielle/hermes-agent-docker-installation-security/)
- **Confiance** : fort

### Ne pas rester trop longtemps sur une vieille version

- **Conseil** : regarder les avis de sécurité chaque semaine. Une correction de sécurité passe avant la prudence du point précédent.
- **Pourquoi** : quatre avis officiels ont été publiés entre le 19 novembre et le 16 décembre. Le dernier demande la v1.0.1.
- **Date** : 16/12/2026
- **Sources** : [avis de sécurité du dépôt](https://github.com/NousResearch/hermes-agent/security/advisories), [notes de la v1.0.1](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.1)
- **Confiance** : fort

### Contrôler les MCP et les tâches après chaque mise à jour

- **Conseil** : vérifier la présence des outils MCP, lancer une tâche planifiée de test et envoyer un message sur chaque canal.
- **Pourquoi** : le processus peut sembler en bonne santé alors que ses outils ont disparu. Une mise à jour ratée peut aussi laisser une installation à moitié faite (surtout signalé sous Windows).
- **Versions** : v0.21.6 ; tickets de septembre-octobre 2026
- **Sources** : [#136015](https://github.com/NousResearch/hermes-agent/issues/136015), [#125437](https://github.com/NousResearch/hermes-agent/issues/125437)
- **Confiance** : fort

### Décider soi-même des mises à jour de plugins

- **Conseil** : lancer `hermes plugins auto-update off` si vous voulez relire chaque changement. Vérifier ensuite que la valeur est `false`, sans guillemets.
- **Pourquoi** : depuis la v1.0.4, la mise à jour automatique des plugins est **activée par défaut**. Un plugin a les mêmes droits que l'agent. Les mises à jour qui demandent un accord sont ignorées, mais les autres passent sans vous.
- **Versions** : v1.0.4 et v1.0.5. L'ancien bug où `"false"` activait la fonction a été fermé le 13/12/2026.
- **Sources** : [notes de la v1.0.4](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.4), code v1.0.5 (`plugins.auto_apply: True`), [#142915](https://github.com/NousResearch/hermes-agent/issues/142915), [#169142](https://github.com/NousResearch/hermes-agent/issues/169142)
- **Confiance** : fort

## 2. Docker et données

### Un seul gateway par dossier de données

- **Conseil** : ne jamais lancer deux conteneurs gateway sur le même `/opt/data`. Le plus simple est un seul conteneur, avec le tableau de bord à l'intérieur.
- **Pourquoi** : la base de conversations et les mémoires ne sont pas faites pour des écritures concurrentes. Le fichier Compose officiel lance pourtant deux conteneurs (gateway et dashboard) sur le même dossier. Un ticket ouvert montre que leur démarrage simultané peut créer deux clés API : 40 essais sur 40.
- **Versions** : ticket du 21/09/2026, encore ouvert ; Compose vérifié en v1.0.5
- **Sources** : [#117937](https://github.com/NousResearch/hermes-agent/issues/117937), [docker-compose.yml v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/docker-compose.yml), [guide Docker v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/apps/docs/content/en/user-guide/docker.md), [article Revos](https://www.revos.ai/blog/hermes-agent-kubernetes)
- **Confiance** : fort

### Garder la base sur un vrai disque Linux

- **Conseil** : sur le VPS, utiliser un dossier local ou un volume Docker. Éviter NFS et SMB. Sur Mac ou Windows, préférer un volume Docker nommé à un dossier partagé.
- **Pourquoi** : dans un test contrôlé, la base s'est abîmée en une minute environ sur un dossier partagé macOS (virtiofs). Le même test sur ext4 a tenu 30 minutes sans erreur.
- **Versions** : test sur v0.21.0. Depuis la v2026.9.14, une base **neuve** est créée dans un mode plus sûr sur ces partages. Une ancienne base doit être convertie à la main.
- **Sources** : [#110848](https://github.com/NousResearch/hermes-agent/issues/110848), [guide Docker v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/apps/docs/content/en/user-guide/docker.md)
- **Confiance** : fort

### Laisser au conteneur le temps de s'arrêter

- **Conseil** : utiliser `docker compose stop`, jamais `kill`. Ajouter par exemple `stop_grace_period: 2m` (valeur proposée par nous, à ajuster).
- **Pourquoi** : des arrêts brutaux ont abîmé l'index de recherche d'une base de 1,5 Go. Les messages étaient intacts, mais l'agent ne pouvait plus écrire.
- **Versions** : v0.21.x sur Docker Desktop pour Mac ; ticket ouvert au 16/12/2026. Non démontré sur un VPS ext4.
- **Source** : [#131851](https://github.com/NousResearch/hermes-agent/issues/131851)
- **Confiance** : moyen

### Surveiller la taille de `state.db`

- **Conseil** : mettre une alerte sur l'espace disque et sur la taille de ce fichier.
- **Pourquoi** : un utilisateur a trouvé 942 Mo de résultats jamais supprimés dans une base de 4 Go. Certaines tâches planifiées créent aussi des sessions vides.
- **Versions** : première fuite fermée le 08/12/2026 ; sessions vides encore ouvertes
- **Sources** : [#158976](https://github.com/NousResearch/hermes-agent/issues/158976), [#140222](https://github.com/NousResearch/hermes-agent/issues/140222)
- **Confiance** : fort

### Ne pas donner le socket Docker à l'agent

- **Conseil** : ne pas monter `/var/run/docker.sock` dans le conteneur Hermes. Si c'est indispensable, passer par un proxy très limité.
- **Pourquoi** : ce socket revient à donner les droits root sur le VPS. L'auteur d'un montage Docker très complet l'écrit lui-même.
- **Versions** : v0.21.6 (octobre 2026), principe valable partout
- **Sources** : [Ricardo de Vries](https://ricardodevries.com/blog/hermes-agent-my-containerized-take), [docker-socket-proxy](https://github.com/Tecnativa/docker-socket-proxy)
- **Confiance** : fort

### Limiter la mémoire et le processeur

- **Conseil** : fixer des limites dans Compose. Prévoir 2 à 4 Go de mémoire, et plus avec un navigateur.
- **Pourquoi** : un navigateur ou une tâche lourde peut bloquer tout le VPS. Un guide descend à 1 Go, ce qui est un minimum.
- **Versions** : v2026.8.27 et v0.21.0
- **Sources** : [Revos](https://www.revos.ai/blog/hermes-agent-kubernetes), [Gekkode](https://www.gekkode.com/en/intelligence-artificielle/hermes-agent-docker-installation-security/)
- **Confiance** : moyen

## 3. Accès et messageries

### Tableau de bord et API : tunnel ou VPN

- **Conseil** : publier les ports uniquement sur `127.0.0.1`, par exemple `127.0.0.1:9119:9119`. Y accéder par tunnel SSH ou VPN. Tester depuis un autre réseau.
- **Pourquoi** : le tableau de bord et l'API pilotent l'agent. Une règle `-p 9119:9119` publie sur toutes les interfaces et contourne `ufw`.
- **Versions** : guide vérifié sur v0.23.4 ; règle toujours valable
- **Sources** : [Bitdoze](https://www.bitdoze.com/hermes-dashboard-guide/), [Witcheer](https://buttondown.com/witcheer/archive/secure-hermes/), [Hostinger](https://www.hostinger.com/tutorials/how-to-set-up-hermes-agent/)
- **Confiance** : fort

### Séparer utilisateurs et administrateurs

- **Conseil** : remplir la liste des utilisateurs autorisés, puis `allow_admin_from` et `group_allow_admin_from`. Ne jamais activer l'accès pour tous.
- **Pourquoi** : sans liste d'administrateurs, tous les utilisateurs autorisés avaient accès à toutes les commandes. Une faille de septembre permettait ainsi d'exécuter des commandes sur le serveur.
- **Versions** : faille corrigée en v0.21.1
- **Sources** : [GHSA-8hwc-9vw4-p6q9](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-8hwc-9vw4-p6q9), [sécurité chez Hostinger](https://www.hostinger.com/tutorials/hermes-agent-security/)
- **Confiance** : fort

### Ne pas prendre les approbations pour un mur

- **Conseil** : pour débuter, mettre `approvals.mode: manual`. Garder `cron_mode: deny`. Isoler aussi l'agent dans un conteneur.
- **Pourquoi** : le mode par défaut est `smart` : un modèle peut approuver à votre place. Sur un Mac, il a laissé passer des commandes qui ont détruit une présentation non enregistrée. La politique du projet dit clairement que seule l'isolation du système est une frontière de sécurité.
- **Versions** : incident du 19/10/2026 ; réglages vérifiés en v1.0.5
- **Sources** : [#141346](https://github.com/NousResearch/hermes-agent/issues/141346), [SECURITY.md v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/SECURITY.md)
- **Confiance** : fort

### Prévoir la fin des connexions Nous Portal

- **Conseil** : pour un agent autonome, noter la date de connexion, surveiller l'erreur `invalid_grant` et prévoir un modèle de secours.
- **Pourquoi** : sur six serveurs, sept connexions ont expiré environ 30 jours après leur création, malgré le renouvellement horaire.
- **Versions** : août-septembre 2026. Ticket fermé comme « non planifié ». Les notes de la v1.0.0 annoncent une alerte avant l'expiration.
- **Sources** : [#117461](https://github.com/NousResearch/hermes-agent/issues/117461), [notes de la v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)
- **Confiance** : moyen (nous ne savons pas si la durée a changé depuis)

## 4. Coûts

### Mettre le vrai plafond chez le fournisseur

- **Conseil** : créer une clé par agent, avec une limite par jour et par mois. Désactiver la recharge automatique au début.
- **Pourquoi** : un utilisateur a signalé plus de 200 € par jour. Un réglage « mélange d'agents » envoyait chaque message à plusieurs modèles coûteux, sans alerte visible.
- **Versions** : v0.22.4, ticket ouvert. Un seul témoignage pour le montant.
- **Sources** : [#145967](https://github.com/NousResearch/hermes-agent/issues/145967), [sécurité chez Hostinger](https://www.hostinger.com/tutorials/hermes-agent-security/)
- **Confiance** : moyen

> **Attention à un conseil qui circule.** Un article de septembre recommande `budget.daily_max_usd`, `budget.monthly_max_usd` et `gateway.conversation_history_limit`. Nous n'avons trouvé **aucune** de ces clés dans les réglages par défaut ni dans l'exemple de configuration de la v1.0.5. Ne comptez pas dessus pour limiter vos dépenses. Source : [YanXbt](https://yanxbt.substack.com/p/hermes-agent-10-ways-to-cut-your).

### Enlever les outils inutiles

- **Conseil** : donner à chaque agent seulement les outils de son métier. Contrôler avec `/context`.
- **Pourquoi** : les descriptions d'outils sont envoyées au modèle à chaque appel. Un test est passé de 30 600 à 6 600 jetons fixes, et de 0,071 $ à 0,028 $ par session. Cela réduit aussi les risques.
- **Versions** : test sur v0.20.0, publié le 10/11/2026 par un revendeur d'accès aux modèles. Petit échantillon.
- **Sources** : [SayGM](https://saygm.com/blog/hermes-agent-cost), [Sharbel](https://sharbel.com/articles/hermes-agent-guide-mistakes-fixes)
- **Confiance** : moyen

### Utiliser un petit modèle pour les tâches de fond

- **Conseil** : choisir un modèle moins cher pour le résumé de contexte et les autres tâches auxiliaires. Vérifier que sa fenêtre de contexte est assez grande.
- **Pourquoi** : ces tâches peuvent utiliser votre modèle principal. Un modèle à fenêtre trop petite peut provoquer des résumés en boucle.
- **Versions** : v0.20.0 à v0.22. Le gain mesuré sur le résumé est faible : environ 0,01 $ par résumé.
- **Sources** : [SayGM](https://saygm.com/blog/hermes-agent-cost), [Sharbel](https://sharbel.com/articles/hermes-agent-guide-mistakes-fixes)
- **Confiance** : moyen

### Ne pas changer de modèle au milieu d'une conversation

- **Conseil** : choisir le modèle au départ. Pour en changer, ouvrir une nouvelle conversation avec un court résumé.
- **Pourquoi** : le changement fait perdre la remise du cache. Le message suivant est facturé au prix plein.
- **Versions** : v0.22. La v1.0.0 gère mieux le cache (`cache_ttl: auto`), mais le principe reste.
- **Sources** : [Sharbel](https://sharbel.com/articles/hermes-agent-guide-mistakes-fixes), [notes de la v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)
- **Confiance** : moyen

## 5. Mémoire

### Terminer les conversations

- **Conseil** : taper `/new` quand le sujet change. Demander d'abord à l'agent de noter les faits durables.
- **Pourquoi** : les fichiers de mémoire sont chargés au début d'une conversation. Un utilisateur a envoyé 1 990 messages en seulement 5 sessions : elles sont devenues longues et chères, et l'agent cherchait peu dans son historique.
- **Versions** : retour de septembre 2026 (version non indiquée) ; guide d'octobre sur v0.22
- **Sources** : [Hey Jonny](https://heyjonny.dev/posts/i-think-i-used-the-hermes-agent-wrong/), [Sharbel](https://sharbel.com/articles/hermes-agent-guide-mistakes-fixes)
- **Confiance** : fort

### Relire ce que l'agent écrit dans sa mémoire

- **Conseil** : activer `memory.write_approval: true` et `skills.write_approval: true` pour un agent d'entreprise.
- **Pourquoi** : les deux contrôles sont désactivés par défaut. Une consigne malveillante ou fausse peut sinon rester en mémoire.
- **Limite** : sur Desktop, une demande en attente peut rester invisible. Il faut taper `/skills pending` ou `/memory pending`.
- **Sources** : code v1.0.5, [#152817](https://github.com/NousResearch/hermes-agent/issues/152817), [Witcheer](https://buttondown.com/witcheer/archive/secure-hermes/)
- **Confiance** : moyen

### Ne jamais faire passer un secret dans la conversation

- **Conseil** : garder les secrets dans `.env` ou un coffre. Si une clé apparaît dans un échange, la remplacer.
- **Pourquoi** : une clé affichée par un outil a été copiée en clair dans une mémoire externe, malgré le masquage des secrets.
- **Versions** : v0.21.3, ticket fermé le 07/10/2026
- **Sources** : [#115104](https://github.com/NousResearch/hermes-agent/issues/115104), [SECURITY.md v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/SECURITY.md)
- **Confiance** : fort

## 6. Tâches planifiées (cron)

### Réveiller le modèle seulement si c'est utile

- **Conseil** : texte fixe ou alerte simple : mode `no_agent`. Données à vérifier : script qui finit par `{"wakeAgent": false}` s'il n'y a rien. Rapport facultatif : réponse `[SILENT]`.
- **Pourquoi** : un contrôle toutes les 5 minutes fait 288 passages par jour. Sans filtre, chacun appelle le modèle.
- **Versions** : fonctions présentes dans la documentation v1.0.5
- **Sources** : [guide cron v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/apps/docs/content/en/user-guide/features/cron.md), [hermes-cron](https://github.com/itpartypattaya/hermes-cron), [YanXbt](https://yanxbt.substack.com/p/hermes-agent-10-ways-to-cut-your)
- **Confiance** : fort

### Donner un modèle aux tâches planifiées

- **Conseil** : fixer `cron.model` et `cron.model_provider`.
- **Pourquoi** : sinon, une tâche sans modèle propre suit le modèle principal. Si vous passez à un modèle cher, toutes vos tâches deviennent chères.
- **Versions** : v1.0.5
- **Sources** : code v1.0.5, [Sharbel](https://sharbel.com/articles/hermes-agent-guide-mistakes-fixes)
- **Confiance** : fort

### Vérifier la réception, pas seulement l'état « ok »

- **Conseil** : contrôler que le message est arrivé. Écrire « toutes les 30 minutes » ou « dans 30 minutes » sans ambiguïté. Vérifier le fuseau horaire.
- **Pourquoi** : une tâche peut réussir sans être livrée. Un simple `30m` crée une répétition, pas un rappel unique.
- **Versions** : skill vérifié par son auteur sur v0.23.3 ; un blocage silencieux, que `hermes cron doctor` ne voyait pas, a été fermé le 03/12/2026
- **Sources** : [hermes-cron](https://github.com/itpartypattaya/hermes-cron), [#146428](https://github.com/NousResearch/hermes-agent/issues/146428)
- **Confiance** : moyen

## 7. Plusieurs agents et profils

### Un profil sépare le travail, pas les clients

- **Conseil** : profils différents pour des rôles d'une même entreprise. Conteneurs ou utilisateurs Linux différents pour des clients ou des personnes qui ne doivent pas se voir.
- **Pourquoi** : le projet considère que les profils d'un même utilisateur Linux partagent la même zone de confiance. En septembre, plusieurs corrections ont traité des fuites entre profils. Un autre bug acceptait le mot de passe d'un autre profil.
- **Versions** : corrections de septembre 2026 ; règle toujours écrite dans SECURITY.md v1.0.5
- **Sources** : [SECURITY.md v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/SECURITY.md), [#109417](https://github.com/NousResearch/hermes-agent/issues/109417), [#118310](https://github.com/NousResearch/hermes-agent/issues/118310)
- **Confiance** : fort

### Commencer avec un seul agent

- **Conseil** : stabiliser un agent avant d'en ajouter. Garder la délégation pour des tâches bien bornées.
- **Pourquoi** : chaque agent ajoute des coûts, des droits et des pannes possibles. Un ticket décrit un gateway surchargé avec 15 profils sur Mac.
- **Versions** : novembre 2026, ticket ouvert
- **Source** : [#153727](https://github.com/NousResearch/hermes-agent/issues/153727)
- **Confiance** : faible (preuve mince, conseil de bon sens)

## 8. MCP

### Peu de serveurs, versions fixes, droits limités

- **Conseil** : installer seulement les MCP utiles. Fixer leur version. Donner à chacun ses seules variables. Commencer en lecture seule. Marquer les serveurs tiers `trust: untrusted`.
- **Pourquoi** : le catalogue MCP officiel a lui-même eu une faille : une entrée suivait une branche modifiable au lieu d'une version figée. Un MCP fonctionne aussi hors du bac à sable du terminal.
- **Versions** : faille de v0.18.2 à avant v0.19.0 ; option `trust: untrusted` décrite dans la v1.0.0
- **Sources** : [CVE-2026-82021](https://nvd.nist.gov/vuln/detail/CVE-2026-82021), [notes de la v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0), [Hostinger](https://www.hostinger.com/tutorials/hermes-agent-security/)
- **Confiance** : fort

### Donner un budget aux MCP payants

- **Conseil** : déclarer `tool_costs` et `spend_limit` pour les outils qui facturent chaque appel.
- **Pourquoi** : Hermes peut alors tenir un total par conversation et par serveur. Ce n'est pas un plafond global du modèle.
- **Versions** : v1.0.5
- **Source** : [guide MCP v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/apps/docs/content/en/user-guide/features/mcp.md)
- **Confiance** : moyen (documenté, pas de retour d'usage trouvé)

## 9. Sauvegardes

### Ne pas compter sur la sauvegarde automatique d'avant mise à jour

- **Conseil** : avant une mise à jour, arrêter le conteneur, copier tout le dossier de données, puis vérifier l'archive.
- **Pourquoi** : le mode par défaut est `quick`. Il ne copie que les petits fichiers importants et ignore ceux de plus de 1 Go. Le mode complet peut être déclaré incomplet si un seul fichier disparaît pendant la copie. Une tâche planifiée fréquente suffit à provoquer ce cas.
- **Versions** : deux tickets ouverts au 16/12/2026 ; réglage vérifié en v1.0.5
- **Sources** : [#127731](https://github.com/NousResearch/hermes-agent/issues/127731), [#156874](https://github.com/NousResearch/hermes-agent/issues/156874), code v1.0.5
- **Confiance** : fort

### Une copie hors du VPS, chiffrée et testée

- **Conseil** : garder au moins une copie ailleurs. La chiffrer, car elle contient `.env` et `auth.json`. Faire un essai de restauration chaque mois.
- **Pourquoi** : perdre le VPS ferait perdre aussi ses sauvegardes locales. Une archive jamais restaurée n'est pas une preuve.
- **Sources** : [Witcheer](https://buttondown.com/witcheer/archive/secure-hermes/), [Hostinger](https://www.hostinger.com/tutorials/how-to-set-up-hermes-agent/), [hermes-backup-recovery](https://github.com/JimmyHuang2002/hermes-backup-recovery)
- **Confiance** : fort

## 10. Le cas Hostinger

- Le modèle « Hermes WebUI » réunit l'interface communautaire WebUI et le gateway Hermes. Le volume garde les sessions, les skills et la mémoire. Source : [page du modèle](https://hostinger.com/vps/docker/hermes-webui).
- Cette page ne donne ni la version de l'image, ni le port exposé, ni la règle de mot de passe. **Il faut les vérifier dans le Docker Manager.**
- WebUI n'a pas de mot de passe par défaut. Il faut définir `HERMES_WEBUI_PASSWORD` avant toute exposition. Source : [README de WebUI](https://github.com/nesquena/hermes-webui).
- WebUI et Hermes sont deux logiciels. Il faut suivre **les deux** numéros de version. Voir [les failles](failles-et-incidents.md).
- Pour le modèle Hermes Agent, la mise à jour se fait dans Docker Manager, menu à trois points, puis « Update ». Ce guide date d'avril 2026. Source : [Hostinger](https://www.hostinger.com/tutorials/how-to-set-up-hermes-agent/).

## Désaccords entre les sources

| Sujet | Version A | Version B | Notre choix |
|---|---|---|---|
| Conteneurs | Compose officiel : gateway et dashboard séparés, même dossier | Ticket #117937 : course au démarrage | Un seul conteneur |
| Image | Hostinger : `latest` | Gekkode : version fixe | Version fixe, mise à jour suivie |
| Approbations | Hermes : `smart` par défaut | Incident #141346 | `manual` pour débuter |
| Plugins | Avis de novembre : mise à jour auto facultative | v1.0.4 : active par défaut | La couper, puis relire |
| Mot de passe du tableau de bord | Guides de juin : aucun mot de passe intégré | Versions récentes : connexion obligatoire hors `127.0.0.1` | Tunnel, plus connexion si exposé au VPN |
| Outil mémoire | SayGM le coupe pour économiser | La mémoire sert au suivi de l'entreprise | La garder, couper d'autres outils |

## Ce que nous n'avons pas pu vérifier

- **Reddit** : refusé à notre outil de recherche. Aucun conseil ici ne vient de Reddit.
- **X et Discord** : non consultés. Des fils Discord sont seulement cités dans un ticket GitHub.
- **YouTube** : les vidéos ont été trouvées, mais les deux transcriptions demandées étaient vides.
- **Blog bednars.me** (« I advise against using Hermes Agent ») : accès refusé.
- La v1.0.5 est sortie le jour de cette recherche. Il n'existe presque aucun retour d'usage sur la branche 1.x.

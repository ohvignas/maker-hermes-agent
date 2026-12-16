# Failles et incidents Hermes Agent

Vérifié le 16 décembre 2026. Version stable du jour : **v1.0.5**.

## À faire maintenant

1. **Hermes Agent** : passer au moins à la **v1.0.1**. C'est le minimum pour corriger les quatre avis officiels ci-dessous. Préférer la dernière version stable.
2. **Hermes WebUI** : passer au moins à la **v0.51.788**. La v0.52.797 est sortie le 13/12/2026.
3. Vérifier depuis un autre réseau que les ports 9119, 8642, 8787 et 2375 ne répondent pas.
4. Relire la liste des plugins, des serveurs MCP et des tâches planifiées.
5. Si un tableau de bord a été public sans connexion : traiter le serveur comme compromis. Le reconstruire et changer toutes les clés.

Ces versions minimales couvrent les failles **que nous avons trouvées**. Elles ne garantissent pas l'absence d'autres failles.

## Avis officiels du projet

Source : [avis de sécurité du dépôt](https://github.com/NousResearch/hermes-agent/security/advisories), textes ouverts un par un.

| Identifiant | Gravité | Versions touchées | Corrigée dans | Risque | À faire |
|---|---|---|---|---|---|
| [GHSA-jhq9-2fj9-wjvq](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-jhq9-2fj9-wjvq)<br>CVE-2026-153026<br>16/12/2026 | Haute | jusqu'à 1.0.0 | **1.0.1** | Une page web piégée peut faire écraser des fichiers du serveur si vous êtes connecté au tableau de bord | Mettre à jour |
| [GHSA-rfch-f32v-386j](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-rfch-f32v-386j)<br>CVE-2026-153028<br>07/12/2026 | Moyenne | jusqu'à 0.23.3 | **0.23.4** | Un plugin « non activé » peut s'exécuter en prenant le nom d'un plugin actif. Une mise à jour peut ajouter le code plus tard | Mettre à jour, supprimer les plugins inutiles |
| [GHSA-8hwc-9vw4-p6q9](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-8hwc-9vw4-p6q9)<br>CVE-2026-144411<br>02/12/2026 | Haute | 0.20.1 à 0.21.0 | **0.21.1** | Tout utilisateur autorisé du chat peut lancer des commandes sur le serveur avec `/goal gate add`, hors du bac à sable | Mettre à jour, définir les administrateurs |
| [GHSA-p22p-9ph6-gmrh](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-p22p-9ph6-gmrh)<br>CVE-2026-130164<br>19/11/2026 | Haute | 0.21.6 à 0.23.1 | **0.23.2** | Avec Bot Desktop dans un terminal Docker ou SSH, un programme peut sortir du bac à sable | Mettre à jour |

## Autres failles récentes de Hermes Agent

Ces fiches viennent de la base NVD, lue par son API, et de la base GitHub. Elles ne figurent pas dans la liste des avis officiels du dépôt que nous avons reçue.

| Identifiant | Versions touchées | Corrigée dans | Risque | À faire |
|---|---|---|---|---|
| [CVE-2026-140425](https://nvd.nist.gov/vuln/detail/CVE-2026-140425) | 0.16.0 à avant 0.22.7 | 0.22.7 | Une page locale sur un autre port peut voler la session du tableau de bord, puis lancer des commandes | Mettre à jour |
| [CVE-2026-114463](https://nvd.nist.gov/vuln/detail/CVE-2026-114463) | non précisées dans la fiche | la fiche renvoie à la v0.22.2 | Une route de webhook dont le nom contient `:` peut obtenir les outils d'une autre route | Mettre à jour, éviter `:` dans les noms |
| [CVE-2026-71963](https://nvd.nist.gov/vuln/detail/CVE-2026-71963) | 0.18.2 à 0.21.0 | après 0.21.0 ([PR 101483](https://github.com/NousResearch/hermes-agent/pull/101483)) | Un dépôt Git piégé exécute une commande et expose les clés | Mettre à jour, ne pas ouvrir un dépôt inconnu |
| [CVE-2026-82021](https://nvd.nist.gov/vuln/detail/CVE-2026-82021) | 0.18.2 à avant 0.19.0 | 0.19.0 | Une entrée du catalogue MCP suivait une branche modifiable | Mettre à jour, figer les versions MCP |
| [CVE-2026-82020](https://nvd.nist.gov/vuln/detail/CVE-2026-82020) | 0.16.0 à avant 0.17.0 | 0.17.0 | Un message piégé peut faire écraser le fichier des identifiants | Mettre à jour |
| [CVE-2026-53869](https://github.com/advisories/GHSA-4pqm-j46f-795x) | avant 0.16.0 | 0.16.0 | Un site piégé peut atteindre le terminal web local | Mettre à jour |
| [CVE-2026-53870](https://github.com/advisories/GHSA-99f9-j8r3-p853) | avant 0.16.0 | 0.16.0 | Des conversations et secrets sont lisibles par les autres comptes du serveur | Mettre à jour, vérifier les droits |

### Failles sans correction confirmée dans la base GitHub

Pour ces trois fiches, GitHub indique « jusqu'à 0.19.0 » et aucune version corrigée. **Nous ne savons pas si la v1.0.5 est touchée.** La base peut simplement ne pas être à jour.

| Identifiant | Sujet | Précaution |
|---|---|---|
| [CVE-2026-14625](https://github.com/advisories/GHSA-5p65-6hm5-c89p) | Une commande du terminal web évite le contrôle de sécurité | Ne pas exposer le tableau de bord |
| [CVE-2026-10221](https://github.com/advisories/GHSA-xq8w-9jvx-gm3v) | Consigne injectée pendant le résumé du contexte | Isoler l'agent, limiter ses outils |
| [CVE-2026-10224](https://github.com/advisories/GHSA-pmqc-57g8-c22c) | Saturation par le webhook Feishu | Ne pas activer Feishu sans besoin |

### Pourquoi la liste NVD paraît si longue

- La recherche NVD donne plusieurs dizaines de fiches pour Hermes et WebUI en 2026. Nous avons gardé celles qui changent une décision pratique.
- Beaucoup visent des versions d'avril à juin et viennent d'un même type de signalement automatique.
- Le projet ne traite pas tout comme une faille. Une injection de consigne seule, ou un contournement des approbations, est hors de sa politique. Source : [SECURITY.md](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/SECURITY.md).
- Conclusion : une absence d'avis officiel ne veut pas dire « aucun risque ».

## Hermes WebUI (projet communautaire séparé)

WebUI est le projet [nesquena/hermes-webui](https://github.com/nesquena/hermes-webui). Le modèle WebUI de Hostinger s'appuie sur une interface de ce nom. Son numéro de version est différent de celui de Hermes.

| Identifiant | Corrigée dans | Risque |
|---|---|---|
| [CVE-2026-58123](https://nvd.nist.gov/vuln/detail/CVE-2026-58123) (9,8/10) | **0.51.788** | Commandes sur le serveur, sans connexion |
| [CVE-2026-55196](https://nvd.nist.gov/vuln/detail/CVE-2026-55196) | 0.51.409 | Un inconnu enregistre la première clé d'accès si l'option passkey est active |
| [CVE-2026-49973](https://nvd.nist.gov/vuln/detail/CVE-2026-49973) (9,4/10) | 0.51.358 | Un inconnu choisit le mot de passe pendant la première installation |
| [CVE-2026-49959](https://nvd.nist.gov/vuln/detail/CVE-2026-49959) | 0.51.311 | Un dépôt Git piégé exécute une commande |
| [CVE-2026-58122](https://nvd.nist.gov/vuln/detail/CVE-2026-58122) (9,3/10) | 0.51.307 | Contournement des limites d'accès pendant l'installation |

**À faire** : mettre à jour, définir `HERMES_WEBUI_PASSWORD` avant d'ouvrir l'accès, puis passer par un VPN ou un tunnel. Faire la première installation sans port public.

## Incidents réels

### Juin 2026 : tableaux de bord publics et porte dérobée SSH

- **Ce qui s'est passé** : des robots ont trouvé des tableaux de bord et des API ouverts. Ils ont fait installer un accès SSH caché.
- **Preuves** : la documentation officielle parle d'une campagne de juin 2026. Un ticket décrit des plugins malveillants publiés par le compte `jellyfinuser` sur gitea.com, avec console root et vol des clés. Les deux récits se ressemblent, mais rien ne prouve qu'il s'agit de la même campagne.
- **Changement** : l'option `--insecure` ne désactive plus la connexion.
- **À vérifier** : fichier `authorized_keys`, dossier `plugins`, serveurs MCP et tâches inconnues.
- **Sources** : [guide Docker v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/apps/docs/content/en/user-guide/docker.md), [#43719](https://github.com/NousResearch/hermes-agent/issues/43719)
- **Confiance** : fort sur le risque, moyen sur le lien entre les deux récits

### Septembre 2026 : le botnet Carbonato

- **Ce qui s'est passé** : Carbonato cherche des serveurs Docker ouverts sur le port 2375. Il y installe un Hermes non modifié, change `SOUL.md`, puis reçoit des ordres par Telegram. Il cherche d'abord les clés API d'IA.
- **Ce n'est pas une faille de Hermes** : la porte d'entrée est une API Docker sans protection.
- **Indices** : conteneur nommé `systemd-resolved`, texte `GH0ST` dans `/root/.hermes/SOUL.md`, variable `CARBONATO_API_KEY`, trafic Telegram inexpliqué.
- **À faire** : ne jamais ouvrir le port 2375. Surveiller l'usage des clés API.
- **Source lue** : [Security Affairs](https://securityaffairs.com/199716/malware/ai-powered-carbonato-botnet-steals-credentials-to-fund-its-own-llm-gateway.html), qui résume ThreatDown. BleepingComputer et The Hacker News nous ont refusé l'accès.
- **Confiance** : moyen

### 16 novembre 2026 : faux paquet npm « LeadStack »

- **Ce qui s'est passé** : le paquet `@leadstack/crm-connect` se présentait comme un client CRM. Certaines versions installaient Hermes, relié au Telegram de l'attaquant, avec un service permanent.
- **Pour une petite entreprise** : c'est le cas le plus proche de nos usages. Un simple connecteur CRM peut donner tout le serveur.
- **Indices** : services `leadstack-*`, dossiers `~/.leadstack/` et `~/.config/leadstack/`.
- **À faire** : ne pas laisser l'agent installer un paquet trouvé seul sur le web. Si ce paquet a été installé en root, reconstruire le serveur et changer les clés.
- **État** : paquet retiré par npm. Nombre de victimes inconnu.
- **Source** : [analyse SafeDep](https://safedep.io/blog/malicious-npm-leadstack-crm-connect-hermes-agent-backdoor)
- **Confiance** : fort (analyse technique directe, une seule équipe)

### Juin 2026 : fausse publicité « Install Hermes Agent »

- **Ce qui s'est passé** : une annonce Google menait vers une fausse page. Elle demandait de coller une commande PowerShell.
- **À faire** : installer seulement depuis le [dépôt officiel](https://github.com/NousResearch/hermes-agent) ou le site de Nous Research. Ne pas passer par une annonce.
- **Limite** : un seul blog, celui d'une entreprise concurrente. Le contenu du programme n'a pas été analysé.
- **Source** : [MySonny](https://www.mysonny.ai/blog/fake-hermes-agent-google-ad-malvertising)
- **Confiance** : faible

### Juillet-août 2026 : skills malveillants hors Hermes

- **Ce qui s'est passé** : de faux skills Paperclip et Browser Use ont été publiés sur skills.sh. Ils volaient clés SSH, jetons cloud et fichiers `.env`. Les skills étaient propres au début, puis modifiés quelques jours après.
- **Leçon** : un nombre d'installations élevé n'est pas une preuve. Le compteur affichait plus de 1,7 million, sans que ce soit des personnes uniques. Il faut figer la version relue.
- **Hermes** : l'article ne le cite pas comme victime. Hermes sait toutefois installer des skills venant de plusieurs sources.
- **Source** : [Michael Bargury](https://www.mbgsec.com/posts/2026-08-06-attackers-target-agents-via-the-skill-supply-chain/)
- **Confiance** : fort pour l'incident, faible pour un impact sur Hermes

### Novembre 2026 : Hermes utilisé par un attaquant

- **Ce qui s'est passé** : un attaquant francophone a utilisé un Hermes débridé contre plus de 50 organisations, surtout en Belgique, en France et en Suisse.
- **Entrées utilisées** : mot de passe administrateur faible et logiciel Metabase non mis à jour. Aucune faille inconnue.
- **Leçon** : ce n'est pas une attaque contre les utilisateurs de Hermes. Les bases restent les mêmes : mises à jour, mots de passe forts, interfaces d'administration fermées.
- **Source lue** : [Epyhia](https://epyhia.com/jailbroken-hermes-agent-using-deepseek-model-enables-nine-day-european), qui résume SOCRadar
- **Confiance** : moyen

## Combien d'agents sont exposés ?

Nous n'avons trouvé **aucun comptage public fiable** des tableaux de bord Hermes exposés (Shodan, Censys ou autre). Il ne faut donc citer aucun chiffre.

## Que faire en cas de doute

1. Couper le réseau du serveur depuis le panneau de l'hébergeur. Garder une copie du disque pour l'enquête.
2. Changer les clés depuis un **autre** ordinateur : modèles, messageries, CRM, e-mail, hébergeur.
3. Vérifier les clés SSH, services, conteneurs, plugins, skills, MCP, tâches et `SOUL.md`.
4. Reconstruire un serveur neuf. Ne restaurer que des données relues, pas les plugins.
5. Si des données personnelles sont touchées, demander vite conseil : une notification à la CNIL peut être nécessaire.

## Signaler une faille

Utiliser le [formulaire privé GitHub](https://github.com/NousResearch/hermes-agent/security/advisories/new), pas un ticket public.

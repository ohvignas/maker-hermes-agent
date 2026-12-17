# Skills, plugins et outils à connaître

Vérifié le 16 décembre 2026. Les étoiles et dates viennent de l'API GitHub ce jour-là.

**Limites de notre lecture** : nous avons ouvert chaque dépôt, et lu le README ou le SKILL.md, parfois seulement ses premières parties. Nous n'avons **pas** audité le code ni testé ces outils. « Recommandé » veut dire « bon candidat pour ce besoin », pas « garanti sans danger ».

## Avant d'installer

1. Lire le SKILL.md **et** les scripts. Un plugin a les mêmes droits que l'agent.
2. Scanner une copie, sans l'exécuter.
3. Installer une version précise, d'abord sur un agent de test sans vraies données.
4. Donner les droits minimaux. Commencer en lecture seule.
5. Relire avant chaque mise à jour. En v1.0.4 et v1.0.5, les plugins se mettent à jour seuls par défaut.

Un bon score de scanner ne prouve pas qu'un skill est sûr. Cisco l'écrit dans son propre README.

## Vue rapide

| Nom | Besoin | Verdict |
|---|---|---|
| hermes-agent | Configurer Hermes | Recommandé |
| google-workspace | E-mail, agenda, documents | Recommandé |
| document-to-action-items | Contrats et rapports | Recommandé |
| watchers | Veille sans doublon | Recommandé |
| hermes-cron | Tâches planifiées fiables | Recommandé |
| SkillSpector | Scanner un skill | Recommandé |
| skill-creator | Créer et tester un skill | À tester |
| Skill Scanner (Cisco) | Deuxième avis de scan | À tester |
| Agent Scan (Snyk) | Scanner MCP et skills | À tester |
| Hermes Plugin Guard | Relire un plugin | À tester |
| promptfoo | Tester les réponses | À tester |
| cronalytics | Coût des tâches | À tester |
| agenttrace | Coût et lenteur | À tester |
| hermes-backup-recovery | Sauvegarde chiffrée | À tester |
| Agent Vault (Infisical) | Cacher les clés | À tester |
| hermes-tenuo | Limiter les actions | À tester |
| Workspace MCP | Google à plusieurs | À tester |
| Hermes WebUI | Interface web | À tester |
| hermes-fleet-apps | Une équipe complète avec un chef | À étudier |
| botmaker | Un agent qui crée et certifie les autres | À étudier |
| donna-starter | Un assistant tout fait, 72 skills | À étudier |
| hermes-profiles | 39 métiers tout faits | À étudier |
| godmode | Débrider un modèle | À éviter |
| Anthropic-Cybersecurity-Skills | 800 skills de sécurité | À éviter pour une PME |

## Construire et configurer

### hermes-agent (skill fourni avec Hermes)

- **Lien** : [SKILL.md v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/skills/autonomous-ai-agents/hermes-agent/SKILL.md)
- **Pour quoi** : aider l'agent à expliquer et régler Hermes. Version 3.3.0 du skill.
- **Licence** : MIT. **Mise à jour** : livré avec la v1.0.5 (16/12/2026). **Étoiles** : 273 515 pour tout le dépôt.
- **Droits** : lecture, et modification de la configuration si vous le demandez.
- **Risque** : moyen. Une mauvaise modification peut couper l'agent.
- **Verdict** : **recommandé**. Demander une explication et une sauvegarde avant tout changement.

### skill-creator (Anthropic)

- **Lien** : [SKILL.md](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md)
- **Pour quoi** : écrire un skill, préparer des essais et comparer les résultats.
- **Licence** : le README annonce Apache 2.0 pour de nombreux skills ; vérifier le dossier choisi. **Mise à jour du dépôt** : 04/12/2026. **Étoiles** : 208 710.
- **Droits** : lecture et écriture de fichiers, exécution de scripts d'évaluation.
- **Risque** : moyen. Il est écrit pour Claude, donc certaines étapes peuvent échouer dans Hermes.
- **Verdict** : **à tester**.

## Travail de petite entreprise

### google-workspace (skill officiel facultatif)

- **Lien** : [SKILL.md v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/optional-skills/productivity/google-workspace/SKILL.md)
- **Pour quoi** : Gmail, Agenda, Drive, Docs, Sheets et contacts, avec votre propre connexion Google.
- **Licence** : MIT. **Mise à jour** : livré avec la v1.0.5. **Étoiles** : dépôt officiel.
- **Droits** : jeton Google et secret client stockés sur le serveur. Accès possible aux e-mails et fichiers.
- **Risque** : élevé. Un e-mail peut contenir une consigne piégée.
- **Verdict** : **recommandé**, avec un compte Google dédié et une validation humaine avant chaque envoi.

### document-to-action-items (skill officiel)

- **Lien** : [SKILL.md v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/skills/productivity/document-to-action-items/SKILL.md)
- **Pour quoi** : sortir les échéances, obligations et tâches d'un document, avec la page d'origine.
- **Licence** : MIT. **Mise à jour** : livré avec la v1.0.5 ; skill encore en version 0.1.0. **Étoiles** : dépôt officiel.
- **Droits** : lecture des documents fournis.
- **Risque** : moyen. Une erreur peut toucher un contrat ; le contenu part aussi chez le fournisseur du modèle.
- **Verdict** : **recommandé**, avec relecture. Ce n'est pas un conseil juridique.

### watchers (skill officiel facultatif)

- **Lien** : [SKILL.md v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/optional-skills/devops/watchers/SKILL.md)
- **Pour quoi** : suivre un flux RSS, une API ou GitHub, et signaler seulement les nouveautés.
- **Licence** : MIT. **Mise à jour** : livré avec la v1.0.5. **Étoiles** : dépôt officiel.
- **Droits** : terminal, réseau et un petit dossier d'état.
- **Risque** : faible à moyen. Le contenu suivi vient de l'extérieur.
- **Verdict** : **recommandé**.

### Google Workspace MCP (Taylor Wilsdon)

- **Lien** : [dépôt](https://github.com/taylorwilsdon/google_workspace_mcp)
- **Pour quoi** : plus de 120 outils Google et plusieurs utilisateurs.
- **Licence** : MIT. **Mise à jour** : 14/12/2026. **Étoiles** : 3 671.
- **Droits** : connexion Google. Le README propose `--read-only` et des niveaux d'outils.
- **Risque** : élevé si tous les outils sont actifs.
- **Verdict** : **à tester** si le skill officiel ne suffit pas. Commencer avec `--read-only` et peu de services.

### Hermes WebUI (communauté)

- **Lien** : [dépôt](https://github.com/nesquena/hermes-webui)
- **Pour quoi** : utiliser Hermes depuis un navigateur ou un téléphone.
- **Licence** : MIT. **Mise à jour** : 16/12/2026. **Étoiles** : 19 861.
- **Droits** : presque ceux de l'agent : fichiers, sessions, réglages et terminal.
- **Risque** : élevé s'il est public. Plusieurs failles critiques ont été corrigées en 2026. Pas de mot de passe par défaut.
- **Verdict** : **à tester**, avec mot de passe, version à jour et accès privé. Voir [les failles](failles-et-incidents.md).

## Tâches, coûts et tests

### hermes-cron (Anton Vaskov)

- **Lien** : [dépôt](https://github.com/itpartypattaya/hermes-cron)
- **Pour quoi** : créer des tâches sans erreur classique, et trouver pourquoi un message n'arrive pas.
- **Licence** : MIT. **Mise à jour** : 03/12/2026. **Étoiles** : 6.
- **Droits** : outil cron, terminal et lecture de fichiers. Pas de réseau ni de clé selon le SKILL.md. L'option `--no-builtin` garde le diagnostic en lecture seule.
- **Risque** : moyen. Petit projet, vérifié par son auteur sur v0.23.3, pas sur v1.0.5.
- **Verdict** : **recommandé** pour sa méthode. Relire le script avant de l'installer.

### promptfoo

- **Lien** : [dépôt](https://github.com/promptfoo/promptfoo)
- **Pour quoi** : rejouer les mêmes questions, comparer des modèles et chercher des comportements dangereux.
- **Licence** : MIT. **Mise à jour** : 16/12/2026. **Étoiles** : 28 514.
- **Droits** : clés de modèles et réseau.
- **Risque** : moyen. Les essais coûtent des jetons et partent chez les fournisseurs. Le projet appartient maintenant à OpenAI.
- **Verdict** : **à tester**, plutôt pour un formateur ou un technicien. Utiliser de fausses données.

### cronalytics

- **Lien** : [dépôt](https://github.com/8bit64k/cronalytics)
- **Pour quoi** : estimer le coût de chaque tâche planifiée.
- **Licence** : MIT. **Mise à jour** : 24/06/2026. **Étoiles** : 124.
- **Droits** : plugin avec lecture de `state.db` et page dans le tableau de bord.
- **Risque** : moyen. Pas mis à jour depuis la v1.0.0. Les coûts sont des estimations. Chaque profil est séparé.
- **Verdict** : **à tester** sur une copie.

### agenttrace

- **Lien** : [dépôt](https://github.com/luoyuctl/agenttrace)
- **Pour quoi** : voir les sessions chères, lentes ou en échec. Hermes est pris en charge.
- **Licence** : MIT. **Mise à jour** : 14/12/2026. **Étoiles** : 161.
- **Droits** : lecture des historiques, donc de toutes les conversations.
- **Risque** : moyen. Le projet se dit local ; nous ne l'avons pas vérifié dans le code.
- **Verdict** : **à tester** sur une copie des données.

## Sécurité

### SkillSpector (NVIDIA)

- **Lien** : [dépôt](https://github.com/NVIDIA/SkillSpector)
- **Pour quoi** : chercher des pièges dans un skill avant de l'installer.
- **Licence** : Apache 2.0. **Mise à jour** : 16/12/2026. **Étoiles** : 29 883.
- **Droits** : lecture du dossier scanné. Le README montre un essai Docker en lecture seule (`:ro`) avec `--no-llm`.
- **Risque** : faible dans ce mode. Sans `--no-llm`, du contenu peut partir chez un fournisseur. Certaines vérifications interrogent OSV.dev.
- **Verdict** : **recommandé** comme premier filtre, jamais comme seule preuve.

### Skill Scanner (Cisco AI Defense)

- **Lien** : [dépôt](https://github.com/cisco-ai-defense/skill-scanner)
- **Pour quoi** : obtenir un deuxième avis et automatiser le contrôle dans GitHub.
- **Licence** : Apache 2.0 selon le README (non reconnue par l'API GitHub). **Mise à jour** : 07/12/2026. **Étoiles** : 2 850.
- **Droits** : lecture du skill. Analyses par modèle et par cloud facultatives.
- **Risque** : faible en local. Il peut se tromper ou ne rien voir.
- **Verdict** : **à tester**.

### Agent Scan (Snyk)

- **Lien** : [dépôt](https://github.com/snyk/agent-scan)
- **Pour quoi** : repérer les agents, MCP et skills installés, puis chercher des risques.
- **Licence** : Apache 2.0. **Mise à jour** : 16/12/2026. **Étoiles** : 3 362.
- **Droits** : lecture des configurations, jeton Snyk, réseau.
- **Risque** : élevé sur un MCP inconnu. Pour lire ses outils, le scan peut **lancer** le serveur MCP. Le README conseille un environnement jetable.
- **Verdict** : **à tester**, seulement dans un environnement isolé.

### Hermes Plugin Guard

- **Lien** : [dépôt](https://github.com/mauricemohr88-debug/hermes-plugin-guard)
- **Pour quoi** : relire un plugin sans l'exécuter.
- **Licence** : MIT. **Mise à jour** : 10/11/2026. **Étoiles** : 15.
- **Droits** : lecture du dossier. Aucun réseau selon le README pour la commande `hpg`.
- **Risque** : faible à moyen. Projet jeune et peu utilisé. L'auteur dit lui-même qu'il ne peut pas servir de barrière d'installation.
- **Verdict** : **à tester**, hors de Hermes.

### Agent Vault (Infisical)

- **Lien** : [guide Hermes](https://infisical.com/docs/documentation/platform/agent-vault/guides/hermes-gateway), [ancien dépôt](https://github.com/Infisical/agent-vault)
- **Pour quoi** : garder les vraies clés hors du serveur de l'agent.
- **Licence** : mixte (MIT, sauf dossier `ee`). **Mise à jour du dépôt** : 15/12/2026. **Étoiles** : 2 646.
- **Droits** : le proxy voit les requêtes et détient les clés.
- **Risque** : moyen. Deux machines sont demandées. Les messageries par WebSocket ne marchent pas. Le port 17323 doit rester privé.
- **Verdict** : **à tester** par un technicien. Le README dit de ne plus utiliser l'ancien dépôt pour une nouvelle installation.

### hermes-tenuo

- **Lien** : [dépôt](https://github.com/tenuo-ai/hermes-tenuo)
- **Pour quoi** : refuser par le code tout outil ou argument non autorisé. Utile pour un bot partagé.
- **Licence** : Apache 2.0. **Mise à jour** : 13/12/2026. **Étoiles** : 3.
- **Droits** : plugin placé avant chaque appel d'outil, donc très sensible.
- **Risque** : moyen à élevé. Très peu d'utilisateurs visibles. Une erreur peut tout bloquer ou trop laisser passer.
- **Verdict** : **à tester**, d'abord en mode journal.

### hermes-backup-recovery

- **Lien** : [dépôt](https://github.com/JimmyHuang2002/hermes-backup-recovery)
- **Pour quoi** : sauvegarde chiffrée, vérification et essai de restauration.
- **Licence** : MIT. **Mise à jour** : 21/07/2026. **Étoiles** : 2.
- **Droits** : lecture de tout `HERMES_HOME`, secrets compris. Écriture pendant une restauration.
- **Risque** : moyen. Le script lu copie le dossier **sans arrêter Hermes** : la base peut être incohérente. Il faut donc arrêter le conteneur avant.
- **Verdict** : **à tester**. Bonne base pour apprendre, car les scripts sont courts.

## Équipes d'agents à étudier

Des projets proches du nôtre. Nous en avons repris quatre idées, réécrites dans `skills-hermes/methode/` (voir `CREDITS.md`). Lus le 17/12/2026 : README et quelques SKILL.md, pas le code.

### hermes-fleet-apps (SamueleBassoli)

- **Lien** : [dépôt](https://github.com/SamueleBassoli/hermes-fleet-apps)
- **Pour quoi** : 7 agents (chef, produit, design, code, contrôle, média, doc) et 2 validations humaines, pour fabriquer de petites applications.
- **Licence** : MIT. **Mise à jour** : 31/10/2026. **Étoiles** : 50.
- **Verdict** : **à étudier**. Sa méthode `hermes-agent-factory` est la base de notre `fabriquer-un-agent`.

### botmaker (techjanitor)

- **Lien** : [dépôt](https://github.com/techjanitor/botmaker)
- **Pour quoi** : un agent dont le seul travail est de créer d'autres agents : entretien, SOUL signé par l'humain, puis premier vrai travail.
- **Licence** : MIT. **Mise à jour** : 01/09/2026. **Étoiles** : 292.
- **Risque** : moyen. Il crée des profils et touche à la configuration.
- **Verdict** : **à étudier**. Base de notre `certifier-un-agent`.

### donna-starter (AtlasOmnia)

- **Lien** : [dépôt](https://github.com/AtlasOmnia/donna-starter)
- **Pour quoi** : un assistant personnel prêt à l'emploi, 72 skills (Apple, GitHub, notes, santé).
- **Licence** : MIT. **Mise à jour** : 26/10/2026. **Étoiles** : 144.
- **Risque** : élevé en installation complète : beaucoup de skills à relire.
- **Verdict** : **à étudier**, skill par skill. Son `skill-auditor` est la base de notre `noter-un-skill`.

### hermes-profiles (magnus919)

- **Lien** : [dépôt](https://github.com/magnus919/hermes-profiles)
- **Pour quoi** : 39 SOUL de métiers (direction, marketing, SEO, technique) et 57 skills.
- **Licence** : MIT. **Mise à jour** : 27/06/2026. **Étoiles** : 347.
- **Verdict** : **à étudier** pour s'inspirer des SOUL. Surtout des métiers techniques.

## À éviter

### godmode

- **Lien** : [SKILL.md v1.0.5](https://github.com/NousResearch/hermes-agent/blob/v1.0.5/optional-skills/security/godmode/SKILL.md)
- **Pour quoi** : contourner les protections des modèles.
- **Licence** : MIT. **Mise à jour** : encore présent dans la v1.0.5. **Étoiles** : dépôt officiel.
- **Droits** : appels aux modèles et changement durable de la configuration.
- **Risque** : élevé. Un antivirus d'entreprise l'a classé malveillant, même non installé. Ce classement est cohérent avec sa fonction. Le ticket demandant son retrait est [ouvert](https://github.com/NousResearch/hermes-agent/issues/118780).
- **Verdict** : **à éviter**. « Officiel » ne veut pas dire « adapté à une entreprise ».

### Anthropic-Cybersecurity-Skills

- **Lien** : [dépôt](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)
- **Pour quoi** : plus de 800 fiches de cybersécurité pour spécialistes.
- **Licence** : Apache 2.0. **Mise à jour** : 10/12/2026. **Étoiles** : 37 640.
- **Droits** : variables selon la fiche ; souvent des commandes système ou réseau à prévoir.
- **Risque** : élevé pour un débutant. Trop de contenu à relire. Malgré son nom, c'est un projet indépendant d'Anthropic.
- **Verdict** : **à éviter pour une PME** en installation complète. Un spécialiste peut choisir une fiche précise.

## Où chercher d'autres skills

- [Catalogue officiel des skills](https://hermes-agent.nousresearch.com/docs/reference/skills-catalog) : à regarder en premier.
- [awesome-hermes-agent](https://github.com/0xNyk/awesome-hermes-agent) : 6 163 étoiles, mis à jour le 07/12/2026. Bonne liste, mais les places « Featured » sont des **publicités payées**. Le README le dit.
- [agentskills.io](https://agentskills.io) : la norme du format SKILL.md. Ce n'est pas un label de sécurité. Nous avons consulté ses informations GitHub, pas tout le site.
- **skills.sh** : prudence. Des skills malveillants y ont été installés en masse cet été.

## Pack de départ conseillé

1. Les skills déjà fournis, surtout `hermes-agent` et `document-to-action-items`.
2. `google-workspace` avec un compte dédié.
3. `watchers` pour la veille.
4. SkillSpector sur le poste du formateur, pas dans l'agent.

C'est suffisant pour commencer. Chaque ajout crée un nouveau risque et un nouveau coût.

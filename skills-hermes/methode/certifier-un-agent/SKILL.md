---
name: certifier-un-agent
description: "À utiliser quand un nouvel agent Hermes doit passer en service : entretien sur son métier, SOUL d'un écran signé par l'humain, premier vrai travail fait par l'agent dans sa propre conversation. Un agent non certifié ne travaille pas seul."
version: 0.1.0
author: maker-hermes-agent, d'après botmaker (techjanitor/botmaker, MIT)
license: MIT
metadata:
  hermes:
    tags: [Hermes, Agent, Validation, Mise en service]
    related_skills: [fabriquer-un-agent, creer-agent]
---

# Certifier un agent

**Résultat attendu :** un agent dont l'humain a signé le SOUL, qui a fait une vraie tâche dans **sa propre** conversation, et qui a lui-même corrigé sa méthode.

Déposer des fichiers dans un profil ne fait pas un agent. Il le devient en faisant le travail.

## When to Use
- Un agent vient d'être fabriqué et doit passer en service
- Le métier ou la voix d'un agent est faux : on réécrit son SOUL

**Ne pas utiliser pour :** créer le profil lui-même (`fabriquer-un-agent`), guider un débutant pas à pas (`creer-agent`), modifier le SOUL de l'agent principal sans l'humain.

## Procedure
1. **Entretien.** Ne crée rien tant que ces trois réponses ne sont pas nettes :
   - Son métier en une phrase. « Et aussi… » : deux agents.
   - La panne qu'il doit survivre : s'il surveille un service, il ne doit pas réfléchir avec ce même service. Choisis son modèle en conséquence.
   - Ce qu'il n'est **pas**.
   Puis : qui il prévient quand il a fini, et s'il partage un skill avec un autre agent.
2. **SOUL d'un écran.** Rédige-le (`fabriquer-un-agent`, étape 3). **Stop.** L'humain le lit et écrit son accord. Sans accord écrit, rien ne continue.
3. **Création.** Suis `fabriquer-un-agent` à partir de l'étape 2, en gardant le SOUL signé : ne le réécris pas. Fixe son modèle (`hermes -p <nom> config set model.provider <fournisseur>`, puis `hermes -p <nom> config set model.default <modèle>`, à vérifier dans la doc de ta version). Puis `hermes -p <nom> config get model` : seulement le fournisseur et le modèle, aucune adresse ni clé héritée (l'humain les retire du `.env`).
4. **Premier vrai travail, dans sa conversation à lui.** Donne-lui une seule tâche réelle : `hermes -p <nom> chat -q "<fais un premier tour de…>"`, puis n'agis plus jusqu'à sa réponse. Tu ne fais pas ses appels d'outils à sa place. Tu n'écris pas sa mémoire.
5. **Certifié quand :**
   - il a fait la tâche sur le vrai système (en lecture seule si la tâche le permet)
   - il a corrigé lui-même son skill, ou écrit « rien à corriger » avec la raison
   - il a prévenu la personne qu'il doit prévenir, ou l'humain a dit qu'il n'y en a pas
   Un premier tour qui ne trouve rien de cassé compte. N'invente pas une panne pour s'entraîner.
6. **Documenter, après seulement :** une ligne dans la liste de l'équipe (par exemple `AGENTS.md`) : `| nom | métier | modèle | certifié le AAAA-MM-JJ |`.

## Pièges
- **SOUL écrit sans accord de l'humain.** Récupération : tout s'arrête jusqu'à son accord écrit.
- **L'agent « indépendant » tourne en fait sur le modèle du profil copié.** Récupération : vérifie le modèle et retire l'adresse et la clé héritées.
- **Faire la tâche à sa place pour aller vite :** il n'a rien appris et sa méthode reste fausse. Récupération : refais l'étape 4 et laisse-le faire.
- **Un agent qui joue un rôle** (« je suis Hermès, le messager des dieux ») au lieu de son métier. Récupération : son identité est le nom de son métier.

## Verification
- L'accord écrit de l'humain sur le SOUL est cité, avec sa date.
- `hermes profile list` montre l'agent sur le bon modèle, pas sur celui du profil copié.
- Sa conversation contient la tâche faite et sa correction de skill.
- La ligne de documentation existe, datée après la certification.

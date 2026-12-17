---
name: fabriquer-un-agent
description: "À utiliser quand il faut créer ou copier un profil d'agent Hermes léger, avec un seul métier : rôle en une phrase, copie d'un modèle, SOUL court, outils au minimum, skills utiles, clés laissées à l'humain, puis mesure et test."
version: 0.1.0
author: maker-hermes-agent, d'après hermes-agent-factory (SamueleBassoli/hermes-fleet-apps, MIT)
license: MIT
metadata:
  hermes:
    tags: [Hermes, Profil, Création, Léger]
    related_skills: [creer-agent, certifier-un-agent, noter-un-skill]
---

# Fabriquer un agent

**Résultat attendu :** un profil Hermes qui fait **un seul métier**, avec un SOUL court, peu d'outils, peu de skills, et une taille de prompt mesurée.

Chaque outil, chaque skill et chaque ligne du SOUL se paient **à chaque message**. On part de rien et on n'ajoute que ce que le métier demande.

## When to Use
- « Crée un agent pour… », « copie cet agent pour un autre métier »
- Un agent existant est lent, cher ou distrait : on le refait léger

**Ne pas utiliser pour :** guider un débutant pas à pas depuis sa première tâche (`creer-agent`), décider si l'agent est prêt (`certifier-un-agent`).

## Les 7 étapes
```
1. RÔLE     une phrase : ce qu'il fait, ce qu'il ne fait jamais
2. COPIE    à partir d'un modèle léger
3. SOUL     4 blocs, moins de 2 Ko
4. OUTILS   le minimum
5. SKILLS   seulement ceux du métier
6. CLÉS     STOP : l'humain les met
7. VÉRIFIER mesurer, tester, nettoyer
```
Ne saute jamais l'étape 1. N'automatise jamais l'étape 6.

## Procedure
1. **Rôle.** Écris : « [nom] est l'agent qui [fait une chose] pour [qui]. » Puis :
   - **Dedans / dehors :** quelles tâches oui, lesquelles non ?
   - **Portée :** quels dossiers, quels services, a-t-il besoin d'internet ?
   - **Danger :** ce qu'il ne doit jamais faire (envoyer, payer, supprimer, toucher aux clés).
   La phrase a besoin d'un « et » : ce sont **deux** agents.
2. **Copie.** `hermes profile create <nom> --clone-from <modele> --description "<ce qu'il sait faire>"`.
   - La description sert à router les tâches : écris ce qu'il sait faire, pas son nom.
   - La copie emporte le `.env` du modèle, donc **ses clés**. Retire celles dont le métier n'a pas besoin (c'est l'humain qui le fait, étape 6).
   - Vérifie juste après la création que les skills livrés avec Hermes ne se sont pas réinstallés au premier lancement : compte-les avant et après le test.
3. **SOUL.** Fichier `profiles/<nom>/SOUL.md`, lu en entier à chaque message. Quatre blocs, rien d'autre :
   - **IDENTITÉ** : qui il est, pour qui, ce qu'il fait
   - **VOIX** : comment il rend compte (court, simple)
   - **LIMITES** : ce qu'il ne fait jamais (les dangers de l'étape 1, en interdictions nettes)
   - **BILAN** : à quoi ressemble un travail fini
   Moins de 2 Ko. Remplace tout `<À REMPLIR>` hérité du modèle.
4. **Outils.** C'est là que le prompt grossit le plus. `hermes -p <nom> config set platform_toolsets.cli '[terminal, file]'`, en partant du métier, pas de la liste par défaut.
   - Un agent sans conversation n'a pas besoin de vision, d'images ni de voix.
   - La délégation à des sous-agents : seulement pour un chef d'équipe.
   - Ne règle que les plateformes qu'il utilise vraiment.
   - Ne modifie jamais `config.yaml` à la main : une indentation cassée peut arrêter la passerelle.
5. **Skills.** Seulement ceux du métier. Souvent un seul au début : celui de sa tâche, écrit **après** l'avoir faite une fois et corrigée.
6. **Clés : STOP.** L'agent ne lit, ne copie, ne déplace jamais une clé. Donne à l'humain le chemin exact (`profiles/<nom>/.env`), le nom de la variable et son format. Il la tape lui-même.
7. **Vérifier.**
   - Taille : `hermes -p <nom> prompt-size` si ta version l'a. Repères pour un agent à un métier : outils < 15 Ko, prompt total < 25 Ko.
   - Santé : `hermes -p <nom> doctor` et `hermes profile show <nom>`.
   - Test : une petite vraie tâche, `hermes -p <nom> chat -q "<tâche>"`.
   - Nettoyage : profils d'essai, fichiers de test. Dis ce que tu as supprimé.

## Pièges
- **Un agent « assistant à tout faire » :** distrait, cher, imprévisible. Récupération : coupe en deux agents à l'étape 1.
- **Copier avec toutes les clés du modèle :** un agent étroit peut alors agir partout. Récupération : l'humain retire les clés inutiles du `.env`.
- **Écrire le skill avant d'avoir fait la tâche :** il décrit une tâche imaginée. Récupération : fais-la une fois, corrige, puis écris.
- **Une question de son domaine posée à un autre agent :** une fois qu'un agent a un domaine, toutes ses questions passent par lui.

## Verification
- La phrase de rôle tient sans « et ».
- Le SOUL fait moins de 2 Ko et n'a plus de `<À REMPLIR>`.
- Aucune clé n'est passée dans la conversation.
- La taille du prompt est notée, et un vrai test a réussi.

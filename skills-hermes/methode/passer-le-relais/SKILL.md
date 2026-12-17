---
name: passer-le-relais
description: "À utiliser quand une conversation doit continuer avec un autre agent ou dans une nouvelle conversation (contexte presque plein, fin de journée, tâche coupée en deux) : écrit un seul texte à coller qui donne l'état réel, les décisions et ce qui a échoué."
version: 0.1.0
author: maker-hermes-agent, d'après handoff (SamueleBassoli/hermes-fleet-apps, MIT), lui-même adapté de davidondrej/skills (MIT)
license: MIT
metadata:
  hermes:
    tags: [Contexte, Relais, Continuité, Équipe]
    related_skills: [fabriquer-un-agent]
---

# Passer le relais

**Résultat attendu :** un seul texte, affiché dans la conversation, qu'on colle dans une nouvelle conversation. L'agent suivant, qui ne se souvient de rien, continue sans redemander ni refaire une erreur.

## When to Use
- Le contexte est presque plein
- La journée finit et la tâche n'est pas finie
- Une tâche passe d'un agent à un autre

**Ne pas utiliser pour :** un compte rendu au responsable (c'est un bilan), un fichier d'archive.

## Les 6 règles
1. **L'état, pas des ordres.** « La relance de Camille n'est pas posée », pas « Pose la relance de Camille ». L'agent suivant décide.
2. **Montrer où, sans recopier.** Un chemin, un lien, un numéro de fiche. Un texte qui recopie tout est déjà périmé.
3. **Le pourquoi.** Les décisions et ce qui a échoué sont le plus précieux : personne d'autre ne s'en souvient.
4. **Rien n'est sûr.** Chaque phrase est à vérifier, pas à croire.
5. **Aucun secret.** Jamais de clé, de mot de passe ni de donnée personnelle. Dis où la chose se trouve, rien de plus.
6. **Couper.** Chaque ligne doit apprendre quelque chose qu'on ne trouve pas en lisant les fichiers.

## Procedure
1. Lis le SOUL et les règles de l'agent suivant : ne répète pas ce qu'ils disent déjà.
2. Une consigne de focus a été donnée : penche le texte vers elle.
3. Remplis chaque partie du modèle. Une partie vide : « Rien ».
4. **Trois lectures au maximum** pour l'agent suivant, seulement celles dont sa prochaine étape a besoin. Une longue liste de lecture lui fait vider son contexte avant de commencer.
5. Affiche le texte dans la conversation. Pas de fichier, sauf si l'humain en demande un.

## Modèle
```
# RELAIS : <titre court>
Date : <date> | Focus : <une ligne>

1. But : <ce qu'on cherche à obtenir, 1 à 3 phrases>
2. État : <ce qui est vrai maintenant : fait, pas fait, en attente de qui>
3. Décisions : <ce qui a été décidé, par qui, pourquoi>
4. Essayé et abandonné : <quoi, pourquoi ça n'a pas marché>
5. En attente : <questions posées, à qui, depuis quand>
6. À lire d'abord (3 au maximum) : <chemin ou lien, avec la partie utile>
```

## Pièges
- **Une liste de 10 fichiers à lire :** l'agent suivant arrive sans contexte pour travailler. Récupération : 3 au maximum.
- **Écrire des ordres :** l'agent suivant les suit même s'ils sont devenus faux. Récupération : décris l'état.
- **Oublier ce qui a échoué :** l'agent suivant refait la même erreur. Récupération : la partie 4 n'est jamais sautée si quelque chose a été essayé.

## Verification
- Les 6 parties sont remplies ou marquées « Rien ».
- Aucun secret ni donnée personnelle dans le texte.
- 3 lectures au maximum.

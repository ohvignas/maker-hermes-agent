---
name: noter-un-skill
description: "À utiliser quand un skill Hermes est à relire, noter ou corriger, avant de le publier ou quand un agent le suit mal : 5 critères sur 100, une note de A à F, et les corrections classées par impact."
version: 0.1.0
author: maker-hermes-agent, d'après skill-auditor (AtlasOmnia/donna-starter, MIT)
license: MIT
metadata:
  hermes:
    tags: [Skills, Qualité, Relecture, Note]
    related_skills: [fabriquer-un-agent]
---

# Noter un skill

**Résultat attendu :** une note sur 100, une lettre de A à F, et au plus 5 corrections classées de la plus utile à la moins utile.

## When to Use
- Avant de publier ou de partager un skill
- Un agent saute un skill, appelle le mauvais outil ou oublie une étape
- On te demande « relis ce skill »

**Ne pas utiliser pour :** régler la configuration d'un agent, choisir un modèle.

## Pourquoi la description compte autant
Hermes ne voit d'abord **que la description** de chaque skill. Si elle est floue, le skill n'est jamais ouvert, et le reste ne sert à rien. Puis le skill entier est lu : la structure et les commandes comptent. Puis l'agent l'exécute : les étapes floues et l'absence de vérification causent des échecs silencieux, surtout avec un petit modèle.

## Les 5 critères

| Critère | Points | Plein si | Retirer si |
|---|---|---|---|
| 1. Entête et description | 25 | `name` et `description` présents (10). La description commence par « À utiliser quand… » ou « Use when… » (5), couvre une famille de demandes (5), se distingue des skills voisins (5) | Retire la part du point manquant ; pas d'entête du tout : 0 |
| 2. Commandes exactes | 25 | Chaque étape donne l'outil, la commande ou le chemin exact, avec ce qu'on attend | −3 par étape sans outil ni chemin (« crée une tâche », « gère les erreurs ») |
| 3. Pièges | 20 | 2 ou 3 pièges vus en vrai, chacun avec sa récupération | −5 par piège sans récupération ; un seul piège : 8 au maximum ; aucun : 0 |
| 4. Vérification | 15 | Au moins un contrôle concret par action importante, que l'agent peut faire lui-même (compter, relire un outil) | −3 par contrôle impossible à faire (« lis-le à voix haute », « rien n'a été deviné ») |
| 5. Structure | 15 | Résultat attendu, « When to Use » avec « Ne pas utiliser pour », sections claires, gros contenus dans `references/` | Pas de contre-cas (−1), pas de « When to Use » (−2), plus de 20 000 caractères sans `references/` (−2) |

Un skill générique qui parle d'outils par leur rôle (`<fiche>`) perd des points au critère 2 seulement si le rôle n'est expliqué nulle part.

## La note
| Lettre | Points | Ce que ça veut dire |
|---|---|---|
| A | 90–100 | Prêt. Marche avec un petit modèle |
| B | 80–89 | Un manque, reste fiable |
| C | 70–79 | Flou par endroits |
| D | 60–69 | Étapes manquantes, échouera en changeant de modèle |
| F | < 60 | Jamais ouvert, ou impossible à suivre |

## Procedure
1. Lis le skill en entier (`read_file`), puis la liste des autres skills de l'agent (`skills_list`, ou les entêtes des `SKILL.md` de son dossier) pour repérer les recouvrements.
2. Note chaque critère, avec la phrase exacte qui fait perdre des points.
3. Additionne, donne la lettre.
4. Écris au plus 5 corrections, de la plus utile à la moins utile, chacune avec le texte à mettre.
5. On te demande de corriger : applique, puis renote. Montre l'avant et l'après.

## Bilan
| Critère | Points | Pourquoi |
Puis : « Note : 84/100, B. Corrections : 1… 2… »

## Pièges
- **Noter la longueur au lieu de la clarté :** un skill long et vague reste vague. Récupération : cite la phrase floue.
- **Oublier les skills voisins :** deux descriptions proches et l'agent choisit au hasard. Récupération : compare avec la liste.
- **Corriger sans renoter :** une correction peut casser autre chose. Récupération : renote toujours après.

## Verification
- Les 5 critères ont une note et une raison citée.
- Le total correspond à la lettre.
- Chaque correction donne le texte exact à écrire.

# Skills pour Hermes

Des skills à mettre dans Hermes pour **créer des agents complets** : du premier entretien à la mise en service.

## Ce qu'il y a

| Skill | Il sert à |
|---|---|
| [`creer-agent`](creer-agent) | Créer un agent pas à pas, depuis Hermes, à partir d'une vraie tâche réussie |
| [`fabriquer-un-agent`](methode/fabriquer-un-agent) | Construire un agent léger en 7 étapes : rôle, copie, SOUL, outils, skills, clés, test |
| [`certifier-un-agent`](methode/certifier-un-agent) | SOUL signé par l'humain, premier vrai travail, puis mise en service |
| [`noter-un-skill`](methode/noter-un-skill) | Noter un skill de A à F et le corriger avant de le donner à un agent |
| [`passer-le-relais`](methode/passer-le-relais) | Continuer une tâche dans une nouvelle conversation ou avec un autre agent |

## Les installer
1. Copie le dossier du skill dans les skills de l'agent qui crée les autres : `~/.hermes/skills/<dossier>/<skill>/` (ou `~/.hermes/profiles/<nom>/skills/…`).
2. Pas besoin de redémarrer : Hermes relit les skills. Ouvre une nouvelle conversation pour qu'il les voie.

Avant de donner un droit d'envoi à un agent, lis [le verrou](../plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/verrou.md).

## Crédits
Les skills de `methode/` sont réécrits à partir de projets sous licence MIT : voir [CREDITS.md](CREDITS.md).

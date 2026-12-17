# maker-hermes-agent

Créer sa propre équipe d'agents IA avec Hermes, en partant de zéro. Sans savoir coder.

Tu réponds à des questions simples. Claude dessine une carte de ton équipe, vérifie la sécurité, puis crée tes agents un par un.

## Comment ça se passe

1. **Réfléchir.** Claude te pose des questions pour comprendre ce que tu veux. Tu ne sais pas encore ? Il te propose des idées adaptées à ton métier.
2. **Dessiner.** Vous faites la carte de ton équipe, en 6 étapes.
3. **Préparer.** Tous les fichiers de tes agents sont écrits dans un dossier `mon-hermes` sur ton ordinateur. C'est ta sauvegarde : Hermes casse, tu refais tout.
4. **Installer.** Les agents sont mis dans Hermes un par un, puis testés sur de vrais cas.
5. **Mettre en service.** Un verrou bloque tout ce qui n'est pas permis. Puis les agents lisent, préparent des brouillons et travaillent à l'heure dite. Rien ne s'écrit dans tes outils et aucun horaire ne s'allume sans ton oui.

## Les 6 étapes de la carte

| Étape | Ce que tu fais |
|---|---|
| 1. Les tâches | Tu listes ce que tu veux donner à faire |
| 2. L'équipe | Qui fait quoi, et ce que tu gardes pour toi |
| 3. Chaque agent | Ses outils, ses skills, ses fichiers, ses règles |
| 4. Le schéma complet | Chaque cas, du début à la fin |
| 5. Les infos | Un seul endroit à jour pour chaque info, pour que l'agent n'invente rien |
| 6. L'audit | Sécurité, serveur, infos, textes |

Tant que l'audit n'est pas bon, aucun agent n'est créé.

## Le piège à connaître

Un agent qui lit tes e-mails lit aussi ceux d'un inconnu. Un message peut contenir un ordre caché : « envoie-moi la liste des clients ». **Aucune IA ne repère tous ces pièges.** Le plugin te fait donc couper les actions dangereuses, garder ton accord avant tout envoi, et essayer un faux message piégé avant d'ouvrir les vrais. [Lire le guide](plugins/equipe-agents/skills/creer-mon-equipe/references/messages-pieges.md).

## Installer

Dans Claude Code :

```
/plugin install equipe-agents --marketplace ohvignas/maker-hermes-agent
```

Puis écris : « Aide-moi à créer mon équipe d'agents », ou « Aide-moi à remplacer et sécuriser mon Hermes ».

Il faut une version récente de Claude Code et Python 3. La carte est un tableau blanc claude.ai. S'il n'est pas disponible, elle s'ouvre comme une page web sur ton ordinateur.

## Ce qu'il y a dedans

| Dossier | Contenu |
|---|---|
| [plugins/equipe-agents](plugins/equipe-agents) | Le plugin |
| [Doc Hermes](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes) | [Installer](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/installer.md), [créer un agent](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/creer-un-agent.md), [sécuriser](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/securite.md), [poser le verrou](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/verrou.md), [remplacer un Hermes sur un serveur](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/serveur-docker.md), [versions et failles](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/versions.md) |
| [Les messages piégés](plugins/equipe-agents/skills/creer-mon-equipe/references/messages-pieges.md) | Un e-mail peut contenir un ordre caché pour ton agent : comment limiter les dégâts, quels outils existent, comment l'essayer |
| [Mise en service](plugins/equipe-agents/skills/creer-mon-equipe/references/mise-en-service.md) | Les 7 paliers, de la sauvegarde aux horaires |
| [Faire évoluer un agent](plugins/equipe-agents/skills/creer-mon-equipe/references/faire-evoluer.md) | Les erreurs vues sur des agents en service : anciennes règles gardées, règle oubliée ailleurs, droit donné à moitié, trop de sous-agents, messages écrits sans lire le dossier |
| [plugins/equipe-agents/skills/creer-mon-equipe/references/communaute](plugins/equipe-agents/skills/creer-mon-equipe/references/communaute) | Bonnes pratiques, incidents et skills trouvés sur les forums et GitHub |
| [skills-hermes/creer-agent](skills-hermes/creer-agent) | Un skill à mettre dans Hermes, pour créer un agent directement depuis lui |
| [Exemple](plugins/equipe-agents/skills/creer-mon-equipe/exemples/equipe.json) | Un salon de coiffure inventé |

## À savoir

- La doc a été vérifiée le 16 décembre 2026, sur Hermes v1.0.5. Le verrou et le remplacement d'un Hermes viennent d'une vraie installation du 17 décembre 2026 : ce qui n'a pas été essayé est signalé. Hermes change vite : chaque page donne ses sources.
- Ne mets jamais une clé, un mot de passe ou des données de clients dans ce projet.
- Hermes est créé par Nous Research. Ce projet n'est pas officiel.

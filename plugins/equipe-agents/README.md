# equipe-agents

Un plugin Claude pour réfléchir à ses agents IA **avant** de les créer. Claude pose les questions une par une, et une carte du process se dessine dans un tableau, étape après étape.

Tout commence par une réflexion : ce que tu veux, pourquoi, et des idées si tu ne sais pas. Puis la carte, en 6 étapes :

1. **Les tâches :** tout ce que je veux donner à faire
2. **L'équipe :** qui fait quoi, et ce que je garde
3. **Chaque agent :** ses outils, ses skills, ses fichiers, ses règles
4. **Le schéma complet :** chaque cas, du début à la fin
5. **Les infos :** un seul endroit à jour pour chaque info
6. **L'audit :** sécurité, serveur, infos, textes

Puis tous les fichiers sont écrits dans `mon-hermes/`, sur ton ordinateur. Ensuite seulement, les agents sont installés dans Hermes, un par un, et testés sur de vrais cas. Enfin, la mise en service, par paliers : un verrou bloque les actions interdites, puis l'agent lit, prépare des brouillons et travaille à l'heure dite, avec ton oui.

**Ton agent lit des e-mails ou des messages ?** Ils peuvent contenir un ordre caché pour lui. Le plugin le vérifie et te fait faire l'essai : [les messages piégés](skills/creer-mon-equipe/references/messages-pieges.md).

## Commencer

Ouvre un dossier vide dans Claude et écris : « Je veux créer mon équipe d'agents ».
Pour reprendre plus tard, ouvre le même dossier et écris : « On reprend ma carte ».

## Il faut

- L'application Claude avec un compte connecté, pour le tableau à modifier. Sans lui, la carte s'ouvre dans un navigateur.
- Python 3.
- Hermes, seulement pour la création, à la fin.

## Ce que le plugin écrit

Dans ton dossier : `equipe.json` (tes réponses), `carte/` (le dessin) et `mon-hermes/` (le dossier complet, à garder en sauvegarde). Il n'envoie aucun message et ne demande jamais un mot de passe. La carte est envoyée sur ton compte claude.ai, en privé : n'y mets pas de vraie donnée de client.

## Installer

```
/plugin install equipe-agents --marketplace ohvignas/maker-hermes-agent
```

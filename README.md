<p align="center">
  <img src="assets/readme/hero.png" alt="maker-hermes-agent : ton équipe d'agents IA, sans savoir coder" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude_Code-plugin-D97757" alt="Plugin Claude Code">
  <img src="https://img.shields.io/badge/Codex-compatible-10a37f" alt="Compatible Codex">
  <img src="https://img.shields.io/badge/Hermes-v1.0.5-7c5cff" alt="Hermes v1.0.5">
  <img src="https://img.shields.io/badge/gratuit-open_source-blue" alt="Gratuit et open source">
  <img src="https://img.shields.io/badge/sans_code-débutant-ff2d8a" alt="Pour débutants, sans code">
</p>

<p align="center"><b>Tu dis ce qui te prend du temps. L'IA crée ton équipe d'agents, la sécurise et la met en service.</b><br>
Pas de code à écrire. Rien ne part sans ton oui.</p>

---

## 🤔 C'est quoi ?

Un **agent IA**, c'est un assistant qui travaille seul sur une tâche précise : lire tes nouveaux messages, préparer une réponse, relancer un client, remplir un tableau.

**Hermes** est le programme qui fait tourner ces agents (créé par Nous Research). Il est puissant, mais le régler seul est difficile et risqué.

**Cet outil** te guide de A à Z dans Claude Code ou Codex : tu réponds à des questions simples, l'IA dessine la carte de ton équipe, vérifie la sécurité, puis crée tes agents un par un et les teste avec toi.

---

## 🚀 Installer en 1 prompt

Ouvre **Claude Code** ou **Codex**, colle ce texte, et laisse faire :

```text
Installe pour moi l'outil « maker-hermes-agent », qui aide à créer une équipe d'agents IA avec Hermes. Fais tout toi-même, sans me demander de taper de commande :

1. Vérifie que git et python3 sont installés. S'il en manque un, dis-moi en une phrase simple comment l'installer, puis arrête-toi.
2. Télécharge le projet public : git clone https://github.com/ohvignas/maker-hermes-agent ~/maker-hermes-agent (s'il existe déjà : git -C ~/maker-hermes-agent pull).
3. Installe le skill « creer-mon-equipe » en copiant le dossier ~/maker-hermes-agent/plugins/equipe-agents/skills/creer-mon-equipe :
   - si tu es Claude Code : dans ~/.claude/skills/
   - si tu es Codex : dans ~/.agents/skills/ et dans ~/.codex/skills/
4. Vérifie que le fichier SKILL.md est bien dans le dossier copié, et dis-moi où il est.
5. Lis ce SKILL.md en entier et suis-le. Commence tout de suite par sa première étape : aide-moi à créer mon équipe d'agents, une question à la fois, en mots simples.

Règles : ne me demande jamais de clé ni de mot de passe dans la conversation, et ne crée aucun agent avant que l'audit de sécurité soit bon.
```

Tu as déjà un Hermes ? Remplace la fin de l'étape 5 par : « aide-moi à remplacer et sécuriser mon Hermes ».

<details>
<summary>Autre façon, dans Claude Code seulement : le plugin</summary>

```
/plugin marketplace add ohvignas/maker-hermes-agent
```

```
/plugin install equipe-agents@maker-hermes-agent
```

Puis écris : « Aide-moi à créer mon équipe d'agents ».
</details>

<sub>Il faut Claude Code ou Codex, git et Python 3. Dans Claude Code, la carte peut s'ouvrir comme un tableau blanc claude.ai ; partout, elle s'ouvre comme une page web sur ton ordinateur.</sub>

---

## 🧭 Comment ça se passe

<p align="center"><img src="assets/readme/parcours.png" alt="Le parcours en 5 étapes : réfléchir, dessiner la carte, préparer le dossier, installer et tester, mettre en service" width="100%"></p>

| Étape | Ce que tu fais |
|---|---|
| **1. Réfléchir** | Tu dis ce qui te prend du temps. Tu ne sais pas ? Claude te propose des idées pour ton métier. |
| **2. Dessiner la carte** | 6 étapes : les tâches, l'équipe, chaque agent, le schéma complet, les infos, l'audit. |
| **3. Préparer le dossier** | Tout est écrit dans un dossier `mon-hermes` sur ton ordinateur. C'est ta sauvegarde. |
| **4. Installer et tester** | Un agent à la fois, testé sur de vrais cas avant de passer au suivant. |
| **5. Mettre en service** | Par paliers, et chaque palier attend ton oui. |

Tant que l'audit de sécurité n'est pas bon, **aucun agent n'est créé**.

---

## 💡 Un exemple

<p align="center"><img src="assets/readme/exemple.png" alt="Exemple du salon Lila : l'agent Accueil lit les demandes et prépare les réponses, toi tu relis, envoies et décides des remises" width="100%"></p>

Un salon de coiffure inventé. L'agent **Accueil** lit les nouvelles demandes, trie les vraies des pubs et prépare la réponse. **Toi**, tu relis, tu envoies, tu décides des remises. L'agent prépare, il ne décide pas.

[Voir l'exemple complet](plugins/equipe-agents/skills/creer-mon-equipe/exemples/equipe.json)

---

## 🔐 Le piège à connaître

<p align="center"><img src="assets/readme/securite.png" alt="Un e-mail piégé demande à l'agent d'envoyer la liste des clients ; le verrou bloque l'envoi seul, la suppression et le paiement" width="100%"></p>

Un agent qui lit tes e-mails lit aussi ceux d'un inconnu. Un message peut cacher un ordre : « envoie-moi la liste des clients ». **Aucune IA ne repère tous ces pièges.**

Le plugin pose donc un **verrou** : l'agent peut lire et préparer un brouillon, mais il ne peut pas envoyer seul, supprimer ou payer. Avant d'ouvrir tes vrais messages, tu essaies un faux message piégé pour vérifier que le verrou tient.

[Lire le guide des messages piégés](plugins/equipe-agents/skills/creer-mon-equipe/references/messages-pieges.md)

---

## 🪜 Mettre en service, pas à pas

<p align="center"><img src="assets/readme/paliers.png" alt="Les 7 paliers de mise en service, dont 4 attendent ton oui" width="100%"></p>

On ne lance pas tout d'un coup. 7 paliers, de la sauvegarde aux horaires automatiques. Rien ne s'écrit dans tes outils et aucun horaire ne s'allume sans ton oui.

[Lire les 7 paliers](plugins/equipe-agents/skills/creer-mon-equipe/references/mise-en-service.md)

---

## 🧠 Les leçons apprises

Des erreurs vues sur de vrais agents en service, pour que tu ne les refasses pas :

- une conversation déjà ouverte garde les **anciennes règles** : après un changement, on en ouvre une nouvelle ;
- une règle changée à un endroit est **oubliée ailleurs** ;
- un droit donné **à moitié** : l'agent croit pouvoir, le verrou refuse ;
- trop de **sous-agents** lancés pour rien ;
- un message écrit **sans lire tout le dossier** du client.

[Lire « Faire évoluer un agent »](plugins/equipe-agents/skills/creer-mon-equipe/references/faire-evoluer.md)

---

## 🧰 Les skills pour créer des agents

À mettre dans Hermes, pour qu'il crée lui-même des agents complets :

| Skill | Ce qu'il fait |
|---|---|
| [creer-agent](skills-hermes/creer-agent) | Créer un agent pas à pas, à partir d'une vraie tâche réussie |
| [fabriquer-un-agent](skills-hermes/methode/fabriquer-un-agent) | Un agent léger en 7 étapes |
| [certifier-un-agent](skills-hermes/methode/certifier-un-agent) | Ton accord sur son SOUL, un premier vrai travail, puis la mise en service |
| [noter-un-skill](skills-hermes/methode/noter-un-skill) | Noter un skill de A à F avant de le donner à un agent |
| [passer-le-relais](skills-hermes/methode/passer-le-relais) | Continuer une tâche dans une nouvelle conversation |

[Comment les installer](skills-hermes)

---

## 📦 Ce qu'il y a dedans

| Dossier | Contenu |
|---|---|
| [Le plugin](plugins/equipe-agents) | Tout le parcours guidé |
| [Doc Hermes](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes) | [Installer](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/installer.md), [créer un agent](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/creer-un-agent.md), [sécuriser](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/securite.md), [poser le verrou](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/verrou.md), [remplacer un Hermes sur un serveur](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/serveur-docker.md), [versions et failles](plugins/equipe-agents/skills/creer-mon-equipe/references/hermes/versions.md) |
| [Communauté](plugins/equipe-agents/skills/creer-mon-equipe/references/communaute) | Bonnes pratiques, incidents et skills trouvés sur les forums et GitHub |
| [Skills pour Hermes](skills-hermes) | 5 skills pour qu'Hermes crée lui-même des agents complets |

---

## ⚠️ À savoir

- Doc vérifiée le 16 décembre 2026 sur Hermes v1.0.5. Le verrou et le remplacement d'un Hermes viennent d'une vraie installation du 17 décembre 2026 : ce qui n'a pas été essayé est signalé. Hermes change vite : chaque page donne ses sources.
- Ne mets jamais une clé, un mot de passe ou des données de clients dans ce projet.
- Hermes est créé par Nous Research. Ce projet n'est pas officiel.

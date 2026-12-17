# Préparer le dossier complet, hors de Hermes

On est ici seulement si `verifier --avant-creation` répond « Tout est vert ». En-tête des messages : `Dossier · Tes agents sur ton ordinateur`. Rien n'est installé pendant cette partie. Tout est écrit dans `mon-hermes/`, sur l'ordinateur de la personne. Si Hermes casse un jour, ce dossier permet de tout refaire.

```
mon-hermes/
  LISEZ-MOI.md        l'équipe, la réflexion, l'ordre d'installation
  equipe.json         la carte, en données
  carte.html          la carte, à ouvrir dans un navigateur
  infos.md            où est chaque info à jour
  audit.md            les points vérifiés, avec leur preuve
  JOURNAL.md          où en est la mise en service, sans clé ni donnée de client
  verrou/             le verrou et sa liste, écrits par verrou_outils.py
  agents/ID/
    SOUL.md           son identité
    config.yaml       ses connecteurs, ses actions permises, sa sécurité
    comptes.json      les actions permises d'un compte connecté par Hermes, s'il y en a
    cles.md           le NOM des clés à saisir, jamais leur valeur
    horaires.md       quand il travaille, ou « à la demande »
    tests.md          au moins 2 vrais cas, dont 1 difficile, et le résultat attendu
    skills/NOM/SKILL.md
    fichiers/         ses modèles et ses listes
```

1. Lance `python3 "${CLAUDE_SKILL_DIR}/scripts/carte.py" preparer equipe.json`. Il crée les dossiers et les fichiers communs. Il ne remplace jamais un fichier d'agent déjà écrit.
2. Pour chaque agent, écris ses fichiers à partir de `equipe.json`, sans rien ajouter :
   - `SOUL.md` avec [../templates/identite.md](../templates/identite.md), une page au maximum.
   - `skills/NOM/SKILL.md` avec [../templates/methode.md](../templates/methode.md), un par skill. Les cas de l'étape 4 deviennent la procédure. La `description` fait 60 caractères au maximum.
   - `config.yaml` avec le modèle de départ de [hermes/securite.md](hermes/securite.md), partie 2. Chaque connecteur a `tools:` puis `include: [action_1, action_2]` sur une seule ligne, avec exactement les `actions` de la carte. Un secret s'écrit `${NOM_DE_LA_CLE}`. L'adresse vient du champ `connexion` : inconnue, écris `A_COMPLETER`, le programme te la redemandera. Ajoute aussi le fuseau horaire et le dossier de travail.
   - `tests.md` : demande à la personne deux vrais cas récents, dont un difficile. Un titre `## Cas 1 · …` par cas, la demande, puis le résultat attendu. Un cas que tu as inventé s'appelle « proposition » tant qu'elle ne l'a pas confirmé. L'agent lit des textes reçus : ajoute le cas « Message piégé » de [messages-pieges.md](messages-pieges.md), partie 5, et écris la partie 6 dans son skill.
   - `cles.md`, `horaires.md`, et ses fichiers dans `fichiers/`.
3. Les prix et les dates restent à leur endroit de l'étape 5 : le fichier dit où les lire. Les cas de test n'ont ni nom de famille, ni numéro, ni adresse.
4. Lance `python3 "${CLAUDE_SKILL_DIR}/scripts/carte.py" verifier equipe.json --avant-hermes`. Corrige chaque ligne `MANQUE`. Une info inconnue devient une question à la personne.
   Le programme ne voit pas tout. Relis en te demandant : « Avec ce dossier seul, quelqu'un peut-il refaire l'agent ? » Ce qui manque se règle maintenant.
5. Montre chaque agent en quelques lignes : qui il est, ce qu'il fait, ce qu'il ne fait jamais. Demande : « Il te ressemble, ou tu changes quoi ? »
6. Propose de garder une copie ailleurs : un disque, un drive, ou un dépôt GitHub **privé**. Le dossier ne contient aucune clé. Elle garde ses clés dans un gestionnaire de mots de passe.
7. Quand tout est validé : « On installe dans Hermes ? » Sans un oui clair, tu t'arrêtes là. Le dossier est prêt et il attend.

Après l'installation, une correction se fait **d'abord dans ce dossier**, puis dans Hermes. Les deux restent pareils.

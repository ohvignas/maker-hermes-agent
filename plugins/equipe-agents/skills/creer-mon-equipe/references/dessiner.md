# Dessiner la carte dans un tableau

La carte est un vrai tableau de claude.ai, le type **Whiteboard** de `/design`. La personne peut le déplacer, l'agrandir et y écrire. Le programme calcule la place de chaque case : envoie ses lots tels quels, sans dessiner à la main.

## Créer le tableau, une seule fois

1. Cherche les outils d'artifacts : `create_from_type`, `db_write` et `db_list`, ou l'outil Artifact avec `read_db` et `write_db`. Ils sont parfois à charger avec ToolSearch.
2. Crée-le à partir du type **Whiteboard**, avec le titre du projet. Son identifiant vient de la liste des types (`list_types`).
3. Écris `carte/tableau.json` : `{"slug": "…", "url": "…"}`. La prochaine fois, réutilise ce tableau.

## Mettre la carte à jour

La personne demande seulement « dessine ma carte » : dessine ce qui existe, même incomplet. Une étape validée a changé depuis : retire-la d'abord de `etapes_validees`, sinon la carte garde son ✅.

1. `python3 "${CLAUDE_SKILL_DIR}/scripts/carte.py" dessiner equipe.json` écrit seulement ce qui a changé, dans `carte/lot-1.json`, `lot-2.json`…
2. Pour chaque lot, dans l'ordre : lis le fichier, envoie son contenu dans `ops` avec `db_write` et le `slug` de `carte/tableau.json`, puis lance `carte.py confirmer equipe.json N`. Un seul envoi à la fois, avec 2 secondes entre deux. Les numéros repartent de 1 à chaque dessin. Le premier dessin est long, les suivants sont courts : préviens la personne.
3. Donne le lien du tableau.

**Un envoi est refusé parce que la version a changé :** la personne a modifié le tableau. Rien n'a été écrit. Lis la collection `elements`. Si son changement est une décision (un texte, une case en plus), reporte-le dans `equipe.json`. Puis, pour chaque case refusée, `carte.py version equipe.json e12 3` avec la version lue, et relance `dessiner`. Pour `board/meta`, c'est `carte.py version equipe.json meta 2`. Les cases ajoutées à la main restent en place.

**Au début d'une étape**, relis `elements` : ce que la personne a changé sur le tableau compte autant que ce qu'elle t'a écrit.

## Pas de tableau disponible

Le programme écrit aussi `carte/carte.html`, la même carte dans une page à ouvrir dans un navigateur. Montre-la, et dis en une phrase que le tableau à modifier demande l'application Claude avec un compte connecté.

## Les couleurs

Bleu : la méthode. Gris : un agent travaille seul. Jaune : la personne décide, ou c'est à régler. Rose : on s'arrête. Le blanc, c'est un outil, un fichier ou un texte. On n'en ajoute pas d'autre.

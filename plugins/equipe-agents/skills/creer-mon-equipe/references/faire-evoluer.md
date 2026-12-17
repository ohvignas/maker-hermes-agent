# Faire évoluer un agent qui tourne

On est ici quand un agent travaille déjà et qu'on change une règle, un droit ou un skill. En-tête des messages : `Évolution · Nom de l'agent`. Ces leçons viennent d'agents en service. Chacune a coûté une erreur.

Une correction se fait toujours d'abord dans `mon-hermes/`, puis dans Hermes, avec une copie de l'ancien fichier à côté (`fichier.avant-NOM-DATE`).

## 1. L'agent garde les anciennes règles

**Ce qui arrive :** on change `SOUL.md` ou un skill, on redémarre, et l'agent dit encore « mes consignes m'interdisent… ».

**Pourquoi :** une conversation garde les consignes lues à son ouverture. Le redémarrage ne change rien pour une conversation déjà ouverte.

**À faire :**
- Après un changement de `SOUL.md`, de la mémoire ou de `config.yaml` : redémarrer, puis dire à la personne d'**ouvrir une nouvelle conversation**.
- Un skill est relu à chaque ouverture. Pas besoin de redémarrer pour un skill, mais l'agent doit l'ouvrir à nouveau.
- Pour vérifier, pose une question de contrôle à une conversation neuve, sans outil : `hermes -p ID chat -Q --oneshot -q "Sans utiliser d'outil : selon tes consignes, as-tu le droit de … et à quelle condition ?"`. Sa réponse doit reprendre la nouvelle règle.

## 2. Une règle changée à un endroit, oubliée ailleurs

**Ce qui arrive :** on autorise un envoi, mais l'agent refuse toujours, ou il trouve une « contradiction dans sa configuration ».

**Pourquoi :** une même règle est souvent écrite à plusieurs endroits : les règles communes, l'identité de l'agent, les skills, la consigne donnée aux sous-agents, les commentaires de `config.yaml`, la mémoire de l'agent.

**À faire :**
- Avant de changer une règle, cherche tous les endroits où elle est écrite, dans `mon-hermes/` **et** dans le dossier du profil sur Hermes : `grep -rniE "n'envoie|jamais|interdit|sans accord" SOUL.md skills/ memories/ config.yaml`.
- Change-les tous en une fois. Garde les interdits qui doivent rester (un sous-agent n'envoie jamais, par exemple) et dis-le à la personne.
- Une règle commune à plusieurs agents vit dans un seul fichier source, recopié dans chaque identité. Change la source, puis toutes les copies.

## 3. Un droit se donne à deux endroits

**Ce qui arrive :** l'outil est ajouté dans `config.yaml`, mais l'appel est bloqué. Ou l'inverse : le verrou laisse passer un outil que la liste ne donne pas.

**Pourquoi :** la liste `tools.include` dit ce que l'agent voit. Le verrou ([hermes/verrou.md](hermes/verrou.md)) dit ce qu'il a le droit de lancer. Les deux doivent dire la même chose.

**À faire :**
- Ajouter ou retirer un outil : dans `include`, **puis** dans la liste du verrou pour cet agent.
- Prouver avec un appel de test du verrou pour l'outil ajouté (passe) et pour un outil interdit (refusé), puis redémarrer.
- Ouvrir un outil sensible (envoi, paiement, suppression, fusion, import) demande un oui de la personne, outil par outil. Ajoute dans l'identité : « jamais sans un oui pour cette action précise », et la liste de ces actions.

## 4. L'agent délègue tout à des sous-agents

**Ce qui arrive :** pour lire une fiche ou écrire une note, l'agent lance un sous-agent. C'est plus lent, plus cher, et le sous-agent ne voit pas la conversation.

**Pourquoi :** une consigne du type « dès qu'il faut un outil, confie-le » pousse à déléguer tout.

**À faire :** écris dans l'identité :
- « Une tâche rapide (quelques outils), tu la fais toi-même. »
- « Une tâche longue ou plusieurs dossiers indépendants : au plus 2 sous-agents à la fois. »
- « Ferme chaque sous-agent quand il a rendu son travail. »
- La consigne d'un sous-agent dit tout : le but, l'élément exact, le skill à suivre, les dates, le résultat attendu avec ses sources, et ce qu'il n'a pas le droit de faire.

Vérifie dans l'historique de l'agent combien de sous-agents il lance, avant et après.

## 5. Un message écrit sur la première demande, pas sur l'avancement

**Ce qui arrive :** l'agent prépare un e-mail ou une relance qui répond à la demande du premier contact, alors que le dossier a avancé : appel fait, rendez-vous pris, pièce reçue. Ou il pose un rappel qui ne colle pas à la suite.

**Pourquoi :** le skill d'écriture part du modèle et de la fiche, pas de tout l'historique.

**À faire :** dans le skill qui écrit un message (`templates/methode.md`), mets ces étapes :
1. **Lire tout le dossier avant d'écrire** : l'historique complet, les derniers messages dans les deux sens, les brouillons en attente, les tâches et rappels ouverts. Écrire en 3 lignes : où en est le dossier, ce qui bloque, la prochaine étape.
2. **Un seul but** : la prochaine étape. Jamais une action déjà faite ni une question déjà réglée.
3. **Double vérification avant le brouillon** : relire le dossier une deuxième fois, puis oui ou non à chaque point. Le message part de l'état actuel ; il tient compte du dernier message reçu et envoyé ; il ne redemande rien de déjà donné ; la réponse probable a une suite prévue ; le prochain rappel est logique (assez de temps pour répondre, avant les échéances, pas en double). Un seul non : corriger et tout refaire.
4. **Le bilan dit** où en est le dossier, et le rappel posé avec sa date et sa raison.

## 6. « Il n'utilise pas le skill » : vérifier avant de corriger

**Ce qui arrive :** la personne pense que l'agent ne suit pas son skill.

**À faire :** regarde son historique avant de toucher quoi que ce soit (la base `state.db` du profil, en lecture seule). Compte les ouvertures du skill et vérifie qu'elles ont lieu juste avant l'action. S'il l'ouvre à chaque fois, le problème est **dans le skill** : c'est lui qu'il faut corriger, pas l'identité.

## 7. Le modèle de secours

Quand le quota du modèle principal est épuisé, Hermes passe au modèle de secours, souvent sans que la personne le voie. Les réponses peuvent changer de style. Dis-le à la personne quand tu le vois dans une sortie (« switching to fallback »), et refais les tests importants avec le modèle principal quand il revient.

## Avant de dire « c'est corrigé »

- [ ] La règle est changée partout : `mon-hermes/`, profil Hermes, skills, mémoire, commentaires.
- [ ] Un outil ajouté est dans `include` **et** dans le verrou, avec un test qui passe et un qui est refusé.
- [ ] Une copie de chaque ancien fichier est gardée à côté.
- [ ] Une question de contrôle à une conversation neuve donne la nouvelle règle.
- [ ] La personne sait qu'elle doit ouvrir une nouvelle conversation.

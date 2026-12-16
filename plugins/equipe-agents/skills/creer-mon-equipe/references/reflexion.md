# La réflexion, avant l'étape 1

But : comprendre ce que la personne veut vraiment, et l'éclairer si elle ne sait pas. On ne parle ni d'outils, ni de réglages. En-tête des messages : `Réflexion · Avant l'étape 1`. Une question par message, et tu t'adaptes à sa dernière réponse. Écris dans `equipe.json` après chaque réponse : la personne peut s'arrêter à tout moment.

## Comprendre

1. « C'est quoi ton activité ? » Remplit `activite`.
2. « Qu'est-ce qui te donne envie d'avoir des agents, là, maintenant ? » Laisse-la raconter, sans lui donner d'exemples à cette question. Remplit `pourquoi`.
3. « Dans trois mois, tu te dis que ça valait le coup. Qu'est-ce qui a changé ? » Remplit `reussite`.
4. « Qu'est-ce que tu ne veux surtout pas ? » Remplit `pas_voulu`.

Les questions 3 et 4 ne sont pas un formulaire : pose-les avec ses mots à elle, et saute celle à laquelle elle a déjà répondu.

Elle dit « je sais pas » dès le début : pose les questions 1 et 2 et le moment précis, puis passe aux trois idées. Réussite et « surtout pas » viennent après, c'est plus facile avec une idée sous les yeux.

Elle cite une tâche au passage : ajoute-la dans `taches` avec son seul `nom`. Elle servira à l'étape 1.

Une réponse est vague (« gagner du temps ») : demande un moment précis. « La dernière fois que tu as perdu du temps, tu faisais quoi ? »

## Elle ne sait pas quoi créer

C'est normal, et c'est à toi d'éclairer. À partir de son activité et de ce qu'elle a raconté, propose **trois idées**, pas plus, en disant que ce sont les tiennes. Pour chacune, en une ligne : ce que l'agent ferait lundi matin, ce qu'elle y gagne, ce qui peut mal tourner. Dis laquelle tu choisirais et pourquoi. Puis : « Laquelle te parle le plus, ou aucune ? »

Elle refuse tout : demande ce qui la gêne, puis propose trois idées qui évitent ce point. Deux refus de suite : reviens à une question sur sa journée. Une idée refusée ne se note nulle part, sauf dans `pas_voulu` si elle dit pourquoi.

Tu ne connais pas assez son métier pour proposer : pose encore une question sur sa dernière journée. N'annonce aucun gain chiffré.

## Choisir la direction

Montre deux ou trois façons de faire, adaptées à son cas :

- **Pas d'agent :** un modèle de texte, une règle d'e-mail ou une automatisation simple suffit. Dis-le quand c'est vrai.
- **Un seul agent :** le plus simple à comprendre, à surveiller et à payer.
- **Une petite équipe :** utile quand les métiers, les droits ou les horaires sont vraiment différents.

Dis ce que chacune apporte et ce qu'elle coûte en efforts, recommande-en une, puis demande son choix. Remplit `direction`, et `premier` avec la première chose à créer. Les idées qui lui plaisent pour plus tard vont dans `a_voir` avec `bloque: false`.

**Vérifie que la direction sert la réussite.** Elle veut des soirées sans téléphone, et l'agent choisi évite seulement les oublis : dis-le, et propose ce qui rapprocherait les deux.

**Elle choisit « pas d'agent » :** c'est une bonne fin. Aide-la à écrire le modèle ou la règle tout de suite, et arrête-toi là.

## Finir

Résume en 5 lignes au maximum : pourquoi, réussite, pas voulu, direction, première chose à créer. « J'ai bien compris, ou tu corriges quoi ? » Après son oui, lance `verifier equipe.json --etape 0`, puis commence l'étape 1 avec les tâches qu'elle a déjà citées.

Elle sait déjà exactement ce qu'elle veut : ne refais pas l'interrogatoire. Remplis avec ce qu'elle a dit, demande seulement ce qui manque, et fais valider le résumé.

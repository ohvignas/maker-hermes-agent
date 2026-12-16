# Le format de equipe.json

Tout se remplit petit à petit. Un champ inconnu reste absent ou vide.

```json
{
  "projet": "Titre de la carte",
  "but": "Le résultat voulu, en une phrase",
  "etapes_validees": [1, 2],

  "reflexion": { "activite": "…", "premier": "…", "pourquoi": "…", "reussite": "…", "pas_voulu": "…", "direction": "Un seul agent, pour les devis" },
  "a_voir": [{ "question": "L'agent peut-il lire mes SMS ?", "bloque": false }],

  "taches": [{ "nom": "Répondre aux demandes", "groupe": "📬 Recevoir", "qui": "agent" }],

  "agents": [{
    "id": "secretaire", "nom": "La secrétaire", "emoji": "📬",
    "mission": "Aucun message ne se perd",
    "taches": ["Répondre aux demandes"],
    "outils": [{ "nom": "Gmail", "droit": "lecture", "usage": "Lire les e-mails reçus", "connexion": "adresse ou commande du connecteur", "actions": ["nom_exact_de_l_action"] }],
    "skills": [{ "nom": "trier-les-emails", "role": "Dire si c'est un client ou une pub" }],
    "fichiers": [{ "nom": "SOUL.md", "role": "Son identité" }],
    "quand": "Quand je lui demande", "demande": "…", "jamais": "…"
  }],
  "je_decide": ["Les prix", "Chaque envoi"],
  "chemin": [{ "qui": "secretaire", "texte": "Elle lit l'e-mail" }, { "qui": "moi", "texte": "Je valide" }],

  "declencheurs": ["✉️ Un e-mail arrive"],
  "stops": ["🔕 La personne ne veut plus de message"],
  "cas": [{ "nom": "❓ Elle pose une question", "signe": "…", "quand": "…", "action": "…", "qui": "moi-valide", "modele": "…", "suite": "…" }],
  "cas_reel_teste": "Une demande de devis reçue en mars, suivie jusqu'à la réponse",

  "infos": [{ "info": "Les prix", "ou": "📊 Tableau des tarifs", "lu_avec": "Nom exact de l'outil ou du fichier", "maj": "Moi, en janvier", "etat": "ok" }],
  "audit": [{ "cle": "droits", "bloc": "securite", "point": "La secrétaire lit Gmail, sans envoyer", "statut": "ok", "preuve": "…" }]
}
```

- `qui` d'une tâche : `agent` ou `moi`. `qui` d'une étape du chemin : l'`id` d'un agent, ou `moi`.
- `qui` d'un cas : `agent` (il fait seul), `moi-valide` (il prépare, la personne valide) ou `moi` (elle s'en occupe).
- `droit` : `lecture` ou `écriture`. `etat` : `ok` ou `à vérifier`. `statut` : `ok` ou `à régler`.
- `bloc` : `securite`, `serveur`, `infos` ou `textes`.
- `id` : minuscules, sans espace ni accent. Il devient le nom de l'agent dans Hermes.
- Les noms des tâches d'un agent sont exactement ceux de l'étape 1.
- Textes courts : la carte se lit de loin. Seul `modele` peut être long.

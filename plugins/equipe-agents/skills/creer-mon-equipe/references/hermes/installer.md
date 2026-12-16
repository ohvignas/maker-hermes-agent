# Installer Hermes Agent

Référence vérifiée le 16 décembre 2026, sur la version stable **v1.0.5**.
Sources : documentation officielle et code source au tag `v1.0.5`. Une remarque marquée « conseil » vient de nous, pas de la documentation.

## 1. Les bons sites

- Le site officiel est **hermesagent.com**. La documentation y a déménagé en décembre 2026.
- L'ancienne adresse, `hermes-agent.nousresearch.com`, redirige vers ce site.
- Le code officiel est sur GitHub : `NousResearch/hermes-agent`.
- L'image Docker officielle est `nousresearch/hermes-agent`.
- Tout autre domaine contenant « hermes » n'est pas officiel (.org, .ai, variantes avec tiret).
- Nous Research ne vend aucun jeton crypto lié à Hermes.
- Licence : **MIT**, avec une note ajoutée. Un fork doit utiliser son propre client OAuth Google. GitHub affiche pour cela une licence « non reconnue ».

Sources : https://hermesagent.com/docs/getting-started/official-domains et https://github.com/NousResearch/hermes-agent/blob/v1.0.5/LICENSE

## 2. Prérequis

| Choix | Il faut |
|---|---|
| Application de bureau Mac | macOS 13 ou plus, puce Apple Silicon |
| Application de bureau Windows | Windows 11 22H2 ou plus |
| Ligne de commande | macOS, Linux, WSL2 ou Windows 10/11, avec Git, curl et tar |
| Docker | 1 Go de mémoire au minimum, 2 à 4 Go conseillés (2 Go minimum avec le navigateur) |

- Sur un Mac Intel ou un Windows plus ancien, utilisez l'installateur en ligne de commande.
- Python 3.14 et Node sont fournis par l'installateur.
- Le modèle d'IA doit accepter **au moins 64 000 tokens** de contexte.
- Il faut un accès à un modèle : compte Nous Portal, clé API ou modèle local.

Sources : https://hermesagent.com/docs/getting-started/installation et https://hermesagent.com/docs/getting-started/platform-support

## 3. Installation locale

macOS, Linux ou WSL2 :

```bash
curl -fsSL https://hermesagent.com/install.sh | bash
source ~/.zshrc    # ou : source ~/.bashrc
hermes
```

Windows, dans PowerShell :

```powershell
iex (irm https://hermesagent.com/install.ps1)
```

Options de l'installateur :

| Option | Effet |
|---|---|
| `--skip-browser` | N'installe pas le navigateur automatisé |
| `--skip-computer-use` | N'installe pas le contrôle de l'ordinateur |
| `--non-interactive` | Ne pose pas de question |
| `--install-gateway-service` / `--no-gateway-service` | Installe ou non le service permanent |
| `--channel main` | Suit la version de développement. À éviter |

Pour passer une option : `curl -fsSL https://hermesagent.com/install.sh | bash -s -- --skip-browser`.

Où sont les fichiers :

- le programme : `~/.hermes/hermes-agent/` ;
- la commande : `~/.local/bin/hermes` ;
- vos données : `~/.hermes/` (Windows : `%LOCALAPPDATA%\hermes\`).

Depuis la v1.0.0, une nouvelle installation peut lancer Hermes à l'ouverture de session. Vous pouvez refuser pendant le réglage.

Conseil : lisez le script avant de l'exécuter. Téléchargez-le avec `curl -fsSL https://hermesagent.com/install.sh -o install.sh`, ouvrez-le, puis lancez `bash install.sh`.

Source : https://hermesagent.com/docs/getting-started/installation

## 4. Installation avec Docker

Premier réglage :

```bash
mkdir -p ~/.hermes
docker run -it --rm -v ~/.hermes:/opt/data nousresearch/hermes-agent setup
```

Lancement permanent :

```bash
docker run -d --name hermes --restart unless-stopped \
  --memory=4g --cpus=2 \
  -v ~/.hermes:/opt/data \
  nousresearch/hermes-agent gateway run
```

- Toutes les données vivent dans `/opt/data`. Sauvegardez ce dossier.
- Le conteneur tourne sous l'utilisateur `hermes`, sans droits root.
- Ne branchez jamais deux conteneurs sur le même dossier de données.
- Pour lancer une commande : `docker exec -u hermes hermes hermes doctor`.
- Tags : `latest` et `stable` pour la version stable, `v1.0.6` pour une version figée (avec le « v »), `main` pour le développement.
- N'ouvrez le port 8642 que si vous utilisez l'API. Conseil : publiez-le en local seulement, avec `-p 127.0.0.1:8642:8642`.

Source : https://hermesagent.com/docs/user-guide/docker

## 5. Installation sur un VPS

1. Connectez-vous en **SSH**. La console web de l'hébergeur peut abîmer les caractères collés.
2. Créez un utilisateur dédié, **sans droits root**.
3. Lancez l'installateur avec cet utilisateur.
4. Vérifiez l'installation.
5. Installez le service permanent.

```bash
curl -fsSL https://hermesagent.com/install.sh | bash
export PATH="$HOME/.local/bin:$PATH"
hermes setup
hermes doctor
hermes gateway install
hermes gateway status
```

Pour que le service reste actif après la déconnexion, un administrateur lance :

```bash
sudo loginctl enable-linger NOM_UTILISATEUR
```

Autre choix sous Linux : `sudo hermes gateway install --system` crée un service lancé au démarrage de la machine.

Conseil : n'ouvrez que le port SSH dans le pare-feu. Une messagerie comme Telegram fonctionne sans port entrant dans son mode par défaut.

Source : https://hermesagent.com/docs/getting-started/installation

## 6. Premier lancement et choix du modèle

```bash
hermes setup            # assistant complet
hermes model            # changer de fournisseur ou de modèle
hermes tools            # choisir les outils
hermes gateway setup    # relier une messagerie
hermes doctor           # vérifier l'état
hermes                  # ouvrir une conversation
```

Dans `hermes setup`, vous avez plusieurs chemins :

- l'offre gratuite pour essayer ;
- le compte Nous Portal (`hermes setup --portal`) ;
- votre propre clé ou abonnement ;
- le réglage complet ;
- **Blank Slate** : tout est coupé, sauf le modèle, les fichiers et le terminal. C'est un bon départ pour un agent limité.

Pour ajouter une clé ou un réglage :

```bash
hermes config set OPENROUTER_API_KEY "VOTRE_CLE"
hermes config set approvals.mode manual
hermes config get approvals.mode
hermes config edit
```

Hermes range les noms en majuscules dans `.env` et les autres réglages dans `config.yaml`.
Conseil : une clé tapée ainsi reste dans l'historique du terminal. Préférez l'assistant `hermes model`.

Source : https://hermesagent.com/docs/getting-started/quickstart

## 7. Mettre à jour

```bash
hermes update --check     # voir si une version existe
hermes update --plan      # voir ce qui va changer
hermes update --backup    # sauvegarde complète puis mise à jour
hermes doctor
```

- Par défaut, l'installation suit le canal `stable`.
- Une copie légère des réglages est faite avant chaque mise à jour (`updates.pre_update_backup: quick`).
- Valeurs possibles : `quick`, `full`, `off`. Conseil : `full` pour une entreprise.
- `updates.backup_keep` garde 5 sauvegardes par défaut.

Avec Docker, `hermes update` ne fonctionne pas. Changez l'image :

```bash
docker pull nousresearch/hermes-agent:latest
docker rm -f hermes
# puis relancez la commande « docker run -d » de la section 4
```

Les données restent dans le dossier monté.

Sources : https://hermesagent.com/docs/getting-started/updating et https://hermesagent.com/docs/user-guide/docker

## 8. Sauvegarder

```bash
hermes backup                      # archive complète dans votre dossier personnel
hermes backup -o /chemin/sauvegarde.zip
hermes backup --quick --label avant-test
```

**L'archive complète contient vos clés** (`.env` et `auth.json`). Gardez-la dans un endroit privé et chiffré. Ne la mettez jamais sur GitHub.

Pour restaurer :

```bash
hermes gateway stop
hermes import /chemin/sauvegarde.zip
hermes gateway start
```

`hermes profile export` sert à partager un agent. Il retire les identifiants. Ce n'est pas une sauvegarde complète.

Source : https://hermesagent.com/docs/user-guide/backup-and-transfer

## 9. Revenir en arrière

### Revenir à une ancienne version

Une ancienne version ne peut pas lire une base `state.db` déjà migrée. Il faut donc restaurer aussi les données.

1. `hermes gateway stop`.
2. Revenez au code de l'ancienne version. Avec Docker, utilisez son numéro comme tag.
3. Restaurez la copie d'avant mise à jour : `/backup snapshot list`, puis `/backup snapshot restore <id>` dans `hermes`. Sinon, utilisez `hermes import <archive.zip>`.

Les conversations créées après la mise à jour sont perdues.
Une copie légère ignore les fichiers de plus de 1 Gio. Dans ce cas, il faut une sauvegarde complète.

« Non confirmé » : la documentation ne donne pas de commande unique pour l'étape 2 sur une installation locale.

### Annuler une modification de fichiers

Les points de restauration sont **coupés par défaut** (`checkpoints.enabled: false`).

```bash
hermes config set checkpoints.enabled true
```

Dans une conversation : `/rollback` liste les points, `/rollback diff 1` montre l'écart, `/rollback 1` restaure.

Sources : https://hermesagent.com/docs/getting-started/updating et https://hermesagent.com/docs/user-guide/checkpoints-and-rollback

## 10. Désinstaller

```bash
hermes uninstall --dry-run   # voir ce qui serait retiré
hermes uninstall
```

Faites une sauvegarde avant.

Source : https://hermesagent.com/docs/getting-started/updating

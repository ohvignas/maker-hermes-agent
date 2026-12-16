# Versions de Hermes Agent

Vérifié le 16 décembre 2026 avec l'API GitHub.

## 1. Dernière version

- Version stable : **v1.0.6**, publiée le **16 décembre 2026 au soir**. Cette documentation a été vérifiée sur la v1.0.5, sortie le même jour. Les notes de la v1.0.6 parlent surtout de corrections (notifications mobiles, application de bureau).
- Les versions « canary » sont des essais. Ne les utilisez pas en entreprise.
- Les versions 1.0.1 à 1.0.5 ont des notes courtes. Les notes détaillées sont annoncées avec la v1.1.0.
- Licence : MIT, avec une note sur les identifiants tiers et les forks.

```bash
hermes --version
hermes update --check
```

Source : https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.5

## 2. Versions récentes

Les dates sont celles de la publication sur GitHub (UTC).

| Version | Date | Réglages | Sécurité |
|---|---|---|---|
| **1.0.5** | 16/12/2026 | Commande `hermes machines`. Un plugin peut exclure ses skills des relectures automatiques | Pas d'avis de sécurité cité |
| **1.0.4** | 14/12/2026 | Écritures de `config.yaml` mieux protégées. Mise à jour auto des plugins active par défaut | Nouveau réglage `security.require_https_downloads` |
| **1.0.3** | 12/12/2026 | Mise à jour manuelle nécessaire pour certaines applications Windows | Pas d'avis de sécurité cité |
| **1.0.2** | 11/12/2026 | Corrections de sauvegarde et d'import | Pas d'avis de sécurité cité |
| **1.0.1** | 11/12/2026 | Ajout de `gateway.api_port`. Gestion des MCP simplifiée | **Corrige CVE-2026-153026, gravité haute** (pages Git du tableau de bord) |
| **1.0.0** | 08/12/2026 | Commandes regroupées. Sous-agents sans plafond | Une tâche sans témoin ne peut plus fusionner, publier ou pousser sur `main` |
| **0.23.6** | 02/12/2026 | Plusieurs messageries passent en plugins | Pas d'avis de sécurité cité |
| **0.23.0** | 05/11/2026 | Nouvel outil navigateur. Webapp coupée par défaut | Plus de secrets masqués. Plus de commandes soumises à accord |

Source : https://github.com/NousResearch/hermes-agent/releases

## 3. Failles publiées récentes

| Identifiant | Gravité | Problème | Corrigé dans |
|---|---|---|---|
| CVE-2026-153026 | Haute | Une page Git du tableau de bord pouvait écraser un fichier | 1.0.1 |
| CVE-2026-153028 | Moyenne | Un plugin non activé pouvait s'exécuter | 0.23.4 |
| CVE-2026-130164 | Haute | Un fichier du terminal isolé pouvait changer l'environnement de la machine | 0.23.2 |
| CVE-2026-144411 | Haute | Une personne autorisée sur la messagerie pouvait lancer des commandes | 0.21.1 |

Ce tableau reprend les avis renvoyés par l'API GitHub le 16 décembre 2026. Restez sur la dernière version stable.

Source : https://github.com/NousResearch/hermes-agent/security/advisories

## 4. Changements qui peuvent casser votre installation

### Depuis la 1.0.0

- Les webhooks génériques doivent utiliser `X-Webhook-Signature-V2` et `X-Webhook-Timestamp`. L'ancienne signature est refusée.
- Feishu, Weixin, QQ Bot, DingTalk, WeCom et Yuanbao sont des plugins.
- `/reload-mcp` devient `/reload mcp`. `/reload-skills` devient `/reload skills`.
- Les sous-agents n'ont plus de plafond d'étapes. Réglez `delegation.max_iterations`.
- Une nouvelle installation peut démarrer avec la session.
- Le tableau de bord séparé est en fin de vie. La Webapp le remplace.

Source : https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0

### Depuis la 0.23.0

- Les anciens outils `browser_navigate`, `browser_click`, etc. ont disparu. Utilisez `browser_exec`.
- `hermes mcp serve` devient `hermes mcp-serve`.
- L'application Mac demande macOS 13 ou plus.
- La Webapp est coupée par défaut.

Source : https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.0

### Depuis la 0.22.0

- Python 3.14 est utilisé. L'installateur le fournit.
- Une seule passerelle par machine sert tous les agents.
- L'application Windows demande Windows 11 22H2 ou plus.
- Le scanner `tirith` a été retiré. Des règles intégrées le remplacent.
- Les conversations ne se réinitialisent plus selon l'heure. Utilisez `/new`.

Source : https://github.com/NousResearch/hermes-agent/releases/tag/v0.22.0

### Autres points à connaître

- `chat -q` ouvre une conversation dans un terminal. Pour un script, utilisez `--oneshot`.
- `hermes mcp install` et l'ancien catalogue MCP ont été retirés. Utilisez `hermes mcp add`.
- `--insecure` n'ouvre plus le tableau de bord sans connexion.
- La documentation est passée sur `hermesagent.com`.

Sources : https://hermesagent.com/docs/reference/cli-commands et https://hermesagent.com/docs/user-guide/features/mcp

## 5. Écart entre une note et le code

Les notes de la 0.22.0 disent que `sessions.auto_prune` est actif par défaut.
Dans le code de la v1.0.5, la valeur par défaut est `false`. Nous retenons le code.
Vérifiez chez vous : `hermes config get sessions.auto_prune`.

Source : https://github.com/NousResearch/hermes-agent/blob/v1.0.5/hermes_cli/config_defaults.py

## 6. Mettre à jour sans surprise

1. Lisez les notes de la version.
2. Lancez `hermes update --plan`.
3. Lancez `hermes update --backup`.
4. Lancez `hermes doctor`.
5. Testez un message, un skill et une tâche planifiée.
6. Relisez `config.yaml` : les valeurs par défaut peuvent changer.

Source : https://hermesagent.com/docs/getting-started/updating

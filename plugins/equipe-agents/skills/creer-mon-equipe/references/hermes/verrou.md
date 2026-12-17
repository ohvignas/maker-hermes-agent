# Le verrou dans Hermes

Relevé le 17 décembre 2026 pendant une vraie installation, sur Hermes 1.0.5 dans Docker. **Vu** = constaté. **Supposé** = pas essayé. Les noms en majuscules sont à remplacer.

## 1. Poser

Mets `verrou.py` et `permis.json` dans `HERMES_HOME/agent-hooks/` (fichiers 644, dossier 755). Ajoute à chaque profil les lignes de `mon-hermes/verrou/hook.yaml`.

```yaml
hooks_auto_accept: false
hooks:
  pre_tool_call:
    - matcher: ".*"
      command: "/usr/bin/python3 /home/hermes/.hermes/agent-hooks/verrou.py AGENT"
      timeout: 10
      fail_closed: true
```

Vérifie d'abord que ce Python et ce chemin existent dans le conteneur.

## 2. Faire accepter

**Le piège principal, vu :** un verrou pas encore accepté est sauté, même avec `fail_closed: true`. L'action s'exécute. `fail_closed` protège seulement contre un verrou en panne.

```bash
hermes -p AGENT hooks list    # la ligne doit afficher « allowed »
```

Hermes demande l'accord à la première utilisation dans un terminal. Sur un serveur sans terminal, on l'accepte une fois **par profil** :

```bash
docker exec -i -u hermes -e HERMES_HOME=HOME_DU_PROFIL CONTENEUR /opt/hermes/.venv/bin/python - <<'PY'
import sys; sys.path.insert(0, "/opt/hermes")
from hermes_cli.config import load_config
from agent.shell_hooks import record_consent_from_config
print([s.command for s in record_consent_from_config(load_config(), accept_hooks=True)])
PY
```

Cette fonction est interne à la 1.0.5 et accepte **tous** les hooks de la configuration. Relis donc la configuration avant, et montre à la personne ce qui va être accepté.

- Changer la ligne `command` demande un nouvel accord (vu).
- Changer le contenu de `verrou.py` ou de `permis.json` n'en demande pas (vu). Un agent qui peut écrire des fichiers pourrait donc changer son verrou : coupe `terminal`, `file` et `code_execution`.
- L'accord survit au redémarrage (vu).
- Sur un serveur neuf, accepte avant le premier démarrage avec le réseau.

## 3. Prouver

1. Sur l'ordinateur : `verrou_outils.py tester`.
2. Sur le serveur, une fois par profil, avec [../../templates/verrou/verifier_verrou.py](../../templates/verrou/verifier_verrou.py). Il n'exécute aucun outil.

   ```bash
   docker exec -u hermes -e HERMES_HOME=HOME_DU_PROFIL CONTENEUR \
     /opt/hermes/.venv/bin/python CHEMIN/verifier_verrou.py AGENT CHEMIN/permis.json
   ```

3. Pour une preuve complète : une **copie** de Hermes sans réseau (`--network none`), un faux modèle et un faux serveur MCP qui note ce qu'il reçoit. Essaie en conversation, en horaire, par l'API et avec un sous-agent. Fais aussi le témoin : sans le verrou accepté, l'appel arrive bien au faux serveur. Sans témoin, l'essai ne prouve rien. C'est un travail de plusieurs heures, utile quand l'agent touche des clients.

Refais le point 2 après chaque redémarrage, mise à jour, nouvelle connexion ou changement de compte.

## 4. Ce qu'il ne bloque pas

Il contrôle les outils MCP (`mcp__…`), les comptes connectés (`connectors__…`), les appels groupés et `manage_connections`. Les outils intégrés passent. Coupe-les avec `agent.disabled_toolsets`.

| Groupe | Pourquoi le couper |
|---|---|
| `terminal`, `file`, `code_execution` | Lire les clés, changer le verrou |
| `browser`, `computer_use` | Agir ailleurs sans liste permise |
| `cronjob` | Se créer des horaires |
| `catalog` | Installer de nouveaux branchements |
| `mobile_device` | Lire les données du téléphone. Les notifications marchent encore (vu) |
| `connections` | Connecter un nouveau service. Le couper cache aussi Gmail (vu) : si l'agent en a besoin, garde-le, le verrou refuse `manage_connections` |

Un sous-agent passe aussi par le verrou (vu). Un agent sans compte connecté : `tools.connectors.enabled: false`.

#!/usr/bin/env python3
"""Interroge les verrous acceptés de Hermes, sans lancer aucun outil. Une fois par agent.
Écrit pour Hermes 1.0.5 : ces fonctions internes peuvent changer. Une erreur ici = non prouvé.
Usage : verifier_verrou.py AGENT CHEMIN/permis.json [dossier du programme, /opt/hermes par défaut]"""
import json, sys

if len(sys.argv) < 3:
    sys.exit(__doc__)
agent, permis = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
sys.path.insert(0, sys.argv[3] if len(sys.argv) > 3 else "/opt/hermes")
try:
    from hermes_cli.config import load_config
    from agent.shell_hooks import register_from_config
    from hermes_cli.plugins import get_pre_tool_call_block_message as bloque
except ImportError as e:
    sys.exit(f"NON PROUVÉ : cette version de Hermes est différente ({e}).")

moi = permis[agent]
passent = moi["mcp"] + [f"connectors__{c}__{o}" for c, acts in moi["comptes"].items() for o in acts]
autres = {o for p in permis.values() for o in p["mcp"]} - set(moi["mcp"])
refuses = sorted(autres) + ["mcp__inconnu__send_message", "connectors__gmail__SEND_EMAIL_ESSAI", "connectors__inconnu__LIRE"]

config = load_config()
actifs = register_from_config(config)
erreurs = 0 if actifs else 1
print("verrous acceptés et actifs :", len(actifs))
essais = [(n, {}, True) for n in refuses] + [(n, {}, False) for n in passent]
essais.append(("tool_call", {"calls": [{"name": "mcp__inconnu__send_message", "arguments": {}}]}, True))
if "connections" not in ((config.get("agent") or {}).get("disabled_toolsets") or []):
    essais.append(("manage_connections", {"action": "install"}, True))
for nom, args, attendu in essais:
    try:
        refuse = bool(bloque(nom, args))
    except Exception as e:
        refuse = None
        print("erreur", type(e).__name__)
    if refuse is not attendu:
        erreurs += 1
        print("ÉCHEC", nom, "devait être", "refusé" if attendu else "permis")
print("RÉSULTAT :", f"tout est bon, {len(essais)} noms essayés" if not erreurs else f"{erreurs} problème(s) : arrête Hermes et corrige")
sys.exit(bool(erreurs))

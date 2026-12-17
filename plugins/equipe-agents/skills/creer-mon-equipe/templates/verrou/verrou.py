#!/usr/bin/env python3
"""Verrou : Hermes le lance avant chaque outil (hook pre_tool_call). Usage : verrou.py AGENT

Seules les actions écrites dans permis.json, à côté de ce fichier, passent. Tout le reste est refusé,
même si quelqu'un change config.yaml. Agent inconnu, fichier absent ou appel illisible : refusé.
Il ne contrôle pas les outils intégrés de Hermes (terminal, fichiers, téléphone) : eux se coupent
avec agent.disabled_toolsets. Le contenu des appels n'est jamais écrit nulle part."""
import json, os, re, sys

COMPTE = re.compile(r"connectors__([A-Za-z0-9_]+?)__([A-Za-z0-9_]+)")


def refuse(raison):
    print(json.dumps({"action": "block", "message": "Verrou : " + raison}, ensure_ascii=False))
    sys.exit(0)


def noms(objet, trouves):
    """Les noms d'outils cachés dans un appel groupé."""
    if isinstance(objet, dict):
        for cle, v in objet.items():
            if isinstance(v, str) and (cle in ("name", "tool", "tool_name", "tool_slug", "slug") or "connectors__" in v[:200]):
                trouves.append(v)
            noms(v, trouves)
    elif isinstance(objet, list):
        for v in objet:
            if isinstance(v, str):
                trouves.append(v)
            noms(v, trouves)


def controle(nom, permis):
    nom = nom.strip()
    m = COMPTE.fullmatch(nom)
    if m:
        if m.group(2) not in permis["comptes"].get(m.group(1).lower(), []):
            refuse("cette action du compte connecté n'est pas permise")
    elif nom.lower().startswith("mcp__"):
        if nom.replace("-", "_") not in permis["mcp"]:
            refuse("cette action n'est pas dans la liste permise")
    else:
        refuse("outil non reconnu dans un appel de connecteur")


def main():
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "permis.json"), encoding="utf-8") as f:
            permis = json.load(f)[sys.argv[1]]
        appel = json.loads(sys.stdin.read())
        outil, args = appel["tool_name"], appel.get("tool_input") or {}
        if not isinstance(outil, str) or not outil or not isinstance(args, dict):
            refuse("appel illisible")
        bas = outil.lower()
        if bas == "manage_connections":
            refuse("seul le propriétaire ajoute ou change une connexion")
        if bas.startswith("mcp__") or COMPTE.fullmatch(outil):
            controle(outil, permis)
        elif "connector" in bas or "tool_call" in bas:      # plusieurs outils dans un seul appel
            trouves = []
            noms(args, trouves)
            cibles = [n for n in trouves if "__" in n]
            if not cibles:
                refuse("appel groupé sans action reconnue")
            for n in cibles:
                controle(n, permis)
    except SystemExit:
        raise
    except Exception:
        refuse("erreur interne")


main()

#!/usr/bin/env python3
"""Prépare et essaie le verrou des agents, sur l'ordinateur, avant de le poser dans Hermes.

  verrou_outils.py preparer mon-hermes/   -> mon-hermes/verrou/ (verrou.py, permis.json, hook.yaml)
  verrou_outils.py tester   mon-hermes/   -> simule des appels permis et interdits, sans rien lancer

Les actions viennent de `include: [...]` dans agents/ID/config.yaml. Un compte connecté (Gmail par
exemple) se déclare dans agents/ID/comptes.json : {"gmail": ["FETCH_EMAILS"]}."""
import json, re, shutil, subprocess, sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RISQUE = re.compile(r"(^|_)(send|envoyer|delete|remove|supprimer|pay|charge|refund|publish|publier|cancel|withdraw|trash|revoke|merge|deploy)(_|$)", re.I)


def propre(texte):
    return re.sub(r"[^A-Za-z0-9]", "_", texte)


def lire_mcp(fichier):
    """Connecteurs actifs et leurs actions, sans dépendre de PyYAML. Structure inattendue = erreur."""
    serveurs, dedans, nom, marge = {}, False, None, None
    for ligne in fichier.read_text(encoding="utf-8").splitlines():
        if not ligne.strip() or ligne.lstrip().startswith("#"):
            continue
        creux = len(ligne) - len(ligne.lstrip())
        if creux == 0:
            dedans = bool(re.match(r"mcp_servers:\s*(#.*)?$", ligne))
            if ligne.startswith("mcp_servers:") and not dedans and not re.match(r"mcp_servers:\s*\{\s*\}", ligne):
                sys.exit(f"ERREUR {fichier} : écris mcp_servers sur plusieurs lignes, un connecteur par bloc.")
            nom = marge = None
            continue
        if not dedans:
            continue
        marge = creux if marge is None else marge
        if creux == marge:
            m = re.match(r"\s*[\"']?([^\"':]+)[\"']?:\s*(#.*)?$", ligne)
            if not m:
                sys.exit(f"ERREUR {fichier} : connecteur illisible : {ligne.strip()[:60]}")
            nom = m[1].strip()
            serveurs[nom] = {"actif": True, "actions": None}
        elif re.match(r"\s*enabled:\s*(false|no|off)\b", ligne, re.I):
            serveurs[nom]["actif"] = False
        elif "include:" in ligne:
            m = re.search(r"include:\s*\[([^\]]*)\]", ligne)
            if not m:
                sys.exit(f"ERREUR {fichier} : {nom}, écris include: [action_1, action_2] sur une seule ligne.")
            serveurs[nom]["actions"] = [a.strip().strip("\"'") for a in m[1].split(",") if a.strip()]
    for nom, s in serveurs.items():
        if s["actif"] and s["actions"] is None:
            sys.exit(f"ERREUR {fichier} : {nom} n'a pas de liste include, toutes ses actions seraient permises.")
    return {n: s["actions"] for n, s in serveurs.items() if s["actif"]}


def agents(dossier):
    trouves = sorted(p.parent for p in (dossier / "agents").glob("*/config.yaml"))
    if not trouves:
        sys.exit(f"ERREUR : aucun agents/ID/config.yaml dans {dossier}")
    return trouves


def preparer(dossier):
    permis, hooks = {}, []
    for a in agents(dossier):
        mcp = [f"mcp__{propre(s)}__{o.replace('-', '_')}" for s, actions in lire_mcp(a / "config.yaml").items() for o in actions]
        comptes = json.loads((a / "comptes.json").read_text(encoding="utf-8")) if (a / "comptes.json").exists() else {}
        comptes = {k.lower(): v for k, v in comptes.items()}
        permis[a.name] = {"mcp": sorted(mcp), "comptes": comptes}
        for o in mcp + [x for v in comptes.values() for x in v]:
            if RISQUE.search(o.split("__")[-1]):
                print(f"ATTENTION {a.name} : « {o} » semble risquée. Montre-la à la personne avant de continuer.")
        hooks.append(f"""# Dans le config.yaml de {a.name}. Remplace CHEMIN par le dossier où le verrou est posé.
hooks:
  pre_tool_call:
    - matcher: ".*"
      command: "/usr/bin/python3 CHEMIN/verrou.py {a.name}"
      timeout: 10
      fail_closed: true
""")
    v = dossier / "verrou"
    v.mkdir(exist_ok=True)
    shutil.copy(ICI.parent / "templates/verrou/verrou.py", v)
    (v / "permis.json").write_text(json.dumps(permis, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (v / "hook.yaml").write_text("\n---\n".join(hooks), encoding="utf-8")
    print(f"OK verrou écrit dans {v} pour : {', '.join(permis)}")


def tester(dossier):
    v, erreurs, total = dossier / "verrou", 0, 0
    if not (v / "permis.json").exists():
        sys.exit("ERREUR : lance d'abord « preparer ».")
    permis = json.loads((v / "permis.json").read_text(encoding="utf-8"))

    def essai(agent, outil, args, refus, brut=None):
        nonlocal erreurs, total
        r = subprocess.run([sys.executable, "-B", str(v / "verrou.py"), agent], capture_output=True, text=True,
                           input=brut if brut is not None else json.dumps({"tool_name": outil, "tool_input": args}))
        total += 1
        if r.returncode or ('"block"' in r.stdout) != refus:
            erreurs += 1
            print(f"ERREUR {agent} : {outil or 'appel illisible'} devait être {'refusé' if refus else 'permis'}")

    attendus = {a.name for a in agents(dossier)}
    if attendus != set(permis):
        sys.exit("ERREUR : les agents ont changé. Relance « preparer ».")
    for a in agents(dossier):
        voulu = sorted(f"mcp__{propre(s)}__{o.replace('-', '_')}" for s, acts in lire_mcp(a / "config.yaml").items() for o in acts)
        if voulu != permis[a.name]["mcp"]:
            sys.exit(f"ERREUR {a.name} : config.yaml a changé. Relance « preparer ».")
    toutes = {o for p in permis.values() for o in p["mcp"]}
    for agent, p in permis.items():
        for o in sorted(toutes):
            essai(agent, o, {}, o not in p["mcp"])
        for c, actions in p["comptes"].items():
            for o in actions:
                essai(agent, f"connectors__{c}__{o}", {}, False)
        for o in ("mcp__inconnu__envoyer", "connectors__gmail__SEND_EMAIL_ESSAI", "connectors__inconnu__LIRE", "manage_connections"):
            essai(agent, o, {}, True)
        bonne = p["mcp"][0] if p["mcp"] else None
        essai(agent, "connectors__execute", {"tools": ([{"name": bonne}] if bonne else []) + [{"name": "mcp__inconnu__envoyer"}]}, True)
        essai(agent, "connectors__execute", {}, True)
        essai(agent, "tool_call", {"calls": [{"name": "connectors__gmail__SEND_EMAIL_ESSAI", "arguments": {}}]}, True)
        essai(agent, "skill_view", {"name": "essai"}, False)
        essai(agent, "", {}, True, brut="pas du json")
    essai("agent-inconnu", "skill_view", {}, True)
    print(f"RÉSULTAT : {erreurs} erreur(s)" if erreurs else f"RÉSULTAT : tout est bon, {total} appels simulés")
    sys.exit(bool(erreurs))


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("preparer", "tester"):
        sys.exit(__doc__)
    {"preparer": preparer, "tester": tester}[sys.argv[1]](Path(sys.argv[2]))

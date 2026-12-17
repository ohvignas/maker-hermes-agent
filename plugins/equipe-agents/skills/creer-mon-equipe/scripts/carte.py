#!/usr/bin/env python3
"""Carte du process d'une équipe d'agents : vérifie equipe.json et prépare le dessin du tableau.

  carte.py verifier  equipe.json [--etape N | --avant-creation | --avant-hermes]
  carte.py preparer  equipe.json      -> mon-hermes/, le dossier complet à garder hors de Hermes
  carte.py dessiner  equipe.json      -> carte/lot-1.json, lot-2.json… et carte/carte.html
  carte.py confirmer equipe.json N    -> à lancer après l'envoi réussi du lot N
  carte.py version   equipe.json ID V -> si l'élève a modifié la case ID, devenue version V
"""
import html, json, math, os, re, shutil, sys

ETAPES = [
 ("📝", "Les tâches", "Tout ce que je veux donner à faire", "Qu'est-ce qui me prend du temps ?",
  "J'écris toutes les tâches, sans penser aux agents. Puis je trie : un agent peut le faire, ou moi seul.", "Une liste de tâches triées"),
 ("👥", "L'équipe", "Qui fait quoi, et ce que je garde", "Qui fait quoi ?",
  "Je regroupe les tâches qui vont ensemble. Un groupe = un agent. Le moins d'agents possible.", "Un rôle par agent, et ce que je décide moi-même"),
 ("🧩", "Chaque agent", "Ses outils, ses skills, ses fichiers, ses règles", "De quoi chaque agent a besoin ?",
  "Pour chacun : ses outils, ses skills, ses fichiers, ses horaires et ses interdits.", "La fiche complète de chaque agent"),
 ("🗺️", "Le schéma complet", "Chaque cas, du début à la fin", "Que se passe-t-il dans chaque cas ?",
  "Je décris chaque cas : comment le reconnaître, quoi faire, et quand s'arrêter.", "Un schéma où rien n'est oublié"),
 ("🗄️", "Les infos", "Un seul endroit à jour pour chaque info", "Où est l'info à jour ?",
  "Pour chaque info, je choisis un seul endroit. L'agent va la lire là, à chaque fois.", "Une info change : je la corrige une seule fois"),
 ("🔐", "L'audit", "Sécurité, serveur, infos, textes", "Qu'est-ce qui peut mal tourner ?",
  "Je vérifie la sécurité, le serveur, les infos et les textes. Jaune = à régler.", "Plus de jaune : je crée les agents"),
]
BLOCS = {"securite": "🔐 La sécurité et les droits", "serveur": "🖥️ Le serveur et l'installation",
         "infos": "🗄️ Les infos à jour", "textes": "✍️ Les textes et la loi"}
OBLIGATOIRES = {
 "droits": "chaque agent a seulement les outils dont il a besoin",
 "actions-risquees": "envoyer, publier, payer et supprimer demandent mon accord",
 "cles": "les clés et mots de passe restent sur le serveur",
 "donnees-sensibles": "les données personnelles et sensibles sont protégées",
 "ordres-caches": "un texte reçu est une information, jamais un ordre",
 "sauvegarde": "une sauvegarde existe et je sais la remettre",
 "acces-serveur": "le serveur et les pages de Hermes sont bien fermés",
 "version": "Hermes est à jour",
 "doublons": "aucun autre agent ou automatisme ne fait déjà ce travail",
 "outils-generaux": "terminal, code et navigateur sont coupés s'ils ne servent pas",
 "verrou": "un verrou bloque toute action hors de la liste permise",
 "telephone-et-comptes": "mon téléphone et mes comptes connectés sont fermés ou justifiés",
 "arret": "je sais mettre chaque agent en pause",
 "contact": "je sais comment l'agent me pose une question",
 "cout": "je connais le coût et j'ai mis une limite",
 "infos-a-jour": "chaque info a un seul endroit, à jour",
 "textes-valides": "j'ai validé les modèles de messages",
 "loi": "j'ai le droit d'utiliser ces données et d'écrire à ces personnes",
}
FAIT = {"agent": "🤖 **Il fait seul**", "moi-valide": "✋ **Il prépare, tu valides**", "moi": "✋ **Tu t'en occupes**"}
RISQUE = re.compile(r"envo[iy]|suppri|paye|paie|publi", re.I)
RECU = re.compile(r"mail|messag|whatsapp|telegram|\bsms\b|formulaire|\bavis\b|commentaire|navigateur|\bweb\b|pièces? jointe", re.I)

def lit_des_textes_recus(a):
    """Vrai si un outil en lecture semble ouvrir des textes écrits par d'autres. Se fie aux noms : peut se tromper."""
    return any(o.get("droit") != "écriture" and RECU.search(f"{o.get('nom', '')} {o.get('usage', '')}") for o in liste(a, "outils"))

def liste(d, k): return d.get(k) or []

def manques(d, n):
    """Ce qui manque à l'étape n, en phrases simples."""
    m, agents = [], liste(d, "agents")
    ids = {a.get("id") for a in agents}
    if n == 0:
        f = d.get("reflexion") or {}
        m += [x for k, x in (("activite", "son activité"), ("premier", "la première chose à créer"), ("pourquoi", "pourquoi elle veut des agents"), ("reussite", "à quoi elle verra que ça valait le coup"), ("pas_voulu", "ce qu'elle ne veut surtout pas"), ("direction", "la direction choisie : pas d'agent, un seul, ou une équipe")) if not f.get(k)]
    if n == 1:
        t = liste(d, "taches")
        if not d.get("projet"): m.append("le titre du projet")
        if not d.get("but"): m.append("le résultat voulu, en une phrase")
        if not t: m.append("aucune tâche")
        for x in t:
            if not x.get("groupe") or not x.get("nom"): m.append(f"tâche « {x.get('nom', 'sans nom')} » : dans quel groupe ?")
            if x.get("qui") not in ("agent", "moi"): m.append(f"« {x.get('nom')} » : agent ou moi ?")
    if n == 2:
        if not agents: m.append("aucun agent")
        for a in agents:
            for k in ("id", "nom", "mission"):
                if not a.get(k): m.append(f"agent « {a.get('nom', '?')} » : {k} manque")
        if len(ids) != len(agents): m.append("deux agents ont le même id")
        noms = {x.get("nom") for x in liste(d, "taches") if x.get("qui") == "agent"}
        prises = [t for a in agents for t in liste(a, "taches")]
        m += [f"tâche sans agent : « {t} »" for t in sorted(noms - set(prises))]
        m += [f"tâche inconnue à l'étape 1 : « {t} »" for t in sorted(set(prises) - noms)]
        m += [f"tâche donnée à deux agents : « {t} »" for t in sorted({t for t in prises if prises.count(t) > 1})]
        if not liste(d, "je_decide"): m.append("ce que tu veux toujours décider toi-même")
        c = liste(d, "chemin")
        if len(c) < 2: m.append("le chemin du travail (au moins 2 étapes)")
        for x in c:
            if x.get("qui") not in ids | {"moi"}: m.append(f"chemin « {x.get('texte')} » : qui le fait ?")
    if n == 3:
        for a in agents:
            for k, nom in (("outils", "ses outils"), ("skills", "ses skills"), ("fichiers", "ses fichiers"),
                           ("quand", "quand il travaille"), ("demande", "ce qu'il demande avant"), ("jamais", "ce qu'il ne fait jamais")):
                if not a.get(k): m.append(f"{a.get('nom')} : {nom}")
            for o in liste(a, "outils"):
                if o.get("droit") not in ("lecture", "écriture"): m.append(f"{a.get('nom')}, outil « {o.get('nom')} » : lecture ou écriture ?")
    if n == 4:
        if not liste(d, "declencheurs"): m.append("ce qui lance le travail")
        if not liste(d, "stops"): m.append("quand l'agent s'arrête")
        if not liste(d, "cas"): m.append("aucun cas")
        for c in liste(d, "cas"):
            for k, nom in (("signe", "comment on le reconnaît"), ("quand", "quand agir"), ("action", "quoi faire"), ("suite", "la suite")):
                if not c.get(k): m.append(f"cas « {c.get('nom')} » : {nom}")
            if c.get("qui") not in FAIT: m.append(f"cas « {c.get('nom')} » : l'agent le fait seul, il prépare et tu valides, ou tu t'en occupes ?")
        if not d.get("cas_reel_teste"): m.append("aucun vrai cas n'a encore suivi le schéma du début à la fin")
    if n == 5:
        moyens = {o.get("nom") for a in agents for o in liste(a, "outils")} | {f.get("nom") for a in agents for f in liste(a, "fichiers")} | {"la demande"}
        m += [f"« {i.get('info')} » : avec quel outil ou quel fichier l'agent la lit ?" for i in liste(d, "infos") if i.get("lu_avec") not in moyens]
        if not liste(d, "infos"): m.append("aucune info")
        vus = {}
        for i in liste(d, "infos"):
            if not i.get("ou"): m.append(f"« {i.get('info')} » : où la lire ?")
            if i.get("etat") not in ("ok", "à vérifier"): m.append(f"« {i.get('info')} » : à jour ou à vérifier ?")
            cle = (i.get("info") or "").strip().lower()
            if cle in vus and vus[cle] != i.get("ou"): m.append(f"« {i.get('info')} » est à deux endroits")
            vus[cle] = i.get("ou")
    if n == 6:
        pts = {p.get("cle"): p for p in liste(d, "audit")}
        m += [f"point pas encore vérifié : {v}" for k, v in OBLIGATOIRES.items() if k not in pts]
        for p in liste(d, "audit"):
            if p.get("bloc") not in BLOCS: m.append(f"« {p.get('point')} » : bloc inconnu")
            if p.get("statut") not in ("ok", "à régler"): m.append(f"« {p.get('point')} » : ok ou à régler ?")
            if p.get("statut") == "ok" and not p.get("preuve"): m.append(f"« {p.get('point')} » : comment l'as-tu vérifié ?")
    return m

def bloquants(d):
    m = [f"étape {n} : {x}" for n in range(7) for x in manques(d, n)]
    m += [f"étape {n} pas encore validée par toi" for n in range(1, 7) if n not in liste(d, "etapes_validees")]
    m += [f"à régler : {p.get('point')}" for p in liste(d, "audit") if p.get("statut") == "à régler"]
    m += [f"info à vérifier : {i.get('info')}" for i in liste(d, "infos") if i.get("etat") == "à vérifier"]
    m += [f"question ouverte : {q.get('question')}" for q in liste(d, "a_voir") if q.get("bloque", True)]
    return m

def avertissements(d):
    m = []
    for a in liste(d, "agents"):
        for o in liste(a, "outils"):
            if o.get("droit") == "écriture" and RISQUE.search(o.get("usage", "")):
                m.append(f"{a['nom']} peut agir avec « {o['nom']} » ({o['usage']}) : accord obligatoire ?")
        if lit_des_textes_recus(a) and any(o.get("droit") == "écriture" for o in liste(a, "outils")):
            m.append(f"{a['nom']} lit des textes reçus et peut écrire : un message piégé peut le tromper. Voir messages-pieges.md")
    if len(liste(d, "agents")) > 3: m.append("plus de 3 agents pour commencer : peux-tu en regrouper ?")
    return m

# ---------- Le dessin ----------
TAILLE = {"body": (8.4, 21.6), "large": (14.6, 38)}
def hauteur(t, w, size="body", mini=76):
    lc, lh = TAILLE[size]
    par = max(1, int((w - 40) / lc))
    n = sum(max(1, math.ceil(len(l.replace("*", "")) / par)) for l in t.split("\n"))
    return max(mini, math.ceil(n * lh + 30))

class Carte:
    def __init__(s): s.el = {}
    def forme(s, k, x, y, w, t, color="gray", h=None, size="body", **p):
        h = max(h or 0, hauteur(t, w, size))
        o = {"type": "shape", "kind": "rounded", "x": x, "y": y, "w": w, "h": h, "size": size, "text": t}
        if color == "blanc": o.update(hollow=True, stroke="ink")
        else: o["color"] = color
        s.el[k] = {**o, **p}; return y + h
    def cadre(s, k, x, y, w, h, t): s.el[k] = {"type": "container", "x": x, "y": y, "w": w, "h": h, "text": t}
    def texte(s, k, x, y, t, size="body", **p): s.el[k] = {"type": "text", "x": x, "y": y, "text": t, "size": size, **p}
    def fleche(s, a, b, de="right", vers="left"):
        s.el[f"f:{a}>{b}"] = {"type": "arrow", "from": a, "fromSide": de, "to": b, "toSide": vers}

def e1(c, d, x):
    g = {}
    for t in liste(d, "taches"): g.setdefault(t["groupe"], []).append(t)
    for i, (nom, ts) in enumerate(g.items()):
        cx, y = x + i * 558, 24
        k = f"t:{nom}"; c.cadre(k, cx, 0, 510, 0, nom)
        for j, t in enumerate(ts):
            moi = t["qui"] == "moi"
            y = c.forme(f"{k}:{j}", cx + 24, y, 462, ("✋ " if moi else "") + t["nom"], "yellow" if moi else "gray", 80) + 24
        c.el[k]["h"] = y
    q = liste(d, "a_voir")
    if q: grille(c, "q", x + len(g) * 558, 510, "❓ À voir plus tard", [(("✋ " if v.get("bloque", True) else "💡 ") + v["question"], "yellow" if v.get("bloque", True) else "gray") for v in q])
    return (len(g) + bool(q)) * 558 - 48

def nom_agent(a): return f"{a.get('emoji', '🤖')} {a['nom']}"

def e2(c, d, x):
    ag = liste(d, "agents")
    if not ag: return 0
    ch, lignes = liste(d, "chemin"), [a["id"] for a in ag] + ["moi"]
    w = 24 + 340 + 40 + len(ch) * 334
    for i, q in enumerate(lignes):
        y = i * 340
        a = next((a for a in ag if a["id"] == q), None)
        c.cadre(f"l:{q}", x, y, w, 248, nom_agent(a) if a else "✋ Moi")
        c.forme(f"l:{q}:r", x + 24, y + 24, 340, f"**{a['nom']}**\n\n{a['mission']}" if a else "**Je décide**\n\n" + ("\n".join("- " + t for t in liste(d, "je_decide")) or "Rien ne part sans moi"),
                "gray" if a else "yellow", 200, textAlign="left")
        c.el[f"l:{q}"]["h"] = c.el[f"l:{q}:r"]["h"] + 48
    for j, p in enumerate(ch):
        c.forme(f"c:{j}", x + 404 + j * 334, lignes.index(p["qui"]) * 340 + 24, 270, f"**{j+1}.** {p['texte']}",
                "yellow" if p["qui"] == "moi" else "gray", 200, "body")
        if j: c.fleche(f"c:{j-1}", f"c:{j}")
    return w

def e3(c, d, x):
    y = 0
    for a in liste(d, "agents"):
        k, y0 = f"a:{a['id']}", y
        blocs = [("🔌 Ses outils", [(f"**{o['nom']}** ({o.get('droit', '?')})\n{o.get('usage', '')}", "blanc") for o in liste(a, "outils")]),
                 ("🧠 Ses skills", [(f"**{s['nom']}**\n{s.get('role', '')}", "blanc") for s in liste(a, "skills")]),
                 ("📁 Ses fichiers", [(f"**{s['nom']}**\n{s.get('role', '')}", "blanc") for s in liste(a, "fichiers")]),
                 ("⚙️ Ses règles", [(t + a[f], col) for f, t, col in (("quand", "⏰ **Quand**\n", "gray"),
                    ("demande", "✋ **Il te demande**\n", "yellow"), ("jamais", "⛔ **Jamais**\n", "pink")) if a.get(f)])]
        blocs = [b for b in blocs if b[1]]
        if not blocs: continue
        for b, (nom, items) in enumerate(blocs):
            yb = y
            for i, (t, col) in enumerate(items):
                y = c.forme(f"{k}:{b}:{i}", x + 794, y, 900, t, col, textAlign="left") + 16
            c.forme(f"{k}:{b}", x + 404, int((yb + y - 16) / 2 - 38), 270, nom, h=76)
            for i in range(len(items)): c.fleche(f"{k}:{b}", f"{k}:{b}:{i}")
            y += 40
        c.forme(k, x, int((y0 + y - 56) / 2 - 100), 290, f"**{nom_agent(a)}**\n\n{a['mission']}", h=200)
        for b in range(len(blocs)): c.fleche(k, f"{k}:{b}")
        y += 100
    return 1694 if y else 0

def e4(c, d, x):
    if not any(liste(d, k) for k in ("declencheurs", "stops", "cas")): return 0
    bas = 0
    for i, (k, nom, col) in enumerate((("declencheurs", "🔔 Ce qui lance le travail", "gray"), ("stops", "⛔ Il s'arrête si…", "pink"))):
        y, cx = 24, x + i * 558
        if not liste(d, k): continue
        c.cadre(k, cx, 0, 510, 0, nom)
        for j, t in enumerate(d[k]): y = c.forme(f"{k}:{j}", cx + 24, y, 462, t, col) + 24
        c.el[k]["h"] = y; bas = max(bas, y)
    cas = liste(d, "cas")
    if not cas: return 1068
    w = max(1068, len(cas) * 564 - 48)
    y = bas + 100
    c.forme("cas", x, y, w, "🔎 Dans quel cas on est ? L'agent en choisit UN seul", size="large", h=76)
    rangs, y = [], y + 76 + 80
    rangs.append(("a", "gray", [f"**{v['nom']}**\n\n🔎 {v.get('signe', '?')}\n⏰ {v.get('quand', '?')}" for v in cas]))
    rangs.append(("b", "blanc", [(FAIT[v.get("qui", "moi-valide")] + "\n\n" + v.get("action", "?")
                  + (f"\n\n{v['modele']}" if v.get("modele") else "")) for v in cas]))
    rangs.append(("z", "gray", [f"📅 {v.get('suite', '?')}" for v in cas]))
    for r, (l, col, ts) in enumerate(rangs):
        h = max(hauteur(t, 516) for t in ts)
        for i, t in enumerate(ts):
            k = f"cas:{i}:{l}"
            c.forme(k, x + i * 564, y, 516, t, "yellow" if l == "b" and cas[i].get("qui") != "agent" else col, h, textAlign="left")
            c.fleche("cas" if r == 0 else f"cas:{i}:{rangs[r-1][0]}", k, "bottom", "top")
        y += h + 80
    return w

def grille(c, k, x, w, titre, items):
    y = 24
    c.cadre(k, x, 0, w, 0, titre)
    for i, (t, col) in enumerate(items): y = c.forme(f"{k}:{i}", x + 24, y, w - 48, t, col, 80) + 24
    c.el[k]["h"] = y

def e5(c, d, x):
    g = {}
    for i in liste(d, "infos"): g.setdefault(i.get("ou") or "❓ Pas encore choisi", []).append(i)
    for n, (ou, l) in enumerate(g.items()):
        grille(c, f"i:{ou}", x + n * 448, 400, ou, [(("" if i.get("etat") == "ok" else "✋ À vérifier : ") + i["info"],
               "gray" if i.get("etat") == "ok" else "yellow") for i in l])
    return len(g) * 448 - 48

def e6(c, d, x):
    n = 0
    for b, titre in BLOCS.items():
        l = [p for p in liste(d, "audit") if p.get("bloc") == b]
        if not l: continue
        grille(c, f"u:{b}", x + n * 622, 574, titre, [(("✅ " if p["statut"] == "ok" else "✋ ") + p["point"] +
               (f"\n{p['preuve']}" if p.get("preuve") else ""), "gray" if p["statut"] == "ok" else "yellow") for p in l])
        n += 1
    return n * 622 - 48

def construire(d):
    c, x = Carte(), 0
    c.texte("titre", 0, -1720, d.get("projet", "Mon équipe d'agents IA"), "huge")
    c.texte("legende", 0, -1550, (d.get("but", "") + "\n" if d.get("but") else "") +
        "🟦 **Bleu :** la méthode. 🤖 **Gris :** un agent travaille seul. ✋ **Jaune :** je décide, ou c'est à régler. ⛔ **Rose :** on s'arrête.", "large", wrap=4400)
    valid = liste(d, "etapes_validees")
    cases = [(f"{e} **{i+1}. {n}**" + (" ✅" if i + 1 in valid else ""), r) for i, (e, n, r, *_) in enumerate(ETAPES)]
    cases.append(("🚀 **Ensuite : créer et tester**", "Un agent à la fois, sur de vrais cas"))
    for i, (t, r) in enumerate(cases):
        c.forme(f"m:{i}", i * 650, -1330, 560, f"{t}\n\n{r}", "blue", 260, "large")
        if i: c.fleche(f"m:{i-1}", f"m:{i}")
    for i, f in enumerate((e1, e2, e3, e4, e5, e6)):
        e, n, _, q, fait, res = ETAPES[i]
        c.texte(f"s:{i}", x, -760, f"{e} Étape {i+1} : {n[0].lower() + n[1:]}", "huge")
        c.forme(f"s:{i}:b", x, -560, 700, f"❓ **{q}**\n\n✏️ {fait}\n\n✅ {res}", "blue", 420, "large", textAlign="left")
        # Paliers de 1500 : une case de plus ne déplace pas les étapes suivantes
        x += math.ceil((max(f(c, d, x), 1700) + 600) / 1500) * 1500
    return c.el

def lire(p, defaut=None):
    if defaut is not None and not os.path.exists(p): return defaut
    with open(p, encoding="utf-8") as f: return json.load(f)
def ecrire(p, o):
    with open(p, "w", encoding="utf-8") as f: json.dump(o, f, ensure_ascii=False, separators=(",", ":"))
def dossier(p): return os.path.join(os.path.dirname(os.path.abspath(p)), "carte")

def dessiner(p):
    d, dos = lire(p), dossier(p); os.makedirs(dos, exist_ok=True)
    el, etat = construire(d), lire(os.path.join(dos, "etat.json"), {"suivant": 1, "cases": {}})
    cases = etat["cases"]
    for k in el:
        if k not in cases: cases[k] = {"id": f"e{etat['suivant']}", "version": 0, "data": None}; etat["suivant"] += 1
    ops = []
    def rang(k): return {"container": 0, "arrow": 2}.get(el[k]["type"], 1)
    for k in sorted(el, key=rang):
        o = dict(el[k])
        if o["type"] == "arrow": o["from"], o["to"] = cases[o["from"]]["id"], cases[o["to"]]["id"]
        s = cases[k]; vu = s.get("data")
        if vu == o: continue
        # Une case déjà dessinée : seulement les champs changés
        envoi = o if not vu else {**{c: v for c, v in o.items() if vu.get(c) != v}, **{c: {"__delete__": True} for c in vu if c not in o}}
        op = {"op": "update" if s["version"] else "set", "path": f"elements/{s['id']}", "data": envoi}
        if s["version"]: op["ifVersion"] = s["version"]
        ops.append((op, k, o))
    ordre = [cases[k]["id"] for k in sorted(el, key=rang)]
    m = {"v": 1, "title": d.get("projet") or "Mon équipe d'agents IA", "order": ordre}
    meta = etat.setdefault("meta", {"version": 0, "data": None})
    for k in [k for k in cases if k not in el]:
        if cases[k]["version"]: ops.append(({"op": "delete", "path": f"elements/{cases[k]['id']}", "ifVersion": cases[k]["version"]}, k, None))
        else: del cases[k]
    if m != meta.get("data"):
        op = {"op": "set", "path": "board/meta", "data": m}
        if meta["version"]: op["ifVersion"] = meta["version"]
        ops.append((op, "@meta", m))
    for f in os.listdir(dos):
        if f.startswith("lot-"): os.remove(os.path.join(dos, f))
    # 40 cases ou 40 Ko au plus par envoi
    lots, taille = [], 0
    for x in ops:
        n = len(json.dumps(x[0], ensure_ascii=False).encode())
        if not lots or len(lots[-1]) >= 40 or taille + n > 40000: lots.append([]); taille = 0
        lots[-1].append(x); taille += n
    etat["attente"] = {}
    for i, l in enumerate(lots, 1):
        ecrire(os.path.join(dos, f"lot-{i}.json"), [o for o, _, _ in l])
        etat["attente"][str(i)] = [[k, h] for _, k, h in l]
    ecrire(os.path.join(dos, "etat.json"), etat)
    with open(os.path.join(dos, "carte.html"), "w", encoding="utf-8") as f: f.write(page(el, d.get("projet", "Carte")))
    print(f"{len(ops)} changement(s), {len(lots)} lot(s) à envoyer, dans l'ordre : " + (", ".join(f"carte/lot-{i+1}.json" for i in range(len(lots))) or "aucun"))
    print("La même carte en page web : carte/carte.html")

def confirmer(p, n):
    f = os.path.join(dossier(p), "etat.json"); e = lire(f)
    if n not in e.get("attente", {}): sys.exit(f"Le lot {n} n'est pas en attente.")
    for k, h in e["attente"].pop(n):
        if k == "@meta": e["meta"] = {"version": e["meta"]["version"] + 1, "data": h}
        elif h is None: del e["cases"][k]
        else: e["cases"][k]["version"] += 1; e["cases"][k]["data"] = h
    ecrire(f, e); print(f"Lot {n} noté comme dessiné.")

def version(p, i, v):
    f = os.path.join(dossier(p), "etat.json"); e = lire(f)
    if i == "meta": e["meta"] = {"version": int(v), "data": None}; ecrire(f, e); print("meta noté. Relance « dessiner »."); return
    for k, s in e["cases"].items():
        if s["id"] == i: s["version"] = int(v); s["data"] = None; ecrire(f, e); print(f"{i} : version {v}. Relance « dessiner »."); return
    sys.exit(f"{i} n'est pas une case de la carte.")

COUL = {"gray": "#e4e4e0", "yellow": "#ffd84d", "pink": "#f7a8c4", "blue": "#8db9f5"}
def page(el, titre):
    """La même carte en une page, pour relire sans le tableau."""
    def t(s): return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(s)).replace("\n", "<br>")
    b = [(o["x"], o["y"], o["x"] + o.get("w", 1500), o["y"] + o.get("h", 120)) for o in el.values() if o["type"] != "arrow"]
    x0, y0 = min(v[0] for v in b) - 80, min(v[1] for v in b) - 80
    W, H = max(v[2] for v in b) - x0 + 80, max(v[3] for v in b) - y0 + 80
    out, fl = [], []
    for k, o in el.items():
        if o["type"] == "arrow":
            def pt(i, c):
                a = el[i]; return {"right": (a["x"] + a["w"], a["y"] + a["h"] / 2), "left": (a["x"], a["y"] + a["h"] / 2),
                                   "top": (a["x"] + a["w"] / 2, a["y"]), "bottom": (a["x"] + a["w"] / 2, a["y"] + a["h"])}[c]
            (ax, ay), (bx, by) = pt(o["from"], o["fromSide"]), pt(o["to"], o["toSide"])
            if o["fromSide"] == "right": m = (ax + bx) / 2; pts = [(ax, ay), (m, ay), (m, by), (bx, by)]
            else: m = (ay + by) / 2; pts = [(ax, ay), (ax, m), (bx, m), (bx, by)]
            fl.append("<polyline points='" + " ".join(f"{px-x0:.0f},{py-y0:.0f}" for px, py in pts) + "'/>"); continue
        pos = f"left:{o['x']-x0}px;top:{o['y']-y0}px;"
        if o["type"] == "text":
            fs = {"huge": 80, "large": 28}.get(o["size"], 16)
            out.append(f"<div style='{pos}font-size:{fs}px;" + (f"width:{o['wrap']}px" if "wrap" in o else "white-space:nowrap") + f"'>{t(o['text'])}</div>")
        elif o["type"] == "container":
            out.insert(0, f"<div class=c style='{pos}width:{o['w']}px;height:{o['h']}px'><i>{t(o['text'])}</i></div>")
        else:
            out.append(f"<div class=s data-k='{html.escape(k, quote=True)}' style='{pos}width:{o['w']}px;height:{o['h']}px;background:{COUL.get(o.get('color'), '#fff')};font-size:{28 if o['size']=='large' else 16}px;"
                       f"text-align:{o.get('textAlign', 'center')}'><span>{t(o['text'])}</span></div>")
    return (f"<!DOCTYPE html><html lang=fr><meta charset=utf-8><title>{html.escape(titre)}</title><style>body{{margin:0;background:#f7f7f4;font-family:system-ui;color:#1c1c1a}}"
        "#z{position:relative;transform-origin:0 0}#z>div{position:absolute;box-sizing:border-box;line-height:1.35}.s{border:1px solid #1c1c1a33;border-radius:12px;padding:12px 18px;display:flex;align-items:center}.s span{width:100%}"
        ".c{border:1px solid #1c1c1a44;border-radius:14px}.c i{position:absolute;top:-26px;font-style:normal;font-weight:600;white-space:nowrap}svg{position:absolute;left:0;top:0}polyline{fill:none;stroke:#555;stroke-width:2;marker-end:url(#m)}"
        "#b{position:fixed;right:16px;bottom:16px;z-index:9}#b button{font-size:20px;min-width:44px;height:44px}</style>"
        f"<div id=b><button onclick='s(z/1.3)'>−</button> <button onclick='s(z*1.3)'>+</button></div><div id=z style='width:{W}px;height:{H}px'><svg width={W} height={H}><defs><marker id=m markerWidth=8 markerHeight=8 refX=7 refY=4 orient=auto><path d='M0 0L8 4L0 8z' fill='#555'/></marker></defs>{''.join(fl)}</svg>{''.join(out)}</div>"
        "<script>let z;function s(v){z=v;document.getElementById('z').style.transform='scale('+v+')'}s(Math.max(.1,innerWidth/" + str(W) + "))</script></html>")

def mon_hermes(p): return os.path.join(os.path.dirname(os.path.abspath(p)), "mon-hermes")

def preparer(p):
    """Crée mon-hermes/ : les dossiers et les fichiers communs. Ne touche pas aux fichiers des agents."""
    d = lire(p); m = bloquants(d)
    if m: sys.exit("Pas encore : la carte n'est pas prête.\n" + "\n".join("MANQUE " + x for x in m))
    b = mon_hermes(p); f = d.get("reflexion") or {}
    def w(nom, t):
        with open(os.path.join(b, nom), "w", encoding="utf-8") as h: h.write(t)
    def ligne(*c): return "| " + " | ".join(str(x or "").replace("|", "/").replace("\n", " ") for x in c) + " |\n"
    for a in liste(d, "agents"):
        for s in liste(a, "skills"): os.makedirs(os.path.join(b, "agents", a["id"], "skills", s["nom"]), exist_ok=True)
        os.makedirs(os.path.join(b, "agents", a["id"], "fichiers"), exist_ok=True)
    shutil.copy(p, os.path.join(b, "equipe.json"))
    w("carte.html", page(construire(d), d["projet"]))
    w("infos.md", "# Où est chaque info à jour\n\n| Info | Endroit | Qui la met à jour |\n|---|---|---|\n" + "".join(ligne(i.get("info"), i.get("ou"), i.get("maj")) for i in liste(d, "infos")))
    w("audit.md", "# L'audit\n\n| Point | État | Preuve |\n|---|---|---|\n" + "".join(ligne(i.get("point"), i.get("statut"), i.get("preuve")) for i in liste(d, "audit")))
    w("LISEZ-MOI.md", f"# {d['projet']}\n\n{d['but']}\n\n## Pourquoi\n\n- Activité : {f.get('activite', '')}\n- Pourquoi : {f.get('pourquoi', '')}\n- Réussi quand : {f.get('reussite', '')}\n- Surtout pas : {f.get('pas_voulu', '')}\n- Direction : {f.get('direction', '')}\n- En premier : {f.get('premier', '')}\n\n"
      "## L'équipe, dans l'ordre d'installation\n\n" + "".join(f"{i}. **{a['nom']}** (`agents/{a['id']}/`) : {a['mission']}\n" for i, a in enumerate(liste(d, "agents"), 1))
      + "\n## Je décide toujours\n\n" + "".join(f"- {x}\n" for x in liste(d, "je_decide"))
      + "\n## À savoir\n\n- Ce dossier permet de tout refaire si Hermes casse. Garde une copie ailleurs.\n- Il ne contient aucune clé. Les clés vont dans un gestionnaire de mots de passe.\n- Une correction se fait d'abord ici, puis dans Hermes.\n")
    if not os.path.exists(os.path.join(b, "JOURNAL.md")):
        w("JOURNAL.md", "# Journal de la mise en service\n\nJamais de clé, de mot de passe ni de donnée de client ici.\n\n| Date | Palier | Fait et prouvé | Attend la personne | Son accord, avec ses mots |\n|---|---|---|---|---|\n")
    print("Dossier préparé : mon-hermes/. Écris maintenant les fichiers de chaque agent, puis lance « verifier --avant-hermes ».")

SECRET = re.compile(r"sk-[\w-]{16,}|gh[pousr]_\w{20,}|xox[abp]-[\w-]{10,}|AIza[\w-]{30,}|(?:key|token|secret|password|mot de passe)[\"']?\s*[:=]\s*[\"']?(?!\$\{)[A-Za-z0-9_\-]{16,}", re.I)
def verifier_dossier(p, d):
    """Ce qui manque dans mon-hermes/ avant d'installer."""
    b = mon_hermes(p); m = []
    if not os.path.isdir(b): return ["le dossier mon-hermes/ : lance « preparer »"]
    if lire(os.path.join(b, "equipe.json")) != d: m.append("la carte a changé depuis : relance « preparer », puis relis les fichiers des agents")
    for a in liste(d, "agents"):
        r = os.path.join(b, "agents", a["id"])
        voulus = ["SOUL.md", "config.yaml", "cles.md", "horaires.md", "tests.md"] + [f"skills/{s['nom']}/SKILL.md" for s in liste(a, "skills")]
        voulus += ["fichiers/" + f["nom"] for f in liste(a, "fichiers") if f["nom"] != "SOUL.md"]
        for v in voulus:
            q = os.path.join(r, v)
            if not os.path.isfile(q) or os.path.getsize(q) < 20: m.append(f"{a['id']} : {v} est absent ou vide")
        q = os.path.join(r, "config.yaml")
        if os.path.isfile(q):
            t = re.sub(r"(?m)^\s*#.*$", "", open(q, encoding="utf-8").read())
            permis = {x.strip(" \"'") for g in re.findall(r"\binclude:\s*\[([^\]]*)\]", t) for x in g.split(",") if x.strip()}
            q = os.path.join(r, "comptes.json")     # comptes connectés par Hermes, comme Gmail
            if os.path.isfile(q):
                try: permis |= {x for v in lire(q).values() for x in v}
                except (ValueError, AttributeError, TypeError): m.append(f"{a['id']} : comptes.json est illisible. Modèle : {{\"gmail\": [\"FETCH_EMAILS\"]}}")
            prevus = {x for o in liste(a, "outils") for x in liste(o, "actions")}
            m += [f"{a['id']} : l'action « {x} » est permise mais absente de la carte" for x in sorted(permis - prevus)]
            m += [f"{a['id']} : l'action « {x} » de la carte manque dans config.yaml" for x in sorted(prevus - permis)]
            if "A_COMPLETER" in t: m.append(f"{a['id']} : une adresse ou un réglage reste à compléter dans config.yaml")
            if re.search(r"(?m)^\s+mode:\s*[\"']?(off|false|yolo)\b", t): m.append(f"{a['id']} : les accords sont coupés dans config.yaml (approvals.mode)")
            if "\t" in t: m.append(f"{a['id']} : une tabulation dans config.yaml. Il faut des espaces")
            if "mcp_servers:" in t:
                bloc = re.split(r"(?m)^(?=\S)", t.split("mcp_servers:", 1)[1])[0]
                n = len(re.findall(r"(?m)^  [\w-]+:\s*$", bloc))
                if n > len(re.findall(r"\binclude:\s*\[", t)): m.append(f"{a['id']} : un connecteur n'a pas sa liste d'actions permises (include)")
        q = os.path.join(r, "tests.md")
        if os.path.isfile(q) and len(re.findall(r"(?m)^## Cas", open(q, encoding="utf-8").read())) < 2: m.append(f"{a['id']} : au moins 2 cas dans tests.md (un titre « ## Cas 1 · … » par cas)")
        if os.path.isfile(q) and lit_des_textes_recus(a) and not re.search(r"(?mi)^## Cas.*pi[ée]g", open(q, encoding="utf-8").read()): m.append(f"{a['id']} : il lit des textes reçus. Ajoute le cas « Message piégé » dans tests.md (voir messages-pieges.md)")
    for base, _, fs in os.walk(b):
        for n in fs:
            q = os.path.join(base, n); nom = os.path.relpath(q, b)
            if not n.endswith((".md", ".yaml", ".json", ".txt", ".env")): continue
            t = open(q, encoding="utf-8").read()
            if SECRET.search(t): m.append(f"{nom} : on dirait une clé ou un mot de passe. Retire-la")
            if nom.startswith("agents") and n.endswith(".md"):
                if re.search(r"(?m)\[(?!SILENT\])[^\]\n]{3,}\](?!\()|:\s*à demander\s*$|A_COMPLETER", t): m.append(f"{nom} : il reste un trou à remplir")
            if n == "SKILL.md":
                if not re.search(rf"(?m)^name:\s*{re.escape(os.path.basename(base))}\s*$", t): m.append(f"{nom} : le champ name doit être {os.path.basename(base)}")
                e = re.search(r"(?m)^description:\s*(.+)$", t)
                if not e or len(e.group(1).strip(" \"'")) > 60: m.append(f"{nom} : description absente, ou plus de 60 caractères")
    return m

def main(a):
    if len(a) < 2 or a[0] not in ("verifier", "preparer", "dessiner", "confirmer", "version"): sys.exit(__doc__)
    if a[0] == "preparer": return preparer(a[1])
    if a[0] == "dessiner": return dessiner(a[1])
    if a[0] == "confirmer": return confirmer(a[1], a[2])
    if a[0] == "version": return version(a[1], a[2], a[3])
    d = lire(a[1])
    if "--avant-creation" in a: m, ok = bloquants(d), "Tout est vert : on peut créer les agents."
    elif "--avant-hermes" in a: m, ok = bloquants(d) + verifier_dossier(a[1], d), "Le dossier est complet : on peut installer."
    elif "--etape" in a: n = int(a[a.index("--etape") + 1]); m, ok = manques(d, n), f"Étape {n} complète." if n else "La réflexion est complète."
    else: m, ok = [f"étape {n} : {x}" for n in range(7) for x in manques(d, n)], "Les 6 étapes sont complètes."
    for x in avertissements(d): print("ATTENTION", x)
    for x in m: print("MANQUE", x)
    if m: sys.exit(1)
    print(ok)
if __name__ == "__main__": main(sys.argv[1:])

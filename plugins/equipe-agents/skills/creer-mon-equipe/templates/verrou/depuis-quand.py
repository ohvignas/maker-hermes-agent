#!/usr/bin/env python3
"""Donne à l'agent l'heure et le point de départ de son passage : il n'a pas d'horloge.
À joindre à une tâche planifiée avec --script. Ne lit et n'envoie rien.
Adapter le fuseau et la période. Le lundi reprend le week-end."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

FUSEAU, HEURES, HEURES_LUNDI = "Europe/Paris", 24, 72

maintenant = datetime.now(ZoneInfo(FUSEAU))
depart = maintenant - timedelta(hours=HEURES_LUNDI if maintenant.weekday() == 0 else HEURES)
print(f"Maintenant : {maintenant.isoformat(timespec='minutes')}")
print(f"Lire depuis : {depart.isoformat(timespec='minutes')}")
print(f"La même date en secondes : {int(depart.timestamp())}, et en millisecondes : {int(depart.timestamp() * 1000)}")

"""Partie Personne 3 — règles de jour, d'horaire et de limite quotidienne (US-04).

RM-02 : la salle est ouverte du lundi au samedi.
RM-03 : Essentiel, accès de 06 h à 16 h, une entrée acceptée par jour.
RM-04 : Liberté, accès de 06 h à 23 h, sans limite d'entrées.
RM-08 : dernière entrée 30 minutes avant la fin de la plage (15 h 30 / 22 h 30).
RM-09 : une entrée refusée ne compte pas dans la limite quotidienne.

Chaque fonction renvoie None si la règle est respectée,
sinon un tuple (règle, motif) que le Service transforme en refus.
"""

PLAGES = {"essentiel": (6 * 60, 16 * 60), "liberte": (6 * 60, 23 * 60)}
DERNIERE_ENTREE_AVANT_FIN = 30   # minutes (RM-08)
REGLE_PLAGE = {"essentiel": "RM-03", "liberte": "RM-04"}


def minutes(heure):
    """'10:30' -> 630"""
    h, m = heure.split(":")
    return int(h) * 60 + int(m)


def verifier_jour(jour):
    """RM-02 : refus le dimanche (weekday() == 6)."""
    if jour.weekday() == 6:
        return ("RM-02", "La salle est fermée le dimanche (RM-02).")
    return None


def verifier_horaire(formule, heure):
    """RM-03 / RM-04 : plage de la formule ; RM-08 : dernière entrée."""
    debut_plage, fin_plage = PLAGES[formule]
    t = minutes(heure)
    if t < debut_plage:
        regle = REGLE_PLAGE[formule]
        return (regle, f"Avant l'ouverture de la plage de la formule ({regle}).")
    if t > fin_plage - DERNIERE_ENTREE_AVANT_FIN:
        return ("RM-08", "Après la dernière entrée autorisée (RM-08).")
    return None


def verifier_limite_quotidienne(formule, nb_entrees_acceptees):
    """RM-03 : Essentiel = une seule entrée acceptée par jour.
    Le Service doit compter seulement les entrées ACCEPTÉES (RM-09).
    Liberté : aucune limite (RM-04)."""
    if formule == "essentiel" and nb_entrees_acceptees >= 1:
        return ("RM-03", "Une seule entrée par jour pour la formule Essentiel (RM-03).")
    return None

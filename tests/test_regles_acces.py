"""Tests de la partie Personne 3 : aucun dépôt, aucune API, aucun partenaire requis."""
from datetime import date

import pytest

from app.regles_acces import verifier_horaire, verifier_jour, verifier_limite_quotidienne

LUNDI, SAMEDI, DIMANCHE = date(2026, 11, 16), date(2026, 11, 21), date(2026, 11, 15)


@pytest.mark.parametrize("jour,attendu", [(LUNDI, None), (SAMEDI, None), (DIMANCHE, "RM-02")])
def test_jour_RM02(jour, attendu):
    r = verifier_jour(jour)
    assert (r[0] if r else None) == attendu


@pytest.mark.parametrize("formule,heure,attendu", [
    ("essentiel", "05:59", "RM-03"),   # avant la plage
    ("essentiel", "06:00", None),      # début de plage inclus
    ("essentiel", "15:30", None),      # dernière entrée
    ("essentiel", "15:31", "RM-08"),
    ("essentiel", "16:30", "RM-08"),
    ("liberte",   "05:59", "RM-04"),
    ("liberte",   "06:00", None),
    ("liberte",   "22:30", None),      # dernière entrée
    ("liberte",   "22:31", "RM-08"),
])
def test_horaire_RM03_RM04_RM08(formule, heure, attendu):
    r = verifier_horaire(formule, heure)
    assert (r[0] if r else None) == attendu


@pytest.mark.parametrize("formule,nb,attendu", [
    ("essentiel", 0, None),
    ("essentiel", 1, "RM-03"),
    ("essentiel", 2, "RM-03"),
    ("liberte",   0, None),
    ("liberte",   5, None),             # pas de limite pour Liberté
])
def test_limite_quotidienne(formule, nb, attendu):
    r = verifier_limite_quotidienne(formule, nb)
    assert (r[0] if r else None) == attendu


def test_le_motif_cite_la_regle():
    for r in (verifier_jour(DIMANCHE), verifier_horaire("essentiel", "15:31"),
              verifier_limite_quotidienne("essentiel", 1)):
        assert r[0] in r[1]

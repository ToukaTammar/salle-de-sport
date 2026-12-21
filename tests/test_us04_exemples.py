"""US-04 — Contrôler l'accès : un test par exemple (deux tests chacun).

test_regle   : la décision du Service (acceptée/refusée, pour la bonne règle).
test_contrat : ce que reçoit l'agent d'accueil (code HTTP de l'API).
"""
from datetime import date

import pytest

LUNDI, DIMANCHE = date(2026, 11, 16), date(2026, 11, 15)

EXEMPLES = [
    # n°  adhérent        jour      heure    décision   règle    HTTP
    (1,  "ESS",          DIMANCHE, "10:00", "refusée",  "RM-02", 403),
    (2,  "ESS",          LUNDI,    "10:00", "acceptée", None,    201),
    (3,  "ESS_DEJA",     LUNDI,    "11:00", "refusée",  "RM-03", 403),
    (4,  "ESS",          LUNDI,    "15:31", "refusée",  "RM-08", 403),
    (5,  "LIB",          LUNDI,    "22:30", "acceptée", None,    201),
    (6,  "LIB",          LUNDI,    "22:31", "refusée",  "RM-08", 403),
    (7,  "EXP_SANS",     LUNDI,    "10:00", "refusée",  "RM-12", 403),
    (8,  "EXP_2J",       LUNDI,    "10:00", "acceptée", None,    201),
    (9,  "SUSP",         LUNDI,    "10:00", "refusée",  "RM-11", 403),
    (10, "EXCL",         LUNDI,    "10:00", "refusée",  "RM-13", 403),
    (11, "ESS",          LUNDI,    "15:30", "acceptée", None,    201),
    (12, "DERNIER_JOUR", LUNDI,    "10:00", "acceptée", None,    201),
    (13, "EXP_4J",       LUNDI,    "10:00", "refusée",  "RM-12", 403),
    (14, "ESS",          LUNDI,    "05:59", "refusée",  "RM-03", 403),
    (15, "LIB_DEJA",     LUNDI,    "11:00", "acceptée", None,    201),
    (16, "ESS_REFUSEE",  LUNDI,    "10:00", "acceptée", None,    201),
    (17, "EXP_3J",       LUNDI,    "10:00", "acceptée", None,    201),
]
IDS = [f"exemple {e[0]}" for e in EXEMPLES]


@pytest.mark.parametrize("n,adh,jour,heure,decision,regle,http", EXEMPLES, ids=IDS)
def test_regle(service, n, adh, jour, heure, decision, regle, http):
    d = service.controler_acces(adh, jour, heure)
    assert d.accepte == (decision == "acceptée")
    if regle:
        assert regle in d.motif
        assert d.regle == regle


@pytest.mark.parametrize("n,adh,jour,heure,decision,regle,http", EXEMPLES, ids=IDS)
def test_contrat(client, n, adh, jour, heure, decision, regle, http):
    r = client.post("/acces/controles",
                    json={"adherent": adh, "date": jour.isoformat(), "heure": heure})
    assert r.status_code == http
    if regle:
        assert regle in r.json()["message"]

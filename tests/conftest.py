"""Jeu de données commun. « Aujourd'hui » : lundi 16 novembre 2026."""
from datetime import date

import pytest
from fastapi.testclient import TestClient

from app.api import creer_app
from app.depot import DepotMemoire
from app.models import Adherent, Tentative
from app.service import ServiceAcces

LUNDI = date(2026, 11, 16)


def adherent(id, formule="essentiel", debut=date(2026, 1, 1), fin=date(2026, 12, 31), **kw):
    return Adherent(id, id, formule, debut, fin, **kw)


@pytest.fixture
def depot():
    d = DepotMemoire()
    d.ajouter_adherent(adherent("ESS"))                                    # Essentiel valide
    d.ajouter_adherent(adherent("ESS_DEJA"))                               # a déjà une entrée acceptée
    d.enregistrer_tentative(Tentative("ESS_DEJA", LUNDI, "08:00", True, "Entrée acceptée."))
    d.ajouter_adherent(adherent("ESS_REFUSEE"))                            # a eu une entrée refusée
    d.enregistrer_tentative(Tentative("ESS_REFUSEE", LUNDI, "07:00", False, "refus"))
    d.ajouter_adherent(adherent("LIB", "liberte"))
    d.ajouter_adherent(adherent("LIB_DEJA", "liberte"))
    d.enregistrer_tentative(Tentative("LIB_DEJA", LUNDI, "08:00", True, "Entrée acceptée."))
    d.ajouter_adherent(adherent("EXP_SANS", fin=date(2026, 11, 14)))       # expiré, pas de renouvellement
    d.ajouter_adherent(adherent("EXP_2J", fin=date(2026, 11, 14), renouvellement_demande=True))
    d.ajouter_adherent(adherent("EXP_3J", fin=date(2026, 11, 13), renouvellement_demande=True))
    d.ajouter_adherent(adherent("EXP_4J", fin=date(2026, 11, 12), renouvellement_demande=True))
    d.ajouter_adherent(adherent("DERNIER_JOUR", fin=LUNDI))
    d.ajouter_adherent(adherent("SUSP", suspensions=[(date(2026, 11, 10), date(2026, 11, 20))]))
    d.ajouter_adherent(adherent("EXCL", exclusions=[(date(2026, 11, 1), date(2026, 11, 30))]))
    return d


@pytest.fixture
def service(depot):
    return ServiceAcces(depot)


@pytest.fixture
def client(depot):
    return TestClient(creer_app(depot))

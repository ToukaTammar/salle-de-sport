from datetime import date

from fastapi.testclient import TestClient

from app.api import creer_app
from app.depot import DepotMemoire
from app.models import Adherent


def construire_app(adherent=None):
    depot = DepotMemoire()
    if adherent is not None:
        depot.ajouter_adherent(adherent)
    return TestClient(creer_app(depot)), depot


def adherent_essentiel():
    return Adherent(
        id="A001",
        nom="Ada",
        formule="essentiel",
        debut=date(2026, 1, 1),
        fin=date(2026, 12, 31),
    )


def test_essentiel_accepts_first_entry_and_records_it():
    client, depot = construire_app(adherent_essentiel())

    response = client.post(
        "/acces/controles",
        json={"adherent": "A001", "date": "2026-03-10", "heure": "10:00"},
    )

    assert response.status_code == 201
    assert response.json()["statut"] == "acceptée"
    assert len(depot.tentatives_de("A001")) == 1
    assert depot.tentatives_de("A001")[0].accepte is True


def test_essentiel_refuses_a_second_entry():
    client, depot = construire_app(adherent_essentiel())
    payload = {"adherent": "A001", "date": "2026-03-10", "heure": "10:00"}

    assert client.post("/acces/controles", json=payload).status_code == 201
    response = client.post("/acces/controles", json=payload)

    assert response.status_code == 403
    assert "déjà été acceptée" in response.json()["message"]
    assert len(depot.tentatives_de("A001")) == 2


def test_sunday_is_refused_and_recorded():
    client, depot = construire_app(adherent_essentiel())

    response = client.post(
        "/acces/controles",
        json={"adherent": "A001", "date": "2026-03-15", "heure": "10:00"},
    )

    assert response.status_code == 403
    assert "dimanche" in response.json()["message"]
    assert depot.tentatives_de("A001")[0].accepte is False


def test_liberte_accepts_last_allowed_entry_and_refuses_late_entry():
    adherent = Adherent(
        id="A002",
        nom="Lin",
        formule="liberte",
        debut=date(2026, 1, 1),
        fin=date(2026, 12, 31),
    )
    client, _ = construire_app(adherent)

    accepted = client.post(
        "/acces/controles",
        json={"adherent": "A002", "date": "2026-03-10", "heure": "22:30"},
    )
    refused = client.post(
        "/acces/controles",
        json={"adherent": "A002", "date": "2026-03-10", "heure": "22:31"},
    )

    assert accepted.status_code == 201
    assert refused.status_code == 403


def test_expired_membership_is_allowed_for_three_grace_days_when_renewal_requested():
    adherent = Adherent(
        id="A003",
        nom="Max",
        formule="essentiel",
        debut=date(2026, 1, 1),
        fin=date(2026, 3, 8),
        renouvellement_demande=True,
    )
    client, _ = construire_app(adherent)

    accepted = client.post(
        "/acces/controles",
        json={"adherent": "A003", "date": "2026-03-10", "heure": "10:00"},
    )
    refused = client.post(
        "/acces/controles",
        json={"adherent": "A003", "date": "2026-03-12", "heure": "10:00"},
    )

    assert accepted.status_code == 201
    assert refused.status_code == 403


def test_suspension_and_exclusion_are_refused():
    adherent = Adherent(
        id="A004",
        nom="Sam",
        formule="liberte",
        debut=date(2026, 1, 1),
        fin=date(2026, 12, 31),
        suspensions=[(date(2026, 3, 1), date(2026, 3, 7))],
        exclusions=[(date(2026, 3, 10), date(2026, 3, 24))],
    )
    client, depot = construire_app(adherent)

    suspended = client.post(
        "/acces/controles",
        json={"adherent": "A004", "date": "2026-03-05", "heure": "10:00"},
    )
    excluded = client.post(
        "/acces/controles",
        json={"adherent": "A004", "date": "2026-03-12", "heure": "10:00"},
    )

    assert suspended.status_code == 403
    assert "suspendu" in suspended.json()["message"]
    assert excluded.status_code == 403
    assert "exclu" in excluded.json()["message"]
    assert len(depot.tentatives_de("A004")) == 2

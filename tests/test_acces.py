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

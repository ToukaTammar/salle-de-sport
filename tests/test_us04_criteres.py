"""US-04 — les 5 critères d'acceptation (un test par critère)."""
LUNDI = "2026-11-16"


def controler(client, adherent, heure="10:00", jour=LUNDI, **extra):
    return client.post("/acces/controles",
                       json={"adherent": adherent, "date": jour, "heure": heure, **extra})


def test_critere_1_le_systeme_verifie_toutes_les_conditions(client):
    corps = controler(client, "ESS").json()
    assert corps["verifications"] == ["jour", "exclusion", "suspension",
                                      "validite", "horaire", "limite_quotidienne"]


def test_critere_2_entree_acceptee_quand_les_conditions_sont_respectees(client):
    r = controler(client, "ESS")
    assert r.status_code == 201
    assert "entrée acceptée" in r.json()["message"].lower()


def test_critere_3_entree_refusee_avec_le_motif(client):
    r = controler(client, "ESS", jour="2026-11-15")      # dimanche
    assert r.status_code == 403
    message = r.json()["message"].lower()
    assert "entrée refusée" in message and "dimanche" in message


def test_critere_4_toute_tentative_est_enregistree(client):
    controler(client, "ESS")                              # acceptée
    controler(client, "ESS", heure="15:31")               # refusée
    tentatives = client.get("/acces/tentatives", params={"adherent": "ESS"}).json()
    assert [t["accepte"] for t in tentatives] == [True, False]


def test_critere_5_l_agent_ne_peut_pas_forcer_une_entree_refusee(client):
    r = controler(client, "ESS", jour="2026-11-15", forcer=True)
    assert r.status_code == 403
    assert client.post("/acces/controles/forcer",
                       json={"adherent": "ESS", "date": "2026-11-15", "heure": "10:00"}
                       ).status_code in (404, 405)
    tentatives = client.get("/acces/tentatives", params={"adherent": "ESS"}).json()
    assert not any(t["accepte"] for t in tentatives)

"""API de US-04 : POST /acces/controles (et GET /acces/tentatives)."""
from datetime import date

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.service import AdherentInconnu, ServiceAcces


class DemandeControle(BaseModel):
    adherent: str
    date: date
    heure: str          # "HH:MM"
    # Pas de champ « forcer » : l'agent ne peut pas forcer une entrée (RM-17).


def creer_app(depot):
    app = FastAPI(title="Salle de sport")
    service = ServiceAcces(depot)

    @app.post("/acces/controles")
    def controler(demande: DemandeControle):
        try:
            d = service.controler_acces(demande.adherent, demande.date, demande.heure)
        except AdherentInconnu:
            return JSONResponse(status_code=404, content={"message": "Adhérent inconnu."})
        corps = {"statut": "acceptée" if d.accepte else "refusée",
                 "message": d.motif, "regle": d.regle, "verifications": d.verifications}
        if d.accepte:
            return JSONResponse(status_code=201, content=corps)
        corps["message"] = f"Entrée refusée : {d.motif}"
        return JSONResponse(status_code=403, content=corps)

    @app.get("/acces/tentatives")
    def tentatives(adherent: str):
        return [{"date": t.date.isoformat(), "heure": t.heure,
                 "accepte": t.accepte, "motif": t.motif}
                for t in depot.tentatives_de(adherent)]

    return app

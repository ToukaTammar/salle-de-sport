"""Modèles du domaine pour US-04 (Contrôler l'accès d'un adhérent)."""
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Adherent:
    id: str
    nom: str
    formule: str                      # "essentiel" ou "liberte"
    debut: date                       # début d'abonnement (inclus, RM-07)
    fin: date                         # fin d'abonnement (incluse, RM-07)
    renouvellement_demande: bool = False
    suspensions: list = field(default_factory=list)   # [(debut, fin)]
    exclusions: list = field(default_factory=list)    # [(debut, fin)]


@dataclass
class Tentative:
    adherent: str
    date: date
    heure: str
    accepte: bool
    motif: str


@dataclass
class Decision:
    accepte: bool
    motif: str
    regle: str | None
    verifications: list

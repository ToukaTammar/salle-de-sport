"""Service de US-04 : contrôle d'accès.

Ordre des vérifications = ordre du diagramme de séquence
(docs/modeles/sequence-US-04.md) :
  1. adhérent  2. jour (RM-02)  3. exclusion (RM-13)  4. suspension (RM-11)
  5. validité + tolérance (RM-07, RM-12)  6. horaire (RM-03/04/08)
  7. limite quotidienne Essentiel (RM-03, RM-09)
Toute tentative est enregistrée, acceptée ou refusée (REQ-F-27).
Le Service n'offre aucun moyen de forcer une entrée refusée (RM-17).
"""
from datetime import timedelta

from app.models import Decision, Tentative
from app.regles_acces import (minutes, verifier_horaire, verifier_jour,
                              verifier_limite_quotidienne)

TOLERANCE_JOURS = 3              # RM-12


class AdherentInconnu(Exception):
    pass


def dans_periode(jour, periodes):
    return any(debut <= jour <= fin for debut, fin in periodes)


class ServiceAcces:
    def __init__(self, depot):
        self.depot = depot

    def controler_acces(self, adherent_id, jour, heure):
        adherent = self.depot.lire_adherent(adherent_id)
        if adherent is None:
            raise AdherentInconnu(adherent_id)
        verifs = []

        def refuser(regle, motif):
            return self._conclure(adherent, jour, heure, False, motif, regle, verifs)

        # 2. Jour d'ouverture
        verifs.append("jour")
        if (r := verifier_jour(jour)):
            return refuser(*r)

        # 3. Exclusion
        verifs.append("exclusion")
        if dans_periode(jour, adherent.exclusions):
            return refuser("RM-13", "L'adhérent est exclu (RM-13).")

        # 4. Suspension
        verifs.append("suspension")
        if dans_periode(jour, adherent.suspensions):
            return refuser("RM-11", "L'abonnement est suspendu (RM-11).")

        # 5. Validité de l'abonnement, avec tolérance
        verifs.append("validite")
        if jour < adherent.debut:
            return refuser("RM-07", "L'abonnement n'a pas encore commencé (RM-07).")
        if jour > adherent.fin:
            limite = adherent.fin + timedelta(days=TOLERANCE_JOURS)
            if not (adherent.renouvellement_demande and jour <= limite):
                return refuser("RM-12", "L'abonnement est expiré, sans tolérance applicable (RM-12).")

        # 6. Horaire de la formule
        verifs.append("horaire")
        if (r := verifier_horaire(adherent.formule, heure)):
            return refuser(*r)

        # 7. Limite quotidienne (Essentiel seulement ; les refus ne comptent pas, RM-09)
        verifs.append("limite_quotidienne")
        nb = len(self.depot.entrees_acceptees(adherent.id, jour))
        if (r := verifier_limite_quotidienne(adherent.formule, nb)):
            return refuser(*r)

        return self._conclure(adherent, jour, heure, True, "Entrée acceptée.", None, verifs)

    def _conclure(self, adherent, jour, heure, accepte, motif, regle, verifs):
        self.depot.enregistrer_tentative(Tentative(adherent.id, jour, heure, accepte, motif))
        return Decision(accepte, motif, regle, list(verifs))

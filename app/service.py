"""Business rules for controlling access to the gym."""

from datetime import timedelta

from app.models import Decision, Tentative


class AdherentInconnu(Exception):
    """Raised when an access request refers to an unknown member."""


class ServiceAcces:
    def __init__(self, depot):
        self.depot = depot

    def controler_acces(self, adherent_id, jour, heure):
        adherent = self.depot.lire_adherent(adherent_id)
        if adherent is None:
            raise AdherentInconnu(adherent_id)

        verifications = []
        motif = None
        regle = None

        if jour.weekday() == 6:
            motif = "La salle est fermée le dimanche."
            regle = "RM-02"
            verifications.append("Jour d'ouverture")

        if not motif and any(debut <= jour <= fin for debut, fin in adherent.suspensions):
            motif = "Adhérent suspendu."
            regle = "RM-11"
            verifications.append("Suspension")

        if not motif and any(debut <= jour <= fin for debut, fin in adherent.exclusions):
            motif = "Adhérent exclu."
            regle = "RM-13"
            verifications.append("Exclusion")

        if not motif:
            fin = adherent.fin
            for debut, fin_suspension in adherent.suspensions:
                fin += timedelta(days=(fin_suspension - debut).days + 1)
            if adherent.renouvellement_demande:
                fin += timedelta(days=3)
            if jour < adherent.debut:
                motif = "Abonnement non encore valide."
                regle = "RM-07"
                verifications.append("Validité de l'abonnement")
            elif jour > fin:
                motif = "Abonnement expiré."
                regle = "RM-12"
                verifications.append("Validité de l'abonnement")

        minutes = self._heure_en_minutes(heure)
        if not motif and minutes is None:
            motif = "Heure invalide."
            verifications.append("Format de l'heure")

        formule = adherent.formule.lower()
        if not motif:
            if formule == "essentiel":
                if minutes < 6 * 60 or minutes > 15 * 60 + 30:
                    motif = "Horaire incompatible avec la formule Essentiel."
                    regle = "RM-03/RM-08"
                    verifications.append("Horaires Essentiel")
                elif self.depot.entrees_acceptees(adherent_id, jour):
                    motif = "Une entrée a déjà été acceptée aujourd'hui."
                    regle = "RM-03"
                    verifications.append("Limite quotidienne Essentiel")
            elif formule == "liberte":
                if minutes < 6 * 60 or minutes > 22 * 60 + 30:
                    motif = "Horaire incompatible avec la formule Liberté."
                    regle = "RM-04/RM-08"
                    verifications.append("Horaires Liberté")
            else:
                motif = "Formule d'abonnement inconnue."
                verifications.append("Formule d'abonnement")

        accepte = motif is None
        if accepte:
            motif = "Accès autorisé."
            if formule == "essentiel":
                regle = "RM-03"
            else:
                regle = "RM-04"

        tentative = Tentative(
            adherent=adherent_id,
            date=jour,
            heure=heure,
            accepte=accepte,
            motif=motif,
        )
        self.depot.enregistrer_tentative(tentative)
        return Decision(
            accepte=accepte,
            motif=motif,
            regle=regle,
            verifications=verifications,
        )

    @staticmethod
    def _heure_en_minutes(heure):
        try:
            heures, minutes = heure.split(":")
            heures = int(heures)
            minutes = int(minutes)
        except (AttributeError, TypeError, ValueError):
            return None
        if not 0 <= heures <= 23 or not 0 <= minutes <= 59:
            return None
        return heures * 60 + minutes

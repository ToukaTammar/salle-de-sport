"""Dépôt en mémoire : adhérents et tentatives d'entrée."""


class DepotMemoire:
    def __init__(self):
        self.adherents = {}
        self.tentatives = []

    def ajouter_adherent(self, adherent):
        self.adherents[adherent.id] = adherent

    def lire_adherent(self, id):
        return self.adherents.get(id)

    def enregistrer_tentative(self, tentative):
        self.tentatives.append(tentative)

    def tentatives_de(self, id):
        return [t for t in self.tentatives if t.adherent == id]

    def entrees_acceptees(self, id, jour):
        return [t for t in self.tentatives
                if t.adherent == id and t.date == jour and t.accepte]

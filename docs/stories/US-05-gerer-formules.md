# US-05 — Gérer les formules d’abonnement

**En tant que** gérant,  
**je veux** créer des formules, modifier leur prix pour les nouveaux abonnements et retirer une formule de la vente,  
**afin de** gérer les offres proposées par la salle.

**Exigences liées :** REQ-F-19, REQ-F-20, REQ-F-21.  
**Règles métier liées :** RM-05, RM-06, RM-18, RM-19.

## Règles métier
- Les durées d’abonnement proposées sont de 1, 3 ou 12 mois (RM-05).
- Une formule associée à des adhérents ne peut pas être supprimée ; elle peut être retirée de la vente (RM-18).
- Une modification de prix concerne les nouveaux abonnements (RM-19).

## Critères d’acceptation
- [ ] Étant donné que le gérant crée une formule, quand il renseigne les informations nécessaires, alors le système enregistre la formule.
- [ ] Étant donné qu’une formule existe, quand le gérant modifie son prix, alors le nouveau prix concerne les nouveaux abonnements.
- [ ] Étant donné qu’une formule est associée à des adhérents, quand le gérant tente de la supprimer, alors le système empêche sa suppression.
- [ ] Étant donné qu’une formule ne doit plus être proposée, quand le gérant la retire de la vente, alors elle n’est plus proposée pour les nouveaux abonnements.

## Point ouvert
- Les dates de fin exactes des abonnements de 3 et 12 mois restent à confirmer (PO-07).

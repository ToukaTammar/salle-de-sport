# US-11 — Enregistrer le paiement du renouvellement

**En tant qu’** agent d’accueil,  
**je veux** enregistrer à la réception le paiement d’un renouvellement,  
**afin de** confirmer le paiement du nouvel abonnement.

**Exigences liées :** REQ-F-03, REQ-F-04.  
**Règle métier liée :** RM-22.

## Règles métier
- La demande de renouvellement est faite en ligne, mais le paiement est effectué à l’accueil (RM-22).
- Le nouvel abonnement commence le lendemain de la date de fin de l’abonnement précédent (REQ-F-04).

## Critères d’acceptation
- [ ] Étant donné qu’un adhérent a demandé le renouvellement en ligne, quand il paie à l’accueil, alors l’agent peut enregistrer le paiement.
- [ ] Étant donné qu’un paiement est enregistré, quand le nouvel abonnement est établi, alors sa date de début correspond au lendemain de la date de fin de l’abonnement précédent.
- [ ] L’application ne présente pas le renouvellement comme un paiement en ligne.
- [ ]  Étant donné qu'un renouvellement est en attente de paiement, quand l'agent d'accueil enregistre le paiement, alors le système confirme l'enregistrement du paiement et met à jour le statut du renouvellement.

## Point ouvert
- Les conséquences détaillées d’un paiement réalisé après le délai de tolérance restent à préciser (PO-08).
- Les informations nécessaires à l'enregistrement du paiement et les moyens de paiement acceptés restent à préciser.

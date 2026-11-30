# US-07 — Consulter le taux mensuel de renouvellement

**En tant que** gérant,  
**je veux** consulter le taux mensuel de renouvellement,  
**afin de** suivre les renouvellements des abonnements.

**Exigences liées :** REQ-F-24, REQ-F-25.  
**Règle métier liée :** RM-20.

## Règle de calcul
Le taux mensuel correspond au nombre de renouvellements payés au plus tard trois jours après la date de fin, divisé par le nombre d’abonnements se terminant pendant le mois considéré (RM-20).

## Critères d’acceptation
- [ ] Étant donné qu’il existe des abonnements se terminant pendant un mois, quand le gérant consulte le taux de renouvellement de ce mois, alors le système applique la définition fournie par le client.
- [ ] Étant donné qu’un renouvellement est payé au plus tard trois jours après la date de fin, quand le taux est calculé pour le mois concerné, alors ce renouvellement est comptabilisé selon la règle métier.
- [ ] Étant donné qu’un renouvellement est payé après ce délai, quand le taux est calculé, alors ce paiement n’est pas comptabilisé comme un renouvellement effectué dans le délai défini.
- [ ] Le système présente le taux mensuel au gérant.

## Point ouvert
- Les conséquences opérationnelles d’un paiement après le délai de trois jours restent à préciser (PO-08).

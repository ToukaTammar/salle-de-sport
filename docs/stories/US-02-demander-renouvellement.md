# US-02 — Demander le renouvellement en ligne

**En tant qu’** adhérent majeur,  
**je veux** demander le renouvellement de mon abonnement en ligne,  
**afin de** préparer la continuité de mon accès à la salle.

**Exigences liées :** REQ-F-02, REQ-F-04.  
**Règles métier liées :** RM-12, RM-20, RM-22.

## Règles métier
- La demande est effectuée en ligne, mais le paiement est effectué à l’accueil (RM-22).
- Le nouvel abonnement commence le lendemain de la date de fin de l’abonnement précédent (REQ-F-04).
- Si le renouvellement a été demandé en ligne, une tolérance d’accès de trois jours après la fin de l’abonnement s’applique, sous réserve des autres règles de la formule (RM-12).

## Critères d’acceptation
- [ ] Étant donné qu’un adhérent majeur dispose d’un compte, quand il demande le renouvellement en ligne, alors le système enregistre sa demande.
- [ ] Étant donné qu’un renouvellement a été demandé en ligne, quand l’adhérent se présente pendant les trois jours suivant la fin de son abonnement, alors les règles de tolérance sont appliquées avec les horaires et limites de sa formule.
- [ ] Étant donné que le renouvellement est payé à l’accueil, quand le nouvel abonnement prend effet, alors sa date de début correspond au lendemain de la date de fin de l’abonnement précédent.
- [ ] Étant donné qu'un adhérent majeur dispose d'un abonnement pouvant être renouvelé, quand il soumet une demande de  renouvellement valide, alors le système crée une demande de renouvellement en attente de paiement.

## Points ouverts
- Les conséquences détaillées d’un paiement effectué après le délai de trois jours restent à préciser (PO-08).
- La méthode d’authentification du compte reste à préciser (PO-01).
- La formule actuelle de l’adhérent est reconduite automatiquement lors de sa demande de renouvellement.

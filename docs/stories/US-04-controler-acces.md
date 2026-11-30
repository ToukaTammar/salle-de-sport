# US-04 — Contrôler l’accès d’un adhérent

**En tant qu’** agent d’accueil,  
**je veux** scanner la carte de l’adhérent et consulter la décision du système,  
**afin de** contrôler les entrées selon les règles de la salle.

**Exigences liées :** REQ-F-05 à REQ-F-11, REQ-F-27, REQ-F-28.  
**Règles métier liées :** RM-02 à RM-09, RM-12, RM-13, RM-14, RM-17.

## Règles métier
- La salle est ouverte du lundi au samedi (RM-02).
- Essentiel : accès de 06 h à 16 h, au maximum une entrée acceptée par jour (RM-03).
- Liberté : accès de 06 h à 23 h, sans limite du nombre d’entrées (RM-04).
- La dernière entrée est autorisée 30 minutes avant la fin de la plage : 15 h 30 pour Essentiel et 22 h 30 pour Liberté (RM-08).
- Les dates de début et de fin sont incluses dans la validité, sauf pendant une suspension (RM-07).
- Une entrée refusée ne compte pas dans la limite quotidienne de la formule Essentiel (RM-09).
- La tolérance de trois jours après expiration s’applique si le renouvellement a été demandé en ligne ; les autres règles de la formule continuent de s’appliquer (RM-12).
- Toute tentative, acceptée ou refusée, est enregistrée (REQ-F-27).
- L’agent d’accueil ne peut pas forcer l’acceptation d’une entrée refusée (RM-17).

## Exemples de décisions

| Situation | Décision attendue | Règle |
|---|---|---|
| Présentation un dimanche | Refusée | RM-02 |
| Essentiel, jour d’ouverture, 10 h, abonnement valide, aucune entrée acceptée ce jour | Acceptée | RM-03 |
| Essentiel, seconde entrée acceptée le même jour | Refusée | RM-03 |
| Essentiel, présentation à 15 h 31 | Refusée | RM-08 |
| Liberté, jour d’ouverture, 22 h 30, abonnement valide | Acceptée si les autres conditions sont satisfaites | RM-04, RM-08 |
| Liberté, présentation à 22 h 31 | Refusée | RM-08 |
| Abonnement expiré sans demande de renouvellement | Refusée | RM-12 |
| Abonnement expiré depuis deux jours avec renouvellement demandé en ligne, horaire conforme | Acceptée si les autres conditions sont satisfaites | RM-12 |
| Adhérent en suspension ou en exclusion | Refusée | RM-11, RM-13 |

## Critères d’acceptation
- [ ] Étant donné qu’un adhérent présente sa carte, quand l’agent la scanne, alors le système vérifie la validité, la suspension, l’exclusion, la formule, le jour et l’heure.
- [ ] Étant donné que les conditions d’accès sont respectées, quand le contrôle est effectué, alors le système affiche « entrée acceptée ».
- [ ] Étant donné qu’au moins une condition d’accès n’est pas respectée, quand le contrôle est effectué, alors le système affiche « entrée refusée » et le motif du refus.
- [ ] Étant donné qu’une tentative d’entrée est contrôlée, quelle que soit la décision, quand le contrôle se termine, alors la tentative est enregistrée.
- [ ] Étant donné qu’une entrée est refusée, quand l’agent consulte le résultat, alors il ne peut pas forcer son acceptation.

## Points ouverts
- Le comportement en cas de panne ou d’indisponibilité du système reste à définir (PO-04).
- Le QR code sur téléphone reste une possibilité à décider (PO-06).
- Les jours fériés et fermetures exceptionnelles ne sont pas précisés dans les règles confirmées.

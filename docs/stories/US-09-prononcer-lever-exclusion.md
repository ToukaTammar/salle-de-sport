# US-09 — Prononcer ou lever une exclusion

**En tant que** gérant,  
**je veux** prononcer ou lever une exclusion d’adhérent,  
**afin de** appliquer les sanctions prévues en cas de prêt de carte constaté.

**Exigences liées :** REQ-F-15, REQ-F-16, REQ-F-17.  
**Règles métier liées :** RM-13, RM-14, RM-15, RM-16.

## Règles métier
- En cas de prêt de carte constaté, le gérant peut exclure l’adhérent pendant 15 jours (RM-13).
- L’accès redevient possible le jour suivant la période d’exclusion (RM-13).
- Une exclusion ne prolonge pas la date de fin de l’abonnement (RM-14).
- Une suspension ne peut pas commencer pendant une exclusion (RM-15).
- Seul le gérant peut prononcer ou lever une exclusion (RM-16).

## Critères d’acceptation
- [ ] Étant donné qu’un prêt de carte est constaté, quand le gérant prononce une exclusion, alors le système enregistre une exclusion de 15 jours.
- [ ] Étant donné qu’un adhérent est exclu, quand il tente d’entrer pendant la période d’exclusion, alors l’accès est refusé.
- [ ] Étant donné que la période d’exclusion est terminée, quand l’adhérent se présente et que les autres conditions sont respectées, alors l’exclusion ne bloque plus l’accès.
- [ ] Étant donné qu’une exclusion est prononcée, quand le système conserve les dates de l’abonnement, alors la date de fin n’est pas prolongée.
- [ ] Étant donné qu’une exclusion est active, quand une suspension doit commencer pendant cette période, alors le système empêche son démarrage.
- [ ] Seul le gérant peut prononcer ou lever une exclusion.

## Remarque
La levée anticipée est possible par le gérant, mais les modalités et la traçabilité de cette action ne sont pas précisées.

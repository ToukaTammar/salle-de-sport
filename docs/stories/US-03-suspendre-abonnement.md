# US-03 — Enregistrer une suspension d’abonnement

**En tant qu’** agent d’accueil,  
**je veux** enregistrer une suspension d’abonnement,  
**afin de** permettre à l’adhérent de protéger les jours payés pendant son absence.

**Exigences liées :** REQ-F-12, REQ-F-13.  
**Règles métier liées :** RM-10, RM-11, RM-15.

## Règles métier
- Une suspension peut être utilisée une seule fois par abonnement et dure de 7 à 30 jours (RM-10).
- L’accès est interdit pendant la suspension et la date de fin de l’abonnement est repoussée de la durée de la suspension (RM-11).
- Une suspension ne peut pas commencer pendant une période d’exclusion (RM-15).

## Critères d’acceptation
- [ ] Étant donné qu’un abonnement n’a pas encore été suspendu, quand l’agent enregistre une suspension de 7 à 30 jours, alors le système l’accepte.
- [ ] Étant donné qu’une suspension a déjà été utilisée pour cet abonnement, quand l’agent tente d’en enregistrer une autre, alors le système la refuse.
- [ ] Étant donné qu’un adhérent est en période de suspension, quand sa carte est contrôlée, alors l’accès est refusé.
- [ ] Étant donné qu’une suspension est enregistrée, quand la date de fin est recalculée, alors elle est repoussée de la durée de suspension.
- [ ] Étant donné qu’un adhérent est en période d’exclusion, quand une suspension doit commencer pendant cette période, alors le système refuse son enregistrement.

## Remarque
La procédure de demande par l’adhérent et les justificatifs éventuels ne sont pas décrits dans les exigences confirmées.

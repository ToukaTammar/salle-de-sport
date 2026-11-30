# Product Backlog — Salle de sport : abonnements et accès

Ce backlog regroupe les User Stories identifiées à partir des exigences du projet et des réponses du client. Les priorités sont des propositions de priorisation pour la première version ; elles ne constituent pas une décision explicitement donnée par le client.

| ID | User Story | Priorité proposée | Exigences liées | État de préparation |
|---|---|---|---|---|
| US-01 | Consulter son abonnement | Must | REQ-F-01 | À préciser : authentification et informations affichées (PO-01). |
| US-02 | Demander le renouvellement en ligne | Must | REQ-F-02, REQ-F-04 | À préciser : cas d’un paiement après le délai de trois jours (PO-08). |
| US-03 | Enregistrer une suspension d’abonnement | Must | REQ-F-12, REQ-F-13 | Les règles principales sont définies ; modalités pratiques à confirmer si nécessaires. |
| US-04 | Contrôler l’accès d’un adhérent | Must | REQ-F-05 à REQ-F-11, REQ-F-27, REQ-F-28 | À préciser : panne, QR code, jours fériés et fermetures exceptionnelles. |
| US-05 | Gérer les formules d’abonnement | Must | REQ-F-19 à REQ-F-21 | À préciser : calcul des dates de fin pour 3 et 12 mois (PO-07). |
| US-06 | Consulter les statistiques de fréquentation | Should | REQ-F-23, REQ-F-25 | Périodes et formats de restitution non précisés. |
| US-07 | Consulter le taux mensuel de renouvellement | Should | REQ-F-24, REQ-F-25 | Formule définie ; conséquences d’un paiement tardif à préciser (PO-08). |
| US-08 | Signaler un prêt de carte | Should | REQ-F-14 | Méthode de détection non précisée. |
| US-09 | Prononcer ou lever une exclusion | Should | REQ-F-15 à REQ-F-17 | Règles principales définies ; modalités de levée anticipée à préciser. |
| US-10 | Autoriser une entrée exceptionnelle | Should | REQ-F-18 | Portée de l’exception à préciser (PO-03). |
| US-11 | Enregistrer le paiement du renouvellement | Must | REQ-F-03, REQ-F-04 | Paiement à l’accueil confirmé ; cas tardif à préciser (PO-08). |
| US-12 | Consulter les statistiques horaires en tant que coach | Could | REQ-F-26 | Indicateur défini ; période et présentation non précisées. |
| US-13 | Importer les données des adhérents existants | Must | REQ-F-22 | Format du tableur et contrôles d’import à préciser (PO-05). |

## Définition de « prêt »

Une User Story pourra être considérée comme prête pour sa réalisation lorsque :
- son objectif et son acteur sont compris ;
- ses exigences et règles métier sont identifiées ;
- ses critères d’acceptation sont vérifiables ;
- les points ouverts qui empêchent sa réalisation sont clarifiés.

## Remarques de traçabilité et de périmètre

- Les identifiants REQ-F utilisés dans ce backlog correspondent au document d’exigences fourni.
- Les priorités Must / Should / Could sont proposées par l’équipe et doivent être validées collectivement.
- Les cours collectifs, les plannings et la réservation de séances ne font pas partie de la première version.
- Le QR code sur téléphone reste à décider : il ne doit pas être considéré comme une fonctionnalité confirmée.
- Les mineurs ne possèdent pas de compte dans l’application selon les réponses du client.
- Le paiement du renouvellement est effectué à l’accueil, et non en ligne.

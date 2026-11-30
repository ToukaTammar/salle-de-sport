# Exigences du projet — Salle de sport : abonnements et accès

## 1. Introduction et contexte

### 1.1 Présentation du projet

Le projet consiste à concevoir une application de gestion des abonnements et de contrôle des accès d'une salle de sport.

L'application doit faciliter la gestion des adhérents et de leurs abonnements, contrôler les entrées selon les règles définies par le client et permettre le suivi de la fréquentation de la salle.

### 1.2 Objectifs du système

Les principaux objectifs sont :

- Permettre aux adhérents de consulter leur abonnement et de demander son renouvellement en ligne.
- Faciliter le contrôle des accès par les agents d'accueil.
- Appliquer les règles d'accès selon la formule et la validité de l'abonnement.
- Gérer les suspensions et les exclusions des adhérents.
- Permettre au gérant de gérer les formules et de suivre la fréquentation.
- Fournir des indicateurs sur les entrées et les renouvellements.

### 1.3 Contexte organisationnel

D'après les informations communiquées par le client, la salle compte environ 400 adhérents et dispose du personnel suivant :

- 2 agents d'accueil ;
- 3 coachs ;
- 1 gérant.

## 2. Acteurs du système

### 2.1 Adhérent majeur

L'adhérent majeur peut :

- Consulter les informations de son abonnement.
- Demander le renouvellement de son abonnement en ligne.

### 2.2 Agent d'accueil

L'agent d'accueil peut :

- Scanner la carte de l'adhérent lors de son entrée.
- Consulter la décision d'accès et le motif d'un éventuel refus.
- Encaisser le paiement d'un renouvellement à la réception.
- Enregistrer une suspension d'abonnement.
- Signaler au gérant un cas de prêt de carte.

L'agent d'accueil ne peut pas forcer l'acceptation d'une entrée refusée.

### 2.3 Gérant

Le gérant peut :

- Créer et gérer les formules d'abonnement.
- Modifier le prix des formules pour les nouveaux abonnements.
- Retirer une formule de la vente.
- Prononcer ou lever une exclusion d'adhérent.
- Autoriser une entrée exceptionnelle en indiquant un motif.
- Consulter toutes les statistiques disponibles dans le système, notamment les statistiques de fréquentation et de renouvellement.

### 2.4 Coach

Le coach peut consulter les statistiques du nombre d'entrées acceptées par heure.

### 2.5 Adhérents mineurs

Selon les réponses du client, seuls les adhérents majeurs possèdent un compte dans l'application. Les mineurs sont inscrits par leur parent en dehors de l'application pour le moment.

## 3. Exigences fonctionnelles (REQ-F)

Les exigences fonctionnelles décrivent les services que l'application doit fournir aux différents acteurs. Elles sont établies à partir des réponses du client contenues dans `responses.md`.

| ID | Exigence | Source |
|---|---|---|
| REQ-F-01 | Le système doit permettre à un adhérent majeur de consulter les informations de son abonnement. | Réponse 1 |
| REQ-F-02 | Le système doit permettre à un adhérent de demander le renouvellement de son abonnement en ligne. | Réponse 2 |
| REQ-F-03 | Le système doit permettre à l'agent d'accueil d'enregistrer le paiement du renouvellement à la réception. | Réponse 2 |
| REQ-F-04 | Le système doit fixer le début du nouvel abonnement au lendemain de la date de fin de l'abonnement précédent. | Réponse 2 |
| REQ-F-05 | Le système doit permettre à l'agent d'accueil de scanner la carte de l'adhérent à chaque entrée. | Réponses 2 et 6 |
| REQ-F-06 | Le système doit afficher si l'entrée est acceptée ou refusée et indiquer le motif en cas de refus. | Réponse 2 |
| REQ-F-07 | Le système doit vérifier la validité de l'abonnement en tenant compte des dates de validité, des suspensions, des exclusions et des règles de la formule. | Réponses 3, 4, 5, 9 et 10 |
| REQ-F-08 | Le système doit appliquer les horaires d'accès correspondant à la formule de l'adhérent. | Réponse 5 |
| REQ-F-09 | Pour la formule Essentiel, le système doit autoriser au maximum une entrée acceptée par jour, entre 06 h et 16 h, en tenant compte de l'heure limite de dernière entrée. | Réponses 5 et 13 |
| REQ-F-10 | Pour la formule Liberté, le système doit autoriser un nombre illimité d'entrées entre 06 h et 23 h, en tenant compte de l'heure limite de dernière entrée. | Réponses 5 et 13 |
| REQ-F-28 | Le système doit appliquer les jours d'ouverture de la salle, du lundi au samedi. | Réponse 5 |
| REQ-F-11 | Le système doit autoriser l'accès pendant les trois jours suivant la fin de l'abonnement lorsqu'un renouvellement a été demandé en ligne, tout en appliquant les horaires et limites de la formule. | Réponse 9 |
| REQ-F-12 | Le système doit permettre à l'agent d'accueil d'enregistrer une suspension d'abonnement d'une durée comprise entre 7 et 30 jours, une seule fois par abonnement. | Réponses 3 et 11 |
| REQ-F-13 | Le système doit interdire l'accès pendant une suspension et prolonger la date de fin de l'abonnement de la durée de cette suspension. | Réponse 3 |
| REQ-F-14 | Le système doit permettre à l'agent d'accueil de signaler au gérant un cas de prêt de carte. | Réponses 10 et 11 |
| REQ-F-15 | Le système doit permettre au gérant de prononcer une exclusion de 15 jours lorsqu'un prêt de carte est constaté. | Réponses 10 et 11 |
| REQ-F-16 | Le système doit permettre au gérant de lever une exclusion. | Réponse 11 |
| REQ-F-17 | Le système doit empêcher le début d'une suspension pendant une période d'exclusion. | Réponse 10 |
| REQ-F-18 | Le système doit permettre au gérant d'autoriser une entrée exceptionnelle en indiquant un motif. | Réponse 11 |
| REQ-F-19 | Le système doit permettre au gérant de créer une formule d'abonnement. | Réponse 6 |
| REQ-F-20 | Le système doit permettre au gérant de modifier le prix d'une formule pour les nouveaux abonnements. | Réponse 6 |
| REQ-F-21 | Le système doit permettre au gérant de retirer une formule de la vente. Une formule associée à des adhérents ne doit pas être supprimée. | Réponse 6 |
| REQ-F-22 | Le système doit permettre d'importer depuis un fichier tableur les adhérents, leurs formules et leurs dates d'abonnement actuelles. | Réponse 8 |
| REQ-F-23 | Le système doit fournir le nombre d'entrées acceptées pour chaque heure de chaque journée. | Réponse 12 |
| REQ-F-24 | Le système doit calculer le taux mensuel de renouvellement selon la définition donnée par le client. | Réponse 12 |
| REQ-F-25 | Le système doit permettre au gérant de consulter les statistiques de fréquentation et de renouvellement. | Réponse 12 |
| REQ-F-26 | Le système doit permettre aux coachs de consulter les statistiques du nombre d'entrées acceptées par heure. | Réponse 12 |
| REQ-F-27 | Le système doit enregistrer chaque tentative d'entrée, qu'elle soit acceptée ou refusée. | Réponse 6 |

## 4. Exigences non fonctionnelles (REQ-NF)

Les exigences non fonctionnelles concernent les qualités attendues du système.

| ID | Exigence | Source | État |
|---|---|---|---|
| REQ-NF-01 | L'application doit être moderne et agréable à utiliser. | Demande initiale du client, S10 | Besoin exprimé, mais non mesurable en l'état. |

### 4.1 Limites des exigences non fonctionnelles

Le client souhaite une application moderne et agréable. Cependant, ces termes sont subjectifs et ne permettent pas de vérifier objectivement si l'exigence est satisfaite.

Des précisions sont nécessaires concernant l'ergonomie, les exemples d'interfaces attendues, les temps de réalisation des opérations et les critères d'accessibilité.

Aucune exigence précise de performance, de disponibilité, de sécurité technique ou de compatibilité avec un appareil particulier n'a été confirmée par le client. Ces caractéristiques ne sont donc pas considérées comme des exigences validées à ce stade.

## 5. Règles métier (RM)

Les règles métier définissent les contraintes de fonctionnement que l'application doit respecter.

| ID | Règle métier | Source |
|---|---|---|
| RM-01 | Seuls les adhérents majeurs disposent d'un compte dans l'application. Les mineurs sont inscrits par leur parent en dehors de l'application. | Réponse 1 |
| RM-02 | La salle est ouverte du lundi au samedi. | Réponse 5 |
| RM-03 | La formule Essentiel autorise l'accès de 06 h à 16 h, avec une seule entrée acceptée par jour. | Réponse 5 |
| RM-04 | La formule Liberté autorise l'accès de 06 h à 23 h, sans limite du nombre d'entrées. | Réponse 5 |
| RM-05 | Les formules proposées ont une durée de 1, 3 ou 12 mois. | Réponse 5 |
| RM-06 | Pour un abonnement d'un mois commençant le 15 mars, la date de fin est le 14 avril inclus. La règle générale est de terminer la veille du même jour du mois suivant. Si ce jour n'existe pas, la date de fin correspond au dernier jour du mois suivant. | Réponse 5 |
| RM-07 | La période de validité de l'abonnement inclut sa date de début et sa date de fin, sauf pendant une suspension. | Réponse 4 |
| RM-08 | La dernière entrée est autorisée au plus tard 30 minutes avant la fin des horaires d'accès de la formule. La dernière entrée est donc à 15 h 30 pour Essentiel et à 22 h 30 pour Liberté. | Réponse 13 |
| RM-09 | Une entrée refusée ne compte pas dans la limite d'une entrée quotidienne de la formule Essentiel. | Réponse 5 |
| RM-10 | Une suspension peut être effectuée une seule fois par abonnement et doit durer entre 7 et 30 jours. | Réponse 3 |
| RM-11 | Pendant une suspension, l'adhérent ne peut pas accéder à la salle. La date de fin de son abonnement est repoussée de la durée de la suspension. | Réponse 3 |
| RM-12 | Un adhérent dont l'abonnement est terminé peut encore accéder à la salle pendant les trois jours suivants s'il a demandé son renouvellement en ligne. Les autres règles de sa formule continuent de s'appliquer. | Réponse 9 |
| RM-13 | En cas de prêt de carte constaté, le gérant peut exclure l'adhérent pendant 15 jours. Pour une exclusion prononcée le 3 mars, l'accès redevient possible à partir du 18 mars. | Réponse 10 |
| RM-14 | Une exclusion ne prolonge pas la date de fin de l'abonnement. | Réponse 10 |
| RM-15 | Une suspension ne peut pas commencer pendant une période d'exclusion. | Réponse 10 |
| RM-16 | Seul le gérant peut prononcer ou lever une exclusion. | Réponse 11 |
| RM-17 | L'agent d'accueil ne peut pas forcer l'acceptation d'une entrée refusée. | Réponse 11 |
| RM-18 | Une formule associée à des adhérents ne peut pas être supprimée. Elle peut être retirée de la vente. | Réponse 6 |
| RM-19 | Une modification du prix d'une formule concerne les nouveaux abonnements. | Réponse 6 |
| RM-20 | Le taux mensuel de renouvellement correspond au nombre de renouvellements payés au plus tard trois jours après la date de fin de l'abonnement, divisé par le nombre d'abonnements se terminant pendant le mois considéré. | Réponse 12 |
| RM-21 | Les coachs peuvent consulter les statistiques horaires des entrées acceptées. Le gérant peut consulter toutes les statistiques disponibles dans le système. | Réponse 12 |
| RM-22 | Le paiement du renouvellement est effectué à la réception, même si la demande de renouvellement est faite en ligne. | Réponse 2 |
| RM-23 | L'application ne propose pas de fonctionnalité d'annulation en ligne d'un abonnement. | Réponse 3 |

### 5.1 Précisions sur le calcul des dates

Le client donne une règle détaillée pour les abonnements d'un mois, notamment lorsque le jour de début n'existe pas dans le mois suivant.

La même règle de calcul pour les abonnements de 3 et 12 mois devra être confirmée si nécessaire avant l'implémentation.

### 5.2 Précisions sur les statistiques

Le nombre d'entrées est calculé à partir des entrées acceptées, regroupées par heure et par journée.

Le taux mensuel de renouvellement est calculé à partir des abonnements qui se terminent pendant le mois concerné et des paiements de renouvellement effectués au plus tard trois jours après la date de fin.

## 6. Traçabilité des exigences

La traçabilité permet de relier les exigences aux besoins exprimés par le client.

| Besoin métier | Objectif | Exigences associées | Source |
|---|---|---|---|
| Consulter et renouveler les abonnements | Faciliter la gestion des abonnements par les adhérents | REQ-F-01 à REQ-F-04 | Réponses 1 et 2 |
| Contrôler les entrées à la salle | Empêcher les accès non autorisés et conserver l'historique des tentatives | REQ-F-05 à REQ-F-11 et REQ-F-27 à REQ-F-28 | Réponses 2, 4, 5, 6, 9 et 13 |
| Protéger les jours payés pendant une absence | Permettre la suspension d'un abonnement | REQ-F-12 et REQ-F-13 | Réponse 3 |
| Sanctionner le prêt de carte | Limiter l'utilisation frauduleuse des cartes | REQ-F-14 à REQ-F-18 | Réponses 10 et 11 |
| Gérer les formules | Permettre au gérant de gérer les offres d'abonnement | REQ-F-19 à REQ-F-21 | Réponse 6 |
| Reprendre les données existantes | Faciliter la mise en place de l'application | REQ-F-22 | Réponse 8 |
| Suivre la fréquentation et les renouvellements | Fournir des indicateurs au personnel autorisé | REQ-F-23 à REQ-F-26 | Réponse 12 |
| Proposer une application moderne et agréable | Améliorer l'expérience des utilisateurs | REQ-NF-01 | S10, demande initiale |

## 7. Points ouverts et éléments à confirmer (PO)

Les réponses du client ont permis de préciser une grande partie du fonctionnement. Certains éléments restent cependant à clarifier avant la conception détaillée.

| ID | Point ouvert | Pourquoi une précision est nécessaire |
|---|---|---|
| PO-01 | Le fonctionnement exact des comptes des adhérents majeurs et leur méthode d'authentification. | Le client précise que seuls les majeurs ont un compte, mais ne décrit pas la création ni la connexion à ce compte. |
| PO-02 | Le fonctionnement détaillé de l'inscription des nouveaux adhérents. | Les mineurs sont inscrits en dehors de l'application et les modalités d'inscription des majeurs ne sont pas entièrement précisées. |
| PO-03 | La portée exacte d'une autorisation d'entrée exceptionnelle par le gérant. | Le client autorise cette action avec un motif, mais ne précise pas quelles règles peuvent être exceptionnellement contournées. |
| PO-04 | Le fonctionnement de l'application en cas de panne ou d'indisponibilité du système. | Aucun comportement de secours n'a été défini. |
| PO-05 | Le format du fichier tableur et les modalités d'importation des données existantes. | Les données à importer sont identifiées, mais le format et les contrôles à effectuer ne sont pas précisés. |
| PO-06 | L'utilisation éventuelle d'un QR code sur le téléphone pour accéder à la salle. | Le client indique que cette possibilité reste à décider. |
| PO-07 | Le calcul des dates de fin pour les abonnements de 3 et 12 mois. | La règle détaillée donnée par le client concerne l'abonnement d'un mois. |
| PO-08 | Les modalités de renouvellement lorsque le paiement n'est pas effectué pendant le délai de trois jours. | Le client définit le délai de tolérance et le calcul du taux, mais ne décrit pas toutes les conséquences d'un paiement plus tardif. |
| PO-09 | Les critères concrets permettant d'évaluer une application « moderne et agréable ». | Ces qualités sont subjectives et doivent être précisées pour devenir vérifiables. |

### 7.1 Décisions confirmées et éléments non retenus

Les éléments suivants ont été clarifiés par le client :

- Le paiement du renouvellement est effectué à la réception.
- La demande de renouvellement peut être faite en ligne.
- La période de tolérance après la fin de l'abonnement est de trois jours si le renouvellement a été demandé en ligne.
- La dernière entrée est autorisée 30 minutes avant la fin des horaires de la formule.
- La suspension dure entre 7 et 30 jours et ne peut être utilisée qu'une fois par abonnement.
- Le prêt de carte constaté peut entraîner une exclusion de 15 jours décidée par le gérant.

Les éléments suivants ne font pas partie de la première version ou restent indécis :

- Les cours collectifs avec réservation ne sont pas inclus dans la première version.
- L'accès par QR code sur téléphone reste à décider.
- L'annulation en ligne d'un abonnement n'est pas proposée.

## 8. Évolution des exigences par rapport au TP1

Le TP1 contenait des exigences initiales qui étaient parfois générales ou ambiguës. Les réponses du client ont permis de les préciser.

| Exigence initiale du TP1 | Évolution après les réponses du client |
|---|---|
| REQ-F-01 : consulter son abonnement | Confirmée et précisée pour les adhérents majeurs. |
| REQ-F-02 : renouveler son abonnement | Précisée : demande en ligne et paiement à la réception. |
| REQ-F-03 : refuser l'accès si l'abonnement n'est pas valable | Précisée avec les dates, les formules, les suspensions, les exclusions et le délai de tolérance. |
| REQ-F-04 : suivre la fréquentation | Précisée avec le nombre d'entrées acceptées par heure et par jour ainsi que le taux mensuel de renouvellement. |
| REQ-F-05 : gérer les formules | Précisée : créer une formule, modifier son prix pour les nouveaux abonnements et la retirer de la vente sans supprimer une formule utilisée. |
| REQ-F-06 : protéger les jours payés pendant un voyage | Précisée par une suspension unique de 7 à 30 jours, qui prolonge la date de fin de l'abonnement. |
| REQ-F-07 : autoriser un bon client dont l'abonnement vient de finir | Précisée par une tolérance de trois jours après la fin de l'abonnement si le renouvellement a été demandé en ligne. |
| REQ-F-08 : sanctionner le prêt de carte | Précisée par une exclusion de 15 jours décidée par le gérant. |
| REQ-NF-01 et REQ-NF-02 : application moderne et agréable | Le besoin reste exprimé, mais nécessite des critères mesurables. |

### 8.1 Conclusion

Les réponses du client ont permis de transformer plusieurs besoins initiaux en exigences plus précises et vérifiables.

Les règles relatives aux formules, aux horaires d'accès, aux suspensions, aux exclusions, aux renouvellements et aux statistiques sont maintenant documentées.

Les points ouverts identifiés devront être clarifiés avec le client avant de prendre des décisions de conception qui pourraient modifier le fonctionnement attendu de l'application.
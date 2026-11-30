# Référentiel et périmètre — Sujet 5 « Salle de sport : abonnements et accès »

*Partie 2 du TP1 (Q5, Q6).*

## 0. Référentiel de la demande client

Pour assurer la traçabilité, chaque phrase de la demande initiale est numérotée. Les réponses complémentaires du client permettent de préciser les besoins, de confirmer certaines règles et de résoudre plusieurs points ouverts.

| N° | Phrase de la demande |
|----|----------------------|
| S0 | Contexte : salle de sport de quartier, environ 400 adhérents, 2 agents d'accueil, 3 coachs et un gérant. |
| S1 | « Notre salle de sport veut moderniser sa gestion avec une application. » |
| S2 | « Les adhérents doivent pouvoir consulter leur abonnement et le renouveler, et ceux qui partent en voyage ne veulent pas perdre les jours payés. » |
| S3 | « À l'accueil, le système doit contrôler l'accès des adhérents. » |
| S4 | « Le gérant veut gérer les formules d'abonnement et suivre la fréquentation de la salle. » |
| S5 | « Un adhérent ne doit pas pouvoir entrer si son abonnement n'est pas valable. » |
| S6 | « Il ne faut pas non plus bloquer à la porte un bon client dont l'abonnement vient de finir. » |
| S7 | « Certains adhérents prêtent leur carte à des amis : il faut les sanctionner. » |
| S8 | « Les coachs demandent qu'on arrête les entrées bien avant la fermeture, pour ranger la salle. » |
| S9 | « L'accueil, lui, voudrait laisser entrer les adhérents jusqu'à la dernière minute. » |
| S10 | « L'application doit être moderne et agréable. » |

---

## Périmètre

### Q5 — Tableau connu / inconnu après les réponses du client

| Élément | Catégorie | Source |
|---|---|---|
| Un adhérent adulte peut consulter son abonnement | Dans le périmètre | S2, réponse 1 |
| Un adhérent peut demander le renouvellement de son abonnement en ligne | Dans le périmètre | S2, réponse 2 |
| Le renouvellement est demandé en ligne et payé à l'accueil | Règle confirmée | Réponse 2 |
| Le nouvel abonnement commence le lendemain de la fin du précédent | Règle confirmée | Réponse 2 |
| Un adhérent peut suspendre son abonnement une fois par abonnement, pour une durée de 7 à 30 jours | Dans le périmètre | S2, réponse 3 |
| Pendant une suspension, l'adhérent ne peut pas entrer ; la date de fin est repoussée de la durée de suspension | Règle confirmée | Réponse 3 |
| L'accès est contrôlé à l'accueil par lecture de la carte de l'adhérent | Dans le périmètre | S3, réponse 2 |
| Le système accepte ou refuse chaque tentative d'entrée et indique le motif du refus | Dans le périmètre | S3, réponse 2 |
| La formule Essentiel autorise une entrée acceptée par jour, entre 06 h et 16 h | Règle confirmée | Réponse 5 |
| La formule Liberté autorise un nombre illimité d'entrées, entre 06 h et 23 h | Règle confirmée | Réponse 5 |
| La dernière entrée est autorisée au plus tard 30 minutes avant la fin des horaires de la formule | Règle confirmée | Réponse 13 |
| La salle est ouverte du lundi au samedi | Règle confirmée | Réponse 5 |
| Les abonnements ont une durée de 1, 3 ou 12 mois | Règle confirmée | Réponse 5 |
| Pour un abonnement d'un mois, la date de fin correspond à la veille du même jour du mois suivant ; si ce jour n'existe pas, le dernier jour du mois suivant est retenu | Règle confirmée | Réponse 5 |
| Le calcul précis des dates de fin pour les abonnements de 3 et 12 mois reste à préciser | Point ouvert | Réponse 5 |
| Le gérant peut créer une formule, modifier son prix pour les nouveaux abonnements et retirer une formule de la vente | Dans le périmètre | Réponse 6 |
| Une formule ayant déjà des adhérents ne peut pas être supprimée | Règle confirmée | Réponse 6 |
| Un adhérent peut entrer pendant les 3 jours suivant la fin de son abonnement s'il a demandé son renouvellement en ligne | Règle confirmée | Réponse 9 |
| Les règles horaires et les limites d'entrée de la formule continuent de s'appliquer pendant ces 3 jours | Règle confirmée | Réponse 9 |
| Le prêt de carte entraîne une exclusion de 15 jours décidée par le gérant | Règle confirmée | Réponse 10 |
| Après une exclusion de 15 jours, l'accès redevient possible à partir du jour suivant la période d'exclusion | Règle confirmée | Réponse 10 |
| L'exclusion ne repousse pas la date de fin de l'abonnement | Règle confirmée | Réponse 10 |
| Une suspension ne peut pas commencer pendant une exclusion | Règle confirmée | Réponse 10 |
| L'agent d'accueil peut signaler un prêt de carte, mais seul le gérant peut imposer ou lever une exclusion | Règle confirmée | Réponse 11 |
| Le gérant peut autoriser une entrée exceptionnelle en indiquant un motif | Dans le périmètre | Réponse 11 |
| L'agent d'accueil ne peut pas forcer une entrée refusée | Règle confirmée | Réponse 11 |
| Le gérant suit le nombre d'entrées acceptées par heure et par jour | Dans le périmètre | Réponse 12 |
| Le taux mensuel de renouvellement est calculé à partir des abonnements dont le renouvellement est payé au plus tard 3 jours après la date de fin | Règle confirmée | Réponse 12 |
| Le gérant consulte toutes les statistiques ; les coachs consultent les entrées par heure | Dans le périmètre | Réponse 12 |
| Les adhérents, leurs formules et leurs dates d'abonnement en cours sont importés depuis un tableur | Dans le périmètre | Réponse 8 |
| Seuls les adhérents adultes possèdent un compte dans l'application | Règle confirmée | Réponse 1 |
| Les mineurs sont inscrits par leur parent en dehors de l'application pour le moment | Hors application | Réponse 1 |
| Le QR code sur téléphone comme moyen d'accès | À décider | Réponse 7 |
| La procédure de création des comptes adultes | Point ouvert | Réponse 1 |
| La procédure d'inscription des nouveaux adhérents adultes | Point ouvert | Réponses 1 et 8 |
| La procédure à suivre en cas de panne du système ou de coupure de courant | Point ouvert | Non précisé par le client |
| Les critères permettant de qualifier l'application de « moderne et agréable » | Point ouvert | S10 |
| Les droits détaillés de chaque rôle dans l'application | À préciser | Réponse 11 |
| Les règles applicables aux jours fériés et aux fermetures exceptionnelles | Point ouvert | Non précisé par le client |

### Hypothèses et précautions

Les éléments suivants ne doivent pas être présentés comme des exigences confirmées :

- Le QR code sur téléphone n'est pas une fonctionnalité décidée : le client a indiqué que cette possibilité reste à l'étude.
- Les mineurs ne possèdent pas de compte dans l'application pour le moment ; leur inscription est réalisée par leur parent en dehors de l'application.
- Les données existantes des adhérents, leurs formules et leurs dates d'abonnement en cours doivent être importées depuis un tableur. Le format du fichier et les modalités de vérification des données ne sont pas précisés.
- Le processus de création des comptes adultes et d'inscription des nouveaux adhérents reste à préciser.
- Le client n'a pas indiqué la procédure à appliquer en cas de panne du système.
- Les critères mesurables associés à une application « moderne et agréable » restent à définir.
- Les règles relatives aux jours fériés et aux fermetures exceptionnelles ne sont pas précisées.
- Le calcul des dates de fin des abonnements de 3 et 12 mois doit être confirmé.

### Q6 — Élément hors périmètre

**Proposition :** la gestion des cours collectifs, des plannings et de la réservation de séances avec les coachs.

**Justification :** le client a explicitement indiqué que les cours collectifs avec réservation ne font pas partie de la première version (réponse 14). Ils sont donc exclus du périmètre initial.

**Éléments classés en point ouvert plutôt qu'en hors périmètre :**

- Le QR code sur téléphone : le client n'a pas encore pris de décision (réponse 7).
- La procédure d'inscription des nouveaux adhérents adultes : elle n'est pas encore précisée.
- La procédure de création des comptes adultes : elle reste à définir.
- La procédure à suivre en cas de panne : le client n'a pas donné de consigne.
- Les critères mesurables de qualité de l'application : ils restent à définir.

Le paiement en ligne n'est pas retenu : le client a précisé que le renouvellement est demandé en ligne, mais payé à l'accueil (réponse 2).
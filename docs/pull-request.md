## Story
Fichier de la story : docs/stories/US-04-controler-acces.md

## Ce qui change
- Un test par exemple de US-04 : 17 exemples, deux tests chacun (règle et contrat)
- Un test par critère d'acceptation : 5 critères
- Les règles de US-04 dans le Service, dans l'ordre du diagramme (docs/modeles/sequence-US-04.md)
- La route POST /acces/controles (contrat dans docs/api/openapi.yaml)
- Le workflow GitHub Actions (.github/workflows/tests.yml)

## Definition of Done
- [x] Chaque exemple et chaque critère d'acceptation de la story a son test.
- [x] Tous les tests passent : `pytest` en local, et la coche verte sur GitHub.
- [x] Chaque exemple refusé renvoie le code HTTP de la story (403) et un message qui cite la règle.
- [x] Les vérifications suivent l'ordre du diagramme de séquence.
- [x] Les critères d'acceptation testés sont cochés dans le fichier de la story.

## Hypothèses à valider avec le client
- Entrée refusée : code 403 ; entrée acceptée : 201 ; adhérent inconnu : 404.
- Avant l'ouverture de la plage : RM-03 (Essentiel) ou RM-04 (Liberté) ; après la dernière entrée : RM-08.
- Tolérance de 3 jours incluse (le 3e jour est accepté).
- PO-04 (panne), QR code et jours fériés : hors périmètre.

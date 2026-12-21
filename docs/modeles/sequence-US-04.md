# Diagramme de séquence — US-04 Contrôler l'accès

L'ordre des vérifications dans `app/service.py` suit ce diagramme.

```mermaid
sequenceDiagram
    actor Agent as Agent d'accueil
    participant API as API (POST /acces/controles)
    participant S as Service
    participant D as Dépôt

    Agent->>API: scanner la carte (adhérent, date, heure)
    API->>S: controler_acces()
    S->>D: lire l'adhérent
    alt adhérent inconnu
        S-->>API: AdherentInconnu
        API-->>Agent: 404
    end
    S->>S: 1. jour d'ouverture ? (RM-02)
    S->>S: 2. exclusion ? (RM-13)
    S->>S: 3. suspension ? (RM-11)
    S->>S: 4. validité + tolérance 3 jours ? (RM-07, RM-12)
    S->>S: 5. horaire de la formule ? (RM-03, RM-04, RM-08)
    S->>D: 6. entrées acceptées ce jour ? (RM-03, RM-09)
    S->>D: enregistrer la tentative (REQ-F-27)
    S-->>API: Décision
    alt acceptée
        API-->>Agent: 201 « Entrée acceptée »
    else refusée
        API-->>Agent: 403 « Entrée refusée » + motif (aucun moyen de forcer, RM-17)
    end
```

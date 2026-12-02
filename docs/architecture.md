# Architecture cible — netcli

Diagramme **cible**, non implémenté.

```mermaid
flowchart LR
  A[netcli] --> B[Adaptateur d'accès]
  B --> C[Équipement réseau]
  A --> D[Moteur d'audit]
  A --> E[Export horodaté]
  E --> F[Comparaison de versions]
```

## Rôles

| Composant | Rôle | État |
| --- | --- | --- |
| Adaptateur d'accès | parle au protocole de l'équipement | non implémenté |
| Moteur d'audit | applique les règles à une configuration | non implémenté |
| Export | écrit un fichier daté et lisible | non implémenté |
| Comparaison | montre l'écart entre deux exports | non implémenté |

## Contrainte principale

Aucune commande ne doit modifier un équipement sans que l'effet exact soit affiché avant.

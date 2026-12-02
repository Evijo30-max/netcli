# Choix techniques — netcli

Choix **pressentis**, non validés.

## Python

- Bonne prise en main pour du parsing de configuration texte.
- Écosystème SSH et NETCONF disponible.

À vérifier : distribution du binaire ou de l'environnement sur les postes d'administration.

## CLI à sous-commandes

- `audit`, `export`, `diff` : chaque sous-commande fait une chose.
- Sortie lisible par défaut, option machine pour l'automatisation.

## Règles d'audit en fichiers

- Une règle = un identifiant, une description, une vérification.
- Permet d'ajouter des règles sans modifier le cœur de l'outil.

## Écarté pour l'instant

- Application automatique des changements : risque trop élevé sans garde-fou validé.

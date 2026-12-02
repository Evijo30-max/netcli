# netcli

![statut](https://img.shields.io/badge/statut-en_conception-f59e0b)

> **Projet en conception.** La commande n'existe pas encore : le dépôt contient le cadrage et un squelette Python.

## Objectif

Automatiser les tâches répétitives d'administration réseau depuis un terminal : auditer une configuration, la sauvegarder, et la redéployer de façon contrôlée.

## Périmètre prévu (v0)

- auditer une configuration d'équipement selon une liste de règles ;
- exporter la configuration courante dans un fichier daté ;
- comparer deux versions d'une même configuration.

Hors périmètre : application automatique en production, interface web, inventaire complet.

## Ce qui existe aujourd'hui

- [x] cadrage et architecture cible dans `docs/`
- [ ] connexion aux équipements
- [ ] commandes d'audit
- [ ] export de configuration
- [ ] comparaison de versions

Le module `src/netcli/` ne contient que des signatures qui lèvent `NotImplementedError`.

## Stack envisagée

Python avec une bibliothèque de ligne de commande. Le protocole d'accès aux équipements (SSH, NETCONF, API) n'est pas arrêté.

## Documentation

| Fichier | Contenu |
| --- | --- |
| `docs/specifications.md` | objectif, périmètre, questions ouvertes |
| `docs/architecture.md` | architecture cible (diagramme) |
| `docs/choix-techniques.md` | options envisagées et points à trancher |
| `docs/roadmap.md` | étapes prévues |
| `docs/plan-de-tests.md` | stratégie de test prévue |
| `CONTRIBUTING.md` | comment contribuer |

## Licence

Aucune licence n'est encore choisie.

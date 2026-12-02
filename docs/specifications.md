# Spécifications — netcli

## Problème visé

Auditer et sauvegarder la configuration de plusieurs équipements se fait souvent à la main, sans trace ni comparaison. netcli vise des commandes courtes, lisibles dans un terminal, dont la sortie peut être archivée.

## Objectifs de la v0

1. Lire la configuration courante d'un équipement.
2. L'écrire dans un fichier horodaté.
3. Auditer cette configuration contre une liste de règles.
4. Comparer deux exports.

## Non-objectifs (v0)

- appliquer une configuration sans validation humaine ;
- découvrir l'inventaire du réseau ;
- fournir une interface graphique.

## Questions ouvertes

- Quels protocoles d'accès couvrir en premier (SSH, NETCONF, API constructeur) ?
- Comment stocker les identifiants sans les écrire dans un fichier de configuration ?
- Le format d'audit doit-il être propre à l'outil ou réutiliser un format existant ?
- Jusqu'où va la comparaison : ligne à ligne, par bloc, sémantique ?

Ces points restent ouverts.

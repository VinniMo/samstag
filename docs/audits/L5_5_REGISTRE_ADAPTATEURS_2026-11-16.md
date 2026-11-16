# L5.5 — registre explicite des adaptateurs

**Date :** 16 novembre 2026

**Périmètre :** dispatch des sources configurées vers les familles de lecteurs.

**Hors périmètre :** modification d’un parseur, règle éditoriale, schéma SQLite, nouvelle source, collecte réelle et production.

## Changement

La chaîne séquentielle qui appelait jusqu’à cinq familles pour chaque page a été remplacée par `samstag/collection/adapters/registry.py`. Le registre associe 29 identifiants de sources activées à une seule famille :

| Famille | Sources enregistrées |
|---|---:|
| programmes de lieux | 12 |
| salles | 6 |
| programmes complémentaires | 5 |
| bars | 4 |
| widgets Hango | 2 |

Les dix autres canaux configurés gardent leur comportement : lecteurs génériques JSON-LD/détails/HTML, diagnostic `unsupported`, ou canal désactivé. Lausanne Tourisme continue son parcours générique de fiches détaillées et appelle son parseur nommé au niveau de chaque fiche.

La résolution de la fonction se fait au moment de l’appel. Les remplacements ciblés des tests et l’instrumentation restent donc possibles sans capturer une ancienne fonction dans le registre.

## Vérifications

- le test du registre fixe les 29 associations attendues ;
- chaque identifiant enregistré existe dans `data/sources.json` et est activé ;
- une source non enregistrée utilise les lecteurs génériques ;
- la résolution dynamique est contrôlée avec une fonction remplacée ;
- 38 tests ciblés registre, scraper et pipeline réussissent ;
- `make check` réussit avec 165 tests, registres JSON et JavaScript valides.

La passe réseau L6.1 immédiatement antérieure a fourni la référence fonctionnelle, mais les sites n’ont pas été relancés pour ce lot. Aucun changement de sortie publique n’est revendiqué au-delà de l’équivalence couverte par les fixtures.

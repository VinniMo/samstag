# L5.6 — migrations SQLite versionnées

**Date :** 16 novembre 2026

**Périmètre :** versionnement du schéma, migration atomique, inspection opérateur et retour arrière isolé.

**Hors périmètre :** nouvelle donnée métier, purge des retours, migration de production et accès VPS.

## Implémentation

`samstag/storage/migrations.py` décrit cinq versions ordonnées :

1. événements historiques et journal de collecte ;
2. éléments, observations, verrou et présence des sources ;
3. rapprochements de doublons ;
4. passes et diagnostics par source ;
5. boîte de retours et son index.

`PRAGMA user_version` enregistre la version. Toutes les versions en attente s’appliquent dans une unique transaction `BEGIN IMMEDIATE`. Une erreur annule les objets et la version du lot complet. Une base dont la version dépasse celle du code est refusée sans rétrogradation.

La boîte de retours utilise désormais la migration commune au lieu d’exécuter son propre schéma au démarrage web. Le schéma applicatif effectif reste identique ; sa création devient centralisée et traçable.

## Compatibilité et retour arrière

Les instructions `CREATE … IF NOT EXISTS` permettent :

- de créer une base neuve à la version 5 ;
- de compléter une base historique limitée aux événements ;
- d’adopter une base au schéma courant mais encore à `user_version=0` sans perdre ses lignes.

Le retour arrière n’essaie pas de défaire le schéma par SQL. Avant livraison, une sauvegarde SQLite cohérente est restaurée dans un fichier isolé. En cas d’échec, le code antérieur et cette sauvegarde préalable sont remis ensemble.

## Exercice sur la mesure L6.1

Une copie de `.artifacts/l6-coverage-2026-11-16.sqlite3` a été utilisée :

| Contrôle | Avant | Après migration | Copie restaurée |
|---|---:|---:|---:|
| `user_version` | 0 | 5 | 0 |
| `collection_items` | 947 | 947 | 947 |
| `collection_observations` | 958 | 958 | 958 |
| intégrité | `ok` | `ok` | `ok` |

La sauvegarde préalable mesure 3 850 240 octets et porte l’empreinte `daa5057862a7350b276415596061654c1d4b10d276202b7c8a561c5998890cfa`. La restauration isolée conserve cette taille, cette empreinte, les comptages et la version 0.

## Tests

- base neuve à la dernière version, schéma des retours inclus ;
- migration d’une base historique avec événement conservé, puis restauration pré-migration ;
- adoption idempotente d’un schéma courant non versionné avec retour conservé ;
- refus d’une version future ;
- rollback atomique d’une migration synthétique en erreur ;
- 43 tests ciblés stockage, sauvegarde, retours et pipeline ;
- `make check` avec 170 tests ;
- 17 E2E Chromium, dont enregistrement réel des retours sur base isolée.

Aucune base publique, aucun VPS et aucun service Render n’ont été modifiés.

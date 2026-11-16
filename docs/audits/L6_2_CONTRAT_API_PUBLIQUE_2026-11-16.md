# L6.2 — contrat API public allégé

**Date :** 16 novembre 2026

**Périmètre :** réponse `GET /api/events`, séparation des faits d'affichage et des données internes.

**Hors périmètre :** compression HTTP, cache, pagination, URL sociale et changement éditorial.

## Résultat

`samstag/web/public_api.py` applique une liste positive de champs d'affichage et ajoute `api_version: 1`. Les événements sans identifiant ou titre et les programmes référençant un événement absent sont refusés avant sérialisation.

Les preuves, sources, adaptateurs, clés de suivi, dates de contrôle, identifiants de lieu et drapeaux éditoriaux restent conservés en interne mais ne sortent plus par `/api/events`. L'interface reçoit un booléen `overnight` calculé côté serveur au lieu de recevoir `event_kind` et `end_at` pour refaire ce calcul.

Le contrat complet est documenté dans [API_PUBLIQUE.md](../API_PUBLIQUE.md).

## Mesure sur la fixture publique

Mesure en JSON compact, sans compression, sur les 368 événements de `e2e/fixtures/public-snapshot.json` :

| Forme | Octets |
|---|---:|
| Programme interne historique | 578 939 |
| Projection publique v1 | 337 377 |
| Économie | 241 562 (41,7 %) |

Cette mesure isole l'effet de la projection. L6.3 mesurera séparément la réponse HTTP réelle, la compression et le cache.

## Vérifications

- six tests dédiés : liste positive, non-divulgation, nuit dérivée, identité requise, références cohérentes et route versionnée ;
- tests ciblés du domaine, de la collecte et de l'API : 64 réussis avant la validation complète ;
- `make check` : registres et JavaScript valides, 184 tests Python réussis ;
- `make e2e` : 85 parcours réussis sur Chromium, Firefox, WebKit et leurs profils mobiles, avec 355 événements dans la base isolée.

Aucun appel aux sources, base publique, VPS, Render ou production n'a été modifié. La livraison reste séparée et soumise à autorisation explicite.

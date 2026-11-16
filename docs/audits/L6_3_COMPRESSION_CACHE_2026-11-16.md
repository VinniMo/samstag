# L6.3 — compression et cache HTTP

**Date :** 16 novembre 2026

**Périmètre :** livraison HTTP de `GET /api/events` dans l'application Flask.

**Hors périmètre :** configuration Nginx, CDN, cache de page HTML, pagination et déploiement.

## Politique appliquée

`samstag/web/http_delivery.py` applique à la réponse publique :

- gzip niveau 6 si le client l'accepte et si le corps atteint 1 024 octets ;
- aucune compression si `gzip;q=0` ou pour une petite réponse ;
- `Vary: Accept-Encoding` ;
- un `ETag` propre à la représentation compressée ou non ;
- réponse conditionnelle `304` à `If-None-Match` ;
- `Cache-Control: public, max-age=60, stale-while-revalidate=300`.

La minute de cache frais reste très inférieure au cycle de collecte. La tolérance de cinq minutes est bornée et ne remplace pas la règle métier qui masque les événements non revérifiés après 24 heures. Les réponses de recherche sont naturellement séparées par leur URL.

## Mesure HTTP sur la fixture publique

Réponse Flask réelle contenant la projection v1 des 368 événements de la fixture :

| Représentation | Octets transférés |
|---|---:|
| Identité | 358 488 |
| gzip | 86 228 |
| Économie | 272 260 (75,9 %) |
| Revalidation `304` | 0 |

Le corps gzip décompressé est strictement égal au payload v1 d'origine. Cette mesure est locale et ne revendique pas la configuration actuelle de Nginx ou du site public.

## Vérifications

- cinq tests dédiés : identité, gzip, seuil, refus explicite et revalidation `304` ;
- 40 tests ciblés HTTP, contrat API et pipeline ;
- `make check` : registres et JavaScript valides, 189 tests Python réussis ;
- `make e2e` : 85 parcours réussis sur cinq profils avec négociation HTTP réelle et 355 événements isolés.

Aucun appel aux sources, Nginx, base publique, VPS, Render ou production n'a été modifié.

# L6.7 — directives robots et sitemap

**Date :** 16 novembre 2026  
**Portée :** locale uniquement ; aucune soumission à un moteur ni livraison.

## Résultat

- `/robots.txt` autorise l'indexation des pages publiques, demande de ne pas explorer `/api/` et indique l'URL absolue de `/sitemap.xml`.
- `/sitemap.xml` contient l'accueil puis une URL par identifiant renvoyé par `list_public_events()`.
- Les identifiants sont dédupliqués et triés afin de produire une réponse stable.
- La sérialisation XML échappe les caractères réservés.
- Les événements internes, candidats, exclus ou autrement non publics ne sont jamais lus par cette route.

## Vérifications

- deux tests ciblés des types de contenu, directives, URL absolues, déduplication, ordre, échappement et exclusion des données non publiques ;
- neuf tests ciblés L6.6–L6.7 réussis ;
- `make check` réussi : 198 tests Python, registres valides et syntaxe JavaScript valide.

## Limites

- Aucun robot ou moteur de recherche externe n'a été appelé.
- Le sitemap n'a pas été soumis et son URL publique réelle ne sera confirmée qu'après une livraison autorisée.
- Aucun changement de collecteur, base publique, VPS, Render ou production.

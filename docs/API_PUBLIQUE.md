# Contrat de l'API publique

## Version 1

`GET /api/events` renvoie `api_version: 1`. Une évolution compatible peut ajouter un champ facultatif. La suppression, le renommage ou le changement de sens d'un champ existant exige une nouvelle version.

La réponse contient :

- `today`, `weekend`, `moments` et `events` pour le programme ;
- `search`, `total` et `demo` pour le contexte de la réponse ;
- `rubrics` et `small_price_chf` pour les contrôles d'affichage existants ;
- `last_update` et `source_count` pour l'indication de fraîcheur générale.

Chaque entrée de `events` possède obligatoirement `id` et `title`. Les autres faits sont facultatifs lorsqu'ils ne sont pas connus : `date`, `time`, `end_date`, `location`, `address`, `category`, `subcategory`, `description`, `image`, `url`, `room`, `time_role`, `doors_time`, `availability`, `access_conditions`, `rubric`, `is_free`, `price_min`, `ongoing` et `undated`.

`overnight` est toujours présent. Il vaut `true` uniquement quand les données internes prouvent qu'une soirée de club se termine le lendemain matin. L'API n'expose pas l'horodatage technique utilisé pour ce calcul.

## Séparation des données internes

Les preuves sont conservées dans SQLite et restent disponibles pour le contrôle éditorial, le diagnostic et les rapprochements. Elles ne font pas partie de `/api/events`.

La projection publique exclut notamment :

- les URL de preuve et leur liste ;
- l'URL et l'identifiant interne de la source ;
- le nom de l'adaptateur et ses clés de suivi ;
- les dates de vérification et horodatages de normalisation ;
- les preuves d'adresse ou de commune ;
- les drapeaux de confirmation, conflits et états éditoriaux internes.

L'URL publique `url` reste la destination proposée par la fiche « Voir le site ». Elle est distincte des preuves et de la provenance conservées en interne.

## Cohérence

Avant sérialisation, le serveur vérifie que chaque identifiant référencé dans un jour du programme correspond à un événement projeté. Un événement sans identifiant ou sans titre ne satisfait pas le contrat.

Les routes de diagnostic (`/api/sources` et `/api/health`) ont une fonction opérationnelle différente et ne relèvent pas de ce contrat d'affichage.

## Livraison HTTP

Les réponses d'au moins 1 024 octets sont compressées en gzip lorsque le client l'accepte. `Vary: Accept-Encoding` sépare correctement les représentations en cache.

Chaque représentation possède son propre `ETag`. Une requête `If-None-Match` identique reçoit `304` sans retransmettre le programme. `Cache-Control` vaut `public, max-age=60, stale-while-revalidate=300` : fraîcheur directe d'une minute, puis tolérance bornée de cinq minutes pendant une revalidation. Les recherches restent séparées par leur URL et les petites réponses ne paient pas le coût de compression.

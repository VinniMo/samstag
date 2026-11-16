# L6.4 — rafraîchissement d'un onglet ancien

**Date :** 16 novembre 2026

**Périmètre :** actualisation de l'interface au retour sur un onglet déjà chargé.

**Hors périmètre :** collecte côté serveur, notifications, arrière-plan périodique et déploiement.

## Comportement

L'interface mémorise l'heure du dernier chargement réussi et de la dernière tentative. Lorsqu'un événement `visibilitychange` rend la page visible, elle recharge `/api/events` seulement si cinq minutes se sont écoulées. Le même contrôle s'applique au retour depuis le cache de navigation via `pageshow`.

Le rechargement est silencieux : le programme existant reste visible. En cas de panne, il n'est pas remplacé par un écran d'erreur et l'heure de tentative empêche une boucle à chaque changement de visibilité. L'erreur du tout premier chargement et le bouton explicite « Réessayer » conservent leur comportement.

Le seuil de cinq minutes est supérieur au cache HTTP frais de 60 secondes défini en L6.3. Le navigateur peut donc revalider avec l'`ETag` sans recharger inutilement le corps si le programme est inchangé.

## Vérifications

- scénario E2E ciblé Chromium : aucune requête avant le seuil, une seule après, programme conservé sur panne et nouvelle tentative immédiate bloquée ;
- syntaxe JavaScript valide ;
- `make check` : 189 tests Python réussis ;
- matrice complète : 90 E2E réussis sur Chromium, Firefox, WebKit et leurs profils mobiles.

Aucun appel aux sources, collecte, base publique, VPS, Render ou production n'a été modifié.

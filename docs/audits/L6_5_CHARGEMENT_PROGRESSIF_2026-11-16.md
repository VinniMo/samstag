# L6.5 — chargement progressif de « Plus tard »

**Date :** 16 novembre 2026

**Périmètre :** volume rendu dans le DOM pour la période « Plus tard ».

**Hors périmètre :** pagination serveur, réduction supplémentaire du payload API et déploiement.

## Mesure et comportement

La fixture publique contient 70 journées et 348 occurrences dans « Plus tard ». Les sept premières journées représentent 56 occurrences. L'interface rend désormais sept journées au départ, soit 84 % d'occurrences en moins dans le DOM initial de cette période, puis ajoute des blocs de sept.

Le bouton annonce le nombre exact de prochaines dates et transfère le focus clavier au titre du premier jour ajouté. Les compteurs d'onglets restent fondés sur tout le programme.

La recherche ne passe pas par cette fenêtre de rendu : elle parcourt toutes les périodes et toutes les journées. Le scénario vérifie qu'une recherche « Cat Power » ouvre toujours sa fiche après utilisation du chargement progressif.

## Vérifications

- scénario Chromium ciblé : 7 puis 14 journées, focus transféré et recherche globale ;
- syntaxe JavaScript valide ;
- `make check` : 189 tests Python réussis ;
- matrice complète : 95 E2E réussis sur Chromium, Firefox, WebKit et leurs profils mobiles.

Aucun appel aux sources, collecte, base publique, VPS, Render ou production n'a été modifié.

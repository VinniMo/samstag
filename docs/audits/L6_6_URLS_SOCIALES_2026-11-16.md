# L6.6 — URL événement et métadonnées sociales

**Date :** 16 novembre 2026  
**Portée :** locale uniquement, sans source réelle, VPS, Render ou production.

## Résultat

- Chaque sortie publique peut être servie par `/events/<id>`.
- Le titre, la description et l’image sociales viennent du contrat public ; aucune preuve interne ni donnée technique n’est exposée.
- La description se replie uniquement sur la date, l’heure et le lieu connus, puis sur un texte générique sans fait inventé. Elle est normalisée et limitée à 200 caractères.
- Une image n’est publiée dans les balises sociales que pour une URL HTTP(S).
- L’URL canonique, Open Graph et Twitter sont rendus côté serveur pour les robots qui n’exécutent pas JavaScript.
- Le partage natif et la copie utilisent la nouvelle URL ; les anciens liens `#e=` restent lisibles.
- Une sortie non publique renvoie 404. Si une actualisation retire une sortie déjà ouverte, la fiche est fermée et l’URL revient à l’accueil.

## Vérifications

- sept tests ciblés de métadonnées et de routes ;
- `make check` : 196 tests Python, registres et syntaxe JavaScript valides ;
- `make e2e` : 100 parcours réussis sur cinq profils et base isolée ;
- partage natif simulé, copie du lien, ouverture directe et titre Open Graph couverts par E2E.

## Limites

- Aucun robot social externe n’a été appelé ; l’apparence des aperçus dépend aussi de leurs caches.
- Aucun sitemap ou `robots.txt` dans ce lot : ils constituent L6.7.
- Aucun commit publié, aucune migration, collecte ou livraison de production.

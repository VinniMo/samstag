# Réorganisation R4 — stockage SQLite — 16 novembre 2026

La couche de persistance vit dans `samstag/storage/sqlite.py`. `db.py` reste un
relais vers le même objet module afin de préserver l'API historique et les
remplacements de `DB_PATH`. L'orchestrateur et le worker empaquetés utilisent
directement le nouveau chemin.

Les corps des 31 fonctions et classes sont identiques à la référence Git avant
déplacement. Le texte de `SCHEMA` et le catalogue SQLite produit sont également
identiques : 14 tables et index applicatifs, sans migration implicite.

Trente-cinq scénarios ciblés couvrent la base isolée, la publication, le
dédoublonnage réversible, le verrou, les erreurs partielles, les diagnostics,
les sauvegardes, les retours et la sécurité. `make check` réussit avec 161
tests, registres et JavaScript valides.

Aucune base réelle, collecte distante, interface, VPS, Render ou production
n'est modifiée. La prochaine étape est R5, séparation de l'application web.

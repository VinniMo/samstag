# Réorganisation R4 — règles de qualité — 16 novembre 2026

La validation conservative, l'identité d'occurrence et les règles de visibilité
publique vivent dans `samstag/domain/quality.py`. `collection_quality.py` reste
un relais vers le même état de module, afin de préserver imports, constantes et
remplacements de registres.

Vingt-neuf scénarios ciblés passent, dont le relais historique, les sources
officielles, les horaires artistiques et les exclusions. Les corps de toutes
les fonctions sont identiques à la référence Git avant déplacement.
`make check` réussit avec 160 tests, registres et JavaScript valides.

Aucune base, interface, collecte réelle, VPS, Render ou production n'est
modifiée. Suite R4 : stockage SQLite dans un lot séparé.

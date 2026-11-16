# Réorganisation R6 — finalisation locale

**Date :** 16 novembre 2026

**Périmètre :** chemins d’import, commandes locales, modèle de livraison Infomaniak et retrait des relais historiques.

**Hors périmètre :** collecte réelle, données de production, VPS, Render et livraison.

## Changements

- Configuration déplacée vers `samstag/config.py`, en conservant `events.db` à la racine comme chemin par défaut.
- CLI, rapport et santé déplacés dans `samstag/collection/`; familles d’adaptateurs restantes déplacées dans `samstag/collection/adapters/`.
- Données de démonstration déplacées dans `samstag/web/demo.py`.
- `make dev`, `make report`, `run_service.py`, la fixture E2E et le modèle de préparation Infomaniak utilisent les nouveaux points d’entrée empaquetés.
- Les anciens modules applicatifs de la racine ont été retirés après migration des imports. Les scripts d’exploitation utiles restent à la racine.
- Un test structurel interdit le retour des anciens points d’entrée et un test garantit que le chemin SQLite par défaut n’a pas changé pendant le déplacement de la configuration.

## Vérifications

- Recherche des anciens imports applicatifs : aucun consommateur Python restant.
- `make check` : registres valides, JavaScript valide et 162 tests Python réussis.
- `make report` : rapport local produit via `samstag.collection.cli`, sans collecte.
- Aides de `samstag.collection.cli` et `samstag.collection.worker` : réussies.
- `run_service.py --check-config` avec une base temporaire explicite : configuration valide et points d’entrée Gunicorn/worker empaquetés.
- `make dev` : démarrage sur `127.0.0.1:5000`; `/api/health` répond HTTP 200.
- `make e2e` : 85 parcours réussis sur Chromium, Firefox, WebKit et les deux profils mobiles.

## Limites et livraison

Les tests utilisent des fixtures synthétiques ou l’instantané E2E isolé. Aucun site source n’a été contacté et aucune base réelle n’a été ouverte. Le modèle Render, le VPS et la production n’ont pas été modifiés. Les lots R4 à R6 restent locaux tant que leur publication GitHub n’est pas explicitement autorisée ; R7 garde une autorisation de production séparée.

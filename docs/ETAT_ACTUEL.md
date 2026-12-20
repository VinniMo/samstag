# État actuel de Samstag

**Référence auditée le 20 décembre 2026 (GO 0).** Point d'entrée permanent. Voir [plan priorisé](PLAN_IMPLEMENTATION.md), [suivi](SUIVI_IMPLEMENTATION.md), [mandat](../AGENTS.md) et [passation](PASSATION_PROJET.md).

## Vérifié lors de GO 0

- Dépôt [VinniMo/samstag](https://github.com/VinniMo/samstag), main de départ `adc75f0fe9748f06b32c4dbab028580179107297` (PR #27, R4 agenda, 16 novembre), [CI verte](https://github.com/VinniMo/samstag/actions/runs/43836686022). 159 tests dans le dernier rapport historique ; pas de réexécution locale dans GO 0.
- Production de référence : Flask/Python, SQLite, VPS Infomaniak (architecture documentée). Version réellement déployée non recontrôlée : dernier commit VPS vérifié `b593dc6` le 2 novembre. Ne pas confondre main et production.
- [API publique de santé](https://samstagloz.ch/api/health) consultée en lecture seule le 20 décembre : état degraded ; 230 événements publics, 39 sources configurées dont 37 actives, 37/37 contrôlées ; 17 ok, 16 limited, 1 access_error (Lausanne Tourisme), 3 parse_error (MAD, CityClub, Oblò). Le MAD reste non automatique. Six canaux signalés needs_adapter (Le Montriond, Ta Cave, Café du Simplon, The Great Escape, Le Pavillon, La Bossette). Les limitations de couverture ne sont pas des pannes. 8 198 éléments en base ne sont pas 8 198 événements publics.
- Render : workspace confirmé, deux web services gratuits, samstag et lausanne-cultura, tous deux non suspendus, reliés à ce dépôt/main avec autoDeploy=commit et previews off. Dernier deploy live pour chacun : adc75f0 (16 novembre). Aucun accès secret, changement Render ou paiement. **Ne pas fusionner dans main tant que le déclenchement Render n'est pas résolu/autorisé.**
- PR ouvertes historiques #4, #5, #6, brouillons d'octobre ; ne pas fusionner sans comparaison et décision. Aucune automatisation ChatGPT Samstag active identifiée à ce contrôle. La CI est opérationnelle mais ne développe pas de code ; le worker de collecte tourne indépendamment (état public de passe observé). L'exécution autonome nécessite des sessions déclenchées et un accès GitHub effectif.

## Action suivante

**A1 — Audit qualité des événements en lecture seule.** Réutiliser la santé ci-dessus ; relever /api/events et /api/sources et mesurer dates, lieux, preuves, fraîcheur et doublons probables. Prioriser un lecteur en erreur, avec fixture et tests. Pas de relance de collecte. A0 (découplage Render) est bloquant pour toute fusion main, pas pour un audit ou une PR.

## Périmètre et architecture

Agenda des bars, clubs, concerts, spectacles et cinéma de Lausanne et environs immédiats, plusieurs semaines, diurne inclus selon décision actée. Instagram reporté ; Buzz Club, Satellite et bibliothèques exclus. Ne rien inventer. Préserver design et preuves. Flask et SQLite, Gunicorn/Nginx, collecte et sauvegarde via systemd documentées. Autre application VinniMo/lausanne-events / Vercel hors périmètre.

## Travaux historiques à préserver

L0–L3 réalisés avec environnement local/CI, diagnostics, qualité et dédoublonnage prudents (preuves conservées). L4 : sous-lot livré le 2 novembre avec sauvegarde et restauration isolée, 414 sorties alors ; correction des fausses alertes fusionnée par PR #14 (`3708ba5`), livraison et activation non vérifiées. Copie hors VPS non prouvée. L5 : R0–R3 et R4 agenda fusionnés, R4 qualité/stockage et suite restent à faire. L6.1 diurne testé localement, livraison et couverture réelle à vérifier. Voir les audits du [2 novembre](audits/L4_LIVRAISON_VPS_2026-11-02.md), [1er novembre](audits/AUDIT_2026-11-01.md) et le [plan de réorganisation](PLAN_REORGANISATION_CODE.md).

## Validation et limites

Python 3.12, make setup/check/e2e/report, CI checks + E2E Chromium sur base isolée. Aucun test live, SSH, collecte réelle, contrôle de sauvegarde distante, audit exhaustif des événements ou déploiement pendant GO 0. Les données publiques sont un instantané ; la couverture et la fraîcheur détaillées restent à auditer.

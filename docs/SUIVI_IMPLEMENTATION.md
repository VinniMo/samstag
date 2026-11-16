# Suivi d’implémentation Samstag

Ce fichier est le tableau de bord humain du [plan d’implémentation](PLAN_IMPLEMENTATION.md). Il doit rester court. Les détails techniques appartiennent aux PR, audits et documents de validation.

## État global

| Lot | Responsable | État | Prochaine action | Dernière preuve |
|---|---|---|---|---|
| L0 — Documentation | Codex | Terminé | Maintenir l’état actuel à chaque lot | Contrôle documentaire du 1er novembre 2026 |
| L1 — Développement et CI | Codex | Terminé | Maintenir les verrous et la CI | `make check` et 85 E2E réussis le 1er novembre 2026 |
| L2 — Diagnostics collecte | Codex | Terminé | Maintenir le tableau lors des évolutions de lecteurs | 114 tests et contrôle MAD ciblé du 2 novembre 2026 |
| L3 — Qualité et doublons | Codex | Terminé | Maintenir les règles et preuves lors des évolutions | Taco's contrôlé à la source et 119 tests le 2 novembre 2026 |
| L4 — Exploitation | Codex | En cours | Préparer séparément la livraison VPS de la correction fusionnée ; autorisation requise | PR no 14 fusionnée au commit `3708ba5` le 9 novembre 2026 |
| L5 — Architecture interne | Codex | Terminé localement ; R4–R7 non publiés | Publication GitHub et livraison R7 séparées après autorisation | Contrats aux trois frontières, 178 tests et 85 E2E le 16 novembre 2026 |
| L6 — Produit et performance | Codex | Terminé localement | Préparer une livraison séparée après autorisation | Contrat de tokens aligné, 200 tests et 5 E2E ciblés |

## En cours

- Le sous-lot applicatif est stable et les trois fausses alertes sont corrigées localement. La copie externe et l'activation des alertes restent séparées.

## Prêt à démarrer

- [x] Terminer R2 avec La Brèche et Oblò sur fixtures.
- [x] Extraire les lecteurs génériques et les outils de collecte R3.
- [x] Extraire les règles de programme dans `samstag/domain/agenda.py`.
- [x] Extraire les règles de qualité dans `samstag/domain/quality.py`.
- [x] Extraire le stockage dans `samstag/storage/sqlite.py` sans changer le schéma.
- [x] Séparer factory, routes, retours, WSGI, template et ressources dans le paquet.
- [x] Migrer les scripts, tests et modèle Infomaniak vers le paquet, puis retirer les relais racine R6.
- [x] Remplacer la chaîne de dispatch par un registre explicite des adaptateurs L5.5.
- [x] Versionner et tester les migrations SQLite transactionnelles L5.6 avec sauvegarde et restauration.
- [x] Valider les événements bruts, décisions qualité et occurrences publiques par des contrats immuables L5.7.

## Bloqué ou soumis à décision

- [ ] Toute modification du VPS reste soumise à une nouvelle autorisation explicite.
- Décision `L6.1` actée et terminée localement : code, tests et mesure réelle sur base isolée ; livraison de production à faire séparément.

## Terminé

- [x] `L0.1` Audit complet du site, de l’architecture, des collecteurs et du dossier local.
- [x] `L0.2` Plan d’implémentation, tableau de suivi et diagrammes Mermaid.
- [x] `L0.3` État courant unique créé.
- [x] `L0.4` Documents actifs révisés.
- [x] `L0.5` Documents anciens classés comme historiques.
- [x] `L0.6` Preuves présentes et absentes indexées.
- [x] `L1.1` à `L1.7` Environnement Python 3.12, commandes, verrous, E2E portable, CI et schémas JSON.
- [x] `L2.0` à `L2.7` Tableau de santé des 39 canaux, compteurs par passe, incidents séparés des limites et MAD sécurisé.
- [x] `L3.0` Plan détaillé, règles de sécurité et diagramme de décision préparés.
- [x] `L3.1`, `L3.2` et `L3.6` Fixture Mike D, détection par lieu/date/heure et rapport en lecture seule.
- [x] `L3.3` à `L3.5` Priorité officielle, cas ambigus séparés, preuves conservées et retour arrière.
- [x] `L3.7` Horaire 20:26 de Taco's confirmé dans la source officielle et conservé sans correction.
- [x] `L4.0` Plan d'exploitation, preuves attendues et points d'autorisation préparés sans accès VPS.
- [x] `L4.3` Route de collecte manuelle désactivée par défaut, limitée à POST et protégée par un secret dédié.
- [x] `L4.5`, `L4.6` et `L4.9` Restauration locale isolée, objectifs de reprise et journal de livraison préparés.
- [x] `L4.8` Politique d'accès et de conservation des retours définie ; migration de purge reportée.

## Journal

| Date | Changement | Vérifications | Limites |
|---|---|---|---|
| 2026-11-01 | Audit et planification initiale | 102 tests Python ; syntaxe JS ; lecture des API publiques | Pas de SSH, nouvelle campagne E2E, mobile complet ni restauration |
| 2026-11-01 | Lot L0 finalisé : état courant, index, exploitation et archives | Liens relatifs, statuts, JSON, cohérence documentaire et diff contrôlés | Aucun code ni service distant modifié |
| 2026-11-01 | Lot L1 finalisé : développement reproductible et CI | Installation neuve ; suite finale de 107 tests Python ; 85 E2E sur cinq profils ; schémas JSON ; syntaxe JS ; démarrage local | Workflow GitHub ajouté mais pas encore exécuté à distance |
| 2026-11-02 | Lot L2 finalisé : santé globale des collecteurs | 114 tests ; matrice synthétique des 37 actifs ; 39 canaux visibles ; deux contrôles ciblés MAD | Aucun autre site relancé, aucun déploiement |
| 2026-11-02 | Préparation L3 : séquence détection, décision et vérification | Lecture du dédoublonnage actuel et du cas Mike D ; plan et diagramme | Aucun code métier, aucune donnée et aucun site modifiés |
| 2026-11-02 | Première étape L3 : détection sans fusion | Mike D détecté ; base isolée inchangée ; 116 tests réussis | Le rapport signale des candidats mais ne décide encore aucun rapprochement |
| 2026-11-02 | Deuxième étape L3 : décisions conservatrices | Mike D réduit à une fiche officielle sur base isolée ; preuves et fiches d'origine conservées ; 118 tests | Aucun rapprochement appliqué aux données réelles ; Taco's reste à contrôler séparément |
| 2026-11-02 | Troisième étape et clôture L3 : contrôle Taco's | Trois occurrences à 20:26 confirmées dans la source officielle ; base isolée ; 119 tests | Aucun autre site contrôlé, aucune donnée réelle ni production modifiée |
| 2026-11-02 | Préparation L4 : reprise et exploitation | Risques, six étapes, preuves et autorisations séparées documentés | Aucun accès VPS, restauration réelle, alerte ou déploiement |
| 2026-11-02 | Étape A L4 : sécurité locale | Route manuelle refusée par défaut ; 122 tests réussis sans réseau réel | Code non livré sur le VPS ; session et cookie distants non contrôlés |
| 2026-11-02 | Étape B L4 : reprise locale | Sauvegarde/restauration fictives, intégrité, comptages, lecture et refus d'écrasement ; 125 tests | Aucune sauvegarde de production ni durée distante mesurée |
| 2026-11-02 | Étape C L4 : surveillance locale | Seuils de sources/sauvegardes, copie chiffrée et rétention des retours définis ; 129 tests | Aucun message envoyé, fournisseur ou compte privé configuré |
| 2026-11-02 | Contrôle final local L4 A–C | 129 tests, registres, syntaxe, secrets et différences contrôlés | Aucun accès VPS, transfert, alerte réelle ou déploiement |
| 2026-11-02 | Étape D L4 : constat VPS en lecture seule | Service et HTTPS sains ; session/cookie confirmés ; sauvegarde quotidienne intègre ; version `ed42492` identifiée par empreintes | Flask ancien derrière Nginx ; 24 sources automatiques ; pas de copie externe, restauration distante ni alerte reçue |
| 2026-11-02 | Préparation locale de l'étape E | Paquet complet issu de Git, 43 empreintes internes, simulation isolée et 131 tests réussis ; retour arrière documenté | Aucune livraison ; copie externe et destinataires d'alerte non configurés |
| 2026-11-02 | Livraison applicative de l'étape E | Sauvegarde restaurée, version `b593dc6`, 37/37 sources, 414 sorties, route protégée et dix minutes sans redémarrage | MAD en échec mais non automatique ; trois fausses alertes partielles à corriger ; aucune copie externe |
| 2026-11-02 | Correction locale des alertes partielles | Vidy, Lausanne Tourisme et Château ne sont plus « jamais réussis » après accès/analyse corrects ; erreurs réelles conservées ; 134 tests | Aucun VPS, message ou activation ; livraison et alerte reçue restent à faire |
| 2026-11-09 | Revue locale de la correction des alertes partielles | Diff contrôlé ; 7 tests ciblés et `make check` avec 134 tests, registres et JavaScript valides | Branche non publiée ; aucun VPS, message ou mécanisme d'alerte activé |
| 2026-11-09 | L5/R2 CityClub : lecteur extrait dans le paquet | Import historique identique ; champs et erreurs sur fixtures ; `make check` avec 136 tests | Aucun site réel, VPS, base ou comportement fonctionnel modifié |
| 2026-11-16 | L5.7 contrats de données et clôture locale L5 | Contrats défensifs aux frontières domaine/stockage/API ; `make check` avec 178 tests ; 85 E2E sur cinq profils | JSON public inchangé ; aucun site, base publique, VPS, Render ou production modifiés |
| 2026-11-16 | L6.2 contrat API publique v1 | Liste positive, preuves internes exclues, nuit dérivée ; 184 tests et 85 E2E | −41,7 % en JSON compact sur fixture ; compression HTTP non encore traitée |
| 2026-11-16 | L6.3 compression et cache HTTP | gzip négocié, `ETag`, `304`, cache 60 s ; 189 tests et 85 E2E | −75,9 % sur réponse fixture ; Nginx et production non modifiés |
| 2026-11-16 | L6.4 retour sur onglet ancien | Seuil 5 min, actualisation silencieuse, panne bornée ; 189 tests et 90 E2E | Aucun cycle périodique ni collecte déclenchée côté client |
| 2026-11-16 | L6.5 chargement progressif « Plus tard » | 7 journées par bloc, focus et recherche globale ; 189 tests et 95 E2E | −84 % d'occurrences dans le DOM initial de cette période |
| 2026-11-16 | L6.6 URL événement et métadonnées sociales | `/events/<id>`, partage, canonique, Open Graph/Twitter et retrait borné ; 196 tests et 100 E2E | Local uniquement ; pas de validation par un robot social réel ni de livraison |
| 2026-11-16 | L6.7 découverte par les robots | `robots.txt`, sitemap XML, déduplication et échappement ; 198 tests | Accueil et sorties publiques uniquement ; aucune soumission à un moteur ni livraison |
| 2026-11-16 | L6.8 accessibilité et adaptation | Annonces de recherche, `aria-busy`, cibles tactiles 44 px, image décorative et animations réduites ; 198 tests et 115 E2E | Score 16/20 → 18/20 ; dette de tokens réservée à L6.9 |
| 2026-11-16 | L6.9 contrat de tokens | `DESIGN.md` et CSS alignés sur 14 couleurs nommées ; 200 tests et 5 E2E ciblés | Valeurs visuelles inchangées ; aucune livraison, aucun accès distant |
| 2026-11-10 | L5/R2 Naftule–Boulimie : deux lecteurs et aides minimales extraits | Imports identiques ; six scénarios ciblés ; `make check` avec 139 tests | Aucun site réel, VPS, base ou comportement fonctionnel modifié |
| 2026-11-10 | L5/R2 Arsenic : lecteur JavaScript public extrait | Import identique ; trois scénarios ciblés ; `make check` avec 142 tests | Aucun site réel, VPS, base ou comportement fonctionnel modifié |
| 2026-11-10 | L5/R2 Grange–Pulloff : deux lecteurs extraits | Imports identiques ; sept scénarios ciblés ; `make check` avec 143 tests | Aucun site réel, VPS, base ou comportement fonctionnel modifié |
| 2026-11-10 | L5/R2 Folklor–MAD : deux parseurs extraits | Imports identiques ; quatre scénarios ciblés ; `make check` avec 144 tests | Orchestration MAD et production inchangées ; aucun appel réel |
| 2026-11-10 | L5/R2 JazzOnze+ : parseur et enrichissement extraits | Imports identiques ; cinq scénarios ciblés ; `make check` avec 145 tests | Aucun appel réel, VPS, base ou comportement modifié |
| 2026-11-10 | L5/R2 Docks–Romandie–D! : lecteurs et parcours de détails extraits | Imports identiques ; seize scénarios ciblés ; `make check` avec 147 tests | Aucun appel réel, VPS, base ou comportement modifié |
| 2026-11-10 | L5/R2 Jumeaux–Chorus–Bellevaux : trois lecteurs extraits | Imports identiques ; treize scénarios du bloc lecteurs ; `make check` avec 148 tests | Aucun appel réel, VPS, base ou comportement modifié |
| 2026-11-10 | L5/R2 bars–Hango : calendriers publics et widget extraits | Imports identiques ; douze scénarios ciblés ; `make check` avec 150 tests | Aucun appel réel, VPS, base ou comportement modifié |
| 2026-11-10 | L5/R2 agrégateurs : Lausanne Tourisme et L’Agenda extraits | Imports identiques ; quatre scénarios ciblés ; `make check` avec 152 tests | Aucun appel réel, VPS, base ou comportement modifié |
| 2026-11-16 | L5/R6 finalisation locale : points d’entrée empaquetés et relais racine retirés | `make check` avec 162 tests ; `make report` ; lancement HTTP et santé 200 ; 85 E2E | Branches locales non publiées ; aucun appel réel, VPS, Render ou production modifiés |
| 2026-11-16 | L5/R7 préparation locale : archive du commit R6 et retour arrière | 73 fichiers d’exécution, 74 empreintes vérifiées, smoke test de l’archive, sauvegarde/restauration SQLite identiques et lisibles | Aucune publication GitHub ni livraison ; contrôles publics et prochain cycle soumis à autorisation VPS |
| 2026-11-16 | L6.1 mesure réelle des événements diurnes sur base isolée | 37 sources contrôlées, 947 observations, 311 sorties publiables dont 67 diurnes ; cinq canaux contributeurs | Une passe ponctuelle, non exhaustive ; MAD en erreur de lecture, six sources sans adaptateur ; aucune production modifiée |
| 2026-11-16 | L5.5 registre explicite d’adaptateurs | 29 identifiants de sources reliés à cinq familles ; résolution dynamique ; `make check` avec 165 tests | Aucun site relancé, schéma, règle éditoriale, VPS ou Render modifiés |
| 2026-11-16 | L5.6 migrations SQLite versionnées | Cinq versions atomiques ; copie L6 migrée de 0 à 5 avec 947 éléments et 958 observations conservés ; restauration pré-migration valide ; 170 tests et 17 E2E | Aucune base réelle ni production migrée ; livraison exige sauvegarde et autorisation VPS |

## Modèle d’entrée de journal

Copier une ligne et remplir uniquement des faits vérifiés :

```text
| AAAA-MM-JJ | Tâches Lx.y ; résultat concret | Tests, mesures et preuves | Ce qui reste non vérifié |
```


- 1er novembre 2026 : événements diurnes ajoutés au périmètre et à L6.1 ; documentation seulement, aucun changement de collecte ou de production.

- 1er novembre 2026 : L6.1 implémenté localement ; 107 tests Python réussis, registres et syntaxe JS valides. Livraison et couverture réelle restent à faire.
- Validation finale du lot diurne : 17/17 E2E Chromium réussis sur fixture isolée ; rapport `/private/tmp/samstag-diurne-e2e/report/index.html`.

- 1er novembre 2026 : rangement documentaire et nettoyage local terminés ; guide SE_REPERER et fiche COLLECTEURS ajoutés, dix archives regroupées, caches régénérables supprimés. Aucun code applicatif déplacé.

- 1er novembre 2026 : plan détaillé L5 enregistré dans `PLAN_REORGANISATION_CODE.md` (R0–R7). Planification seulement ; prochaine action R0, prérequis L2–L4 conservés.

- 2 novembre 2026 : R0 et R1 terminés localement (référence propre `3f57d9b`, Vidy extrait, réexports conservés, 109 tests et comparaison avant/après identique). R2–R7 restent à faire ; aucun déploiement.

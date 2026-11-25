# Réception V1 — périmètre fixé et candidat local

23 novembre 2026. Étape 1 du [plan de clôture](PLAN_CLOTURE_V1.md), engagée après accord utilisateur pour avancer. Priorité confirmée : régularité, fiabilité et usage ; design conservé pendant la clôture. Aucune nouvelle collecte ni intervention distante pendant cette étape.

## Sources prioritaires

Ces 15 sources constituent la liste de réception, fixée avant la prochaine collecte. Les autres collecteurs restent configurés. Les chiffres ci-dessous proviennent exclusivement de la passe isolée du **16 novembre**, et ne sont ni des comptages publics actuels ni une preuve de couverture complète. « Publiées » est le compteur du diagnostic de source, pas un total de sorties uniques par lieu.

| Source | Identifiant | Publiées le 16/11 | Complétude déclarée | Point à contrôler |
|---|---|---:|---|---|
| [Les Docks](https://www.docks.ch/programme/) | `SRC_L001` | 18 | complete | Comparer les séances, dates, horaires, lieux et annulations au programme officiel. |
| [Le Romandie](https://www.leromandie.ch/programmation) | `SRC_L002` | 4 | complete | Concerts exclus par la restriction actuelle ClubNight ; mesurer cet écart explicitement. |
| [D! Club](https://dclub.ch/agenda/) | `SRC_L003` | 0 | unknown | Zéro observation : vérifier le programme officiel, sans conclure à un agenda vide. |
| [Folklor](https://www.folklor.club/events/) | `SRC_L005` | 6 | unknown | Comparer les séances, dates, horaires, lieux et annulations au programme officiel. |
| [Jumeaux Jazz Club](https://www.jumeaux.club/) | `SRC_L006` | 19 | unknown | Comparer les séances, dates, horaires, lieux et annulations au programme officiel. |
| [Taco’s Bar](https://tacos-bar.ch/events) | `SRC_B001` | 13 | unknown | Conserver les horaires atypiques explicitement publiés. |
| [L’Étoile Blanche](https://etoileblanche.ch/) | `SRC_B007` | 18 | complete | Ne publier que les événements qualifiés, pas les offres ou ouvertures. |
| [Théâtre Boulimie](https://theatreboulimie.com/) | `SRC_N001` | 6 | complete | Comparer les séances, dates, horaires, lieux et annulations au programme officiel. |
| [Pavillon Naftule](https://naftule.ch/programme/) | `SRC_L028` | 72 | unknown | Comparer les séances, dates, horaires, lieux et annulations au programme officiel. |
| [Théâtre Vidy-Lausanne](https://www.vidy.ch/fr/calendrier/) | `SRC_L018` | 70 | partial | Lecture bornée à 20 fiches : mesurer les séances manquantes. |
| [Arsenic](https://arsenic.ch/) | `SRC_L019` | 10 | unknown | Comparer les séances, dates, horaires, lieux et annulations au programme officiel. |
| [La Grange UNIL](https://www.grange-unil.ch/) | `SRC_L029` | 12 | unknown | Comparer les séances, dates, horaires, lieux et annulations au programme officiel. |
| [Cinéma CityClub](https://www.cityclubpully.ch/) | `SRC_E005` | 27 | unknown | Comparer les séances, dates, horaires, lieux et annulations au programme officiel. |
| [Cinéma Bellevaux](https://www.cinemabellevaux.ch/) | `SRC_E006` | 0 | unknown | Zéro observation : distinguer agenda réellement vide et défaut de lecture. |
| [Cinéma Oblò](https://oblo.ch/cinema) | `SRC_E007` | 4 | unknown | Comparer les séances, dates, horaires, lieux et annulations au programme officiel. |

Les bars sont représentés par Taco’s et L’Étoile Blanche ; cela ne signifie pas que tous les bars lausannois sont couverts. CityClub est à Pully ; La Grange à Ecublens, dans le périmètre voisin déjà admis. Le Romandie est volontairement conservé pour rendre visible sa couverture actuellement limitée aux soirées club. D! Club et Bellevaux ne seront pas remplacés par des sources plus faciles si leur programme révèle un défaut.

## Classement des 39 canaux

« Complément » signifie publication configurée sous conditions et lecture historiquement réussie, à recontrôler ; cela ne qualifie pas automatiquement le lecteur. Aucun drapeau du registre n'a changé.

| Canal | Identifiant | Rôle V1 | Limite issue du diagnostic ou du registre |
|---|---|---|---|
| Les Docks | `SRC_L001` | Prioritaire | docks.ch: 18 liens, 18 contrôlés, 0 erreurs |
| Le Romandie | `SRC_L002` | Prioritaire | leromandie.ch: 33 liens, 33 contrôlés, 0 erreurs |
| D! Club | `SRC_L003` | Prioritaire | dclub-official-programme-v2 (concerts confirmés, portes distinctes) |
| MAD Club | `SRC_L004` | Reporté de la publication automatique | mad.club-v3: 3 liens, 3 contrôlés, 3 erreurs |
| Folklor | `SRC_L005` | Prioritaire | folklor-programme-v3 |
| Jumeaux Jazz Club | `SRC_L006` | Prioritaire | jumeaux-html-v1 |
| Chorus Jazz Club | `SRC_L007` | Complément avec sorties mesurées | chorus-programme-v1 (mois et année publiés) |
| Cave du Bleu Lézard | `SRC_L009` | Reporté de la publication automatique | bleu-lezard: programme officiel explicitement vide |
| Barberousse | `SRC_L012` | Reporté de la publication automatique | json-ld |
| Satellite | `SRC_L013` | Exclu / désactivé | Désactivation conservée. |
| Théâtre Boulimie | `SRC_N001` | Prioritaire | theatreboulimie.com-v3: 11 liens, 11 contrôlés, 0 erreurs |
| Brasserie du Château / Château Music Club | `SRC_N019` | Complément limité | hango-public-pages: 4 fiches annoncées, 0 erreurs (sélection non exhaustive) |
| La Datcha | `SRC_E001` | Reporté de la publication automatique | official-programme (année, horaires et lieu à vérifier dans les détails) |
| Cinéma Bellevaux | `SRC_E006` | Prioritaire | bellevaux-sessions-v1 (période explicite, séances distinctes) |
| Taco’s Bar | `SRC_B001` | Prioritaire | public-calendar (JSON5, sans exécution JS) |
| Bruxelles Café | `SRC_B002` | Reporté de la publication automatique | official-articles (validation requise) |
| Captain Cook | `SRC_B006` | Reporté de la publication automatique | public-calendar (JSON, horaires à vérifier) |
| L’Étoile Blanche | `SRC_B007` | Prioritaire | hango-public-v1: 7/7 pages ; calendrier officiel intégré |
| Holy Monkey | `SRC_B008` | Reporté de la publication automatique | holy-monkey: annonces sans année ni heure, en revue |
| Le Montriond | `SRC_B018` | Reporté de la publication automatique | html (validation requise) |
| Hungry Bear | `SRC_B019` | Reporté de la publication automatique | hungry-bear: annonces sans heure, en revue |
| Ta Cave | `SRC_B020` | Reporté de la publication automatique | html (validation requise) |
| Café du Simplon | `SRC_B021` | Reporté de la publication automatique | html (validation requise) |
| Les Gosses du Québec — Lausanne | `SRC_B023` | Complément sans sortie mesurée | hango-public-v1: 1/0 pages ; calendrier officiel intégré |
| Lausanne Tourisme | `S019` | Complément limité | pages-detail (40/1131 liens, 0 erreurs) |
| L’Agenda | `S020` | Complément limité | lagenda-filtered-v3: 7 pages contrôlées, maximum 20 par région (sélection filtrée) |
| Guidle | `S022` | Exclu / désactivé | Désactivation conservée. |
| La Brèche | `SRC_E002` | Complément avec sorties mesurées | la-breche.fun-v3: 11 liens, 11 contrôlés, 0 erreurs |
| Cinéma CityClub | `SRC_E005` | Prioritaire | cityclub-monthly-sessions-v3 |
| Pavillon Naftule | `SRC_L028` | Prioritaire | naftule-performances-v3 |
| JazzOnze+ | `SRC_E014` | Complément sans sortie mesurée | jazzonze-programme-v3: 0 fiches contrôlées |
| Arsenic | `SRC_L019` | Prioritaire | arsenic-public-calendar-v3 |
| La Grange UNIL | `SRC_L029` | Prioritaire | grange-programme-v3: 3 fiches, 0 erreurs, 0 sans séance lisible |
| Théâtre Vidy-Lausanne | `SRC_L018` | Prioritaire | vidy-public-calendar-v2: 20/20 fiches, 0 erreurs ; séances recoupées (sélection publiée) |
| Pulloff Théâtres | `SRC_L023` | Complément avec sorties mesurées | pulloff.ch-v3: 11 liens, 11 contrôlés, 0 erreurs |
| Cinéma Oblò | `SRC_E007` | Prioritaire | oblo-programme-v3 |
| The Great Escape | `SRC_B025` | Reporté de la publication automatique | html (validation requise) |
| Le Pavillon / Pavillon Bar & Kitchen | `SRC_B026` | Reporté de la publication automatique | html (validation requise) |
| La Bossette | `SRC_B027` | Reporté de la publication automatique | html (validation requise) |

## Candidat exact

- Commit applicatif : `26b7b312eb52d840e28bc9016befe2cd929f4745`, branche `codex/l6-9-design-tokens`.
- 17 commits au-dessus du `main` local ; dernière production prouvée : `b593dc6` le 2 novembre. État distant actuel non revérifié.
- Diff applicatif de l'arbre de travail par rapport au candidat : aucun dans `samstag`, `data`, `deploy`, `scripts`, `tests`, `e2e` et les dépendances verrouillées au moment du contrôle.
- Archive reconstruite depuis le commit : `.artifacts/releases/v1-cloture/samstag-26b7b312eb52.tar.gz`, 79 fichiers d'exécution, 80 empreintes internes vérifiées.
- SHA-256 : `8a633b234b5db8ad6545ac141dbad88073939ac697b9d6f6eee63575553d3961`.
- Le candidat inclut la réorganisation empaquetée, les migrations SQLite, les contrats, les événements diurnes et les améliorations web déjà développées. Toute correction de collecte à l'étape 2 impose un nouveau commit candidat et une nouvelle archive avant livraison.

## Vérifications réalisées

- Registres valides : 39 sources, 159 lieux, 28 bars.
- `make test` : **200 tests réussis**, sans collecte réelle.
- Archive extraite dans un dossier temporaire : accueil, événements, santé, sources, robots et sitemap répondent 200 ; POST administratif non activé refusé avec 404.
- Base temporaire neuve : intégrité SQLite `ok`, schéma version 5.
- Limite : `make check` s'arrête après validation des registres car Node.js est absent du PATH. La résolution du runtime fourni a aussi échoué. Syntaxe JavaScript et E2E non revérifiés pendant cette étape ; les preuves précédentes restent datées du 16 novembre. Ce manque doit être résolu avant livraison.

## Liste fermée des points de réception

1. Couverture : mesurer les 15 sources sur les 28 prochains jours après une unique passe isolée à horizon 90 jours. Aucun taux de 90 % n'est revendiqué aujourd'hui. Les restrictions éditoriales actuelles sont visibles dans les écarts : elles ne doivent pas servir à masquer des concerts manquants du périmètre utilisateur.
2. Zéros suspects : qualifier D! Club et Bellevaux ; un calendrier vide doit être prouvé à la source.
3. Sources partielles : quantifier les limites Vidy et Romandie ; corriger les défauts bloquants ou soumettre explicitement une limitation résiduelle. Pas de nouvelle architecture.
4. Livraison : terminer les vérifications du candidat final, publier la version revue et livrer avec sauvegarde/migration/retour arrière. La présente étape n'effectue aucune de ces opérations distantes.
5. Exploitation : prouver le worker indépendant des visites, la fraîcheur avant 24 h, la copie hors VPS restaurable et la réception d'une alerte ; fournisseur et destination privée restent à renseigner.
6. Réception publique : observer 72 h après livraison, vérifier le parcours mobile et les liens source, puis consigner les incidents et limites avant clôture.

## Usage réel

Un contrôle mobile fait partie de la réception technique : trouver une sortie pour aujourd'hui ou le week-end, comprendre date/heure/lieu et ouvrir sa source. Pour vérifier l'intérêt réel, proposer ensuite un essai simple à cinq personnes et relever leurs blocages ainsi que leur retour spontané au site. Cela reste à organiser avec l'utilisateur ; aucune personne n'a été contactée et aucune statistique d'usage n'est disponible. Ce retour ne déclenche pas de refonte avant la collecte fiable.

## Prochain lot

Mise à jour après exécution par l’utilisateur : les 15 sources sont accessibles depuis son Mac, et les captures sont disponibles. Le [premier lot de correction](audits/RECEPTION_V1_CORRECTIONS_1_2026-11-23.md) répare D! Club et les jours abrégés Bellevaux. Rejeu isolé : 175 → 190 sorties publiables, sans nouvelle requête réseau. Décision du 24 novembre : l’utilisateur retire la correction Naftule/Romandie du périmètre de clôture ; leurs écarts restent des limites connues non bloquantes. La comparaison officielle complète reste ouverte. Le candidat et l’archive ci-dessus n’incluent pas les corrections D! Club/Bellevaux et devront être reconstruits avant livraison.

Mise à jour finale locale du 24 novembre : le [contrôle final](audits/RECEPTION_V1_FINALE_2026-11-24.md) clôt la comparaison sur les captures et l’échantillon de 30 occurrences. Une déduplication bornée des deux flux Taco’s retire trois doublons certains ; le rejeu final contient 187 sorties et aucun doublon certain restant. Les 115 parcours E2E passent sur cinq profils. Prochaine opération : figer le commit et l’archive, puis publier et livrer sur le VPS avec sauvegarde et retour arrière.

Mise à jour de livraison : le commit final `ec58b1089ff9` est actif sur `samstagloz.ch`. Les deux premiers cycles observés ont contrôlé 37 sources ; le second publie 250 sorties. Une ancienne fiche Taco's antérieure au nouveau lecteur restait visible dans sa fenêtre de fraîcheur : elle a été classée comme remplacée, preuves conservées. Le contrôle public ne trouve désormais aucun doublon certain ni occurrence des lieux exclus. L'observation de 72 heures court jusqu'au 27 novembre à 17:06 ; détails dans [le rapport VPS](audits/V1_LIVRAISON_VPS_2026-11-24.md).

Historique du blocage initial, désormais levé par l’exécution sur le Mac : première tentative isolée bloquée par 15 échecs DNS avant toute lecture de page. Les programmes D! Club et Bellevaux avaient été consultés séparément via l’outil web. Le [diagnostic initial et la commande de reprise](audits/RECEPTION_V1_MESURE_2026-11-23.md) restent conservés comme preuve datée.

Étape 2 : collecte isolée et comparaison officielle des seules sources prioritaires. Réutiliser les diagnostics ci-dessus, conserver les preuves et limiter les corrections à deux sessions avant arbitrage. Ne pas étendre la recherche à tous les lieux. Aucun déploiement Render.

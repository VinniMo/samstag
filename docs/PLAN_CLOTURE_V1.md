# Finir Samstag — première version exploitable

Plan accepté le 23 novembre 2026 pour avancer par étapes, avec priorité confirmée à la collecte régulière, fiable et à l'usage. Ce document donne une séquence de clôture ; les anciens plans restent des références techniques, sans ajouter de prérequis à cette séquence. Les opérations de production restent soumises aux autorisations applicables au candidat concret.

## Résultat attendu

Le site public collecte et publie automatiquement des événements fiables de Lausanne et de ses communes immédiatement voisines, sur plusieurs semaines. Son fonctionnement est surveillé et ses limites de couverture sont connues. Le design actuel est conservé.

La dernière passe isolée documentée du 16 novembre a produit 311 sorties publiables ; ce nombre ne décrit ni la production actuelle ni l'exhaustivité. Six sources étaient sans adaptateur et le MAD en erreur d'analyse. L5 et L6 sont validés localement mais leur livraison reste à faire. La préparation R7 ancienne doit être reconstruite depuis le candidat final, pas réutilisée comme si elle contenait tous les changements récents.

## Quatre étapes, puis clôture

| Étape | Travail borné | Critère de sortie |
|---|---|---|
| 1. Figer la version | Choisir dans les sources existantes environ 12 à 15 sources prioritaires, représentant concerts, clubs, bars, spectacles et cinéma. Fixer leur liste avant la mesure. Revoir le candidat local à livrer et relever les écarts avec la version publique. | Une liste nominative, un candidat de livraison et une liste fermée de défauts bloquants. Chaque source restante est explicitement classée : complément fiable, limitée ou reportée. Aucun collecteur fiable n'est retiré uniquement pour réduire le nombre de sources. |
| 2. Prouver la collecte | Une passe réelle sur base isolée, horizon 90 jours. Comparer chaque source prioritaire à son programme officiel sur les 28 prochains jours. Corriger uniquement les défauts empêchant cette version ; au maximum deux sessions de correction. | Pour chaque source : événements officiels repérés, correctement publiables, manquants et motifs. Objectif proposé : au moins 90 % des occurrences dans le périmètre dont date, heure et lieu sont explicitement vérifiables. Les annonces incomplètes sont comptées séparément avec leur motif. Contrôler au moins 30 occurrences réparties entre catégories, sources et semaines : aucune erreur critique de date, heure, lieu, annulation ou doublon certain dans cet échantillon. |
| 3. Livrer et sécuriser | Après autorisations applicables, publier le candidat revu puis livrer sur le VPS Infomaniak avec sauvegarde, migration contrôlée et retour arrière. Vérifier la collecte périodique, la copie chiffrée hors VPS et la réception d'une alerte de test. | Version publique reliée au commit livré ; parcours mobile et liens source corrects ; cycle automatique réussi sans visite ; copie externe restaurée en fichier isolé ; alerte de test reçue. Fournisseur et destination privée à fixer avant activation, sans secret dans le dépôt. |
| 4. Observer et fermer | Observer 72 heures de fonctionnement automatique, sans nouvelle fonctionnalité. Contrôler les journaux, la fraîcheur et les évolutions du programme. | Cycles exécutés au rythme configuré, aucune panne silencieuse non résolue des sources prioritaires, aucun défaut critique ouvert. Événements futurs toujours visibles et revérifiés avant leur seuil de masquage de 24 h. Bilan final daté et liste séparée des limites acceptées. |

L'objectif de 90 % est une proposition de réception, pas une couverture déjà démontrée. Un calendrier officiel vide ne prouve pas le bon fonctionnement du lecteur : utiliser aussi une preuve de lecture et les fixtures existantes. Les sources saisonnières sans programme sont signalées comme non mesurables sur cette fenêtre.

Si un défaut dépasse le budget de deux sessions, décider explicitement si la source peut être reportée sans vider une catégorie importante. Sinon, conserver le blocage et annoncer son coût ; ne pas réduire silencieusement les critères pour déclarer le projet terminé.

## Budget et règle d'arrêt

Viser trois à cinq sessions de travail ciblées, suivies des 72 heures d'observation, sous réserve des défauts réels et des accès nécessaires. Cette estimation n'est pas une promesse de délai.

La V1 n'ajoute ni refonte, ni nouvelle architecture, ni Instagram, ni recherche exhaustive de tous les lieux. Les exclusions éditoriales restent inchangées. Les sources complémentaires fiables restent actives ; les connecteurs non opérationnels ne sont pas présentés comme une couverture acquise.

À la réception, le développement initial est clos. La suite est de la maintenance : traiter les alertes et réparer les sources qui changent. Tout élargissement devient un nouveau lot explicitement choisi.

## Avancement et prochain lot

Étape 1 réalisée localement : 15 sources prioritaires fixées, 39 canaux classés et archive du candidat `26b7b31` reconstruite et contrôlée. Voir [RECEPTION_V1.md](RECEPTION_V1.md) pour la liste, les preuves et les limites de validation. Aucun déploiement ni nouvelle collecte réelle.

Étape 2 engagée : passe réelle exécutée par l’utilisateur, 15 sources accessibles, 175 sorties publiables dans la base isolée. Premier lot de correction réalisé sur D! Club et Bellevaux ; rejeu des mêmes captures sans réseau : 190 sorties publiables. Voir [le bilan de correction 1/2](audits/RECEPTION_V1_CORRECTIONS_1_2026-11-23.md). La comparaison officielle complète et l’échantillon restent ouverts ; aucun taux de couverture n’est revendiqué.

Décision du 24 novembre : le second lot de correction Naftule/Romandie est retiré du périmètre de clôture à la demande de l’utilisateur. Leurs écarts restent des limites connues et ne bloquent pas la V1. Prochain lot : terminer la réception sur les captures existantes sans corriger ces deux sources, résoudre la disponibilité de Node.js, valider le candidat final et reconstruire son archive. Le contrôle mobile est requis à la réception ; un essai avec cinq personnes est proposé ensuite pour mesurer l'utilité réelle, sans ajouter une refonte au périmètre.

Réception locale terminée le 24 novembre : comparaison consignée sur les captures, échantillon de 30 occurrences sans erreur critique après correction d’un doublon Taco’s, 205 tests Python et 115 E2E réussis. Voir [le rapport final local](audits/RECEPTION_V1_FINALE_2026-11-24.md). Naftule et Romandie restent des limites acceptées et l’objectif de 90 % n’est pas revendiqué. Restent la construction du candidat final, sa livraison autorisée, les preuves d’exploitation et l’observation de 72 heures.

Étape 3 livrée le 24 novembre : le commit `ec58b1089ff9` est actif sur le VPS Infomaniak, avec sauvegarde, restauration isolée et retour arrière vérifiés. Deux cycles automatiques ont contrôlé 37 sources ; les routes publiques répondent 200, les exclusions sont respectées et l'ancien doublon Taco's résiduel a été classé comme remplacé en conservant ses preuves. Voir [le rapport de livraison](audits/V1_LIVRAISON_VPS_2026-11-24.md). La copie chiffrée hors VPS attend une autorisation explicite d'exporter la base vers le Mac ; l'alerte reçue attend un fournisseur et un destinataire privé.

Étape 4 engagée : suivi automatique en lecture seule jusqu'au 27 novembre 2026 à 17:06 Europe/Zurich. La V1 ne sera déclarée entièrement close qu'après ce bilan et l'arbitrage des deux preuves d'exploitation encore ouvertes.

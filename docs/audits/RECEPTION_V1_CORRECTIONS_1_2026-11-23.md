# Réception V1 — première passe accessible et correction ciblée

23 novembre 2026. Premier des deux lots de correction au maximum prévus par le plan de clôture. Travail limité aux lecteurs D! Club et Bellevaux, sur captures conservées ; aucun déploiement.

## Mesure de départ

L’utilisateur a exécuté l’utilitaire sur son Mac à 22 h 55, heure suisse. Les 15 sources ont été accessibles, sans erreur d’accès. Les fichiers produits sont présents et ont été lus dans le workspace.

- 718 lignes brutes signalées par les diagnostics de lecture des 15 sources ;
- 637 fiches après regroupement par identifiant dans le moteur ;
- 175 sorties publiables dans cette base isolée ;
- 109 réponses reçues conservées : toutes les empreintes SHA-256 des octets UTF-8 ont été vérifiées.

Le champ `observations: 637` affiché par l’utilitaire correspond à la longueur du résultat regroupé du moteur, pas à la somme des lignes brutes. Une fiche regroupée n’est pas une preuve que les observations initiales étaient correctement dédupliquées : Naftule présente notamment des dates absentes pouvant faire converger des identifiants.

La couverture officielle sur 28 jours reste **non mesurée globalement**. Aucun de ces compteurs ne constitue un taux de couverture ni une mesure de la production.

## Avant / après sur les mêmes réponses

| Source | Lignes brutes avant | Publiables avant | Lignes brutes après | Publiables après | Complétude déclarée |
|---|---:|---:|---:|---:|---|
| Les Docks | 18 | 18 | 18 | 18 | complete |
| Le Romandie | 34 | 1 | 34 | 1 | complete |
| D! Club | 0 | 0 | 23 | 13 | unknown |
| Folklor | 7 | 7 | 7 | 7 | unknown |
| Jumeaux Jazz Club | 19 | 18 | 19 | 18 | unknown |
| Théâtre Boulimie | 13 | 6 | 13 | 6 | complete |
| Cinéma Bellevaux | 1 | 0 | 5 | 2 | unknown |
| Taco’s Bar | 75 | 10 | 75 | 10 | unknown |
| L’Étoile Blanche | 27 | 16 | 27 | 16 | complete |
| Cinéma CityClub | 13 | 12 | 13 | 12 | unknown |
| Pavillon Naftule | 121 | 0 | 121 | 0 | unknown |
| Arsenic | 62 | 10 | 62 | 10 | unknown |
| La Grange UNIL | 12 | 9 | 12 | 9 | partial |
| Théâtre Vidy-Lausanne | 315 | 67 | 315 | 67 | partial |
| Cinéma Oblò | 1 | 1 | 1 | 1 | unknown |

Les chiffres par source ne doivent pas être additionnés pour revendiquer un nombre de sorties uniques intersources. La complétude est le statut du lecteur, pas le résultat d’une comparaison indépendante.

## D! Club : changement de structure confirmé

La page sauvegardée ne contient plus les anciennes cartes `.event[data-date][data-place]`. Elle expose 24 lignes `.row[data-ymd]` ; une ligne n’a pas de titre et reste ignorée. Le JSON-LD n’en décrit que 19 et qualifie uniformément les annonces en MusicEvent : il ne suffit pas comme solution générique.

Le lecteur corrigé traite les 23 annonces nommées en utilisant la date explicite, le nom d’événement porté par le lien accessible, les styles et les salles visibles. L’ordre artiste/titre change selon les lignes : le libellé du lien évite de remplacer le nom d’une soirée par celui de ses artistes. Les métadonnées structurées enrichissent l’annonce, sans remplacer sa classification visible ; une divergence horaire/date est mise en revue et une annulation structurée reste exclue.

Résultat sur tout l’horizon : 13 soirées publiables dans la salle D! Club ; dix annonces en revue pour lieu ABC ou combinaison de salles non qualifiés par le registre. Aucun lieu n’a été ajouté et aucun drapeau de publication n’a changé. Les heures conservent le rôle « portes » ; les nouveaux formats de concert ou d’humour ne sont pas publiés automatiquement sur cette seule base. L’ancien lecteur et la confirmation de concert via billetterie restent compatibles.

Sur la fenêtre du 23 novembre au 20 décembre inclus, la page contient 19 lignes, dont une sans titre : 18 annonces nommées sont retrouvées, avec neuf soirées D! Club publiables, sept annonces ABC et deux multisalles en revue. Ce rapprochement concerne cette page seulement ; les limites de lieux ne sont pas retirées silencieusement du périmètre de réception. Il ne justifie donc pas une annonce de couverture de 100 % de cette source.

## Bellevaux : jours abrégés dans une semaine explicite

La page sauvegardée contient cinq séances datables dans sa semaine du 18 au 24 novembre. Le lecteur initial n’en lisait qu’une ; les quatre autres utilisent « Lu » ou « Ma » sans jour du mois.

Le lecteur corrigé résout le jour abrégé uniquement dans la semaine complète donnée par l’URL officielle, si une seule date correspond. Une semaine sans année et une plage offrant deux dates possibles pour le même jour sont refusées. Les simples annonces de films à venir restent sans séance. Le millésime d’un film ne fournit jamais l’année de programmation.

Les cinq séances sont désormais lues : trois séances du 23 novembre sont déjà commencées à l’instant de mesure et restent en revue, deux séances futures du 24 novembre deviennent publiables. Les futurs films annoncés dès le 25 novembre ne reçoivent aucun horaire inventé. La navigation du site expose aussi une autre semaine : sa couverture n’est pas encore contrôlée par cette correction de l’accueil.

## Validation et conservation

- 36 tests ciblés réussis, puis `make test` : 204 tests réussis, dont quatre nouvelles régressions regroupant les cas limites des deux lecteurs.
- Registres inchangés et valides : 39 sources, 159 lieux, 28 bars ; diff sans erreur d’espaces.
- Rejeu intégral des 15 sources par remplacement du client HTTP avec les seules 109 réponses sauvegardées. Une URL absente provoque une erreur locale, sans accès réseau. Évaluation qualité figée à l’instant de la passe initiale.
- Résultat : 745 lignes brutes, 664 fiches regroupées et 190 sorties publiables, soit 15 sorties de plus ; les 13 autres sources gardent exactement leurs compteurs de départ.
- Pas de nouvelle validation JavaScript/E2E : Node.js reste indisponible ici. Aucun changement d’interface, de registre ou de schéma.

Captures et base d’origine préservées sous `.artifacts/reception-v1-20261123T225535455663/`. Rejeu corrigé et nouvelle base sous `.artifacts/reception-v1-corrected-2026-11-23-validated/` : `report.json`, `items.json`, `public.json`, `collection.sqlite3`. Script de rejeu dans le dossier original : `replay_corrected.py` ; il refuse d’écraser son dossier de sortie. Le libellé de diagnostic D! Club a été actualisé après le rejeu pour identifier le nouveau format ; le résultat de lecture reste identique.

Les modifications applicatives sont locales et non commitées. Le candidat `26b7b31` ne les contient pas : il devra être remplacé et son archive reconstruite après la fin des corrections et validations.

## Blocages restants et point d’arrêt

1. Naftule : 121 lignes brutes, aucune sortie publiable ; les fiches regroupées présentent notamment des débuts absents. La cause précise et sa correction restent à traiter.
2. Romandie : 34 observations, une seule publiable ; les concerts sont encore insuffisamment classés/qualifiés. Ce défaut reste ouvert et n’est pas masqué par les compteurs globaux.
3. Comparaison indépendante des 15 programmes sur 28 jours, y compris les pages suivantes/semaines disponibles ; échantillon de 30 occurrences non encore réalisé. Sources partielles Vidy et Grange à quantifier.
4. Node.js puis validation finale, candidat, livraison autorisée et observation : étapes distinctes, non effectuées.

Ce lot se clôt sur les deux corrections vérifiées. Prochain lot proposé : diagnostiquer Naftule et Romandie à partir des captures existantes, puis arbitrer les limites après la deuxième session de correction. Aucune relance générale des sources et aucune opération GitHub, Infomaniak ou Render pendant ce lot.

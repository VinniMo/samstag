# Réception V1 — mesure bloquée par l’environnement local

23 novembre 2026, 22 h 51, heure suisse. Candidat applicatif de référence : `26b7b31`.

## Objectif et résultat

Mesurer la couverture des 15 sources prioritaires après une passe isolée à horizon 90 jours, puis les comparer aux programmes officiels du 23 novembre au 20 décembre 2026 inclus.

**Résultat : bloqué avant lecture des pages.** Les 15 requêtes initiales ont échoué en résolution DNS (`NameResolutionError`). Les 15 analyses n’ont pas été exécutées. Aucun taux de couverture, aucune exactitude factuelle et aucun nouveau total d’événements disponibles ne peuvent être annoncés. Les zéros de la base vide ne sont pas des agendas vides.

Le caractère commun et immédiat des échecs indique un problème d’accès de cet environnement ; il ne démontre pas une panne des sources ni un défaut des lecteurs. Aucune nouvelle tentative générale n’a été lancée après ce constat.

| Source | Identifiant | État de cette passe |
|---|---|---|
| Les Docks | `SRC_L001` | Accès réseau impossible ; analyse non exécutée |
| Le Romandie | `SRC_L002` | Accès réseau impossible ; analyse non exécutée |
| D! Club | `SRC_L003` | Accès réseau impossible ; analyse non exécutée |
| Folklor | `SRC_L005` | Accès réseau impossible ; analyse non exécutée |
| Jumeaux Jazz Club | `SRC_L006` | Accès réseau impossible ; analyse non exécutée |
| Théâtre Boulimie | `SRC_N001` | Accès réseau impossible ; analyse non exécutée |
| Cinéma Bellevaux | `SRC_E006` | Accès réseau impossible ; analyse non exécutée |
| Taco’s Bar | `SRC_B001` | Accès réseau impossible ; analyse non exécutée |
| L’Étoile Blanche | `SRC_B007` | Accès réseau impossible ; analyse non exécutée |
| Cinéma CityClub | `SRC_E005` | Accès réseau impossible ; analyse non exécutée |
| Pavillon Naftule | `SRC_L028` | Accès réseau impossible ; analyse non exécutée |
| Arsenic | `SRC_L019` | Accès réseau impossible ; analyse non exécutée |
| La Grange UNIL | `SRC_L029` | Accès réseau impossible ; analyse non exécutée |
| Théâtre Vidy-Lausanne | `SRC_L018` | Accès réseau impossible ; analyse non exécutée |
| Cinéma Oblò | `SRC_E007` | Accès réseau impossible ; analyse non exécutée |

## Preuves conservées

- Dossier local ignoré par Git : `.artifacts/reception-v1-2026-11-23/`.
- Base isolée : `collection.sqlite3` ; identifiant de passe : `02672275dc794014b89816de796819db`.
- `scope.json` : liste exacte, instant et fenêtre ; `fetches.json` : 15 accès échoués ; `report.json` et `run.log` : diagnostics ; `items.json` et `public.json` : listes vides de cette seule base.
- Aucun HTML reçu dans cette passe. Aucun collecteur complémentaire lancé ; aucune base existante ou publique modifiée.

## Contrôle officiel séparé, via l’outil web

Deux pages officielles ont pu être consultées indépendamment du collecteur Python le même jour :

- [D! Club](https://dclub.ch/agenda/) : calendrier contenant des soirées datées en novembre et décembre 2026 ainsi qu’en janvier 2027, avec distinction D! Club / Bar Club ABC. Le prochain événement mis en avant est CURIOUS BEATS le 26 novembre, portes à 22 h. Cela réfute l’hypothèse d’un calendrier actuellement vide ; cela ne prouve pas que le lecteur local sait le lire. L’heure de portes ne doit pas devenir une heure de début artistique.
- [Cinéma Bellevaux](https://www.cinemabellevaux.ch/) : semaine du 18 au 24 novembre, séances annoncées les 23 et 24 novembre ; par exemple Les Braves le mardi à 18 h 15. Des films suivants sont annoncés dès le 25 novembre sans séance horaire complète sur cette page. La structure de séances abrégées appelle une comparaison avec le lecteur actuel, mais aucun défaut de parseur n’est déclaré reproduit à partir du texte web seul.

Ces observations textuelles servent au diagnostic. Elles ne sont ni une capture HTML brute exploitable par les lecteurs ni une comparaison exhaustive sur 28 jours. Le programme Bellevaux ne permet pas d’inventer les séances des semaines non annoncées. Aucune de ces observations n’a été injectée dans une base d’événements.

## Reprise concrète

L’utilitaire `scripts/measure_reception_v1.py` prépare la reprise depuis une session locale disposant du réseau. Il force une base neuve dans un dossier `.artifacts/reception-v1-<instant>/`, désactive la collecte sur visite et limite la passe aux 15 identifiants déjà fixés. Il conserve les réponses reçues en UTF-8 avec empreintes SHA-256, URL et instants, puis exporte diagnostics, observations et sorties publiables. Il ne calcule aucun pourcentage officiel et ne contacte ni VPS, ni Render, ni GitHub.

Depuis la racine du dépôt :

```sh
.venv/bin/python scripts/measure_reception_v1.py
```

Le chemin des résultats est affiché en fin de commande. Le code de sortie 2 signale une passe dégradée ou un accès en erreur ; les diagnostics restent conservés. Une source vide peut malgré tout laisser un code 0 : il faut examiner le programme officiel avant de conclure à son bon fonctionnement.

Vérification effectuée ici : mode `--dry-run` réussi, 15 sources connues et actives, horizon 90 jours ; syntaxe Python et espaces du diff contrôlés. Le parcours réseau de cet utilitaire reste non validé dans un environnement connecté. Aucun test applicatif complet, JavaScript ou E2E n’est revendiqué pendant ce lot.

## Point d’arrêt

La comparaison officielle des 15 sources et l’échantillon de 30 occurrences restent ouverts. Prochaine action unique : exécuter cette passe depuis un environnement ayant un accès réseau normal, puis examiner ses preuves. Aucune session de correction de lecteur consommée, aucun défaut applicatif corrigé, aucun changement du candidat de production. Le blocage Node.js reste distinct et à traiter avant livraison.

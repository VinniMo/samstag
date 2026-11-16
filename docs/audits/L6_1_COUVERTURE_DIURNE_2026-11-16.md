# L6.1 — mesure locale des événements diurnes

**Date :** 16 novembre 2026

**Base isolée :** `.artifacts/l6-coverage-2026-11-16.sqlite3`, ignorée par Git et distincte de toute base de production.

**Passe :** `23bf9840e4054469a117a504e4cf521d`, horizon 90 jours, 37 sources actives contrôlées une seule fois.

## Résultat

- 947 observations collectées ;
- 311 sorties qualifiées pour publication ;
- 67 séances entre 6 h et 16 h 59, soit 21,5 % du programme publiable de cette passe ;
- 17 séances entre 6 h et 11 h 59, 50 entre 12 h et 16 h 59, et 244 entre 17 h et 23 h 59 ;
- aucune sortie publiée sans horaire explicite.

Les 67 séances passent les règles actuelles de date, heure, lieu, catégorie, preuve et source. Dans la version précédant le commit diurne `21ac481`, elles auraient toutes été exclues par la règle `daytime_event` appliquée aux horaires de 6 h à 16 h 59.

## Origine des séances diurnes

| Canal | Associations source–séance diurne | État de la lecture |
|---|---:|---|
| Pavillon Naftule | 31 | accès et analyse réussis |
| Théâtre Vidy-Lausanne | 24 | accès et analyse réussis, couverture partielle documentée |
| Cinéma CityClub | 8 | accès et analyse réussis |
| L’Agenda | 3 | accès et analyse réussis, sélection filtrée et bornée |
| Arsenic | 2 | accès et analyse réussis |

La somme vaut 68 associations pour 67 séances uniques : « First Date » est observé à la fois dans le programme officiel Naftule et dans L’Agenda. Les preuves sont réunies sans créer une deuxième sortie publique.

Répartition éditoriale : 29 Humour, 18 Théâtre, 11 Cinéma, 5 Musique et 4 Danse. Les lieux représentés sont Pavillon Naftule (31), Théâtre Vidy-Lausanne (24), Cinéma CityClub (8), Arsenic (2), Opéra de Lausanne (1) et Espace Amaretto (1).

Les trois observations diurnes de L’Agenda sont « Mercredi à l’Opéra » à 14 h, « OSOMO – Concert allongé au coucher du soleil » à 16 h et « First Date » à 14 h ; cette dernière est également observée dans le programme officiel Naftule. Les deux séances Arsenic correspondent à « Primala Casse — Vieille » à 16 h et 15 h. Les autres séances viennent des programmes officiels Naftule, Vidy et CityClub. Les URL et décisions individuelles restent dans les observations de la base isolée.

## Santé et limites de la passe

- les 37 sources ont répondu au niveau accès ;
- 30 ont été analysées, six restent `unsupported` faute d’adaptateur et le MAD est en erreur d’analyse sur ses trois fiches liées ;
- sept calendriers sont déclarés complets, six partiels et 24 de complétude inconnue ;
- Lausanne Tourisme reste borné à 40 fiches sur 1 131 liens repérés ; L’Agenda à sept pages filtrées ; Vidy à 20 fiches recoupées ;
- neuf groupes de doublons possibles restent en revue, sans fusion automatique.

Cette passe ponctuelle mesure le gain concret de la règle diurne, pas la couverture exhaustive de Lausanne. Elle ne justifie aucun nouveau drapeau de publication et n’a modifié ni le VPS, ni Render, ni la base publique.

## Contrôles complémentaires déjà réussis

`make check` passe avec 162 tests. La matrice locale complète compte 85 E2E réussis sur Chromium, Firefox, WebKit et deux profils mobiles. Les tests couvrent notamment les frontières horaires, les séances cinéma et théâtre diurnes, la période « Aujourd’hui », les annulations, les horaires non vérifiés et les longues périodes.

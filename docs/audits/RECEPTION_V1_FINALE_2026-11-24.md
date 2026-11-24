# Réception V1 — contrôle final local

24 novembre 2026. Contrôle réalisé sur les 109 réponses officielles conservées le 23 novembre, sans nouvel appel réseau et sans modification de production.

## Résultat

- Les 109 empreintes des captures ont été revérifiées avant rejeu.
- Le rejeu final produit 657 fiches regroupées et 187 sorties publiables sur l’horizon de 90 jours.
- Sur la fenêtre du 23 novembre au 20 décembre inclus, 184 occurrences datées sont lues et 129 sont publiables. Ce rapport ne transforme pas ce rapport brut en taux d’exhaustivité officielle : certaines lignes sont volontairement en revue et Naftule ne fournit pas de dates exploitables.
- Un doublon certain a été découvert entre les deux flux Taco’s : le même événement pouvait porter ou non le préfixe `CONCERT:` ou `THÉATRE:`. Le lecteur déduplique désormais uniquement à date, heure et titre normalisé identiques. Trois sorties du rejeu précédent étaient concernées.
- Après correction, aucune collision ne subsiste selon titre normalisé, lieu, date et heure parmi les 187 sorties.

## Fenêtre de 28 jours

| Source | Occurrences datées lues | Publiables | Limite principale |
|---|---:|---:|---|
| Les Docks | 11 | 11 | aucune dans la capture contrôlée |
| Le Romandie | 13 | 1 | 12 types éditoriaux en revue ; limite acceptée par l’utilisateur |
| D! Club | 18 | 9 | neuf annonces ABC ou multisalles restent en revue |
| Folklor | 7 | 7 | aucune dans la capture contrôlée |
| Jumeaux Jazz Club | 14 | 14 | aucune dans la capture contrôlée |
| Taco’s Bar | 12 | 3 | huit types éditoriaux en revue et une soirée privée exclue |
| L’Étoile Blanche | 12 | 7 | cinq types éditoriaux en revue |
| Théâtre Boulimie | 5 | 5 | aucune dans la capture contrôlée |
| Pavillon Naftule | 0 datée | 0 | 121 lignes brutes sans début exploitable ; limite acceptée par l’utilisateur |
| Théâtre Vidy-Lausanne | 59 | 44 | dix types, trois lieux et deux horaires restent en revue |
| Arsenic | 11 | 10 | un type éditorial en revue |
| La Grange UNIL | 3 | 3 | lecture déclarée partielle |
| Cinéma CityClub | 13 | 12 | une séance déjà commencée lors de la mesure |
| Cinéma Bellevaux | 5 | 2 | trois séances déjà commencées lors de la mesure |
| Cinéma Oblò | 1 | 1 | une seule occurrence dans la capture |

Ces compteurs décrivent les réponses conservées à l’instant de la passe. Ils ne prouvent pas une exhaustivité durable et ne doivent pas être présentés comme la couverture actuelle de production.

## Échantillon éditorial

Trente occurrences ont été réparties entre 14 sources publiant sur la fenêtre, plusieurs catégories et plusieurs semaines. Pour chaque occurrence, le titre, la date, l’heure, le lieu et la provenance ont été rapprochés de la réponse officielle conservée. Aucun défaut critique de date, heure, lieu, annulation ou doublon certain n’a été relevé dans cet échantillon après la correction Taco’s.

Naftule n’entre pas dans l’échantillon faute d’occurrence datée. Le Romandie y figure avec sa seule sortie publiable ; sa restriction restante est acceptée comme limite non bloquante. L’objectif proposé de 90 % n’est pas revendiqué : l’utilisateur a explicitement choisi de clôturer sans corriger Naftule et Le Romandie.

## Validation technique

- `make check` final : registres valides, syntaxe JavaScript valide et 205 tests Python réussis ; 24 tests ciblés avaient déjà réussi après la correction Taco’s.
- Matrice Playwright : 115 parcours réussis sur Chromium, Firefox, WebKit, mobile Chromium et mobile WebKit.
- Le rejeu final se trouve dans `.artifacts/reception-v1-final-2026-11-24/`.

La construction du candidat, sa publication, la livraison VPS et l’observation publique restent des opérations séparées de ce contrôle local.

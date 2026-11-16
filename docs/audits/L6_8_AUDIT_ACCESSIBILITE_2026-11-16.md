# L6.8 — audit mobile, zoom, clavier et lecteur d'écran

**Date :** 16 novembre 2026  
**Portée :** interface locale existante, sans refonte ni changement de données.

## Score initial

| Dimension | Score | Constat principal |
|---|---:|---|
| Accessibilité | 3/4 | Structure et clavier solides ; recherche sans résultat insuffisamment annoncée |
| Performance | 4/4 | Images différées, rendu progressif et animations bornées |
| Responsive | 3/4 | 320 px sans débordement ; cibles de tablette tactile à renforcer |
| Thème | 2/4 | Palette cohérente à l'écran mais tokens documentés et CSS encore désynchronisés, prévu en L6.9 |
| Intégrité d'implémentation | 4/4 | Système spécifique, sémantique et cohérent avec Samstag |
| **Total** | **16/20** | **Bon — corrections bornées** |

## Verdict d'intégrité

Réussi. L'interface exprime le programme imprimé Samstag : une seule colonne, titres et rubriques structurés, composants natifs (`button`, `dialog`, formulaires étiquetés), palette et typographie spécifiques. Les événements ne sont pas transformés en cartes génériques et le design existant peut être préservé.

## Constats prioritaires

### [P1] Recherche sans résultat non annoncée de façon fiable

- **Emplacement :** `samstag/static/js/main.js`, rendu de `#search-summary` et chargement asynchrone.
- **Impact :** un lecteur d'écran peut ne recevoir aucune annonce quand une recherche passe à zéro résultat ; lors d'une nouvelle requête, `aria-busy` reste à `false` si un programme est déjà affiché.
- **Standard :** WCAG 4.1.3 (messages d'état).
- **Correction :** conserver le résumé vivant pour zéro résultat et signaler chaque requête par `aria-busy` jusqu'à sa résolution.

### [P2] Cibles tactiles réduites sur certaines tablettes larges

- **Emplacement :** `samstag/static/css/style.css`, tailles 44 px limitées à `max-width: 719px`.
- **Impact :** un appareil tactile de 720 px ou plus retrouve des contrôles de 29 à 40 px, moins confortables pour la motricité fine.
- **Standard :** recommandation de cible 44 × 44 px ; le minimum WCAG 2.5.8 de 24 px reste respecté.
- **Correction :** appliquer la même taille confortable aux pointeurs grossiers, indépendamment de la largeur.

### [P2] Texte alternatif d'affiche peu informatif

- **Emplacement :** image de la fiche événement dans `samstag/static/js/main.js`.
- **Impact :** « Visuel de [titre] » répète le titre sans décrire l'image ; aucune description fiable de l'affiche n'est disponible dans les données.
- **Standard :** WCAG 1.1.1.
- **Correction :** traiter l'affiche comme décorative (`alt=""`) puisque tous les faits utiles sont adjacents.

### [P2] Tokens de couleur désynchronisés

- **Emplacement :** `DESIGN.md` et variables/couleurs de `samstag/static/css/style.css`.
- **Impact :** risque de dérive lors d'une évolution ultérieure, sans défaut de contraste actuel.
- **Mesure :** contrastes contrôlés de 6,27:1 à 9,01:1 pour les couples texte/fond principaux.
- **Correction :** lot L6.9 dédié ; ne pas mélanger cette synchronisation au présent correctif.

## Points positifs à préserver

- zoom autorisé par le viewport, contenu fluide à 320 px et dialogues défilables en hauteur dynamique ;
- focus visible, lien d'évitement, ordre de titres cohérent et onglets à navigation fléchée ;
- dialogues natifs avec retour du focus et fermeture par Échap ;
- formulaires étiquetés, messages d'état vivants et boutons à noms accessibles ;
- animations uniquement sous `prefers-reduced-motion: no-preference` ;
- images de grille différées et chargement progressif de « Plus tard ».

## Vérifications existantes avant correction

- 198 tests Python et syntaxe JavaScript valides ;
- 100 E2E de référence sur cinq profils ;
- scénarios dédiés au clavier, au retour du focus, au débordement à 320/390/1100 px et aux images défaillantes.

## Actions recommandées

1. **[P1] `$impeccable harden`** : fiabiliser annonces de recherche et état occupé.
2. **[P2] `$impeccable adapt`** : étendre les cibles 44 px aux pointeurs grossiers.
3. **[P2] `$impeccable polish`** : confirmer la sémantique d'image et les parcours après correction.

Le score sera réévalué après ces corrections. La synchronisation des couleurs reste réservée à L6.9.

## Résultat après correction

| Dimension | Score | Résultat |
|---|---:|---|
| Accessibilité | 4/4 | Messages d'état et images corrigés ; clavier et réduction des animations validés |
| Performance | 4/4 | Aucun changement défavorable |
| Responsive | 4/4 | Cibles 44 px liées au type de pointeur, sans débordement |
| Thème | 2/4 | Dette explicitement conservée pour L6.9 |
| Intégrité d'implémentation | 4/4 | Correctifs intégrés aux composants existants |
| **Total** | **18/20** | **Excellent — reste la synchronisation documentaire L6.9** |

### Correctifs réalisés

- résumé vivant conservé pour annoncer aussi « 0 résultat » ;
- `aria-busy="true"` pendant toute requête, puis retour borné à `false`, y compris après une erreur ou l'annulation d'une requête précédente ;
- champ de recherche relié au résumé et au panneau par `aria-controls` ;
- affiche de fiche déclarée décorative en l'absence de description d'image fiable ;
- cibles de 44 px étendues aux pointeurs grossiers, indépendamment de la largeur ;
- scénarios E2E ajoutés pour zéro résultat, tablette tactile large et `prefers-reduced-motion`.

### Validation finale

- `make check` : 198 tests Python, registres et syntaxe JavaScript valides ;
- 15 scénarios accessibilité ciblés réussis sur cinq profils ;
- matrice complète : 115 E2E réussis sur cinq profils en 5 min 36 s ;
- détecteur Impeccable exécuté une fois : avertissement de hiérarchie plate classé faux positif car le template Jinja non rendu empêchait la lecture de sa feuille CSS ; avis sur couleurs, tailles et rayons conservés comme entrée de L6.9.

### Limites

- aucune session sur appareil physique ni avec VoiceOver/NVDA réel ; les contrôles portent sur sémantique DOM, clavier, médias CSS et moteurs de navigateur ;
- la désynchronisation des tokens n'est volontairement pas corrigée dans ce lot ;
- aucune livraison ou modification de production.

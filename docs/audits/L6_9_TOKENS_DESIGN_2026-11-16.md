# L6.9 — synchronisation des tokens de design

## Périmètre

Synchroniser le contrat visuel de `DESIGN.md` avec l'identité approuvée et déjà
rendue par le CSS, sans refonte ni modification des valeurs affichées.

## Constat

Le CSS utilisait depuis le 22 octobre l'accent bleu `#243bdb`, l'en-tête papier
et six couleurs fixes de rubrique. Le préambule de `DESIGN.md` décrivait encore
l'ancienne identité rose `#ff2e88`, une barre noire et trois styles de rubrique.
Les couleurs approuvées étaient aussi répétées littéralement dans les règles CSS.

## Correction

- le contrat documentaire décrit désormais l'accent bleu, l'en-tête papier et
  les six identités de rubrique effectivement approuvées ;
- les 14 couleurs utiles portent le même nom et la même valeur dans `DESIGN.md`
  et dans `:root` ;
- les couleurs de rubrique, le repli média et le survol du bouton principal
  utilisent leurs variables CSS nommées ;
- les anciens tokens `fluo`, `rose-ink` et `rose-pale` sont retirés ;
- un test de contrat empêche une nouvelle divergence entre document et CSS.

Les valeurs calculées avant et après sont identiques : le lot ne modifie ni la
palette visible, ni la typographie, ni la géométrie de l'interface.

## Vérifications

- `make check` : 200 tests Python, registres valides et syntaxe JavaScript valide ;
- contrat de tokens : deux scénarios dédiés réussis ;
- parcours « préférences enregistrées et Pour moi réversible » : cinq profils
  réussis sur Chromium, Firefox, WebKit et les deux profils mobiles ;
- `git diff --check` sans erreur.

## Limites

Aucun navigateur physique, site distant, VPS, Render ou donnée événementielle
n'a été modifié. La matrice E2E complète de 115 parcours reste celle du lot L6.8 ;
le présent lot ajoute une validation ciblée de cinq parcours, car les valeurs
visuelles ne changent pas.

# Plan d’implémentation Samstag

**État de référence : 1er novembre 2026.**
**Objectif :** rendre le développement, la collecte et l’exploitation de Samstag reproductibles, fiables et faciles à reprendre, sans modifier le design ni élargir silencieusement le périmètre éditorial.

Ce plan découle de l’[audit du 1er novembre](audits/AUDIT_2026-11-01.md). Il organise le travail en petits lots indépendants. Chaque lot doit conserver le site utilisable et produire une preuve vérifiable.

## Principes de mise en œuvre

1. Une session traite un objectif borné et se termine par des tests, un bilan et la mise à jour de la passation.
2. Aucun test de collecteur ne doit inventer de date, d’heure, d’adresse ou d’événement.
3. Les fixtures locales et bases jetables précèdent tout appel réel à une source.
4. Un changement d’organisation ne doit pas être mêlé à un changement fonctionnel.
5. Le design actuel est conservé, sauf décision explicite distincte.
6. Render reste hors périmètre. Toute intervention sur la production Infomaniak nécessite l’autorisation applicable et un retour arrière préparé.
7. Un canal inventorié, un lecteur fonctionnel et une source autorisée à publier sont trois états différents.


## Ordre d'exécution actif — GO 0 (20 décembre 2026)

Ce tableau pilote la finalisation du produit ; les lots L0–L6 et leur historique ci-dessous restent la référence technique. Toujours commencer par le premier travail actionnable ; traiter un seul sous-lot par exécution autonome. Aucune fusion/déploiement ne contourne AGENTS.md.

| Priorité / identifiant | Travail | Critère de fin | État initial |
|---|---|---|---|
| P0 / A0 | Découpler main des deux anciens services Render (accord préalable), vérifier leur état et le réglage autoDeploy | Les fusions ne déclenchent plus de déploiement Render non autorisé, ou accord explicite documenté pour l'effet | Bloqué par accord ; PR possibles |
| P0 / A1 (L2/L3) | Audit qualité public GET seul : santé, événements, sources, fraîcheur, dates, lieux, preuves, doublons probables ; distinguer compteurs et limites | Rapport daté, chiffres reproductibles, anomalies et correctif prioritaire ; aucune modification de données | Prêt, prochaine mission |
| P1 / A2 (L2) | Diagnostiquer et réparer un lecteur à la fois : Lausanne Tourisme (accès), CityClub, Oblò, MAD (non automatique) ; prioriser régressions reproductibles | Fixture réelle autorisée ; erreur expliquée ; tests de succès/échec ; pas de publication automatique forcée | 4 incidents au 20/12 |
| P1 / A3 (L4) | Préparer la livraison infomaniak de la correction de fraîcheur des alertes et des corrections prêtes ; confirmer version réellement en place | CI verte, paquet et rollback prêts ; livraison uniquement autorisée, contrôle public et prochaine passe | Correctif L4 déjà sur main, livraison non vérifiée |
| P1 / A4 (L4) | Sauvegarde hors VPS et alertes, selon politique existante | RPO/RTO mesurés, restauration isolée, test d'alerte reçu ; accord sur accès, destination et activation | Non prouvé |
| P2 / A5 (L2/L3/L6) | Améliorer couverture des bars, cinéma et programmes diurnes ; résoudre les anomalies mesurées, pas de quota de sources fictif | Échantillon de preuves officielles, couverture mesurée et aucune régression de qualité | À prioriser sur audit A1 |
| P3 / A6 (L5) | Reprendre R4 qualité/stockage et R5–R7 uniquement si utile à la fiabilité ou à la livraison | Compatibilité et tests ; changements structurels séparés | R0–R3 et R4 agenda fusionnés ; reste à faire |
| P3 / A7 (L6) | Finaliser l'expérience publique et mesurer mobile/performance, sans refonte | E2E, vérification mobile et parcours principaux, données fiables | Après stabilisation |

Critères proposés de bêta fiable : aucune erreur silencieuse ; 100 % des actifs diagnostiqués par passe ; 100 % des fiches publiées avec date, lieu et preuve source vérifiables (heure inconnue admise si affichée comme telle) ; aucun doublon certain dans l'échantillon ; fraîcheur conforme aux seuils existants ; suivi de 7 jours sans incident majeur non traité, restauration et procédure d'alerte éprouvées. Les objectifs ne sont pas des mesures acquises. Préférer des corrections de collecte à une réorganisation esthétique.

## Vue d’ensemble

| Lot | Résultat recherché | Dépend de | État |
|---|---|---|---|
| L0 | Référence documentaire et suivi communs | Audit | Terminé |
| L1 | Environnement local et CI reproductibles | L0 | Terminé |
| L2 | Diagnostics de collecte fiables | L1 | Terminé |
| L3 | Qualité des événements et dédoublonnage | L2 | Prêt |
| L4 | Exploitation, sauvegardes et alertes prouvées | L1, L2 | Préparé |
| L5 | Architecture interne progressivement clarifiée | L1 à L4 | À faire |
| L6 | Performance, SEO et accessibilité mesurés | L3 | À faire |

Le suivi quotidien se trouve dans [SUIVI_IMPLEMENTATION.md](SUIVI_IMPLEMENTATION.md). Les dépendances sont représentées dans [implementation-roadmap.mmd](diagrams/implementation-roadmap.mmd).

## L0 — Référence documentaire et suivi

### But

Disposer d’un seul point d’entrée qui indique l’état courant, les décisions actives et le prochain travail autorisé.

### Tâches

- [x] `L0.1` Auditer le site public, le code, les collecteurs et le dossier local.
- [x] `L0.2` Créer le présent plan, le suivi et les diagrammes Mermaid.
- [x] `L0.3` Créer `docs/ETAT_ACTUEL.md`, court et réécrit à chaque étape importante.
- [x] `L0.4` Réviser `README.md`, `PRODUCT.md` et `docs/EXPLOITATION.md` pour retirer les informations devenues fausses.
- [x] `L0.5` Classer les anciens documents comme historiques sans supprimer leurs preuves.
- [x] `L0.6` Ajouter un index des preuves externes absentes du dépôt et de leur emplacement.

### Critères de fin

- Un nouvel intervenant identifie en moins de cinq minutes le domaine public, le dépôt, la branche de référence, l’architecture, l’état des collecteurs et la prochaine tâche.
- Les documents actifs ne disent plus que le domaine est indécis ou que le site est uniquement accessible par tunnel.
- Les documents historiques portent une date et ne sont pas présentés comme l’état courant.

## L1 — Développement reproductible et CI

### But

Permettre à un nouveau checkout d’installer, tester et lancer Samstag avec des commandes stables et sans utiliser une base de production.

### Tâches

- [x] `L1.1` Déclarer Python 3.12 comme version de développement de référence.
- [x] `L1.2` Ajouter `.env.example` sans secret, avec une base locale absolue et la collecte sur visite désactivée.
- [x] `L1.3` Ajouter des commandes uniques : `setup`, `dev`, `test`, `e2e`, `check` et `report`.
- [x] `L1.4` Choisir et documenter un verrouillage reproductible des dépendances Python.
- [x] `L1.5` Rendre les chemins E2E indépendants d’un `.venv` portant un nom imposé.
- [x] `L1.6` Ajouter une CI Linux moderne : tests Python, syntaxe JavaScript, validation JSON et contrôle E2E selon la portée.
- [x] `L1.7` Ajouter une validation de schéma pour `sources.json`, `venues.json` et `bars.json`.

### Critères de fin

- Un checkout neuf exécute la suite Python complète avec une procédure unique documentée.
- La CI échoue sur un test métier cassé, un JSON invalide ou une erreur de syntaxe JavaScript.
- Aucune commande de développement ne contacte les 37 sources par défaut.
- Aucune donnée fictive n’apparaît sans activation explicite du mode démonstration.

## L2 — Diagnostics de collecte fiables

### But

Faire en sorte qu’un statut de source dise précisément si la source répond, si le lecteur fonctionne, quelle portion a été lue et si des événements peuvent être publiés.

### Tâches

- [x] `L2.0` Couvrir les 39 canaux du registre : diagnostic des 37 actifs et visibilité explicite des 2 désactivés, sans confondre canaux, lieux et bars inventoriés.
- [x] `L2.1` Remplacer les retours tuple résiduels Docks/Romandie par `CollectionResult`.
- [x] `L2.2` Ajouter les tests « toutes les fiches échouent » et « une partie des fiches échoue ».
- [x] `L2.3` Distinguer quatre dimensions : accès, parsing, complétude de la passe, qualification éditoriale.
- [x] `L2.4` Ajouter un identifiant de passe et des compteurs par source : pages attendues/lues, observations, candidats, refus, publications et retraits.
- [x] `L2.5` Rendre `/api/health` actionnable : incident réel séparé d’une limitation connue et permanente.
- [x] `L2.6` Diagnostiquer uniquement le MAD, préserver les preuves et corriger son lecteur si la source officielle le permet.
- [x] `L2.7` Définir la rétention des journaux et observations techniques.

### Critères de fin

- Une panne de toutes les fiches ne peut plus être déclarée `empty` ou `ok`.
- Une source volontairement bornée n’empêche pas à elle seule de voir un incident nouveau.
- Le rapport d’une passe explique l’écart entre entrées lues et sorties publiques.
- Le MAD est soit rétabli, soit explicitement désactivé de la publication automatique avec justification datée.

## L3 — Qualité des événements et dédoublonnage

### But

Réduire les doublons sans fusionner des représentations distinctes ni perdre les preuves officielles.

### Tâches

- [x] `L3.0` Préparer l'ordre d'exécution, les règles de sécurité et les contrôles dans [PLAN_L3_QUALITE_DOUBLONS.md](PLAN_L3_QUALITE_DOUBLONS.md).
- [x] `L3.1` Transformer le cas « Mike D / Mike D 5D » en fixture et test de régression.
- [x] `L3.2` Calculer des candidats au rapprochement sur lieu canonique, date et heure.
- [x] `L3.3` Donner priorité à la source officielle lorsque les occurrences sont confirmées comme identiques.
- [x] `L3.4` Mettre en revue les rapprochements ambigus au lieu de les fusionner automatiquement.
- [x] `L3.5` Conserver toutes les URL de preuve après rapprochement.
- [x] `L3.6` Ajouter un rapport des doublons probables sans modifier les données.
- [x] `L3.7` Contrôler à la source les horaires atypiques de Taco’s avant toute correction.

### Critères de fin

- Le cas Mike D ne produit plus deux sorties publiques identiques.
- Deux spectacles distincts au même lieu et à la même heure restent séparés.
- Chaque fusion est explicable par ses sources et peut être annulée.
- Le nombre de rapprochements automatiques et ambigus apparaît dans le rapport.

## L4 — Exploitation et reprise après incident

### But

Prouver que le service peut être surveillé, sauvegardé et restauré sans dépendre d’une seule machine.

### Tâches

- [x] `L4.0` Préparer l'ordre d'exécution, les autorisations et les preuves dans [PLAN_L4_EXPLOITATION.md](PLAN_L4_EXPLOITATION.md).
- [x] `L4.1` Vérifier sur le VPS les unités, versions, variables non secrètes et empreintes réellement actives. Contrôle en lecture seule du 2 novembre : service sain, version `ed42492` identifiée par empreintes.
- [x] `L4.2` Confirmer une clé de session persistante et `COOKIE_SECURE=1` sans révéler les secrets. Les deux sont configurés ; aucune valeur secrète n'a été lue ni consignée.
- [x] `L4.3` Désactiver et authentifier `/api/refresh` dans Flask, en plus du blocage Nginx. Livré et vérifié le 2 novembre : public 403, Flask direct GET 405 et POST non autorisé 404.
- [ ] `L4.4` Automatiser une copie chiffrée hors VPS avec rétention définie.
- [x] `L4.5` Tester une restauration dans un fichier isolé : intégrité, comptages et lecture applicative. Exercice distant réussi avant la livraison du 2 novembre.
- [x] `L4.6` Définir RPO 24 h, RTO 4 h et procédure de retour arrière ; mesure distante encore requise.
- [ ] `L4.7` Alerter avant que les événements d’une source importante deviennent invisibles après 24 heures. Calcul corrigé localement pour les lecteurs partiels réussis ; activation et réception d'un test encore requises.
- [x] `L4.8` Définir la conservation et l’accès aux retours utilisateurs. Automatisation après migration SQLite versionnée.
- [x] `L4.9` Documenter un journal de livraison : commit, sauvegarde, vérifications et rollback. Paquet applicatif complet et retour arrière préparés le 2 novembre.

### Critères de fin

- Une sauvegarde hors VPS et sa restauration ont été vérifiées et datées.
- Une alerte de test a été reçue sans provoquer d’incident public.
- La route de rafraîchissement reste inaccessible publiquement même si le proxy est contourné.
- La version déployée est reliée à un commit revu et à une procédure de retour arrière.

## L5 — Clarification progressive de l’architecture

### But

Réorganiser le code par responsabilités sans réécriture globale et sans modifier simultanément le comportement des collecteurs.

Le [plan détaillé de réorganisation](PLAN_REORGANISATION_CODE.md) découpe ce chantier en sessions R0 à R7, avec pilote Vidy, contrôles et retour arrière. Les changements fonctionnels L5.5 à L5.7 restent des lots distincts du rangement.

### Ordre proposé

1. `L5.1` Introduire un paquet `samstag/` et conserver temporairement les points d’entrée actuels comme wrappers.
2. `L5.2` Séparer routes web, domaine agenda, stockage et collecte.
3. `L5.3` Extraire le client HTTP et les politiques de délai/encodage.
4. `L5.4` Déplacer les lecteurs dans `collection/adapters/` avec un module nommé par source ou format.
5. `L5.5` Remplacer le dispatch conditionnel par un registre explicite d’adaptateurs.
6. `L5.6` Ajouter des migrations SQLite versionnées et testées sur une copie isolée.
7. `L5.7` Définir des objets de contrat pour événement brut, décision qualité et occurrence publique.
8. `L5.8` Séparer l’instance WSGI des effets de bord d’initialisation.

### Critères de fin

- Les anciennes commandes restent fonctionnelles pendant la transition.
- Chaque déplacement passe les tests avant le déplacement suivant.
- Une PR d’architecture ne change pas les sorties publiques attendues.
- Le schéma d’une base existante peut évoluer et revenir en arrière selon une procédure documentée.

## L6 — Produit, performance et visibilité

### Décision produit actée le 1er novembre 2026

Inclure les événements diurnes dans les catégories déjà admises, à Lausanne et dans les communes immédiatement voisines. Les expositions et longues périodes ne sont pas automatiquement incluses par cette décision. Préserver les exclusions et la validation des dates, horaires et lieux.

### Tâches

- [ ] `L6.1` Inclure les événements diurnes : retirer le rejet systématique de 6 h à 16 h 59, vérifier les filtres propres aux adaptateurs et aux registres, tester les frontières de journée et les périodes d’affichage, puis mesurer la couverture sur une base isolée. Conserver les preuves et les contrôles de qualité ; livraison de production séparée et autorisée.
- [ ] `L6.2` Définir un contrat API public allégé, distinct des preuves internes.
- [ ] `L6.3` Mesurer puis activer la compression et une stratégie de cache adaptée.
- [ ] `L6.4` Actualiser les données au retour sur un onglet ancien, avec fréquence bornée.
- [ ] `L6.5` Paginer ou charger progressivement « Plus tard » sans casser la recherche.
- [ ] `L6.6` Créer des URL événement partageables avec métadonnées sociales.
- [ ] `L6.7` Ajouter `robots.txt` et un sitemap après validation du modèle d’URL.
- [ ] `L6.8` Réaliser un audit mobile, zoom, clavier et lecteur d’écran avec correctifs bornés.
- [ ] `L6.9` Synchroniser les tokens de `DESIGN.md` avec les couleurs réellement approuvées.

### Avancement diurne au 1er novembre 2026

Code local adapté : validation sans exclusion horaire, confirmation Vidy et enrichissement JazzOnze+ en journée, période « Aujourd’hui » de 6 h à 6 h le lendemain. Contrôles synthétiques sur base isolée ; aucune mesure de couverture des programmes réels et aucune livraison en production. `L6.1` reste ouvert pour ces deux étapes.

### Critères de fin

- Les mesures avant/après montrent le gain de poids et de temps de rendu.
- Une fiche partagée expose le bon titre, la bonne description et la bonne image quand elle existe.
- Les parcours principaux restent utilisables à 320 px, au clavier et avec zoom à 200 %.
- Le design approuvé reste reconnaissable.

## Première séquence recommandée

### Session A — Base de développement

Terminée le 1er novembre 2026 : documentation actuelle, environnement local sûr, dépendances verrouillées, commandes stables, schémas JSON et CI.

### Session B — CI et registres

Traiter `L1.4` à `L1.7`. Sortie attendue : contrôle automatique d’un checkout neuf et validation des trois registres JSON.

### Session C — Premier défaut de collecte

Traiter `L2.1` et `L2.2` uniquement. Sortie attendue : une panne Docks/Romandie correctement classée, tests ciblés et aucun appel général aux sources.

### Session D — MAD ciblé

Traiter `L2.6` uniquement. Lire d’abord le diagnostic public, puis consulter la seule source MAD si nécessaire. Sortie attendue : lecteur rétabli ou décision explicite et réversible.

### Session E — Dédoublonnage conservateur

Commencer par `L3.1`, `L3.2` et `L3.6` sur des données de test et une base isolée, sans modifier les données. Traiter ensuite `L3.3` à `L3.5` seulement après contrôle du rapport. Sortie attendue : correction du cas Mike D sans fusion risquée. Le contrôle Taco's `L3.7` reste une session ciblée distincte.

## Règle de mise à jour du suivi

À chaque session :

1. déplacer les tâches concernées dans la bonne section de `SUIVI_IMPLEMENTATION.md` ;
2. inscrire la date, la branche ou le commit, les tests et les limites ;
3. mettre à jour les classes `done`, `doing`, `blocked` ou `todo` dans `implementation-roadmap.mmd` ;
4. ajouter un court résumé à `PASSATION_PROJET.md` ;
5. ne marquer un lot terminé que lorsque tous ses critères de fin sont vérifiés.

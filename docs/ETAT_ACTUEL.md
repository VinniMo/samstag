# État actuel de Samstag

**Référence mise à jour le 16 novembre 2026.** Ce document est le point d’entrée pour reprendre le projet. La passation conserve l’historique détaillé ; ce fichier décrit uniquement l’état courant vérifié ou explicitement limité.

## Références

| Élément | Valeur |
|---|---|
| Site public | [samstagloz.ch](https://samstagloz.ch) |
| Production de référence | application Flask sur VPS Infomaniak |
| Dépôt | `https://github.com/VinniMo/samstag.git` |
| Branche locale en cours | `codex/l6-9-design-tokens` |
| Dernier lot local validé | L6.9, contrat de tokens synchronisé sans changement visuel |
| Commit déployé vérifié | `b593dc6`, livré et contrôlé le 2 novembre |
| Autre application | `VinniMo/lausanne-events` / Vercel, hors production Samstag |

## Instantané public contrôlé

Le 1er novembre 2026, les API publiques ont renvoyé 322 événements, 19 lieux représentés et 2 675 éléments de collecte. La configuration publique comprenait 39 sources, dont 37 actives et 24 autorisées à publier sous conditions. Le code local en autorise désormais 23 après la désactivation automatique du MAD.

La santé déclarée était dégradée : 23 sources `ok`, 5 `partial`, 5 `needs_adapter`, 3 `empty` et 1 `error` pour le MAD. Ces états sont provisoires : l’inventaire ne prouve pas le bon fonctionnement d’un lecteur et les drapeaux v3 demandent encore validation.

Les mesures détaillées sont dans [audits/AUDIT_2026-11-01.md](audits/AUDIT_2026-11-01.md) et [audits/2026-11-01-mesures.json](audits/2026-11-01-mesures.json).

## Architecture active

L’application est un monolithe Flask/Python avec interface HTML/CSS/JavaScript et persistance SQLite. Les lecteurs de sources alimentent des observations, une décision qualité et des éléments publiables. Gunicorn sert l’application derrière Nginx ; la collecte planifiée est documentée avec systemd.

Les responsabilités sont séparées dans le paquet `samstag` : web, domaine, stockage versionné, collecte, lecteurs et configuration. L5.1 à L5.8 sont terminés localement ; les lots non fusionnés et leur livraison restent séparés.

## Fonctions présentes

- navigation par périodes, catégories et recherche ;
- fiches détaillées et liens publics officiels, avec preuves conservées en interne ;
- préférences locales de thèmes et lieux ;
- partage et collecte de retours ;
- diagnostics de santé et de sources ;
- conservation des observations de collecte.

## Périmètre et règles actives

Bars, clubs, concerts, spectacles et cinéma ; Lausanne et communes immédiatement voisines ; plusieurs semaines de programme. Décision du 1er novembre : inclure les événements diurnes dans les catégories déjà admises. `L6.1` est terminé localement : code testé et mesure réelle sur base isolée, avec 67 séances diurnes publiables sur une passe de 311 sorties. La livraison de production reste séparée. Instagram est reporté. Buzz Club, Satellite et les bibliothèques sont exclus. Une annonce de location de salle sans événement public est rejetée. Aucune information manquante ne doit être inventée.

## Validation disponible

- 200 tests Python réussis sous Python 3.12 avec les dépendances verrouillées ;
- 115 parcours E2E réussis sur cinq profils avec la base isolée et syntaxe JavaScript contrôlée ;
- trois registres JSON validés par schéma, unicité et références croisées ;
- CSS et JavaScript publics identiques aux fichiers locaux par empreinte ;
- réponses publiques et comptages archivés dans l’audit.

Python 3.12 est la référence reproductible. Les commandes `make setup`, `dev`, `test`, `e2e`, `check` et `report` utilisent un environnement local protégé. Le workflow GitHub est actif. Le 2 novembre, le service, HTTPS, la session, le cookie sécurisé, la sauvegarde quotidienne et une restauration distante isolée ont été contrôlés. Aucun test sur téléphone physique ni observation sur 24 heures n'a été réalisé.

## Points restant à traiter

- le MAD reste suivi mais sa publication automatique locale est désactivée tant que ses fiches liées sont illisibles ;
- la sauvegarde locale et la restauration isolée sont prouvées, mais la copie hors VPS ne l'est pas encore ;
- le calcul des trois fausses alertes est corrigé, revu et fusionné dans `main` ; aucun envoi n'est activé et cette correction n'est pas encore livrée sur le VPS.

## Prochaine étape

Les lots L0 à L3 sont terminés localement. L3 rapproche le cas Mike D vers la fiche officielle sur une base isolée, conserve toutes les preuves et laisse les cas ambigus séparés. Le contrôle ciblé de Taco's confirme que l'horaire 20:26 est explicitement publié par la source officielle ; aucune correction n'est nécessaire.

L4 a livré son sous-lot applicatif le 2 novembre après sauvegarde et restauration isolée. La production exécute `b593dc6` : Nginx et Flask protègent la route administrative, 39 canaux sont visibles, 37 actifs et 23 automatiques. Le premier cycle complet a publié 414 sorties et la version est restée stable sans redémarrage pendant dix minutes. L'ancien dossier `ed42492` reste disponible pour retour arrière. Le calcul des trois fausses alertes découvertes après livraison a été fusionné dans `main` par la PR no 14 au commit `3708ba5`, sans activation ni envoi. La copie externe, la livraison VPS de cette correction et la réception d'une alerte de test restent à réaliser. Voir le [rapport de livraison](audits/L4_LIVRAISON_VPS_2026-11-02.md) et le [plan L4](PLAN_L4_EXPLOITATION.md).

L6.1 à L6.9 sont terminés localement. Le contrat v1 de `/api/events` sépare les faits d'affichage des preuves et données techniques, avec une réduction de 41,7 % du JSON compact sur la fixture publique. La réponse Flask négocie ensuite gzip, un `ETag` et un cache frais de 60 secondes ; la fixture HTTP passe de 358 488 à 86 228 octets, soit 75,9 % de moins. Un onglet redevenu visible se rafraîchit silencieusement après cinq minutes. « Plus tard » rend sept journées par bloc, soit 84 % d'occurrences en moins dans son DOM initial, sans limiter la recherche. Chaque sortie publique possède une URL `/events/<id>` avec métadonnées sociales issues des seuls faits publiés. `robots.txt` autorise les pages, écarte `/api/` de l'indexation et déclare un sitemap limité aux sorties publiques. L'audit L6.8 a renforcé les annonces de recherche, les cibles tactiles larges, la sémantique des affiches et la validation des animations réduites, sans refonte. L6.9 aligne désormais le contrat de `DESIGN.md` et les variables CSS sur l'identité bleue et les six couleurs de rubrique approuvées, à valeurs visuelles constantes. Les opérations restantes portent sur L4/R7 et requièrent une autorisation distincte pour GitHub ou le VPS. Le détail et les critères de fin se trouvent dans [PLAN_IMPLEMENTATION.md](PLAN_IMPLEMENTATION.md). Le statut court se trouve dans [SUIVI_IMPLEMENTATION.md](SUIVI_IMPLEMENTATION.md).

## Réorganisation locale — 16 novembre 2026

R2, R3 et les règles de programme R4 sont fusionnés par les PR no 25 à 27. La fin de R4, R5, R6, la préparation R7 et L5.5 à L5.7 sont validées localement : qualité, stockage SQLite et migrations, application web, configuration, collecte, commandes, contrats de données et modèle Infomaniak utilisent le paquet `samstag`. Les anciens relais racine ont été retirés. `make check` réussit avec 184 tests et la matrice complète passe 85 E2E après L6.2. La préparation R7 a produit et vérifié une archive du commit R6, puis validé sauvegarde, restauration et lecture applicative sur une base isolée. La publication GitHub attend une autorisation explicite distincte. La livraison VPS, les contrôles publics et le prochain cycle de collecte nécessitent une autorisation de production séparée ; aucun VPS ou Render n'a été modifié. Voir le [plan de réorganisation](PLAN_REORGANISATION_CODE.md).

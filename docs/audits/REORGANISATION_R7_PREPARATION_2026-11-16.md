# Réorganisation R7 — préparation locale de la livraison

**Date :** 16 novembre 2026

**Candidat :** commit `6498cc3ffa26375ed3b72e03a609dec5e2a346f9`

**Périmètre :** archive d’exécution, contrôle d’intégrité, exercice de sauvegarde/restauration et critères de livraison.

**Hors périmètre :** publication GitHub, accès VPS, changement de production, Render et appels aux sources réelles.

## Candidat vérifié

`deploy/infomaniak/prepare_release.py` a construit localement `samstag-6498cc3ffa26.tar.gz` depuis le commit, et non depuis l’arbre de travail. L’archive contient 73 fichiers d’exécution. Son empreinte locale est :

```text
e2125d5ebfe579093d081158ba66240a7a4ce96860be19dbe454e5dbafd65383
```

Le fichier latéral SHA-256 est valide. Après extraction, `verify_release.py` contrôle 74 empreintes, manifeste inclus. L’archive exclut tests, documentation, fixture E2E, environnement privé et bases. Un test applicatif exécuté depuis le dossier extrait obtient HTTP 200 pour l’accueil, `/api/events` et `/api/health` avec une base temporaire explicite.

## Sauvegarde et restauration isolées

Une base neuve créée par le stockage empaqueté a été sauvegardée avec l’API SQLite, puis restaurée dans un autre fichier. Les deux fichiers mesurent 106 496 octets et partagent l’empreinte :

```text
ef053cf60fb56ea5b1d4a649103ec480d42c137b4884d2315b0a6ca9d5debdf6
```

L’intégrité vaut `ok`, les neuf tables attendues sont lisibles et l’application répond sur `/api/events` et `/api/health` avec la copie restaurée. Cet exercice prouve le mécanisme local, pas l’état ni la durée de reprise du VPS.

## Conditions de livraison et retour arrière

La future opération autorisée devra :

1. constater la version, les services, le timer, la santé et la fraîcheur avant changement ;
2. créer une sauvegarde SQLite cohérente, la restaurer dans un fichier isolé et conserver l’application active entière ;
3. vérifier l’empreinte de l’archive revue avant remplacement atomique du code ;
4. contrôler accueil, événements, santé, sources, refus de la route administrative et journaux ;
5. observer le prochain passage de collecte et la sauvegarde planifiée avant de supprimer un retour arrière ;
6. restaurer immédiatement l’ancien dossier applicatif si le service ou une API essentielle échoue ; préserver la base en échec avant toute décision séparée de restauration des données.

## Limite d’autorisation

R7 n’est pas livré. Les contrôles publics, l’identification de la version effectivement servie et le prochain passage de collecte ne peuvent être validés qu’après une autorisation explicite d’intervention sur le VPS. Render reste hors périmètre et inchangé.

# L5.7 — contrats de données

**Date :** 16 novembre 2026

**Périmètre :** frontières entre lecteurs, qualité, stockage SQLite et occurrence publique.

**Hors périmètre :** changement du JSON public, nouvelle règle éditoriale, appel aux sources, migration de base et livraison.

## Implémentation

`samstag/domain/contracts.py` définit trois objets immuables :

- `RawEvent` copie défensivement la sortie d'un lecteur, conserve ses champs additionnels et refuse une structure ou des champs textuels connus mal typés ;
- `QualityDecision` associe l'événement à un statut connu, un motif et, après stockage, ses preuves ;
- `PublicOccurrence` exige un identifiant et associe les preuves conservées au dictionnaire public.

Les contrats ne remplacent pas les dictionnaires aux interfaces existantes. Leur sérialisation restitue la même forme : un adaptateur peut garder ses champs propres, une décision d'évaluation n'invente pas `evidence_urls`, et l'occurrence publique reste l'événement aplati avec cette liste.

## Intégration

- `assess()` valide l'entrée brute et construit chaque décision via le contrat qualité ;
- `publicly_visible()` refuse une décision structurellement invalide avant la réévaluation métier ;
- `stage_collection()` valide la décision avant toute écriture ;
- `collection_items()` reconstruit des décisions validées depuis SQLite ;
- `list_public_events()` construit explicitement l'occurrence publique finale.

`ContractError` hérite de `ValueError`, donc le runner conserve son traitement existant des enregistrements mal formés sans arrêter une passe complète.

## Compatibilité vérifiée

- huit tests dédiés : copies défensives, champs additionnels, absence de valeurs inventées, statut inconnu, preuves facultatives et identifiant public obligatoire ;
- 44 tests ciblés des contrats, du pipeline et du service ;
- `make check` : registres et JavaScript valides, 178 tests Python réussis ;
- `make e2e` : 85 parcours réussis sur Chromium, Firefox, WebKit et leurs profils mobiles ; instantané public isolé de 355 événements.

Le premier lancement E2E a été refusé par le bac à sable lors de l'ouverture du port local. Le même contrôle a ensuite réussi hors de cette restriction, sans accès à un service distant.

Aucun site source, base publique, VPS, service Render ou production n'a été modifié. Le lot L5 est terminé localement ; publication GitHub et livraison R7 restent des opérations séparées.

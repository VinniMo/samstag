# Livraison V1 sur le VPS Infomaniak — 24 novembre 2026

## Résultat

La V1 issue du commit `ec58b1089ff9c6a41be0f0749b7098497ee15b70` est en production sur `https://samstagloz.ch`. La branche `codex/l6-9-design-tokens` est publiée sur `VinniMo/samstag`. La branche principale distante n'a pas été modifiée.

L'archive livrée est `.artifacts/releases/v1-final-2026-11-24/samstag-ec58b1089ff9.tar.gz`, SHA-256 `7f3733e6db32553af41639463795c0f8022571ce6e590d990a6bc7f8f1ef3c69`. Le VPS a vérifié l'empreinte extérieure et les 80 empreintes internes avant l'échange atomique de `/opt/samstag/app`.

## Sauvegarde et retour arrière

- Sauvegarde avant livraison : `/var/lib/samstag/backups/samstag-20261124T160425171797Z.sqlite3`, 32 550 912 octets, SHA-256 `a852d0d476548e60504a38923afbfd0be14cba1d4690e211acd7b925c059aaf2`, intégrité SQLite `ok`.
- Restauration isolée vérifiée dans `/var/lib/samstag/restore-tests/pre-20261124T160425Z.sqlite3` : même taille, même empreinte, mêmes compteurs et intégrité `ok`.
- Ancienne application conservée dans `/opt/samstag/rollback/app-20261124T160425Z-b593dc6`.
- Sauvegarde supplémentaire avant correction de donnée : `/var/lib/samstag/backups/samstag-20261124T161139154663Z.sqlite3`, 32 661 504 octets, SHA-256 `775f6a781d7d48a6e97701f2aa1241737d3f1c105f621a0ad85d50a4f9a32e60`, intégrité `ok`. La rétention à huit copies a supprimé automatiquement la plus ancienne copie du 19 novembre.

## Contrôles après livraison

- `samstag.service` actif depuis le 24 novembre à 17:05:56 Europe/Zurich, même PID principal et zéro redémarrage au contrôle du 25 novembre.
- `samstag-backup.timer` actif et activé au démarrage ; Cockpit Immobilier resté actif et non modifié.
- Accueil, événements, santé, sources, robots et sitemap : HTTP 200.
- Accès administratif public refusé ; aucune collecte manuelle déclenchée pour le test.
- Version installée confirmée par `RELEASE.json` : commit `ec58b1089ff9`, 79 fichiers d'exécution.
- Aucun avertissement ou erreur du service depuis la livraison au niveau `warning` ou supérieur.

Le premier cycle de la nouvelle version a contrôlé 37 sources et publié 235 sorties. Le cycle observé le 25 novembre de 09:28:07 à 09:29:27 a de nouveau contrôlé 37 sources et publiait 250 sorties. L'état global reste `degraded` uniquement à cause de `SRC_L004` MAD Club, incident connu, non automatique et accepté dans cette réception.

## Correction de donnée après livraison

Le premier contrôle public a montré une ancienne fiche Taco's encore visible pendant sa fenêtre de fraîcheur de 24 heures, à côté de la fiche désormais retenue par le lecteur corrigé. Après la sauvegarde supplémentaire, la seule ancienne fiche `0ca19cbd852fda642dac46ad` a été classée `superseded` avec le motif `duplicate_feed_entry`. Son contenu, son observation et ses preuves sont conservés.

Après cette correction : 250 sorties publiques, aucun doublon certain selon titre normalisé, lieu, date et heure, et aucune occurrence Buzz Club, Satellite ou bibliothèque dans l'API.

## Points encore ouverts

- Observation de 72 heures engagée jusqu'au 27 novembre 2026 à 17:06 Europe/Zurich par l'automatisation `observation-v1-samstag-72-h`. Elle est en lecture seule et tolère uniquement l'incident MAD déjà connu.
- Copie chiffrée hors VPS : une clé locale privée a été préparée hors dépôt, mais l'export de la base a été bloqué avant transfert car il nécessite une autorisation explicite portant sur cette donnée potentiellement sensible et sa destination sur le Mac.
- Alerte de test reçue : impossible à prouver sans fournisseur et destinataire privé configurés. Aucun destinataire ne doit être inventé ni inscrit dans le dépôt.
- Naftule et Romandie restent les deux limites fonctionnelles explicitement acceptées. Aucun taux de couverture de 90 % n'est revendiqué.
- Aucun changement Render.

# Développer et terminer un projet — méthode appliquée à Samstag

Guide proposé le 23 novembre 2026. Il sert à piloter le travail avec un assistant de développement. Il ne déclenche aucune collecte, publication ou livraison et ne remplace pas le [plan de clôture V1](PLAN_CLOTURE_V1.md).

## 1. Partir du service rendu

Pour tout projet, écrire trois phrases avant de choisir les outils : qui utilise le produit, pour accomplir quelle action, et comment constater que cela fonctionne.

Pour Samstag : une personne cherche une sortie à Lausanne ou dans une commune immédiatement voisine. Elle trouve un événement pour aujourd’hui, le week-end ou les semaines suivantes, comprend quand et où il a lieu et accède à sa source. Le programme reste fiable et actualisé sans intervention manuelle quotidienne.

Le projet est né autour des sorties nocturnes ; les décisions documentées incluent aussi les séances diurnes des catégories admises. Un recentrage exclusivement nocturne serait une nouvelle décision produit.

Le socle reste bars, clubs, concerts, spectacles et cinéma. Instagram, Buzz Club, Satellite, bibliothèques et locations de salles sans événement public restent hors de cette V1. Le design est conservé pendant la clôture.

## 2. Définir « terminé » avant de travailler

Chaque version reçoit une courte liste de conditions observables. Les améliorations souhaitables qui ne sont pas nécessaires à ces conditions attendent la version suivante.

Pour Samstag, reprendre les conditions du plan existant :

| Dimension | Preuve attendue pour la V1 |
|---|---|
| Couverture | Comparaison des 15 sources prioritaires aux programmes officiels sur 28 jours. Objectif proposé de 90 % des occurrences vérifiables, à confirmer lors de la réception. |
| Exactitude | Au moins 30 occurrences contrôlées entre sources, semaines et catégories, sans erreur critique de date, heure, lieu, annulation ou doublon certain dans cet échantillon. |
| Régularité | Collecte automatique indépendante des visites ; fraîcheur maintenue avant le seuil de masquage de 24 heures. |
| Livraison | Version publique identifiée, sauvegarde et retour arrière ; copie chiffrée hors VPS restaurée en fichier isolé et alerte de test reçue. |
| Consultation | Sur mobile, trouver une sortie, comprendre ses informations et ouvrir le lien source. |
| Stabilité | Observation de 72 heures sans défaut critique ouvert ni panne silencieuse non résolue des sources prioritaires. |

Ces critères sont des objectifs de réception, pas des résultats déjà acquis. L’échantillon ne prouve pas l’absence de toute erreur dans le catalogue. Une source sans programme sur la fenêtre est non mesurable ; elle ne vaut pas automatiquement 100 % de couverture.

## 3. Un chantier actif, une réserve d’idées

Piloter avec cinq colonnes : **À faire → En cours → À vérifier → Terminé**, plus **Bloqué** lorsqu’une dépendance empêche la suite. Une seule tâche passe en cours à la fois.

Une tâche décrit un résultat précis : « expliquer puis corriger les séances Bellevaux manquantes sur la fenêtre de réception ». « Améliorer les collecteurs » est trop large pour une session.

Toute idée découverte pendant le travail rejoint la réserve, sauf si elle empêche directement le résultat convenu. Un défaut critique est signalé immédiatement ; il ne justifie pas automatiquement d’élargir la session.

Dans ce projet, utiliser les documents existants comme tableau de pilotage. Ce guide ne crée pas un deuxième suivi des mêmes tâches.

## 4. Préparer une fiche de session

Avant de modifier du code, l’assistant annonce une fiche courte. Une session peut durer, à titre de repère, 30 à 60 minutes ; si le lot demande davantage, le découper en livrables indépendants.

```text
Objectif : résultat concret visible à la fin.
Périmètre : sources, fonctions ou parcours concernés.
Hors périmètre : ce qui attendra une autre session.
Point de départ : version et diagnostics disponibles, avec leur date.
Livrable : correction, mesure ou décision documentée.
Validation : preuve nécessaire pour accepter le livrable.
Règle d’arrêt : critère de fin ou blocage à rapporter.
```

Ne pas remplir cette fiche avec un long plan technique. L’utilisateur doit pouvoir comprendre et arbitrer le résultat sans connaître les fichiers Python.

## 5. Exécuter une boucle complète

1. **Lire.** Consulter la passation, le lot courant et les diagnostics existants. Relever la version locale, les changements présents et les limites des preuves.
2. **Établir le problème.** Reproduire le défaut ou mesurer l’écart. Pour une collecte réelle, utiliser une base isolée et conserver la référence officielle datée.
3. **Modifier au minimum.** Corriger la cause dans le périmètre convenu. Ne pas mêler réparation de source, rangement du code et refonte visuelle.
4. **Vérifier au bon niveau.** Une correction de lecteur demande un exemple représentatif et un test de régression pertinent ; une modification d’interface demande un contrôle du parcours ; une livraison demande les contrôles d’exploitation.
5. **Fermer.** Produire un bilan court, mettre à jour la passation et indiquer exactement ce qui reste à faire.

Les tests sur exemples sauvegardés prouvent un comportement du code. La comparaison officielle prouve une couverture sur une fenêtre donnée. Les cycles automatiques observés prouvent le fonctionnement régulier. Ces preuves se complètent ; aucune ne remplace les autres.

## 6. Séparer avancement du code et mise en service

Toujours nommer l’état exact :

| État | Signification |
|---|---|
| Développé localement | Le changement existe dans le dossier de travail. |
| Vérifié localement | Les contrôles nécessaires ont réussi, avec date et limites. |
| Versionné et publié | Le changement est enregistré dans Git puis disponible sur GitHub ; préciser si la branche est fusionnée. |
| Livré | Le serveur exécute la version identifiée. |
| Observé | Le fonctionnement réel a été contrôlé pendant la durée prévue. |

Une tâche locale peut être terminée alors que sa livraison reste ouverte. Ne pas annoncer « le site est corrigé » quand seul le code local a changé.

Viser une petite modification cohérente par commit et une revue avant livraison. Avant toute action distante, vérifier les autorisations déjà données et celles requises par le lot. Pour Samstag, la production de référence est Flask sur Infomaniak ; Render ne doit jamais être modifié ni déployé sans autorisation explicite.

## 7. Mesurer ce qui compte

Pour Samstag, suivre quatre éléments : couverture réelle des sources prioritaires, erreurs factuelles critiques, fraîcheur des événements et réussite du parcours utilisateur.

Calculer la couverture par source : **occurrences correctement publiables / occurrences officielles vérifiables dans le périmètre et la fenêtre**. Conserver aussi les nombres bruts, les manquants et leurs motifs. Séparer les annonces officielles incomplètes du dénominateur, en les comptant explicitement. Un zéro demande une explication : programme vide, panne, lecture incomplète ou informations insuffisantes.

Un nombre de lieux inventoriés, de collecteurs configurés ou de tests réussis aide au suivi technique. Il ne mesure pas à lui seul le service rendu.

Après la réception technique, proposer un essai à cinq personnes : demander de trouver une sortie, observer les blocages et relever un éventuel retour au site. Ne pas ajouter d’outil de suivi ni contacter des personnes sans cadrage avec l’utilisateur.

## 8. Répartir les rôles

| L’utilisateur décide | L’assistant prend en charge |
|---|---|
| Public, périmètre et résultat attendu | État des lieux et proposition du prochain lot utile |
| Arbitrage entre délai, couverture et limites acceptées | Recherche de la cause, mise en œuvre et contrôles |
| Choix qui changent le produit | Choix techniques courants dans le cadre autorisé |
| Autorisations nécessaires aux actions distantes | Préparation du candidat concret, preuves et retour arrière avant demande d’autorisation |
| Réception finale | Bilan compréhensible, incertitudes et prochaine étape |

L’assistant ne redemande pas confirmation pour chaque opération locale réversible déjà couverte par la demande. Il sollicite une décision lorsqu’un arbitrage change le périmètre ou lorsqu’une autorisation manque réellement.

## 9. Appliquer la méthode à Samstag maintenant

La documentation montre une séparation locale déjà réalisée entre collecte, domaine, stockage et web. Elle ne justifie pas une nouvelle réorganisation générale. Le risque principal identifié dans cette lecture est le décalage entre travaux locaux, couverture prouvée et version livrée.

Le 23 novembre, l’étape 1 du plan de clôture est documentée : 15 sources de réception, candidat local `26b7b31` et contrôles Python réussis. La couverture des 15 sources reste à mesurer. La disponibilité de Node.js bloque la nouvelle validation complète du candidat. Ces constats viennent des documents ; aucun nouveau test applicatif ou contrôle distant n’a été effectué pour ce guide.

| Séquence | Livrable | Point d’arrêt |
|---|---|---|
| Mesurer | Tableau des 15 sources après passe isolée à horizon 90 jours et comparaison officielle sur 28 jours | Manquants et motifs connus ; aucune extension de la recherche à tous les lieux |
| Corriger | Défauts bloquants et preuves de correction | Deux sessions de correction au maximum, puis arbitrage explicite si nécessaire |
| Préparer et livrer | Candidat final vérifié, environnement Node.js résolu, sauvegarde et procédure de retour arrière | Autorisations applicables obtenues avant opérations distantes ; version publique contrôlée |
| Observer et recevoir | Bilan de 72 heures et limites acceptées | Critères de réception examinés ; clôture ou blocages précis |

L’étape suivante du développement reste la mesure de couverture déjà prévue dans [RECEPTION_V1.md](RECEPTION_V1.md). La présente demande porte sur la méthode : elle ne lance pas cette étape.

## 10. Deux textes à réutiliser

Pour lancer une session :

> Lis la passation et le lot courant. Propose une seule tâche qui rapproche le projet de sa réception, avec un résultat observable, le périmètre, la preuve attendue et le point d’arrêt. Après accord sur le lot, réalise-le et vérifie-le dans le cadre autorisé. Garde les améliorations supplémentaires pour plus tard. Termine par un bilan et mets la passation à jour.

Pour le bilan de fin :

```text
Résultat obtenu :
Preuves et limites :
État exact : local / vérifié / publié / livré / observé.
Blocage ou décision nécessaire :
Prochaine tâche unique :
```

À la clôture de la V1, passer à la maintenance : réparer les sources qui changent et traiter les alertes. Les nouvelles fonctions et l’élargissement de couverture deviennent des lots distincts, choisis selon les retours d’usage.

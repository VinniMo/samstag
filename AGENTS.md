# Samstag — consignes de reprise

Lire `docs/PASSATION_PROJET.md` avant toute modification. Il décrit le point d’arrêt et distingue le code validé des travaux incomplets.

- Ne jamais modifier ni déployer Render en production sans autorisation explicite de l’utilisateur.
- La marque publique est **Samstag**. Les noms `Samstag` encore présents dans le
  service, les chemins et les variables sont des identifiants techniques
  historiques à migrer séparément.
- La production de référence est l'application Flask sur le VPS Infomaniak.
  `VinniMo/lausanne-events` et la version Vercel sont une autre application.
- Préserver le design. Priorité au moteur Flask/Python, aux collecteurs, à la fraîcheur et à la couverture réelle des événements.
- Bars, clubs, concerts, spectacles et cinéma ; Lausanne et communes immédiatement voisines. Collecter plusieurs semaines, pas seulement ce soir.
- Instagram reporté. Buzz Club, Satellite et bibliothèques exclus. Aucune annonce de location de salle sans événement public.
- Aucune invention de date, heure, adresse ou événement. Conserver les preuves ; distinguer lieux physiques, programmateurs et agrégateurs.
- L’inventaire n’est pas un indicateur de collecteurs opérationnels. Les drapeaux v3 sont provisoires jusqu’à validation.
- Sessions ciblées et courtes ; lire les diagnostics existants avant de relancer les sites. Ne pas poursuivre au-delà du lot demandé.
- Conclure chaque session par un récapitulatif simple et mettre à jour la passation.
## Mandat autonome — GO 0 (20 décembre 2026)

- Source de vérité : `docs/ETAT_ACTUEL.md` (état et prochaine action), `docs/PLAN_IMPLEMENTATION.md` (priorités et critères), `docs/SUIVI_IMPLEMENTATION.md` (suivi), `docs/PASSATION_PROJET.md` (preuves chronologiques). Lire d'abord l'état, le mandat et les dernières entrées pertinentes de la passation ; ne pas dupliquer les plans.
- Dans une session autonome, choisir le premier lot actionnable, vérifier main et les PR existantes, travailler sur branche dédiée et produire un résultat vérifiable. Une session = un lot borné ; le passage au lot suivant est autorisé dans une nouvelle exécution sans nouveau GO, dans les limites ci-dessous. Si bloqué, documenter puis sélectionner un lot indépendant ; ne pas répéter un échec sans fait nouveau.
- Autorisés sans nouvelle validation : lecture du dépôt et API publiques, correction locale et tests isolés, documentation, commits de branche et PR. Ne jamais fusionner une PR concurrente, ancienne ou hors mandat sans revue ; une PR de documentation doit aussi respecter les effets de déploiement.
- **Verrou constaté :** les deux services historiques Render samstag et lausanne-cultura suivent main avec autoDeploy=commit ; leurs previews sont désactivées. Toute fusion dans main déclenche leurs déploiements. En conséquence, garder les PR non fusionnées tant que cet effet n'est pas explicitement autorisé ou que le découplage n'est pas confirmé. Ne pas modifier Render pour lever ce verrou sans accord. Infomaniak : toute intervention distante ou livraison reste soumise à autorisation explicite, avec sauvegarde, restauration et rollback.
- Pas de dépense supplémentaire, modification majeure d'architecture/design/périmètre, modification de secrets, suppression de données de production ou activation d'alerte externe sans accord. Ne jamais mettre les secrets ou données privées dans Git. Les diagnostics du site public sont uniquement en lecture (GET), pas de refresh, ni relance réelle de collecte.
- Validation : lire le diff, effectuer les tests ciblés puis make check ou CI équivalente sur fixtures ; E2E si UI, routes ou chemins modifiés ; vérifier les résultats réellement exécutés et distinguer local, PR, main et production. Ne pas annoncer une correction livrée avant preuve publique. PR à CI rouge ou non vérifiée = non terminée.
- Économie : réutiliser audits et fixtures, cibler les fichiers/diagnostics, éviter relances globales ou refactorings sans bénéfice produit. Écrire un bilan court : résultat, preuve/lien, blocage, prochaine tâche. Actualiser les documents légers et la passation à chaque lot.

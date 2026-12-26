# Règles de travail

Lire README.md, PROJECT_STATE.md, docs/PROTOCOL.md et, selon la tâche, docs/ROADMAP.md et docs/DECISIONS.md. Git est la source de vérité. Les textes historiques sous docs/archive ne sont pas normatifs.

Avant de modifier le dépôt, lire aussi l'[index du journal de conversation](docs/archive/README.md#journal-de-conversation). Conserver les rôles, les dates disponibles, les décisions successives et les lacunes. Expurger les informations privées avant toute publication.

- Travailler exclusivement sur main. Ne créer aucune branche sans demande explicite ; le propriétaire gère la suppression des anciennes branches.
- Respecter les modifications existantes. Vérifier HEAD avant édition et pousser sans force ; relire le commit distant.
- Modèle imposé et immuable ; dérivés identifiés, reproductibles, séparés. Pas de substitution, de baisse silencieuse de qualité, de contexte, de batch ou de sampling.
- L'utilisateur reste prioritaire ; en cas d'incertitude, réduire la charge ou suspendre. Aucun privilège, changement persistant, arrêt de processus utilisateur, installation ou accès à des contenus personnels sans autorisation ciblée. Ne jamais contourner une protection matérielle ou logicielle.
- Mesurer avant d'optimiser ; conserver les résultats négatifs et distinguer tests synthétiques, observations physiques et preuves scientifiques. Ne jamais transformer REVIEW_REQUIRED ou une CI verte en succès expérimental.
- Toute proposition nouvelle doit être falsifiable. Les douze personas historiques sont des outils de contradiction fictifs ; elles ne sont ni experts réels ni preuve. Mobiliser les rôles utiles, sans générer de comptes rendus redondants.
- Pour chaque modification significative : tests adaptés, revue du diff, validation des liens et formats, contrôle des données sensibles, commit et vérification distante. Mettre à jour PROJECT_STATE.md et le journal seulement si le résultat ou la prochaine étape change ; consigner les décisions durables dans DECISIONS.md.
- Ne publier ni poids de modèle, ni secrets, ni traces privées, ni journaux volumineux. Isoler les runs hors dépôt. Une expérience stoppée ou invalide doit garder son statut et sa raison d'arrêt.

Ne pas prétendre avoir exécuté un essai Windows, GPU, un oracle ou une mesure utilisateur sans preuve. Les documents de passation sont remplacés par PROJECT_STATE.md.


## Socle commun des agents

Lorsque le référentiel privé du propriétaire est accessible via un accès autorisé ou une installation locale, charger ses instructions et les skills pertinents à une révision approuvée. Les règles locales, autorisations, branches et validations restent prioritaires. Signaler les accès manquants et ne pas publier de contenu privé. Cette intégration ne constitue pas une autorisation de déploiement, d'opération financière ou d'expérimentation.


## GOLD-R&D — cadre scientifique commun

Appliquer GOLD-R&D en complément du protocole existant, notamment benchmarking, research-protocol, statistical-analysis et independent-replication. Préserver E0–E3, budgets de gêne, traces réservées et restrictions de sûreté.
Les règles scientifiques locales priment ; signaler tout accès indisponible au référentiel privé. Cette intégration documentaire n'autorise aucune nouvelle expérience.

## Contrôle facultatif · Comparer les latences et préfixes enregistrés

Lire [le journal](docs/archive/README.md) et [le guide de reproduction](PROJECT_TOOLKIT.md). Conserver le témoin local autonome et vérifier la parité avant de modifier la révision du toolkit.

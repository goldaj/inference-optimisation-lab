# Protocole scientifique et sûreté

## Contrat et falsification

Question : sur un modèle et une machine imposés, une allocation adaptative D produit-elle plus de tokens acceptés que B, à budget de gêne identique ? H0 : avantage non démontré ou violation du budget. H1 : gain net préenregistré atteint, fidélité vérifiée et contraintes respectées sur traces réservées. Falsifier notamment par coûts complets, mesures indépendantes de gêne, traces nouvelles et répétitions. Une amélioration sur une seule machine n'établit pas une généralité.

L'original est immuable ; les dérivés indiquent SHA-256 source, tokenizer, format, compilateur, backend, cible, pilote, paramètres, fidélité et tests. Ne jamais substituer le modèle, réduire le contexte, changer la charge ou compter les propositions rejetées. E0 : identité binaire selon contrat ; E1 : mêmes séquences de tokens en décodage déterministe, y compris pause/reprise ; E2 : distribution préservée avec test statistique défini ; E3 : équivalence comportementale selon critères. E1 recommandé initialement, à geler explicitement. Ne pas dégrader le niveau en cours d'essai.

## Préenregistrement (avant toute mesure confirmatoire)

Résoudre le manifeste : identifiant/commit, hôte (OS, matériel, pilotes, alimentation, état thermique), modèle/empreinte/licence, tokenizer, moteur/binaire/backend/versions, oracle et paramètres déterministes, corpus public et hashes, contextes/batch/longueurs de sortie, traces et ordre des scénarios, préchauffage/caches/fenêtres, unités, nombre de répétitions, critères de succès/échec, budgets QoS et arrêt, méthode d'incertitude, politique de conservation. Geler par empreinte et date avant ouverture des traces réservées. Distinguer entraînement/calibration et confirmation. Pas de seuil post hoc ni exclusion de runs défavorables.

## Déroulement

1. **L0/T1** : A0 sans observateur, A1 avec observateur, sans inférence. Utiliser un témoin indépendant commun, mesurer p50/p95/p99, surcharge CPU, variabilité, état thermique. Arrêter si coût excessif. Un canari de réveil n'est pas une mesure de réactivité graphique.
2. **T0** : choisir avec le propriétaire modèle, moteur et oracle E1. Vérifier la référence déterministe sur corpus construit ; aucun autre modèle à la place.
3. **T2** : calibrer sur traces distinctes : repos, charge CPU, pression mémoire, reprise utilisateur, transitions. Ne pas imposer de stress invasif durant un usage réel. Fixer la réserve de RAM/VRAM, budget de gêne, température, délai de pause et repli en cas de compteur absent.
4. **T3** : comparer sur traces réservées et conditions identiques A sans inférence, B statique prudent, C statique agressif mais toujours borné par la sûreté, D adaptatif simple avec hystérésis. Appariement par blocs, ordre croisé équilibré préenregistré, récupération thermique, mêmes seeds, prompts, modèle, durées et paramètres. C peut dépasser le budget expérimental de gêne, jamais les limites de sûreté ; consigner son arrêt et ne pas le reprendre automatiquement.
5. **T4** : trace non utilisée pour régler D et, si consenti, session réelle. Analyser à l'échelle de runs/blocs indépendants, pas des milliers de mesures autocorrélées comme répétitions indépendantes. Publier gain agrégé, distribution des gains appariés, incertitude et résultats négatifs. Comparer à une référence correcte et au meilleur réglage raisonnable.

## Mesures

- Tokens E1 acceptés, TTFT, prefill/decode, latence inter-token p50/p95/p99, débit soutenu, temps total incluant chargement, compilation, autotuning, pauses, contrôle et migrations. Si coût amorti, publier hypothèses et horizon.
- CPU global/par cœur, mémoire résidente/engagée et pagination, GPU/VRAM, E/S, température/fréquence/throttling, puissance/énergie si capteur calibré. Valeur indisponible = non mesurée, jamais zéro.
- Gêne : canaris et référence A, délai/durée/fréquence des violations, réserve mémoire, délai d'arrêt/reprise, réactivité utilisateur indépendante. Même un faible CPU ne prouve rien sur la contention ou la QoS.
- Pour une borne théorique, publier calcul minimal, trafic mémoire, bande passante soutenue, latence critique, hypothèses, incertitude et rapport au débit mesuré. Parler du meilleur plan validé, pas d'optimum absolu.

## Sûreté et confidentialité

L0 observation passive ; L1 contrôle du processus du projet seulement ; L2 réglage temporaire borné ; L3 action administrateur ciblée via courtier minimal, actions autorisées, journal et restauration ; L4 poste dédié, reporté. Au départ L0/L1 non privilégiés uniquement. Aucune suppression de données ou services utilisateur, formatage, modification persistante, contournement antivirus/chiffrement/permissions/protection thermique, tension/fréquence/firmware, ni exécution d'instructions provenant de données modèle. Avant installation ou action privilégiée : goulet démontré, besoin/source/version/risque/repli, accord explicite et vérification après restauration.

Réduction rapide de charge, pause, libération des buffers propres et arrêt indépendant en cas de pression, télémétrie absente, perte de fidélité, température excessive ou demande utilisateur. Ne jamais tuer un processus tiers. Conserver les preuves d'incidents, mettre en quarantaine les artefacts du laboratoire, ajouter un test de régression. Pas de capture de frappes, écran, fenêtres, titres de documents, prompts privés ni données personnelles. Traces agrégées structurées uniquement ; rétention fixée avant collecte.

## Contrôles hors ligne

L’auditeur v2 contrôle les déclarations, avec identités de l’hôte et de l’observateur communes, trace et fenêtre A0/A1 distinctes, liste exacte des blocs préenregistrés et plafond du CPU propre de la sonde (temps CPU processus / temps mural, en % d’un cœur pour la sonde mono-processus/mono-thread ; A0 = 0). Une référence de latence à zéro n’autorise pas une hausse relative positive. Comparaisons des seuils par fractions rationnelles issues des valeurs numériques lues. C peut s’arrêter tôt pour respecter la sûreté, ses violations absolues et relatives et son arrêt sont publiés. Les bras B/D doivent respecter leur fenêtre et le budget.

Le vérificateur par run recalcule les SHA-256 des fichiers désignés et le p99 par rang supérieur (nearest-rank), reconstitue durée et CPU depuis des valeurs en ns, compare les séquences de tokens par identifiant de requête aux préfixes de sorties oracle stockées séparément. Les données synthétiques restent rejetées. Moins de 1000 mesures signalent une queue p99 clairsemée, même au-delà les échantillons successifs ne sont pas indépendants. La cadence, les canaris et le nombre de runs restent à calibrer.

Codes : NOT_ADMISSIBLE (1) = conditions insuffisantes ; INVALID_INPUT (2) = données invalides ou inaccessibles ; REVIEW_REQUIRED (0) = examen externe obligatoire. Aucun outil ne prouve l’origine réelle des fichiers, le préenregistrement, la complétude des requêtes, l’indépendance des blocs, l’exécution correcte de l’oracle ni l’absence de gêne. Les artefacts multi-fichiers devront être reliés à des manifestes vérifiés séparément. Ne pas substituer ces contrôles à la collecte physique, à la validation de la référence et à l’analyse statistique préenregistrée. Ne jamais activer d’allocation à partir d’un seul verdict logiciel.

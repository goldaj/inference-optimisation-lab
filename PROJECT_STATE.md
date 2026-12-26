# État du projet

Mise à jour : 2026-11-29. Branche de travail : main.

## Réalisé

- Fondation scientifique, règles de sûreté, inventaire initial du PC et exemples de manifestes.
- Sonde passive L0 v2 : mesures brutes en ns, horodatage de début/fin, retards et réveils anticipés signalés, avertissement p99 si échantillon court, export opt-in validé.
- Audit A0/A1 et A/B/C/D v2 : comparaisons rationnelles, bornes numériques, identité hôte/observateur/trace, blocs préenregistrés, budget CPU et restitution des violations/arrêts de C. Fixture synthétique rejetée.
- Vérificateur hors ligne par run : calcule les hashes des artefacts, reconstitue p50/p95/p99 et le coût CPU, compare les préfixes des tokens enregistrés à une référence fournie séparément. N’exécute aucun moteur ni oracle.
- Consolidation Git : `main` est l’unique branche distante et la branche par défaut sur GitHub. Les quatre anciennes branches ont été supprimées à la demande du propriétaire après vérification que leurs commits sont dans l’ascendance de `main`.
- Documentation active synthétisée ; anciennes versions conservées par commit dans docs/archive/README.md.

## À faire, dans l'ordre

| Jalon | État / condition de passage |
| --- | --- |
| M0 Assainissement | Correctifs et refonte livrés ; validation logicielle par CI Linux/Windows, sans conclusion scientifique. |
| M1 L0 réel | Répéter sur le poste cible, mesurer la surcharge avec une référence indépendante A0/A1. Calibrer les canaris ; préciser les conditions et incertitudes. |
| M2 Protocole gelé | Modèle original et licence, moteur et tokenizer choisis par le propriétaire, oracle E1 reproductible, corpus et traces réservées, budgets et règles d'arrêt préenregistrés. |
| M3 Harnais | Collecteur de preuves brutes, exécution réelle de l’oracle, liaison des rapports par run à l’étude préenregistrée, télémétrie, baseline A/B/C, pause/reprise et garde mémoire. Vérificateur hors ligne déjà disponible. |
| M4 Compagnon D | Politique à règles, comparaison appariée A/B/C/D, coûts complets et analyse indépendante. |
| M5 Recherche | Explorer de nouveaux plans et transformations seulement si les baselines révèlent un goulet mesurable. |

## Décisions encore ouvertes

Modèle et moteur ; choix final de fidélité E1 ; CPU seul ou GPU ; canaris de réactivité et budget de gêne ; seuil CPU de la sonde ; longueur de fenêtres et taille des blocs ; méthode statistique et gestion des traces ; amortissement des coûts de chargement, compilation et migration.

Aucun modèle ni moteur choisi, aucune mesure d'inférence et aucun changement sur le PC pendant l'assainissement. Les configurations exemple ne sont pas des autorisations d'exécution. Ne pas démarrer une allocation active avant M1/M2 et l'accord du propriétaire.

## 2026-12-26 — Vérification hors ligne

[Comparaison facultative des métriques stockées](PROJECT_TOOLKIT.md) sur données synthétiques. Le protocole et les étapes expérimentales restent inchangés. Aucun résultat de performance supplémentaire.

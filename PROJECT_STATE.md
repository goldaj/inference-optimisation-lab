# État du projet

Mise à jour : 2026-11-29. Branche de travail : main.

## Réalisé

- Fondation scientifique, règles de sûreté, inventaire initial du PC et exemples de manifestes.
- Sonde passive L0 (retard de réveil et temps CPU propre), export JSON optionnel.
- Audit de cohérence déclarative A0/A1 et A/B/C/D, fixture synthétique rejetée, tests unitaires.
- Consolidation Git : `main` est l’unique branche locale et distante et la branche par défaut sur GitHub. Les quatre anciennes branches ont été supprimées à la demande du propriétaire après vérification que leurs commits sont dans l’ascendance de `main`.
- Documentation active synthétisée ; anciennes versions conservées par commit dans docs/archive/README.md.

## À faire, dans l'ordre

| Jalon | État / condition de passage |
| --- | --- |
| M0 Assainissement | Corriger les instruments et vérifier les tests/CI. Aucune conclusion scientifique. |
| M1 L0 réel | Répéter sur le poste cible, mesurer la surcharge avec une référence indépendante A0/A1. Calibrer les canaris ; préciser les conditions et incertitudes. |
| M2 Protocole gelé | Modèle original et licence, moteur et tokenizer choisis par le propriétaire, oracle E1 reproductible, corpus et traces réservées, budgets et règles d'arrêt préenregistrés. |
| M3 Harnais | Manifeste résolu, télémétrie, preuves brutes, vérification des tokens, baseline A/B/C, pause/reprise et garde mémoire. |
| M4 Compagnon D | Politique à règles, comparaison appariée A/B/C/D, coûts complets et analyse indépendante. |
| M5 Recherche | Explorer de nouveaux plans et transformations seulement si les baselines révèlent un goulet mesurable. |

## Décisions encore ouvertes

Modèle et moteur ; choix final de fidélité E1 ; CPU seul ou GPU ; canaris de réactivité et budget de gêne ; seuil CPU de la sonde ; longueur de fenêtres et taille des blocs ; méthode statistique et gestion des traces ; amortissement des coûts de chargement, compilation et migration.

Aucun modèle ni moteur choisi, aucune mesure d'inférence et aucun changement sur le PC pendant l'assainissement. Les configurations exemple ne sont pas des autorisations d'exécution. Ne pas démarrer une allocation active avant M1/M2 et l'accord du propriétaire.

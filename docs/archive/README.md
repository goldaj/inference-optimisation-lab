# Archive historique (non normative)

Le corpus documentaire d'avant assainissement est conservé intégralement dans Git au commit [0ba74e0](https://github.com/goldaj/inference-optimisation-lab/tree/0ba74e065510bd43bf07cd03ac8c402da59ecffc). Il n'est pas dupliqué dans les documents actifs : les anciens noms de dépôt, branches, états contradictoires et propositions non adoptées y restent des témoignages datés.

Accès direct :
- [Rapport fondateur](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/RAPPORT_FONDATEUR.md)
- [Charte](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/CHARTE_RECHERCHE.md), [sûreté](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/SURETE.md), [mode compagnon](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/MODE_COMPAGNON.md), [roadmap originale](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/ROADMAP.md)
- [Douze personas originales](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/PANEL_PERSONAS.md)
- [Décisions complètes](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/DECISIONS.md), [journal](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/JOURNAL_TRAVAUX.md), [gouvernance](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/GOUVERNANCE_DOCUMENTAIRE.md)
- [Protocole candidat](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/PROTOCOLE_EXPERIMENTAL_CANDIDAT_20261025.md), [audit hors ligne](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/AUDIT_EXPERIENCES_HORS_LIGNE_20261027.md), [observateur L0](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/OBSERVATEUR_L0.md)
- [Passations et audits](https://github.com/goldaj/inference-optimisation-lab/tree/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs), [archives de fusion](https://github.com/goldaj/inference-optimisation-lab/tree/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/merge-archive), [contexte de reprise](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/CONTEXT_TRANSFER.md), [historique ChatGPT](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/CHATGPT_PROJECT_HISTORY.md)

Toutes les anciennes branches sont des ancêtres de ce commit. Conserver ce commit dans l'ascendance de main ; ne pas réécrire l'histoire. L'archive n'est pas une preuve expérimentale.

## Journal de consolidation

- 2026-10-18 : publication du dépôt documentaire.
- 2026-10-25 à 30 : protocole candidat, auditeur de déclarations, sonde L0 et consolidation des contributions. Les dernières CI connues du 30/10 étaient vertes sur 0ba74e0 ; aucun benchmark réel.
- 2026-11-29 : la consolidation a créé `main` et réorganisé la documentation. L’audit a confirmé l’absence de commits exclusifs aux anciennes branches et de pull request ouverte. À la demande du propriétaire, `main` est devenue la branche par défaut et les quatre références ci-dessous ont été supprimées sur GitHub.

| Ancienne branche | Dernier commit, accessible depuis `main` |
| --- | --- |
| `chatgpt/research-review-20261025` | `7513d6a` |
| `chatgpt/trial-audit-gate-20261027` | `2d9f55b` |
| `codex/foundation` | `0ba74e0` |
| `feat/l0-passive-canary-observer-20261029` | `fff4121` |

- 2026-11-29 : instruments corrigés, contrôles déclaratifs v2, sonde L0 v2, vérification des preuves stockées par run. CI logicielle étendue à Windows et Linux. Aucune expérience physique ni mesure d’inférence exécutée.

## Journal de conversation

L’[historique ChatGPT archivé](https://github.com/goldaj/inference-optimisation-lab/blob/0ba74e065510bd43bf07cd03ac8c402da59ecffc/docs/CHATGPT_PROJECT_HISTORY.md) indexe les échanges antérieurs récupérés et précise ses lacunes. Ce journal reprend les échanges pertinents disponibles, avec leur rôle. Les échanges indisponibles et les heures inconnues restent signalés. Le dépôt public exclut les identifiants privés, les messages internes et les sorties brutes d’outils.

### 2026-11-29 — Suppression des anciennes branches

- **Utilisateur, extrait exact, heure indisponible** — « je veux que tu supprimes les 4 branches inutiles »
- **Assistant, résumé opérationnel, heure indisponible** — Vérification de l’ascendance et des pull requests, bascule de la branche par défaut, suppression des quatre branches sur GitHub et de l’ancienne branche locale. Vérification à distance que seule `main` reste.

### 2026-11-29 — Assainissement

- **Utilisateur, résumé fidèle** : une seule branche de travail main ; simplifier ou réécrire la documentation et assainir tout le dépôt ; le propriétaire se charge de la suppression des anciennes branches.
- **Assistant, résumé** : refonte des sources actives avec conservation par commit ; renforcement des instruments et des tests ; aucune activation d’inférence réelle. Les choix expérimentaux restent ouverts.

### 2026-12-26 — Comparer les latences et préfixes enregistrés

Date de séance, heures individuelles non disponibles. Résumés limités à ce dépôt, hors échanges privés, identifiants et sorties brutes.

- **Utilisateur** (résumé) — Vérifier l’existant, avancer dépôt par dépôt, tester la parité et documenter la reprise. Étendre ensuite la passe et fusionner les intégrations contrôlées.
- **Assistant** (résumé) — Quatre cas de latence et cinq cas de préfixes sur données neutres. Les 45 tests historiques sont conservés. Le dossier fictif reste non admissible. [Protocole, limites et retour arrière](../../PROJECT_TOOLKIT.md).
- **Utilisateur** (verbatim) — « Rester sur main et pousser après contrôles locaux »

### 27 décembre 2026 · Licence du projet

Résumé des échanges disponibles sur la licence de ce dépôt. Heures individuelles indisponibles. Les informations privées et les échanges hors sujet sont exclus.

- **Utilisateur** — Demande une licence très permissive pour partager ses créations et évoque MIT.
- **Assistant** — Compare MIT et 0BSD et précise la différence sur la conservation des mentions.
- **Utilisateur** — Retient MIT avec conservation du copyright et de la licence.
- **Assistant** — Ajoute la licence et précise dans le README la portée de l’autorisation et les droits des tiers.

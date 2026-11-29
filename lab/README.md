# Laboratoire

Python 3.10+ ; aucune dépendance externe pour les outils actuels.

- scripts/observe_passive.py : sonde L0, sans modèle. Par défaut JSON sur stdout. Ex. `python lab/scripts/observe_passive.py --samples 40 --interval-ms 100`. Export explicite : `--lab-root D:/InferenceCompanionLab --report results/L0_01.json` (dossier existant, pas d'écrasement).
- scripts/audit_experiment.py : contrôle hors ligne des agrégats déclarés (schéma v2) ; `python lab/scripts/audit_experiment.py lab/config/study-audit.synthetic.json`. Codes 0 REVIEW_REQUIRED (pas un succès), 1 NOT_ADMISSIBLE, 2 INVALID_INPUT.
- scripts/verify_run.py : vérificateur en lecture seule de fichiers stockés ; commande : `python -m lab.scripts.verify_run --lab-root D:/InferenceCompanionLab --manifest runs/EXEMPLE/verify.json`. Format dans [config/README.md](config/README.md). Mêmes codes de sortie que l’auditeur. Aucune exécution d’oracle.
- config/ : manifestes candidats non exécutables et exemple synthétique ; valeurs REPLACE_ME à résoudre et figer avant expérimentation réelle.
- machine/initial-host.json et .md : inventaire historique, pas mesure courante.
- INSTALLATIONS.md : journal historique des installations sur le poste.
- experiments/ et results/ : conventions et résumés non sensibles uniquement.

Données lourdes hors Git dans D:/InferenceCompanionLab : models (originaux), derived, traces, runs, results, exports, tmp, quarantine. Run isolé avec ID unique, manifest.json, environment.json, events.jsonl, metrics.jsonl, summary.json ; statut final et raison d'arrêt obligatoires. Les artefacts sont reliés aux hashes du modèle, moteur, tokenizer, traces, protocole, hôte et commit. Ne pas publier de secrets, données privées ou poids.

Une sonde courte est un contrôle descriptif. Pour une première mesure de queue, exemple : `--samples 1000 --interval-ms 100` (100 s nominales). Bornes : 2–6000 échantillons, 10–2000 ms par intervalle, 600 s nominales maximum. Les échéances déjà dépassées et réveils anticipés sont signalés ; les retards bruts sont conservés en ns. Aucun seuil de sécurité utilisateur n’est déduit automatiquement. Export seulement dans un laboratoire local de confiance, sans adversaire capable de modifier les liens pendant l’écriture.

Les mesures L0 portent sur le réveil d'un processus et son temps CPU, pas sur la QoS utilisateur, la charge globale ou les tokens. Répéter les mesures sur le poste cible avant toute interprétation ; la CI n'est pas cette machine. Voir [protocole](../docs/PROTOCOL.md).

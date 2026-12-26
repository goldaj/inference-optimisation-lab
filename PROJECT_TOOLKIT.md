# Comparer les latences et préfixes enregistrés

Base de comparaison sur `main` au commit `73d7c2d9c0533637f5c0c270a68d12393bf28694`. Le 26 décembre 2026, capacité `stored-inference-evidence` vérifiée sur Agent Toolkit 0.11.3 au commit `e5041c177f31f4f46d03eabd664e2c9ba9bf826f`. Contrôle local facultatif avec Git et un clone privé autorisé. Aucun accès privé requis dans la CI publique.

## Reproduire depuis la racine

```powershell
$env:AGENT_TOOLKIT_DIR = 'D:\chemin\agent-toolkit'
python -B -m unittest discover -s tests -q
python -B tools/check_toolkit.py
python -B lab/scripts/audit_experiment.py lab/config/study-audit.synthetic.json
```

Python 3.11.1 et Git. Le comparateur lit les deux scripts de référence dans HEAD, refuse les fichiers modifiés et vérifie leurs empreintes avant extraction ciblée des fonctions. Les comparaisons portent sur quatre jeux de latences et cinq séquences synthétiques. Le vérificateur de laboratoire conserve le protocole v2, les niveaux E0–E3 et l’autorité sur la recevabilité. L’audit de study-audit.synthetic.json doit retourner NOT_ADMISSIBLE avec le code 1. Aucun lancement de modèle. Aucune conclusion sur la machine, la fidélité réelle ou les performances.

## Maintenance

Le profil reste dans ce dépôt. Aucun changement de l’outil générique. Conserver les deux commandes, vérifier le catalogue, les tests et les écarts avant un changement de SHA. Aucune synchronisation automatique. La réversion du commit d’intégration retire uniquement le contrôle optionnel et sa documentation.

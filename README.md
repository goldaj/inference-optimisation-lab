# Laboratoire d’optimisation d’inférence

Recherche expérimentale : maximiser le nombre de tokens **validés** produits par un modèle imposé sur une machine imposée, sans modifier l'original ni dégrader l'usage de la machine au-delà d'un budget fixé. Premier objectif : un compagnon local non privilégié qui utilise les ressources disponibles et se suspend quand l'utilisateur en a besoin.

## État réel

- Trois outils Python : sonde passive L0, auditeur de cohérence déclarative (schéma v2) et vérificateur de preuves enregistrées par run (empreintes, percentiles, séquences de tokens fournies).
- Aucun moteur d'inférence, contrôleur adaptatif actif, oracle E1 ou benchmark A/B/C/D réel implémenté.
- Aucun gain d'inférence ni absence de gêne démontré. Les données synthétiques et la CI ne sont pas des mesures sur la machine cible.
- Poste initial inventorié : Windows 10, i5-6600K, 16 Gio RAM, GTX 1070 8 Gio. Le profil de 2026 est historique, à vérifier avant les essais.
- Modèle, moteur, budget de gêne et protocole définitif à choisir avant l'inférence.

## Démarrer

Python 3.10+ ; bibliothèque standard uniquement. Depuis la racine :

```sh
python -m unittest discover -s tests -v
python lab/scripts/observe_passive.py --samples 40 --interval-ms 100
python lab/scripts/audit_experiment.py lab/config/study-audit.synthetic.json
```

La sonde ne charge aucun modèle et n'écrit rien par défaut. L'exemple d'audit est fictif : son rejet avec le code de sortie 1 est attendu. Le meilleur verdict des outils d'audit est REVIEW_REQUIRED, jamais une certification. Pour vérifier des fichiers de preuves locaux, voir [le guide du laboratoire](lab/README.md).

## Documents actifs

- [État et prochaines étapes](PROJECT_STATE.md)
- [Protocole scientifique et sûreté](docs/PROTOCOL.md)
- [Architecture et feuille de route](docs/ROADMAP.md)
- [Décisions durables](docs/DECISIONS.md)
- [Historique et archives](docs/archive/README.md)
- [Consignes de contribution](AGENTS.md)
- [Guide du laboratoire](lab/README.md)

La branche unique de travail est **main**. Les données lourdes et personnelles restent hors Git ; voir le guide du laboratoire.

## Licence

Les outils, protocoles et rapports originaux de goldaj sont sous [licence MIT](LICENSE). Les modèles, poids, jeux de données et bibliothèques de tiers conservent leurs propres conditions d’utilisation et de redistribution.

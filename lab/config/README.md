# Configurations et formats de preuves

experiment.example.json et companion-policy.example.json sont des modèles non exécutables ; les champs REPLACE_ME doivent être résolus avec le propriétaire. Les autres valeurs sont des exemples et non des paramètres adoptés. Figer les seuils, identités, conditions, répétitions et versions avant les essais confirmatoires.

## Audit d’étude v2

[study-audit.synthetic.json](study-audit.synthetic.json) contient le schéma complet avec données fictives : il doit être rejeté (code 1). Le protocole fixe planned_blocks et planned_preflight_blocks (listes d'IDs uniques, sans retrait de blocs défavorables), min_blocks, seuil de gain, fenêtres A/B/C/D et A0/A1, limites QoS et max_observer_cpu_pct. Les hashes host_sha256 et observer_sha256 sont communs ; preflight_trace_sha256 est la trace spécifique A0/A1. Les enregistrements reprennent les hashes correspondants, durées et métriques. Pour A0, observed_cpu_pct = 0 (observateur absent) ; A1 mesure le CPU propre de la sonde en pourcentage temps CPU / temps mural, pas CPU global. Les anciens JSON v1 ne sont pas convertis implicitement.

## Vérification d’un run : manifeste v1

Le manifeste verify.json, à conserver dans le laboratoire **hors Git**, contient exactement :

| Champ | Contenu |
| --- | --- |
| schema_version | 1 |
| origin | synthetic ou externally_measured ; déclaration, non attestation |
| kind | preflight (A0/A1) ou run (A/B/C/D) |
| declaration | Enregistrement correspondant du schéma d’audit v2 |
| identities | Objet {nom_du_champ_sha256: chemin_relatif_du_fichier}, un fichier pour chaque empreinte du record |
| raw | Objet {path, sha256} pointant sur le JSON de mesures |
| oracle | Objet {path, sha256} vers sorties tokenisées séparées pour B/C/D ; null pour A/A0/A1 |

Les fichiers bruts JSON contiennent block_id, scenario ou condition, duration_ns (entier), latencies_ns (liste d’entiers non négatifs) ; en préflight observer_cpu_ns ; pour A/B/C/D seed, stop_triggered (booléen) et generated_tokens (objet associant chaque ID de requête unique à sa liste d’IDs de tokens, vide pour A). Le fichier oracle est un objet ID de requête → liste d’IDs de tokens attendus. Chaque séquence générée doit être un préfixe de la séquence attendue de cette requête. Toute divergence est signalée ; aucune donnée de texte ou de token n’est publiée par le rapport.

Les chemins sont relatifs à la racine absolue du laboratoire, séparés par des slashs, avec fichiers réguliers à l’intérieur de cette racine. Les fichiers d’identité sont hachés par blocs ; JSON borné à 2 Mo, 200 000 mesures ou tokens maximum, sans doublons de clés ni constantes non finies. Cette limite est volontaire pour le premier outillage ; les études volumineuses nécessiteront un format de preuves par fragments. Le rapport restitue les valeurs recalculées pour comparaison à l’étude v2. Les artefacts multi-fichiers, la complétude des requêtes et l’authenticité des mesures requièrent un harnais indépendant à venir.

Ne jamais publier de secrets, de poids ou de traces privées. Voir [protocole](../../docs/PROTOCOL.md).

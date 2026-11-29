# Architecture et feuille de route

Objectif long terme : tirer le meilleur parti du modèle imposé sur le matériel disponible, sans enfreindre la fidélité ni le budget utilisateur. Pas de changement de modèle, pas d'optimisation aveugle.

| Phase | Livrable | Porte de sortie |
| --- | --- | --- |
| 0 | Instruments, manifestes, observateur L0 | Tests adversariaux ; aucune inférence |
| 1 | Mesures A0/A1, canaris CPU/mémoire, télémétrie GPU si utile | Surcharge bornée, répétitions et calibration, pas de capture personnelle |
| 2 | Oracle E1, harnais reproductible, A/B/C | Même modèle/charge/fidélité ; arrêt et pause/reprise sûrs |
| 3 | Contrôleur D non privilégié à règles | A/B/C/D préenregistré ; gain net et non-gêne démontrés sous mêmes charges |
| 4 | Portefeuille de plans | Profilage, transitions mesurées, repli, hystérésis, gain amorti |
| 5 | Dérivés exacts et autotuning | Cache adressé par contenu, fidélité testée, coûts complets, original intact |
| 6 | Hétérogénéité CPU/GPU et transferts | Ajout d'un appareil à la fois, mesure des bus/VRAM/thermiques ; repli |
| 7 | Généralisation | Adaptateurs OS/backend, représentation extensible, essais sur plusieurs classes matérielles |
| 8 | Recherche risquée conditionnelle | Compression sans perte, spéculation, kernels générés, superoptimisation formelle, hors mémoire ; OS minimal uniquement si goulet mesuré et consentement ciblé |

## Mode compagnon

Trois boucles séparées : protection rapide déterministe (pause, réserves, arrêt) ; planification intermédiaire (choix d'un plan validé selon slack, coût de migration, hystérésis) ; apprentissage/autotuning lent (hors boucle de sûreté). Ne jamais dépendre d'un composant appris pour la protection. Augmenter lentement, réduire rapidement. Préférer une pause à la gêne.

Un plan décrit ressources minimales, plage de contexte, artefacts/empreintes, fidélité, débit, gêne, thermiques, coûts d'activation/sortie/migration et conditions d'invalidation. Préserver modèle, tokenizer, sampler/seed, historique logique et cache KV lors des transitions ; tester la fidélité. Écarter les plans dominés. L'utilisateur garde le contrôle de ses ressources et le retour au plan sûr est permanent.

## Priorité immédiate

Voir PROJECT_STATE.md : état réel, dépendances et prochaines portes. N'implémenter aucune allocation active avant le protocole et le modèle choisis. Le code d'inférence et le contrôleur ne sont pas encore réalisés.

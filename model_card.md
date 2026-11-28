
# Sentiment Model

## Use case
Classification binaire de sentiment des avis clients :
- 0 : sentiment négatif.
- 1 : sentiment positif.

## Version
- Modèle : sentiment-model
- Version MLflow : 2
- Commit du dataset enrichi : cd9f53e

## Dataset
reviews.csv — jeu de données pédagogique enrichi.
- 199 avis en français.
- 100 avis positifs et 99 avis négatifs.
- 149 exemples d'entraînement.
- 50 exemples de test.
- Enrichissement reproductible via enrich_dataset.py.

## Method
TF-IDF + Logistic Regression.

## Parameters
- C = 1.0
- max_features = 5000
- ngram_range = (1, 2)
- max_iter = 1000
- test_size = 0.25
- random_state = 42

## Metrics
- Accuracy = 0.78
- F1 = 0.80

## Quality Gates

| Contrôle | Seuil | Résultat | Statut |
|---|---|---|---|
| Unit tests | Tous critiques | Réussis | PASS |
| Data tests | Règles du TP | Réussis | PASS |
| Model tests | Règles du TP | Réussis | PASS |
| Accuracy | >= 0.60 | 0.78 | PASS |
| F1-score | >= 0.50 | 0.80 | PASS |
| Coverage | >= 70% | 100% | PASS |
| Bandit | Aucun problème bloquant | 0 problème détecté | PASS |
| pip-audit | Aucune vulnérabilité | Aucune détectée | PASS |

Total : 11 tests réussis sur 11.

## Known limitations
- Jeu de données pédagogique de taille limitée.
- Données principalement en français.
- Présence d'avis synthétiques.
- Évaluation non représentative d'un contexte industriel.
- Jeux de test différents entre les versions 1 et 2,
  limitant la comparaison directe des performances.

## Governance
- validation_status = passed
- approval_status = approved
- aliases = candidate, champion
- Environnements : development, staging, production.
- Approbation humaine requise pour la production.
- Déploiement limité à la branche main en production.

## Deployment decision
La version 1 a été rejetée en raison d'une accuracy
inférieure au seuil minimal.

La version 2 satisfait les Quality Gates pédagogiques.
Elle a été approuvée et promue vers l'alias champion.

Le workflow GitHub Actions #5 a validé les jobs :
- quality : success
- staging : success
- production : success

Le déploiement simulé en production a été effectué
après approbation humaine.

## Traceability
Le modèle MLflow a été enregistré avant le commit
du dataset enrichi. Le dataset utilisé est désormais
versionné dans Git au commit cd9f53e.

Le déploiement reste une simulation pédagogique,
sans mise en service réelle du modèle.

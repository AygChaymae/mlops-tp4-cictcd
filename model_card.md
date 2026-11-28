
# Sentiment Model

## Use case
Classification binaire de sentiment des avis clients :
- 0 : sentiment négatif.
- 1 : sentiment positif.

## Version
Version MLflow : à confirmer dans le Model Registry.

## Dataset
reviews.csv — jeu de données pédagogique.
- 50 avis en français.
- 25 avis positifs et 25 avis négatifs.
- 37 exemples d'entraînement.
- 13 exemples de test.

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
- Accuracy = 0.4615
- F1 = 0.5333

## Quality Gates

| Contrôle | Seuil | Résultat | Statut |
|---|---|---|---|
| Unit tests | Tous critiques | Réussis | PASS |
| Data tests | Règles du TP | Réussis | PASS |
| Accuracy | >= 0.60 | 0.4615 | FAIL |
| F1-score | >= 0.50 | 0.5333 | PASS |
| Coverage | >= 70% | 100% | PASS |
| pip-audit | Aucune vulnérabilité | Aucune détectée localement | PASS |
| Bandit | Aucun problème bloquant | À confirmer | Non confirmé |

## Known limitations
- Petit jeu de données pédagogique.
- Données principalement en français.
- Présence d'avis synthétiques.
- Performances insuffisantes en accuracy.
- Évaluation non représentative d'un contexte industriel.

## Governance
- validation_status = failed
- approval_status = not approved
- alias = à confirmer dans MLflow
- Environnements : development, staging, production.
- Approbation humaine configurée pour la production.
- Déploiement limité à la branche main en production.

## Deployment decision
Le modèle évalué est rejeté pour le déploiement en
production, car son accuracy est inférieure au seuil
minimal de 0.60.

Le pipeline CI/CD bloque les étapes de déploiement
lorsque les Quality Gates ne sont pas satisfaites.

Une nouvelle validation sera nécessaire avant toute
promotion vers l'alias champion.

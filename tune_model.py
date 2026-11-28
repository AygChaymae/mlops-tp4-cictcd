from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold

from src.data import load_data, load_params, split_data
from src.model import build_model

params = load_params()
df = load_data()

X_train, X_test, y_train, y_test = split_data(df, params)

model = build_model(params)

param_grid = {
    "tfidf__ngram_range": [(1, 1), (1, 2)],
    "tfidf__sublinear_tf": [False, True],
    "clf__C": [0.1, 1, 10, 100],
    "clf__class_weight": [None, "balanced"],
}

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42,
)

search = GridSearchCV(
    estimator=model,
    param_grid=param_grid,
    scoring="f1_macro",
    cv=cv,
    n_jobs=-1,
    verbose=1,
)

search.fit(X_train, y_train)

print("\nMeilleurs parametres :")
print(search.best_params_)

print("\nF1 macro moyen en validation croisee :")
print(search.best_score_)

best_model = search.best_estimator_

y_pred = best_model.predict(X_test)

print("\nMetriques sur le test :")
print("Accuracy :", accuracy_score(y_test, y_pred))
print("F1 :", f1_score(y_test, y_pred))

print("\nRapport de classification :")
print(classification_report(y_test, y_pred, zero_division=0))
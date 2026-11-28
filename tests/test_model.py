from src.data import load_params
from src.quality import check_non_regression
from src.train import train


def test_model_quality_gate():
    params = load_params()
    _, metrics = train()

    assert metrics["accuracy"] >= params["quality_gate"]["min_accuracy"]
    assert metrics["f1"] >= params["quality_gate"]["min_f1"]


def test_model_can_predict():
    model, _ = train()
    prediction = model.predict(["Ce produit est excellent"])
    assert prediction[0] in [0, 1]



def test_non_regression_pass():
    params = load_params()
    delta = params["quality_gate"]["max_regression"]

    assert check_non_regression(
        candidate=0.88,
        baseline=0.90,
        delta=delta
    )


def test_non_regression_fail():
    params = load_params()
    delta = params["quality_gate"]["max_regression"]

    assert not check_non_regression(
        candidate=0.75,
        baseline=0.90,
        delta=delta
    )
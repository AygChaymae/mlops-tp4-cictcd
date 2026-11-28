def check_non_regression(candidate, baseline, delta):
    return candidate >= baseline - delta
"""Baseline regression training and evaluation utilities."""

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


def train_baseline(features, target, random_state: int = 42):
    """Train a simple random-forest baseline using a demonstration random split."""
    if len(features) != len(target) or len(features) < 20:
        raise ValueError("Features and target must have equal lengths and at least 20 rows")
    x_train, x_test, y_train, y_test = train_test_split(
        features, target, test_size=0.2, random_state=random_state
    )
    model = RandomForestRegressor(
        n_estimators=250, min_samples_leaf=2, random_state=random_state, n_jobs=-1
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    metrics = {
        "mae_kg": float(mean_absolute_error(y_test, predictions)),
        "rmse_kg": float(mean_squared_error(y_test, predictions) ** 0.5),
        "r2": float(r2_score(y_test, predictions)),
        "test_rows": int(len(y_test)),
    }
    return model, metrics

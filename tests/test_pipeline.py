import numpy as np
import pytest

from apple_yield.data import FEATURE_COLUMNS, TARGET_COLUMN, load_orchard_data
from apple_yield.modeling import train_baseline
from apple_yield.synthetic import make_synthetic_data


def test_synthetic_data_is_reproducible_and_has_expected_schema():
    first = make_synthetic_data(n_samples=40)
    second = make_synthetic_data(n_samples=40)
    assert first.equals(second)
    assert list(first.columns) == FEATURE_COLUMNS + [TARGET_COLUMN]
    assert len(first) == 40


def test_synthetic_data_rejects_too_few_rows():
    with pytest.raises(ValueError, match="at least 20"):
        make_synthetic_data(n_samples=10)


def test_csv_loader_rejects_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("orchard_area_ha,harvest_yield_kg\\n1,100\\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Missing required columns"):
        load_orchard_data(path)


def test_csv_loader_rejects_negative_yield(tmp_path):
    frame = make_synthetic_data(n_samples=25)
    frame.loc[0, TARGET_COLUMN] = -1
    path = tmp_path / "bad_yield.csv"
    frame.to_csv(path, index=False)
    with pytest.raises(ValueError, match="negative"):
        load_orchard_data(path)


def test_baseline_returns_finite_metrics():
    frame = make_synthetic_data(n_samples=80)
    model, metrics = train_baseline(frame[FEATURE_COLUMNS], frame[TARGET_COLUMN])
    assert model is not None
    assert metrics["test_rows"] == 16
    assert all(np.isfinite(value) for value in metrics.values())

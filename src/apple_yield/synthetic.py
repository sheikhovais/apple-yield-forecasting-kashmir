"""Synthetic data for testing the pipeline; not representative of Kashmir orchards."""

import numpy as np
import pandas as pd

from .data import FEATURE_COLUMNS, TARGET_COLUMN


def make_synthetic_data(n_samples: int = 160, random_state: int = 42) -> pd.DataFrame:
    """Create deterministic toy data with plausible units, not empirical relationships."""
    if n_samples < 20:
        raise ValueError("n_samples must be at least 20 for a train/test demonstration")
    rng = np.random.default_rng(random_state)
    area = rng.uniform(0.2, 2.0, n_samples)
    trees_per_ha = rng.uniform(250, 1100, n_samples)
    tree_count = area * trees_per_ha
    age = rng.uniform(3, 18, n_samples)
    rainfall = rng.uniform(350, 950, n_samples)
    temperature = rng.uniform(12, 22, n_samples)
    fruit_set = rng.uniform(35, 85, n_samples)
    # An intentionally artificial formula to exercise model code only.
    yield_kg = (tree_count * (age / (age + 5)) * fruit_set / 100 * 0.42)
    yield_kg *= np.clip(1.15 - abs(temperature - 17) * 0.025, 0.65, 1.1)
    yield_kg *= np.clip(rainfall / 650, 0.65, 1.3)
    yield_kg += rng.normal(0, 35, n_samples)
    frame = pd.DataFrame({
        "orchard_area_ha": area,
        "tree_count": tree_count,
        "avg_tree_age_years": age,
        "growing_season_rainfall_mm": rainfall,
        "mean_growing_season_temp_c": temperature,
        "fruit_set_rate_pct": fruit_set,
        TARGET_COLUMN: np.maximum(yield_kg, 0),
    })
    return frame[FEATURE_COLUMNS + [TARGET_COLUMN]]

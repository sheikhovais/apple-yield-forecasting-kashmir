"""Input validation and loading for orchard-season yield records."""

from pathlib import Path

import pandas as pd

FEATURE_COLUMNS = [
    "orchard_area_ha",
    "tree_count",
    "avg_tree_age_years",
    "growing_season_rainfall_mm",
    "mean_growing_season_temp_c",
    "fruit_set_rate_pct",
]
TARGET_COLUMN = "harvest_yield_kg"
REQUIRED_COLUMNS = FEATURE_COLUMNS + [TARGET_COLUMN]


def load_orchard_data(path: str | Path, target: str = TARGET_COLUMN) -> tuple[pd.DataFrame, pd.Series]:
    """Load a CSV and return numeric features and a non-negative yield target."""
    frame = pd.read_csv(path)
    required = FEATURE_COLUMNS + [target]
    missing = sorted(set(required) - set(frame.columns))
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    selected = frame[required].copy()
    if selected.empty:
        raise ValueError("Dataset must contain at least one orchard-season row")
    selected = selected.apply(pd.to_numeric, errors="raise")
    if selected.isna().any().any():
        raise ValueError("Features and target must not contain missing values")
    if not selected.map(lambda value: pd.notna(value) and abs(value) != float("inf")).all().all():
        raise ValueError("Features and target must contain only finite values")
    if (selected[FEATURE_COLUMNS] < 0).any().any():
        raise ValueError("Feature values must be non-negative")
    if (selected[target] < 0).any():
        raise ValueError("Harvest yield cannot be negative")
    return selected[FEATURE_COLUMNS], selected[target]

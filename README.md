# Kashmir Apple Yield Forecasting

An open research and engineering project exploring **pre-harvest apple yield estimation for orchards in Kashmir, India**.

The long-term goal is to combine orchard-level observations, weather and management records, and computer-vision measurements from orchard images to estimate harvest quantity early enough to support planning by growers.

> **Research status:** This repository is at the project-scaffolding stage. It does not yet contain a verified Kashmir orchard dataset, a validated predictive model, or measured field performance. Any example data added for software testing will be explicitly labelled synthetic and must not be interpreted as agricultural evidence.

## Research objectives

1. Define a practical, repeatable orchard data-collection protocol.
2. Build a transparent tabular baseline for orchard-level yield estimation.
3. Investigate image-based fruit detection and fruit-count estimation as a complementary signal.
4. Combine orchard, weather, management, and image-derived features without data leakage.
5. Evaluate generalisation across orchards, locations, cultivars, and seasons.
6. Eventually deliver an understandable tool for growers and horticulture stakeholders.

## Proposed system

```text
Orchard records ─┐
Weather records ─┼─> Quality checks ─> Feature engineering ─> Yield model
Orchard images ──┘                                      │
                                                       v
                                      Orchard yield estimate (kg)
                                      + uncertainty / confidence
```

The first implementation will focus on structured orchard data. Object detection (for example, a YOLO-based apple detector) will be a later research component, after suitable labelled orchard images are collected or licensed.

## Repository structure

- `src/apple_yield/` — reusable data validation and modelling code.
- `scripts/` — command-line training and prediction utilities.
- `data/` — data dictionary and clearly labelled demonstration data.
- `docs/` — research design, data collection, and evaluation protocol.
- `tests/` — automated tests.
- `.github/workflows/` — continuous integration.

## Quick start

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
pip install -e .
pytest
```

Train the baseline using the included demonstration data:

```bash
python scripts/train_baseline.py --data data/synthetic_demo.csv --target harvested_yield_kg --output models/demo_model.joblib
```

The resulting metrics describe only the synthetic demonstration dataset. They are not evidence of real-world predictive accuracy.

## Data and responsible research

Before training a research model, collect orchard-season records with a consistent definition of harvested yield and measurement units. Record the orchard identity, location at an appropriately privacy-preserving level, cultivar, rootstock, tree count, planting age, management practices, weather source, observation dates, and harvest outcome.

Keep orchard-season groups intact when splitting data. Randomly splitting rows from the same orchard or season across training and test sets can produce overly optimistic results. Prefer orchard-held-out and year-held-out evaluation when sample size permits.

Do not upload identifiable farm-owner information or precise private property coordinates without informed permission. Document data provenance, consent, licences, missing values, and measurement uncertainty.

See [the research plan](docs/research_plan.md) and [data dictionary](data/README.md).

## Current limitations

- No verified local orchard dataset is included yet.
- The initial baseline is not a production model.
- No YOLO detector or mobile application is implemented yet.
- Weather and orchard features must be sourced and validated before scientific conclusions can be drawn.
- Predictions should not be used for financial, crop-insurance, or farm-management decisions until independently validated.

## Contributing

Issues and research feedback are welcome. Please distinguish measured field data from simulated or illustrative data, and include reproducible details for experiments.

## Author

**Sheikh Ovais** — M.Tech Computer Science; research interests include machine learning, computer vision, biometric recognition, and AI for agriculture.

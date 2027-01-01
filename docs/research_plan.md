# Research plan

## Aim

Develop and evaluate a pre-harvest model that estimates total apple harvest weight (kg) at orchard/block level in Kashmir.

## Hypotheses to investigate

- Orchard structure and management records provide a useful baseline.
- Weather and fruit-set observations may improve predictions when their measurement windows are consistent.
- Image-derived fruit counts and size features may add information, but require annotated images and calibration to actual harvested weight.

These are research hypotheses, not established findings.

## Work packages

1. **Protocol and dataset:** define orchard-season unit, target, consent, data dictionary and measurement procedures with horticulture expertise.
2. **Exploratory analysis:** inspect coverage, missingness, outliers, cultivar/region differences and target distribution.
3. **Baselines:** compare mean/linear models with tree-based models; tune only within training folds.
4. **Evaluation:** group splits by orchard; add temporal holdout; report MAE (kg), RMSE (kg), R², sample counts and uncertainty intervals.
5. **Computer vision:** annotate orchard images across lighting, canopy density, cultivar and growth stages; assess detection precision/recall and count error.
6. **Calibration and integration:** relate detected counts and fruit-size estimates to harvested kg, explicitly accounting for sampling, thinning, drop and losses.
7. **Field validation:** test on orchards and seasons not used for training before considering farmer-facing deployment.

## Key limitations

The current model is a software pipeline demonstration trained on artificial data. It cannot currently forecast a real orchard's yield. A useful model depends on representative labelled data, robust measurement, external validation and agronomic review.

# Data

The committed sample is generated synthetic data for exercising code only. It is not orchard survey data, not official Kashmir horticulture statistics and not suitable for drawing agronomic conclusions.

One row represents one orchard in one harvest season. Required columns and units:

| Column | Unit / meaning |
|---|---|
| orchard_area_ha | Orchard area, hectares |
| tree_count | Number of productive and non-productive trees; document the counting rule |
| avg_tree_age_years | Mean tree age, years |
| growing_season_rainfall_mm | Rainfall over the documented growing-season window, mm |
| mean_growing_season_temp_c | Mean temperature over the same documented window, °C |
| fruit_set_rate_pct | Fruit-set rate, percent; document sampling protocol |
| harvest_yield_kg | Measured total harvested weight, kg (target) |

Real collection must also retain orchard ID (pseudonymised), season/year, measurement dates, data source, cultivar, rootstock, planting density, management and harvest measurement method in a controlled data dictionary. Those metadata are not model inputs in this first baseline.

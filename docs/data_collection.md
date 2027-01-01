# Field data collection guide

## Unit of observation

Use one record per **orchard × season**. If an orchard is subdivided, define stable block IDs and keep the boundary consistent over time. Never mix tree-level and orchard-level measurements in one row.

## Minimum record

1. Pseudonymous orchard and block identifiers.
2. Season/year, orchard area (ha), tree count and tree-age summary.
3. Cultivar, rootstock, planting density/system where known.
4. Fruit-set sampling date, method, number of sampled trees and fruit-set estimate.
5. Weather source, coordinates at an appropriately protected precision, aggregation window and units.
6. Harvest start/end dates, total harvested kg, weighing method and whether rejected fruit is included.
7. Missingness, unusual events, thinning, irrigation and other relevant management notes.

## Quality controls

- Record actual measurements and their provenance; do not estimate harvest weight from memory when a scale or reliable record is available.
- Keep gross harvested weight and marketable weight as separate targets if both matter.
- Check units, impossible values, duplicate orchard-season rows and inconsistent block boundaries.
- Record uncertainty and measurement method.
- Obtain informed permission from orchard owners and protect personal and precise location data.
- Maintain a data dictionary and versioned, access-controlled raw data. Do not commit identifiable farmer data to a public repository.

## Avoiding evaluation leakage

Random row splits can put the same orchard in both training and test sets. For research results, group by orchard/block and evaluate on unseen orchards; also consider a forward-in-time test on a later season. Report the number of orchards, seasons and held-out groups.

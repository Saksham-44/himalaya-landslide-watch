# Presentation explanation

"Our project, Himalaya Landslide Watch, is a transparent retrospective screening prototype. The user selects a place and a completed date interval. The app geocodes the place, obtains observed daily precipitation from NASA POWER, and searches the Global Landslide Catalog for reported events within a chosen radius.

The score is split into two visible parts. Rainfall contributes up to 60 points based on the rainfall total, wettest day, and count of days with at least 10 millimetres. Nearby reported historical events contribute up to 40 points, at five points per event. The sum is clipped to a 0–100 index and grouped into LOW, MEDIUM, or HIGH using prototype thresholds.

It is explainable because we display the inputs and each contribution. It is not a probability or a trained ML forecast, and we do not claim an accuracy percentage. The catalog is incomplete and has no verified no-landslide labels. This version uses observed rainfall for past/completed dates and one point location. Future work is to add terrain, geology, soil, land cover, drainage, better labelled observations, forecast data, and independent time/location-based validation."


## Explaining both model evaluation scores

- Initial spatial holdout: **77.7% accuracy** (earlier single geographic test split).
- Five-fold spatial cross-validation: **68.2% ± 8.9% accuracy** (primary validation result).

Say: “The first holdout gave 77.7%. We then performed five-fold spatial cross-validation to check whether the result was consistent across geographic regions; the mean was 68.2% with an 8.9% standard deviation. We report both and rely on five-fold validation as the more robust estimate.”

The 77.7% figure is retained as an earlier reported result and is not reproducible from the current saved five-fold metrics alone. Both scores describe exploratory catalog-event versus random-background discrimination, not verified real-world landslide prediction accuracy.

# Himalaya Landslide Watch — final reviewed package

## Run on Windows / VS Code
Open this folder in VS Code, then open Terminal > New Terminal and run:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the localhost URL shown in the terminal.

## Files
- `app.py`: Streamlit dashboard and external data retrieval
- `risk_core.py`: independently testable rainfall cleaning, distance, and screening calculations
- `data/Global_Landslide_Catalog_Export_rows.csv`: supplied catalog
- `test_risk_core.py`: automated tests
- `TEST_RESULTS.txt`: checks run while preparing this package

## What the score means
The dashboard contains two distinct components: (1) an explainable, rule-based retrospective screening index using observed rainfall and nearby catalogued events; and (2) a supplementary exploratory Random Forest model that distinguishes catalogued event points from randomly sampled background points. The Random Forest is not a calibrated landslide-occurrence probability or a future forecast.

Rainfall contribution (max 60):
`min(60, (period_total_mm / 100)*20 + (max_daily_mm / 50)*20 + (days_at_least_10mm)*2)`

Historical context (max 40):
`min(40, nearby_reported_catalog_events * 5)`

Categories: LOW < 25; MEDIUM 25 to <55; HIGH >=55. These are demonstration thresholds and have not been calibrated against a verified event/non-event dataset. The catalog is a reported-event inventory; no record does not mean no landslide occurred. The app uses observed rainfall at one geocoded point for completed dates. It is not for emergency decisions.

## Deployment
Upload the complete folder structure to a GitHub repository, then deploy `app.py` using Streamlit Community Cloud. Ensure the CSV remains in the `data/` directory.


## Exploratory ML component
The app displays both evaluation results: an earlier single spatial holdout accuracy of 77.7% and the primary five-fold spatial cross-validation accuracy of 68.2% ± 8.9%. The 77.7% result is retained as an earlier reported experiment and is not recomputed by the current training script; the five-fold result is the more robust primary validation. Five-fold metrics are precision 77.4% ± 3.8%, recall 50.7% ± 22.2%, F1 0.592 ± 0.175, and ROC-AUC 0.860 ± 0.024. Because random background points are not verified landslide-free observations, neither score is real-world landslide-occurrence accuracy. See `ML_MODEL_NOTES.md` and `models/evaluation_metrics.json` for details. To retrain, run `python train_ml_model.py`.

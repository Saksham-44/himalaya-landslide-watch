# Model improvement and evaluation

We compared multiple classifiers under the same exploratory geographic holdout. A regularized Random Forest was selected as a stable, interpretable baseline. A single split can overstate performance, so the dashboard reports 5-fold spatial GroupKFold results, keeping 2-degree geographic blocks together.

Mean results across five folds:
- Accuracy: 68.2% ± 8.9%
- Precision: 77.4% ± 3.8%
- Recall: 50.7% ± 22.2%
- F1: 0.592 ± 0.175
- ROC-AUC: 0.860 ± 0.024

The selected model uses 500 trees, maximum depth 12, minimum leaf size 5, max_features 0.8 and balanced subsampling. Features remain latitude, longitude and event month.

**Critical limitation:** random background samples are not verified landslide-free observations. These metrics measure exploratory catalogued-event versus sampled-background discrimination. They are not real-world landslide occurrence prediction accuracy, calibrated probabilities or future forecasts. The fold-to-fold variation is substantial. Meaningful improvement requires verified non-event observations and validated rainfall, elevation, slope, geology and land-cover features—not just hyperparameter tuning.


## Showing both evaluation results in the dashboard and report

The dashboard presents two separate results:

- **77.7% initial spatial holdout accuracy:** an earlier, previously reported result from one geographic holdout split. The current training script and saved `evaluation_metrics.json` do not contain the split-level predictions or enough details to independently reproduce this legacy number. Present it as an earlier initial experiment, not as the current cross-validation score.
- **68.2% ± 8.9% five-fold spatial cross-validation accuracy:** the primary validation result saved in `models/evaluation_metrics.json`, averaged across five geographic folds.

These values must not be averaged or described as competing measurements from the same test set. A single holdout can be more optimistic or pessimistic depending on its geographic composition; five-fold spatial validation gives a more stable view across held-out geographic groups. Both results remain exploratory presence-background discrimination because background samples are not verified landslide-free observations. They are not real-world landslide-occurrence accuracy or future forecasting performance.

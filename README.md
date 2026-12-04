# 🏔️ Himalaya Landslide Watch

### Retrospective Rainfall and Landslide-History Screening with an Exploratory Machine-Learning Study

**Himalaya Landslide Watch** is a Python and Streamlit-based student research prototype developed as part of the Minor Degree Course project in Artificial Intelligence and Machine Learning at Model Institute of Engineering and Technology (MIET), Jammu.

The application combines historical rainfall observations and reported landslide events to provide an interactive retrospective screening assessment for a user-selected location in the Himalayan region.

> **Important:** This is an academic research prototype, not an operational landslide early-warning system. Its screening score is not a calibrated probability, future forecast, or safety guarantee.

---

## 📌 Project Overview

The application allows users to:

- Enter a location in the Himalayan region.
- Select a completed historical date range.
- Retrieve observed daily rainfall data.
- Explore nearby reported landslide events.
- Calculate a transparent retrospective screening index.
- Visualize rainfall observations and historical event information.
- Review an exploratory Random Forest machine-learning experiment and its evaluation metrics.

The project has two separate analytical components:

1. **Rule-based retrospective screening index:** Combines observed rainfall and nearby reported landslide history.
2. **Exploratory Random Forest experiment:** Distinguishes catalogued event locations from randomly sampled background locations using basic geographic and temporal features.

These components serve different purposes and should not be interpreted as the same prediction model.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing |
| NumPy | Numerical calculations |
| Scikit-learn | Random Forest and model evaluation |
| Matplotlib | Data visualization and ROC curves |
| Requests | API communication |
| Joblib | Saving and loading the trained model |
| NASA POWER API | Historical daily rainfall observations |
| NASA Global Landslide Catalog | Reported landslide event data |
| OpenStreetMap Nominatim | Location geocoding |

---

## 📂 Project Structure

```text
himalaya-landslide-watch/
│
├── app.py
├── risk_core.py
├── train_ml_model.py
├── test_risk_core.py
├── requirements.txt
├── README.md
├── TEST_RESULTS.txt
│
├── data/
│   └── Global_Landslide_Catalog_Export_rows.csv
│
├── models/
│   ├── catalog_presence_rf.joblib
│   └── evaluation_metrics.json
│
├── PRESENTATION_NOTES.md
├── ML_DATA_AUDIT.md
├── DATA_SOURCES_ML_UPGRADE.md
├── ML_MODEL_NOTES.md
└── FINAL_PROJECT_GUIDANCE.md
```

---

## 📊 Data Sources

### 1. NASA Global Landslide Catalog

The project uses the NASA Global Landslide Catalog as its historical reported-event inventory.

- Original dataset: approximately 11,033 records and 31 columns.
- Date coverage: 7 November 1988 to 28 September 2017.
- Approximate Himalayan study region: 26°N–37°N and 72°E–97°E.
- Regional subset: approximately 1,677 records.
- Unique event points used in the experiment after duplicate removal: 1,670.

The catalogue represents reported events and may not contain every landslide that occurred.

### 2. NASA POWER Daily Point API

The application retrieves daily corrected precipitation using the `PRECTOTCORR` parameter.

- Data frequency: Daily.
- Measurement: mm/day.
- Used to calculate rainfall summaries for the selected historical period.
- Retrieved for the user's selected coordinates and date interval.

Rainfall observations are fetched through the API when the application is used; a separate rainfall CSV is not bundled with the project.

### 3. OpenStreetMap Nominatim

Nominatim is used to convert the location entered by the user into geographic coordinates.

---

## ⚙️ How the Application Works

1. The user enters a place name, historical start date, end date and search radius.
2. Nominatim converts the place name into latitude and longitude.
3. NASA POWER supplies daily precipitation observations.
4. Rainfall data is cleaned and summarized.
5. The application searches the landslide catalogue for nearby reported events.
6. Haversine distance is used to calculate geographic distance.
7. A retrospective screening index is calculated.
8. Streamlit displays the score, category, rainfall information and nearby event records.

---

## 🧮 Retrospective Screening Index

The application calculates a score between 0 and 100.

### Rainfall component — Maximum 60 points

```text
Rainfall Score =
min(60,
    (Period Total Rainfall / 100) × 20
    + (Maximum Daily Rainfall / 50) × 20
    + (Number of Days with Rainfall ≥ 10 mm) × 2
)
```

### Historical event component — Maximum 40 points

```text
Historical Score =
min(40, Nearby Reported Events × 5)
```

### Final score

```text
Final Score =
Rainfall Score + Historical Score
```

The final result is restricted to the range 0–100.

| Score | Category |
|---|---|
| Below 25 | LOW |
| 25 to below 55 | MEDIUM |
| 55 and above | HIGH |

**Note:** These are demonstration thresholds and have not been calibrated against verified landslide and non-landslide observations. The result is a retrospective screening index, not a scientifically validated hazard probability.

---

## 🤖 Machine-Learning Experiment

A supplementary Random Forest classifier was developed using:

- 1,670 unique catalogued event points.
- An equal number of randomly sampled background points.
- Features: latitude, longitude and event month.
- Algorithm: Random Forest Classifier.
- Number of estimators: 500.
- Maximum tree depth: 12.
- Minimum samples per leaf: 5.
- Class weighting: `balanced_subsample`.

### Model Evaluation

The project presents two evaluation results separately.

| Evaluation method | Accuracy |
|---|---:|
| Initial single spatial holdout | 77.7% |
| Five-fold spatial cross-validation | 68.2% ± 8.9% |

### Five-fold spatial cross-validation metrics

| Metric | Mean ± Standard Deviation |
|---|---:|
| Accuracy | 68.2% ± 8.9% |
| Precision | 77.4% ± 3.8% |
| Recall | 50.7% ± 22.2% |
| F1-score | 0.592 ± 0.175 |
| ROC-AUC | 0.860 ± 0.024 |

The five-fold spatial cross-validation result is the primary evaluation result because it summarizes performance across five held-out geographic groupings.

The 77.7% result is retained as an earlier single-split experiment and is not presented as the five-fold result.

### Important Machine-Learning Limitation

The randomly sampled background points are not verified landslide-free locations. They are pseudo-absence/background samples.

Therefore:

- The experiment evaluates discrimination between catalogued event points and sampled background points.
- The metrics are exploratory.
- They are not real-world landslide-occurrence prediction accuracy.
- They do not establish calibrated probabilities or future forecasting capability.

---

## 💻 Installation and Local Execution

### Prerequisites

- Python 3.10 or a compatible Python version.
- Git.
- Internet connection for external API requests.

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/himalaya-landslide-watch.git
```

Replace `YOUR-USERNAME` with your GitHub username.

### Step 2: Open the project folder

```bash
cd himalaya-landslide-watch
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

---

## 🧪 Testing

The project includes unit tests for core calculations.

Run:

```bash
python -m unittest test_risk_core.py
```

The recorded project test results report:

**7 out of 7 unit tests passed.**

Tests cover:

- Risk category boundaries.
- Rainfall data cleaning.
- Empty rainfall handling.
- Haversine distance calculations.
- Nearby-event radius filtering.
- Score component limits.
- Final score bounds.

---

## ☁️ Deployment with Streamlit Community Cloud

1. Upload the complete project folder to a GitHub repository.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using GitHub.
4. Select **Create app**.
5. Choose your repository.
6. Select the branch containing the project.
7. Set the main file path to:

```text
app.py
```

8. Deploy the application.

Ensure that the `data/` and `models/` directories and `requirements.txt` are included in the repository.

Deployment should be tested after publishing because the application depends on external APIs and network availability.

---

## 🔮 Future Scope

Possible future improvements include:

- Adding verified landslide and non-landslide observations.
- Integrating elevation, slope, aspect and terrain information.
- Adding geology, soil and land-cover datasets.
- Incorporating scientifically justified antecedent rainfall features.
- Improving spatial and temporal model validation.
- Calibrating model probabilities and quantifying uncertainty.
- Improving API caching, error handling and application performance.
- Exploring operational forecasting only after rigorous validation.

---

## ⚠️ Disclaimer

Himalaya Landslide Watch is an academic student research prototype.

The displayed screening category is based on historical rainfall observations and reported landslide history. The supplementary machine-learning experiment uses background samples that are not confirmed landslide-free.

The application must not be used as a substitute for official warnings, professional geological assessment, emergency-management instructions or government hazard information.

---

## 👨‍🎓 Project Information

**Project Title:** Himalaya Landslide Watch

**Project Type:** Minor Degree Course (MDC) Project

**Programme:** Bachelor of Technology

**Department:** Computer Science and Engineering

**Institution:** Model Institute of Engineering and Technology (MIET), Jammu

**Domain:** Artificial Intelligence, Machine Learning, Geospatial Analysis and Environmental Data Science

**Developed for academic and research purposes.**

---

## 📚 References

1. NASA Global Landslide Catalog — https://landslides.nasa.gov/
2. NASA POWER Project — https://power.larc.nasa.gov/
3. NASA POWER API Documentation — https://power.larc.nasa.gov/docs/services/api/
4. OpenStreetMap Nominatim — https://nominatim.org/
5. Scikit-learn Documentation — https://scikit-learn.org/
6. Streamlit Documentation — https://docs.streamlit.io/
7. Pandas Documentation — https://pandas.pydata.org/docs/

# ML upgrade: data audit and acquisition status

## Existing dataset audit
- Source file: `data/Global_Landslide_Catalog_Export_rows.csv`
- Rows: 11,033
- Columns: 31
- Valid event dates: 11,033
- Date coverage: 1988-11-07 to 2017-09-28
- Rows inside the project's approximate Himalayan bounding box (26–37°N, 72–97°E): 1,677
- Rows with valid coordinates: 11,033

## Important limitation
This file is a landslide-event inventory. It contains reported landslide events, not verified non-landslide observations for matching locations and dates. An absent catalog record is **not** a reliable negative label.

Therefore, this file alone cannot support a defensible supervised model that predicts landslide occurrence. A classifier trained by treating arbitrary unreported points as confirmed safe locations could produce misleading accuracy.

## External source investigation
### ISRO / NRSC Landslide Atlas of India
ISRO describes a geospatial inventory of approximately 80,000 landslides mapped during 1998–2022, covering landslide-vulnerable Himalayan and Western Ghats regions. It describes seasonal, event-based and route-wise inventories.
- Official atlas landing page: https://www.isro.gov.in/Landslide_Atlas_India.html
- Bhuvan landslide web-GIS: https://bhuvan-app1.nrsc.gov.in/disaster/usrtasks/landslide/landslide.php
- ISRO/NRSC atlas PDF: https://www.isro.gov.in/media_isro/pdf/LandslideAtlas_new_2023.pdf

**Acquisition status:** The public atlas page provides the report and points to a web-GIS inventory. During this run, the underlying GIS layer was not available as a direct, openly downloadable CSV/GeoJSON/Shapefile through the accessible page. The report itself is not a substitute for the underlying point/polygon records. No Atlas records have been fabricated or appended.

## Recommended defensible ML design
1. Obtain actual NRSC/Bhuvan GIS inventory features and metadata, where access permits.
2. Create spatial-temporal samples with documented landslide presence and carefully defined background/pseudo-absence samples.
3. Use rainfall, elevation, slope, geology and land-cover features only where their spatial and temporal resolution is documented.
4. Split by geographic blocks and/or time to reduce spatial/temporal leakage.
5. Report precision, recall, F1, ROC-AUC/PR-AUC, confusion matrix and class balance. Do not promise a target accuracy.
6. Call outputs susceptibility or screening estimates unless the training labels and validation design support event-probability claims.

## What is not changed
The current Streamlit app remains the transparent rule-based retrospective screening prototype. No ML prediction has been added and no accuracy has been claimed. Keeping the existing app intact avoids silently replacing its known behavior with an unvalidated model.

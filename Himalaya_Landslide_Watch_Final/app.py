import streamlit as st
import pandas as pd
import requests
from datetime import date, timedelta
from pathlib import Path
from risk_core import clean_rainfall, nearby_events, screening_index

st.set_page_config(page_title="Himalaya Landslide Watch", page_icon="⛰️", layout="wide")
BASE = Path(__file__).parent
CSV_PATH = BASE / "data" / "Global_Landslide_Catalog_Export_rows.csv"
NASA_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
:root{--ink:#173b35;--muted:#536b64;--paper:#f3f7f5;--line:#dce7e2;--green:#176b50}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:var(--paper)}
.block-container{max-width:1240px;padding-top:1.5rem;padding-bottom:3rem}
.hero{background:linear-gradient(120deg,#102d2a,#1f5149 70%,#28665a);padding:32px 36px;border-radius:22px;color:#fff;margin-bottom:22px}
.hero .eyebrow{color:#b9ded1;letter-spacing:.16em;font-size:.72rem;font-weight:700}
/* Hero text needs stronger selectors than the global Markdown heading/text rules below. */
div[data-testid="stMarkdownContainer"] .hero h1{
  font-family:Manrope,sans-serif!important;
  color:#ffffff!important;-webkit-text-fill-color:#ffffff!important;
  opacity:1!important;font-size:clamp(2rem,4vw,2.65rem);
  font-weight:800;margin:10px 0;line-height:1.2
}
div[data-testid="stMarkdownContainer"] .hero p{
  color:#e1eee9!important;-webkit-text-fill-color:#e1eee9!important;
  opacity:1!important;margin:0;font-size:1rem;line-height:1.55
}
div[data-testid="stMarkdownContainer"] .hero .eyebrow{
  color:#b9ded1!important;-webkit-text-fill-color:#b9ded1!important;opacity:1!important
}
h1,h2,h3,h4,h5,h6{color:var(--ink)!important}
div[data-testid="stMarkdownContainer"],div[data-testid="stMarkdownContainer"] p,
div[data-testid="stMarkdownContainer"] li,div[data-testid="stMarkdownContainer"] th,
div[data-testid="stMarkdownContainer"] td{color:var(--ink)!important;opacity:1!important}
div[data-testid="stMarkdownContainer"] h1,div[data-testid="stMarkdownContainer"] h2,
div[data-testid="stMarkdownContainer"] h3,div[data-testid="stMarkdownContainer"] h4{color:var(--ink)!important;opacity:1!important}
/* Force readable text in the dark sidebar */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] h4,
section[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] h1,
section[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] h2,
section[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] h3,
section[data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] p,
section[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}
div[data-testid="stMetricLabel"],div[data-testid="stMetricLabel"] p,
div[data-testid="stMetricValue"],div[data-testid="stMetricValue"] div,
div[data-testid="stMetricValue"] span{color:#173b35!important;opacity:1!important}
div[data-testid="stMetricLabel"] p{font-size:.83rem!important;font-weight:700!important}
div[data-testid="stMetricValue"] div{font-size:1.55rem!important;font-weight:800!important}
.panel{background:#fff;border:1px solid var(--line);border-radius:17px;padding:20px}
.result{background:#fff;border:1px solid var(--line);border-left:7px solid #176b50;border-radius:18px;padding:22px 24px}
.result small{color:#536b64;font-weight:800;letter-spacing:.14em}
.result .level{font-family:Manrope,sans-serif;font-size:2.6rem;font-weight:800;line-height:1.2}
.result .place{color:#536b64;font-size:.9rem}
div.stButton>button[kind="primary"]{background:#176b50;border:1px solid #176b50;border-radius:11px;font-weight:700;min-height:2.8rem}
[data-testid="stSidebar"]{background:#202b2a}
[data-testid="stSidebar"] *{color:#f3f7f5}
/* Keep sidebar headings and labels readable on the dark panel. */
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#f3f7f5!important}
/* Light input surfaces + dark entered text: fixes low-contrast location/date fields. */
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] [data-baseweb="input"] input,
[data-testid="stSidebar"] [data-baseweb="datepicker"] input{
  background:#f5f8f7!important;color:#173b35!important;
  -webkit-text-fill-color:#173b35!important;caret-color:#176b50!important;
  border-color:#cbd9d3!important;opacity:1!important
}
[data-testid="stSidebar"] input::placeholder{
  color:#61766f!important;-webkit-text-fill-color:#61766f!important;opacity:1!important
}
[data-testid="stSidebar"] [data-baseweb="select"] *{color:#173b35!important}
[data-testid="stSidebar"] [data-baseweb="datepicker"] svg,
[data-testid="stSidebar"] [data-baseweb="input"] svg{fill:#173b35!important;color:#173b35!important}
[data-testid="stSidebar"] .stCaption{color:#d0ded9!important}
.eval-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:12px 0 18px}
.eval-card{background:#fff;border:1px solid #dce7e2;border-radius:15px;padding:18px 20px}
.eval-label{font-size:.9rem;color:#36534c;font-weight:600;margin-bottom:7px}
.eval-value{font-family:Manrope,sans-serif;font-size:2rem;line-height:1.15;font-weight:800;color:#173b35}
.eval-note{font-size:.82rem;color:#536b64;margin-top:7px}
.eval-table{width:100%;border-collapse:collapse;margin:10px 0 18px;background:#fff;border:1px solid #dce7e2;border-radius:12px;overflow:hidden}
.eval-table th{background:#eaf1ee;color:#173b35;text-align:left;font-weight:700}
.eval-table th,.eval-table td{padding:12px 14px;border-bottom:1px solid #e3ebe7;color:#173b35;font-size:.9rem}
.eval-caveat{background:#f0f4f2;border:1px solid #d5e0db;border-radius:11px;padding:13px 16px;color:#344f48;font-size:.88rem;line-height:1.55;margin:14px 0}
@media(max-width:700px){.eval-grid{grid-template-columns:1fr}.eval-table th,.eval-table td{padding:9px 8px;font-size:.8rem}}
/* Keep the methodology expander visibly interactive and readable when opened. */
div[data-testid="stExpander"] details{
  border:1px solid #dce7e2!important;
  border-radius:12px!important;
  overflow:hidden!important;
}
div[data-testid="stExpander"] details summary{
  background:#202b2a!important;
  color:#ffffff!important;
  cursor:pointer!important;
  padding:12px 16px!important;
}
div[data-testid="stExpander"] details summary p,
div[data-testid="stExpander"] details summary span,
div[data-testid="stExpander"] details summary svg{
  color:#ffffff!important;
  fill:#ffffff!important;
}
div[data-testid="stExpander"] details[open] > div{
  background:#ffffff!important;
  padding:16px 20px!important;
}
div[data-testid="stExpander"] details[open] [data-testid="stMarkdownContainer"],
div[data-testid="stExpander"] details[open] [data-testid="stMarkdownContainer"] p,
div[data-testid="stExpander"] details[open] [data-testid="stMarkdownContainer"] li,
div[data-testid="stExpander"] details[open] [data-testid="stMarkdownContainer"] strong,
div[data-testid="stExpander"] details[open] [data-testid="stMarkdownContainer"] h1,
div[data-testid="stExpander"] details[open] [data-testid="stMarkdownContainer"] h2,
div[data-testid="stExpander"] details[open] [data-testid="stMarkdownContainer"] h3{
  color:#173b35!important;
  opacity:1!important;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data(show_spinner=False)
def load_catalog():
    if not CSV_PATH.exists():
        raise FileNotFoundError("CSV missing. Keep it in the data/ folder beside app.py.")
    frame = pd.read_csv(CSV_PATH, low_memory=False)
    required = {"event_date", "latitude", "longitude"}
    if not required.issubset(frame.columns):
        raise ValueError(f"CSV must include: {', '.join(sorted(required))}")
    frame["event_date"] = pd.to_datetime(frame["event_date"], errors="coerce")
    frame["latitude"] = pd.to_numeric(frame["latitude"], errors="coerce")
    frame["longitude"] = pd.to_numeric(frame["longitude"], errors="coerce")
    frame = frame.dropna(subset=["event_date", "latitude", "longitude"]).copy()
    frame = frame[frame.latitude.between(-90,90) & frame.longitude.between(-180,180)]
    return frame

def geocode(query):
    response = requests.get(
        "https://nominatim.openstreetmap.org/search",
        params={"q":query,"format":"jsonv2","limit":1},
        headers={"User-Agent":"HimalayaLandslideWatch/1.0 (academic demo)"},
        timeout=25)
    response.raise_for_status()
    results=response.json()
    if not results: raise ValueError("Location not found. Try a town or district name.")
    return float(results[0]["lat"]),float(results[0]["lon"]),results[0].get("display_name",query)

def fetch_rain(lat,lon,start,end):
    params={"parameters":"PRECTOTCORR","community":"AG","longitude":lon,"latitude":lat,
            "start":start.strftime("%Y%m%d"),"end":end.strftime("%Y%m%d"),"format":"JSON"}
    response=requests.get(NASA_URL,params=params,timeout=90)
    response.raise_for_status()
    try: raw=response.json()["properties"]["parameter"]["PRECTOTCORR"]
    except (KeyError,TypeError): raise ValueError("NASA POWER response did not contain daily rainfall.")
    return clean_rainfall(raw)

st.markdown("""<div class="hero"><div class="eyebrow">HIMALAYAN TERRAIN · STUDENT RESEARCH PROTOTYPE</div>
<h1>Himalaya Landslide Watch</h1>
<p>Explore observed rainfall and nearby reported landslide history with a transparent local screening assessment.</p></div>""",unsafe_allow_html=True)

try:
    catalog=load_catalog()
except Exception as exc:
    st.error(f"Dataset could not be loaded: {exc}")
    st.stop()

with st.sidebar:
    st.markdown("## Assessment settings")
    place=st.text_input("Location", "Jammu, Jammu and Kashmir, India")
    yesterday=date.today()-timedelta(days=1)
    start=st.date_input("Start date",yesterday-timedelta(days=13))
    end=st.date_input("End date",yesterday)
    radius=st.slider("Historical search radius",10,100,30,5,format="%d km")
    run=st.button("Assess this area",type="primary",use_container_width=True)
    st.caption("Select completed dates. Rainfall is observed data, not a forecast.")

st.markdown('<div class="section">Dataset at a glance</div>',unsafe_allow_html=True)
m1,m2,m3=st.columns(3)
m1.metric("Catalogued landslides",f"{len(catalog):,}")
m2.metric("Historical coverage",f"{catalog.event_date.min():%Y} – {catalog.event_date.max():%Y}")
m3.metric("Records with valid coordinates",f"{len(catalog):,}")

if run:
    if not place.strip(): st.error("Enter a location first."); st.stop()
    if start>end: st.error("Start date must be on or before end date."); st.stop()
    if end>=date.today(): st.error("Choose a completed date range ending before today."); st.stop()
    with st.spinner("Looking up the place and retrieving observed rainfall…"):
        try:
            lat,lon,display_place=geocode(place)
            rain=fetch_rain(lat,lon,start,end)
            if rain.empty: raise ValueError("No valid daily rainfall observations were returned.")
            nearby=nearby_events(catalog,lat,lon,radius)
            result=screening_index(rain,len(nearby))
        except Exception as exc:
            st.error(f"Assessment could not be completed: {exc}")
            st.stop()

    palette={"LOW":("#176b50","#e8f4ed"),"MEDIUM":("#93600a","#fff4dc"),"HIGH":("#a8322a","#fdecea")}
    color,bg=palette[result["level"]]
    st.markdown('<div class="section">Assessment result</div>',unsafe_allow_html=True)
    st.markdown(f"""<div class="result" style="border-left-color:{color}">
    <small>SCREENING CATEGORY</small><div style="display:flex;align-items:center;gap:18px;flex-wrap:wrap">
    <span class="level" style="color:{color}">{result['level']}</span>
    <span style="background:{bg};color:{color};padding:8px 14px;border-radius:24px;font-weight:800">Index {result['score']} / 100</span>
    </div><div class="place">{display_place}</div></div>""",unsafe_allow_html=True)

    st.write("")
    x1,x2,x3,x4=st.columns(4)
    x1.metric("Rainfall total",f"{result['total_mm']} mm")
    x2.metric("Wettest day",f"{result['peak_mm']} mm")
    x3.metric("Days ≥ 10 mm",result["wet_days"])
    x4.metric("Nearby recorded events",result["event_count"])

    st.markdown('<div class="section">Why did it receive this category?</div>',unsafe_allow_html=True)
    st.markdown('<p class="subtle">This is a transparent demonstration index, not a probability or validated machine-learning prediction.</p>',unsafe_allow_html=True)
    left,right=st.columns(2)
    with left:
        st.markdown("**Score contributions**")
        chart=pd.DataFrame({"Points":[result["rain_points"],result["history_points"]]},
            index=["Rainfall · max 60","Recorded history · max 40"])
        st.bar_chart(chart,height=230)
    with right:
        st.markdown("**How to interpret it**")
        st.write(f"**Rainfall: {result['rain_points']}/60.** Based on period total, wettest day and days with at least 10 mm.")
        st.write(f"**Historical context: {result['history_points']}/40.** {result['event_count']} reported events within {radius} km, capped at 40.")
        st.write("**Bands:** LOW <25; MEDIUM 25–<55; HIGH ≥55. These are prototype thresholds, not calibrated safety thresholds.")

    st.markdown('<div class="section">Daily observed rainfall</div>',unsafe_allow_html=True)
    st.line_chart(rain.rename("Precipitation (mm/day)"),height=240)
    st.markdown('<div class="section">Nearby historical catalog records</div>',unsafe_allow_html=True)
    if len(nearby):
        fields=[c for c in ["event_date","event_title","landslide_trigger","landslide_size","distance_km","country_name"] if c in nearby.columns]
        table=nearby[fields].head(20).copy()
        table["event_date"]=table["event_date"].dt.strftime("%Y-%m-%d")
        if "distance_km" in table: table["distance_km"]=table["distance_km"].round(1)
        st.dataframe(table,use_container_width=True,hide_index=True)
    else:
        st.info("No catalogued events found within this radius. That does not prove no landslides occurred.")
    st.warning("The Global Landslide Catalog is an incomplete reported-event inventory. Missing records are not verified non-landslide observations. This is retrospective research screening, not an emergency warning system.")
else:
    st.markdown("""<div class="panel"><h3 style="margin-top:0">Start with a place you know</h3>
    <p class="subtle">Choose a location and completed date range in the sidebar, then select <b>Assess this area</b>.
    The app retrieves observed rainfall and compares the point with nearby reported landslide records.</p>
    <p class="subtle"><b>Research note:</b> This prototype is retrospective and must not be used for evacuation or safety decisions.</p></div>""",unsafe_allow_html=True)


st.markdown('<div class="section">Exploratory machine-learning component</div>',unsafe_allow_html=True)
st.caption("Regularized Random Forest · spatial cross-validation · exploratory presence-background experiment")
try:
    import joblib, json
    ml_model=joblib.load(BASE/"models"/"catalog_presence_rf.joblib")
    ml_metrics=json.loads((BASE/"models"/"evaluation_metrics.json").read_text())
    st.write("This supplementary model uses latitude, longitude and calendar month to distinguish catalogued event locations from randomly sampled background points.")

    st.markdown("#### Model evaluation")
    cv_acc = f"{ml_metrics['accuracy_mean']*100:.1f}%"
    cv_std = f"± {ml_metrics['accuracy_std']*100:.1f}% across five folds"
    st.markdown(f"""
    <div class="eval-grid">
      <div class="eval-card"><div class="eval-label">Initial spatial holdout</div><div class="eval-value">77.7%</div><div class="eval-note">Previously reported result · one geographic test split</div></div>
      <div class="eval-card"><div class="eval-label">5-fold spatial cross-validation</div><div class="eval-value">{cv_acc}</div><div class="eval-note">{cv_std}</div></div>
    </div>
    <table class="eval-table"><thead><tr><th>Evaluation method</th><th>Accuracy</th><th>What it represents</th></tr></thead>
    <tbody><tr><td>Initial spatial holdout</td><td><b>77.7%</b></td><td>One geographic test split</td></tr>
    <tr><td>5-fold spatial cross-validation</td><td><b>{cv_acc} {cv_std}</b></td><td>Average across five held-out geographic folds</td></tr></tbody></table>
    """, unsafe_allow_html=True)
    st.markdown("#### Additional 5-fold metrics")
    ml_cols=st.columns(3)
    ml_cols[0].metric("Precision",f"{ml_metrics['precision_mean']*100:.1f}%")
    ml_cols[0].caption(f"Standard deviation: ± {ml_metrics['precision_std']*100:.1f}%")
    ml_cols[1].metric("Recall",f"{ml_metrics['recall_mean']*100:.1f}%")
    ml_cols[1].caption(f"Standard deviation: ± {ml_metrics['recall_std']*100:.1f}%")
    ml_cols[2].metric("F1 score",f"{ml_metrics['f1_mean']:.3f}")
    ml_cols[2].caption(f"Standard deviation: ± {ml_metrics['f1_std']:.3f}")
    st.markdown("<div class='eval-caveat'><b>How to read these results:</b> the 77.7% score is the earlier single-split result; the five-fold mean is the primary validation result because it averages across geographic folds. Background samples are not confirmed landslide-free locations, so these scores do not represent real-world landslide prediction accuracy or a future forecast.</div>", unsafe_allow_html=True)
    with st.expander("View ML model details"):
        st.write(f"Validation: {ml_metrics['validation']}")
        st.write(f"Features: {', '.join(ml_metrics['features'])}")
        st.write(f"Samples: {ml_metrics['samples']:,} · Spatial folds: {ml_metrics['folds']}")
        st.write(f"Mean F1: {ml_metrics['f1_mean']:.3f} ± {ml_metrics['f1_std']:.3f} · Mean ROC-AUC: {ml_metrics['roc_auc_mean']:.3f} ± {ml_metrics['roc_auc_std']:.3f}")
        st.write("Feature importance")
        st.bar_chart(pd.Series(ml_model.feature_importances_,index=ml_metrics["features"]))
except Exception as exc:
    st.warning(f"ML model files could not be loaded: {exc}. Run train_ml_model.py to rebuild them.")


with st.expander("Model methodology · presentation explanation"):
    st.markdown("""
**Type:** Hybrid research prototype: an explainable rainfall/history screening index plus a supplementary Random Forest presence-background experiment. The Random Forest distinguishes catalogued event points from randomly sampled background points; it is not a calibrated landslide occurrence forecast.

**Inputs:** Geocoded point, observed NASA POWER daily precipitation for completed dates, and nearby reported catalog events.

**Process:** Resolve location → retrieve daily rainfall → calculate event distances using the Haversine formula → calculate rainfall contribution (max 60) and historical-context contribution (max 40) → add to a 0–100 index → assign LOW/MEDIUM/HIGH.

**Why explainable:** The app exposes each input and score contribution; the arithmetic can be checked manually.

**Limitations:** The thresholds are demonstration values, not calibrated hazard thresholds. The catalog is incomplete and has no verified negative examples. The app uses a single point, observed rainfall, and does not include slope, soil, geology, land cover, drainage or forecast rainfall. The Random Forest metrics describe this sampling experiment only and must not be presented as real-world occurrence accuracy.
""")

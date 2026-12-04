"""Transparent screening calculations for Himalaya Landslide Watch."""
import numpy as np
import pandas as pd

def clean_rainfall(values):
    """Convert NASA POWER daily precipitation mapping to valid nonnegative series."""
    series = pd.Series(values, name="rainfall_mm_day")
    series.index = pd.to_datetime(series.index, format="%Y%m%d", errors="coerce")
    series = pd.to_numeric(series, errors="coerce")
    series = series[series.index.notna()]
    # NASA POWER missing values are negative sentinels; reject all negatives.
    return series[(series >= 0) & np.isfinite(series)].dropna().sort_index()

def haversine_distances_km(df, lat, lon):
    lat1 = np.radians(float(lat))
    lat2 = np.radians(pd.to_numeric(df["latitude"], errors="coerce").to_numpy())
    dlat = lat2 - lat1
    dlon = np.radians(pd.to_numeric(df["longitude"], errors="coerce").to_numpy() - float(lon))
    a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    return 6371.0 * 2 * np.arcsin(np.sqrt(np.clip(a, 0, 1)))

def nearby_events(df, lat, lon, radius_km=30):
    out = df.copy()
    out["distance_km"] = haversine_distances_km(out, lat, lon)
    return out.loc[out["distance_km"] <= float(radius_km)].sort_values("event_date", ascending=False)

def screening_index(rainfall, event_count):
    """Heuristic index (not probability or ML model), bounded to [0,100]."""
    rain = pd.to_numeric(pd.Series(rainfall), errors="coerce")
    rain = rain[(rain >= 0) & np.isfinite(rain)].dropna()
    if rain.empty:
        raise ValueError("No valid rainfall observations for the selected period.")
    total = float(rain.sum())
    peak = float(rain.max())
    wet_days = int((rain >= 10).sum())
    n_events = max(0, int(event_count))
    rain_points = min(60.0, (total / 100.0) * 20.0 + (peak / 50.0) * 20.0 + wet_days * 2.0)
    history_points = min(40.0, n_events * 5.0)
    score = float(np.clip(rain_points + history_points, 0.0, 100.0))
    level = "LOW" if score < 25 else ("MEDIUM" if score < 55 else "HIGH")
    return {
        "score": round(score, 1), "level": level,
        "rain_points": round(rain_points, 1),
        "history_points": round(history_points, 1),
        "total_mm": round(total, 1), "peak_mm": round(peak, 1),
        "wet_days": wet_days, "event_count": n_events,
    }

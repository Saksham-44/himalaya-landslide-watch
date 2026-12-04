"""Train exploratory presence-background Random Forest; see ML_MODEL_NOTES.md."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupKFold
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

ROOT=Path(__file__).parent
df=pd.read_csv(ROOT/"data"/"Global_Landslide_Catalog_Export_rows.csv")
df["date"]=pd.to_datetime(df["event_date"],errors="coerce")
df["latitude"]=pd.to_numeric(df["latitude"],errors="coerce")
df["longitude"]=pd.to_numeric(df["longitude"],errors="coerce")
events=df[df.latitude.between(26,37)&df.longitude.between(72,97)&df.date.notna()][["latitude","longitude","date"]].drop_duplicates().copy()
rng=np.random.default_rng(42); n=len(events)
background=pd.DataFrame({"latitude":rng.uniform(26,37,n),"longitude":rng.uniform(72,97,n),
 "date":pd.to_datetime(rng.choice(events.date.astype("int64").to_numpy(),n))})
events["label"]=1; background["label"]=0
data=pd.concat([events,background],ignore_index=True); data["event_month"]=data.date.dt.month
features=["latitude","longitude","event_month"]; X=data[features]; y=data.label
groups=np.floor(data.latitude/2).astype(str)+"_"+np.floor(data.longitude/2).astype(str)
model=RandomForestClassifier(n_estimators=500,max_depth=12,min_samples_leaf=5,max_features=0.8,
 class_weight="balanced_subsample",random_state=42,n_jobs=-1)
rows=[]
for fold,(tr,te) in enumerate(GroupKFold(n_splits=5).split(X,y,groups),1):
 model.fit(X.iloc[tr],y.iloc[tr]); pred=model.predict(X.iloc[te]); prob=model.predict_proba(X.iloc[te])[:,1]
 rows.append({"fold":fold,"accuracy":float(accuracy_score(y.iloc[te],pred)),
 "precision":float(precision_score(y.iloc[te],pred,zero_division=0)),
 "recall":float(recall_score(y.iloc[te],pred,zero_division=0)),
 "f1":float(f1_score(y.iloc[te],pred,zero_division=0)),
 "roc_auc":float(roc_auc_score(y.iloc[te],prob))})
cv=pd.DataFrame(rows); means=cv.mean(numeric_only=True); stds=cv.std(numeric_only=True)
model.fit(X,y)
metrics={"model":"Regularized Random Forest","features":features,
 "validation":"5-fold GroupKFold; 2-degree geographic blocks kept together","folds":5,
 "samples":int(len(data)),"catalogued_events":int(n),"random_background_samples":int(n),
 "accuracy_mean":float(means.accuracy),"accuracy_std":float(stds.accuracy),
 "precision_mean":float(means.precision),"precision_std":float(stds.precision),
 "recall_mean":float(means.recall),"recall_std":float(stds.recall),
 "f1_mean":float(means.f1),"f1_std":float(stds.f1),
 "roc_auc_mean":float(means.roc_auc),"roc_auc_std":float(stds.roc_auc),
 "fold_results":rows,"label_definition":"1=catalogued event; 0=random background sample",
 "caution":"Background samples are not verified landslide-free observations. Metrics are exploratory presence-background discrimination, not real-world occurrence prediction accuracy or future hazard forecast."}
(ROOT/"models").mkdir(exist_ok=True); joblib.dump(model,ROOT/"models"/"catalog_presence_rf.joblib")
(ROOT/"models"/"evaluation_metrics.json").write_text(json.dumps(metrics,indent=2))
print(json.dumps(metrics,indent=2))

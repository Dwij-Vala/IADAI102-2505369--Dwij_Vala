from pathlib import Path
import re
import numpy as np
import pandas as pd

PHASES = ["Before injury", "During absence", "After recovery"]
RESULT_POINTS = {"win": 3, "draw": 1, "lose": 0, "loss": 0}

def numeric_rating(value):
    if pd.isna(value): return np.nan
    s = str(value).strip()
    if s.lower() in {"", "n.a.", "n/a", "na", "nan", "none", "null"}: return np.nan
    m = re.search(r"-?\d+(?:\.\d+)?", s)
    return float(m.group()) if m else np.nan

def normalize_text(s):
    return s.astype("string").str.strip().replace({
        "": pd.NA, "N.A.": pd.NA, "N/A": pd.NA, "NA": pd.NA,
        "n.a.": pd.NA, "nan": pd.NA, "None": pd.NA
    })

def load_dataset(path):
    path = Path(path)
    if not path.exists(): raise FileNotFoundError(f"Dataset not found: {path}")
    raw = pd.read_csv(path)
    raw.columns = raw.columns.astype(str).str.strip()
    df = raw.copy()
    for c in df.select_dtypes(include=["object", "string"]).columns:
        df[c] = normalize_text(df[c])
    for c in ["Age", "FIFA rating"]:
        if c in df: df[c] = pd.to_numeric(df[c], errors="coerce")
    for c in ["Date of Injury", "Date of return"]:
        if c in df: df[c] = pd.to_datetime(df[c], errors="coerce")
    df["Recovery Days"] = (df["Date of return"] - df["Date of Injury"]).dt.days
    df.loc[df["Recovery Days"] < 0, "Recovery Days"] = np.nan
    df["Injury Month"] = df["Date of Injury"].dt.month_name()
    df["Injury Year"] = df["Date of Injury"].dt.year
    df["Injury Month Number"] = df["Date of Injury"].dt.month
    df["Age Band"] = pd.cut(df["Age"], bins=[0,20,25,30,35,100],
        labels=["Under 21","21–25","26–30","31–35","Over 35"], include_lowest=True)
    for phase, suffix in [("Before injury","before_injury"),("During absence","missed_match"),("After recovery","after_injury")]:
        results, gd_cols, rating_cols = [], [], []
        for i in range(1,4):
            rc=f"Match{i}_{suffix}_Result"; gc=f"Match{i}_{suffix}_GD"; pc=f"Match{i}_{suffix}_Player_rating"
            if rc in df:
                df[rc] = df[rc].astype("string").str.lower().str.strip()
                results.append(rc)
            if gc in df:
                df[gc] = pd.to_numeric(df[gc], errors="coerce"); gd_cols.append(gc)
            if pc in df:
                nc=f"Match{i}_{suffix}_Player_rating_numeric"
                df[nc]=df[pc].map(numeric_rating); rating_cols.append(nc)
        phase_key = {"Before injury":"Before","During absence":"During","After recovery":"After"}[phase]
        df[f"{phase_key} Matches"] = df[results].notna().sum(axis=1) if results else 0
        df[f"{phase_key} Points"] = sum(df[c].map(RESULT_POINTS).fillna(0) for c in results) if results else 0
        df[f"{phase_key} Points Per Match"] = (
            df[f"{phase_key} Points"] / df[f"{phase_key} Matches"].replace(0,np.nan)
        )
        df[f"{phase_key} Wins"] = sum((df[c]=="win").fillna(False).astype(int) for c in results) if results else 0
        df[f"{phase_key} Draws"] = sum((df[c]=="draw").fillna(False).astype(int) for c in results) if results else 0
        df[f"{phase_key} Losses"] = sum(df[c].isin(["lose","loss"]).fillna(False).astype(int) for c in results) if results else 0
        df[f"{phase_key} Win Rate"] = df[f"{phase_key} Wins"] / df[f"{phase_key} Matches"].replace(0,np.nan)
        df[f"{phase_key} Avg Goal Difference"] = df[gd_cols].mean(axis=1) if gd_cols else np.nan
        df[f"{phase_key} Avg Player Rating"] = df[rating_cols].mean(axis=1) if rating_cols else np.nan
    df["Team Points Drop Index"] = df["Before Points Per Match"] - df["During Points Per Match"]
    df["Team Win Rate Change"] = df["After Win Rate"] - df["Before Win Rate"]
    df["Player Rating Change"] = df["After Avg Player Rating"] - df["Before Avg Player Rating"]
    df["Goal Difference Drop"] = df["Before Avg Goal Difference"] - df["During Avg Goal Difference"]
    df["Valid Recovery Duration"] = df["Recovery Days"].between(0, 365, inclusive="both")
    return raw, df

def match_long(df):
    records=[]
    phases=[("Before injury","before_injury",True),("During absence","missed_match",False),("After recovery","after_injury",True)]
    for idx,r in df.iterrows():
        for label,suffix,has_rating in phases:
            for i in range(1,4):
                rc=f"Match{i}_{suffix}_Result"; gc=f"Match{i}_{suffix}_GD"; pc=f"Match{i}_{suffix}_Player_rating_numeric"
                if rc not in df: continue
                result=r.get(rc)
                gd=r.get(gc,np.nan)
                rating=r.get(pc,np.nan) if has_rating else np.nan
                if pd.isna(result) and pd.isna(gd) and pd.isna(rating): continue
                result=str(result).lower().strip() if pd.notna(result) else None
                records.append({
                    "Record ID":idx,"Name":r.get("Name"),"Team Name":r.get("Team Name"),
                    "Position":r.get("Position"),"Season":r.get("Season"),"Age":r.get("Age"),
                    "Injury":r.get("Injury"),"Phase":label,"Match":i,"Result":result,
                    "Points":RESULT_POINTS.get(result,np.nan),"Goal Difference":gd,"Player Rating":rating
                })
    return pd.DataFrame(records)

def data_quality(raw, clean):
    rows=[]
    for c in raw.columns:
        rows.append({"Column":c,"Type":str(raw[c].dtype),"Missing":int(raw[c].isna().sum()),
                     "Missing %":round(raw[c].isna().mean()*100,2),"Unique":int(raw[c].nunique(dropna=True))})
    return pd.DataFrame(rows).sort_values("Missing %",ascending=False)

def player_summary(long):
    if long.empty: return pd.DataFrame()
    x=long.dropna(subset=["Player Rating"])
    if x.empty: return pd.DataFrame()
    p=x.groupby(["Name","Team Name","Season","Injury","Phase"],dropna=False)["Player Rating"].mean().unstack("Phase")
    for c in ["Before injury","After recovery"]:
        if c not in p: p[c]=np.nan
    p["Rating Change"]=p["After recovery"]-p["Before injury"]
    return p.reset_index()

def phase_summary(long):
    if long.empty: return pd.DataFrame()
    x=long.dropna(subset=["Points"])
    if x.empty: return pd.DataFrame()
    return x.groupby("Phase").agg(
        Matches=("Points","count"), Points_Per_Match=("Points","mean"),
        Win_Rate=("Result",lambda s:(s=="win").mean()),
        Draw_Rate=("Result",lambda s:(s=="draw").mean()),
        Loss_Rate=("Result",lambda s:s.isin(["lose","loss"]).mean()),
        Avg_Goal_Difference=("Goal Difference","mean"),
        Avg_Player_Rating=("Player Rating","mean")
    ).reindex(PHASES).reset_index()

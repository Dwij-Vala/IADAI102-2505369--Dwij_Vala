import numpy as np
import pandas as pd

def safe_mean(s):
    return float(s.mean()) if s.notna().any() else np.nan

def kpis(df,long):
    return {
        "records":len(df),"players":df["Name"].nunique(),"teams":df["Team Name"].nunique(),
        "injury_types":df["Injury"].nunique(),
        "median_recovery":df.loc[df["Valid Recovery Duration"],"Recovery Days"].median(),
        "avg_before_ppm":safe_mean(df["Before Points Per Match"]),
        "avg_during_ppm":safe_mean(df["During Points Per Match"]),
        "avg_rating_change":safe_mean(df["Player Rating Change"])
    }

def injury_impact(df):
    g=df.groupby("Injury",dropna=False).agg(
        Injury_Records=("Name","size"), Players=("Name","nunique"),
        Avg_Recovery_Days=("Recovery Days","mean"),
        Before_PPM=("Before Points Per Match","mean"),
        During_PPM=("During Points Per Match","mean"),
        Team_Points_Drop=("Team Points Drop Index","mean"),
        Goal_Difference_Drop=("Goal Difference Drop","mean")
    ).reset_index()
    return g.sort_values("Team_Points_Drop",ascending=False)

def team_season(df):
    return df.groupby(["Team Name","Season"],dropna=False).agg(
        Injury_Records=("Name","size"), Players=("Name","nunique"),
        Avg_Recovery_Days=("Recovery Days","mean"),
        Before_PPM=("Before Points Per Match","mean"),
        During_PPM=("During Points Per Match","mean"),
        After_PPM=("After Points Per Match","mean"),
        Avg_Points_Drop=("Team Points Drop Index","mean")
    ).reset_index()

def season_trend(df):
    return df.dropna(subset=["Date of Injury"]).groupby(
        [df["Date of Injury"].dt.year.rename("Year"),"Team Name"]
    ).size().reset_index(name="Injuries")

def correlation_table(df):
    cols=["Age","Recovery Days","FIFA rating","Before Avg Player Rating",
          "After Avg Player Rating","Player Rating Change","Team Points Drop Index",
          "Goal Difference Drop"]
    x=df[[c for c in cols if c in df]].corr(numeric_only=True)
    return x

def statistical_tests(df):
    """Welch t-test if scipy is installed; otherwise report descriptive-only."""
    try:
        from scipy.stats import ttest_ind
        a=df["Before Points Per Match"].dropna()
        b=df["During Points Per Match"].dropna()
        if len(a)>1 and len(b)>1:
            stat,p=ttest_ind(a,b,equal_var=False,nan_policy="omit")
            return {"test":"Welch independent-samples t-test","statistic":float(stat),
                    "p_value":float(p),"n_before":len(a),"n_during":len(b),
                    "note":"Rows are injury records and may not be independent because players/teams can recur. Treat inferential results cautiously."}
    except Exception:
        pass
    return {"test":"Descriptive comparison only","note":"SciPy unavailable or insufficient observations; no inferential test was calculated."}

def insights(df):
    out=[]
    if df.empty:return ["No records match the current filters."]
    top=df["Injury"].value_counts().head(1)
    if len(top): out.append(f"The most frequent recorded injury is **{top.index[0]}**, appearing in **{int(top.iloc[0])}** selected records.")
    if df["Recovery Days"].notna().any():
        out.append(f"The median recorded recovery interval is **{df['Recovery Days'].median():.0f} days**. This is a date difference, not a clinical recovery benchmark.")
    d=df["Team Points Drop Index"].dropna()
    if len(d):
        mean=d.mean()
        comparison=("lower" if mean>0 else "higher" if mean<0 else "the same")
        out.append(f"Across comparable injury records, teams averaged **{abs(mean):.2f} {('fewer' if mean>0 else 'more' if mean<0 else 'the same number of')} points per match** during absence than before injury. The before-minus-during index is **{mean:+.2f}**; positive values indicate lower points per match during absence.")
    r=df["Player Rating Change"].dropna()
    if len(r):
        out.append(f"The average post-recovery minus pre-injury player-rating difference is **{r.mean():+.2f}** across **{len(r)}** records with both phases observed.")
    team=df.groupby("Team Name").size().sort_values(ascending=False)
    if len(team): out.append(f"**{team.index[0]}** has the highest injury-record count in the current selection (**{int(team.iloc[0])}**). This is a count, not an injury rate adjusted for squad size or minutes played.")
    return out

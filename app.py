
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from utils.data import (
    load_dataset,
    match_long,
    data_quality,
    player_summary,
    phase_summary,
)
from utils.analysis import (
    kpis,
    injury_impact,
    team_season,
    correlation_table,
    statistical_tests,
    insights,
)
from utils import charts


# ---------------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="FootLens Analytics",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# CUSTOM CSS: HYBRID DARK + LIGHT THEME
# ---------------------------------------------------------

st.markdown(
    """
    <style>
    :root {
        --navy: #101b2b;
        --navy2: #17283d;
        --teal: #12a98b;
        --ink: #17263b;
        --muted: #64748b;
        --paper: #f5f8fc;
    }

    .stApp {
        background: var(--paper);
        color: var(--ink);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #101b2b, #17283d);
        color: #f4f7fb;
    }

    [data-testid="stSidebar"] * {
        color: #edf4fb;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] div {
        color: #17263b;
    }

    .block-container {
        padding-top: 1.6rem;
        padding-bottom: 2.8rem;
        max-width: 1500px;
    }

    .hero {
        background: linear-gradient(110deg, #101b2b, #173b4a);
        padding: 25px 30px;
        border-radius: 18px;
        color: #f5f9ff;
        margin-bottom: 18px;
        border: 1px solid #29485b;
    }

    .hero .eyebrow {
        font-size: .72rem;
        letter-spacing: .16em;
        color: #7de0c8;
        font-weight: 700;
    }

    .hero h1 {
        font-size: 2.15rem;
        line-height: 1.15;
        margin: .3rem 0;
        color: #fff;
    }

    .hero p {
        color: #c7d7e5;
        margin: 0;
    }

    .section-kicker {
        font-size: .72rem;
        letter-spacing: .12em;
        text-transform: uppercase;
        color: #0c9279;
        font-weight: 800;
    }

    .metric-card {
        background: white;
        border: 1px solid #e1e8f0;
        border-radius: 14px;
        padding: 14px 16px;
        box-shadow: 0 3px 14px rgba(20, 40, 65, .04);
    }

    .metric-label {
        font-size: .78rem;
        color: #64748b;
        font-weight: 600;
    }

    .metric-value {
        font-size: 1.55rem;
        font-weight: 750;
        color: #17263b;
        margin-top: 3px;
    }

    .metric-help {
        font-size: .72rem;
        color: #7a899b;
        margin-top: 2px;
    }

    .insight-card {
        background: white;
        border: 1px solid #dce8ef;
        border-left: 4px solid #12a98b;
        border-radius: 10px;
        padding: 13px 16px;
        margin: 8px 0;
        color: #23364b;
    }

    .note {
        background: #eaf5f4;
        border: 1px solid #c9e7e1;
        padding: 12px 15px;
        border-radius: 10px;
        color: #28534d;
        font-size: .88rem;
    }

    .small-muted {
        font-size: .82rem;
        color: #6b7b8e;
    }

    h1, h2, h3 {
        color: #17263b;
    }

    [data-testid="stTabs"] button {
        font-weight: 650;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# DATA LOADING
# ---------------------------------------------------------

@st.cache_data(show_spinner="Preparing the dataset and analytical features...")
def get_data():
    return load_dataset("data/football_injuries.csv")


try:
    raw, df = get_data()

except Exception as e:
    st.error(f"Dataset loading failed: {e}")
    st.info(
        "Check that data/football_injuries.csv is present. "
        "The CSV is included in the project ZIP."
    )
    st.stop()


# ---------------------------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------------------------

st.sidebar.markdown("## ⚽ FOOTLENS")
st.sidebar.caption("INJURY & TEAM PERFORMANCE INTELLIGENCE")
st.sidebar.divider()
st.sidebar.markdown("### Explore the data")


def options(col):
    if col in df.columns:
        return sorted(df[col].dropna().astype(str).unique().tolist())
    return []


teams = options("Team Name")
seasons = options("Season")
positions = options("Position")
injuries = options("Injury")


sel_teams = st.sidebar.multiselect(
    "Teams",
    teams,
    default=teams,
)

sel_seasons = st.sidebar.multiselect(
    "Seasons",
    seasons,
    default=seasons,
)

sel_positions = st.sidebar.multiselect(
    "Player positions",
    positions,
    default=positions,
)

sel_injuries = st.sidebar.multiselect(
    "Injury types",
    injuries,
    default=injuries,
)


ages = df["Age"].dropna()

if len(ages):
    age_range = st.sidebar.slider(
        "Player age range",
        int(ages.min()),
        int(ages.max()),
        (int(ages.min()), int(ages.max())),
    )
else:
    age_range = (0, 100)


date_valid = df["Date of Injury"].dropna()

if len(date_valid):
    date_range = st.sidebar.date_input(
        "Injury date range",
        (date_valid.min().date(), date_valid.max().date()),
    )
else:
    date_range = None


# ---------------------------------------------------------
# APPLY FILTERS
# ---------------------------------------------------------

f = df[
    df["Team Name"].astype(str).isin(sel_teams)
    & df["Season"].astype(str).isin(sel_seasons)
    & df["Position"].astype(str).isin(sel_positions)
    & df["Injury"].astype(str).isin(sel_injuries)
    & df["Age"].between(
        age_range[0],
        age_range[1],
        inclusive="both",
    )
].copy()


if (
    date_range
    and isinstance(date_range, (tuple, list))
    and len(date_range) == 2
):
    f = f[
        f["Date of Injury"].between(
            pd.Timestamp(date_range[0]),
            pd.Timestamp(date_range[1])
            + pd.Timedelta(days=1)
            - pd.Timedelta(seconds=1),
        )
    ]


# ---------------------------------------------------------
# PREPARE ANALYTICAL DATA
# ---------------------------------------------------------

long = match_long(f)
players = player_summary(long)
phases = phase_summary(long)


# ---------------------------------------------------------
# MAIN HEADER
# ---------------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">
            FOOTBALL PERFORMANCE INTELLIGENCE
        </div>
        <h1>FootLens Analytics</h1>
        <p>
            Explore injury patterns, team results during player absence,
            and performance after recovery.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption(
    "Mathematics for AI-II • Scenario 1: Player Injuries and Team Performance "
    "• Descriptive analysis of supplied records"
)


if f.empty:
    st.warning(
        "No records match the selected filters. "
        "Adjust the sidebar selections."
    )
    st.stop()


# ---------------------------------------------------------
# KEY PERFORMANCE INDICATORS
# ---------------------------------------------------------

k = kpis(f, long)

metrics = [
    (
        "INJURY RECORDS",
        f"{k['records']:,}",
        "Filtered injury incidents",
    ),
    (
        "PLAYERS AFFECTED",
        f"{k['players']:,}",
        "Unique player names",
    ),
    (
        "TEAMS",
        f"{k['teams']:,}",
        "Teams represented",
    ),
    (
        "MEDIAN RECOVERY",
        (
            f"{k['median_recovery']:.0f} days"
            if pd.notna(k["median_recovery"])
            else "N/A"
        ),
        "Valid date intervals only",
    ),
    (
        "AVG. RATING CHANGE",
        (
            f"{k['avg_rating_change']:+.2f}"
            if pd.notna(k["avg_rating_change"])
            else "N/A"
        ),
        "After recovery minus before",
    ),
]


cols = st.columns(5)

for c, (label, value, helptext) in zip(cols, metrics):
    c.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-help">{helptext}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------
# DASHBOARD NAVIGATION
# ---------------------------------------------------------

st.write("")

overview, impact, recovery, team_tab, stats, data_tab = st.tabs(
    [
        "Executive Overview",
        "Injury Impact",
        "Player Recovery",
        "Team & Season",
        "Statistical Analysis",
        "Data Quality",
    ]
)


# =========================================================
# 1. EXECUTIVE OVERVIEW
# =========================================================

with overview:

    st.markdown(
        '<div class="section-kicker">01 / Executive overview</div>',
        unsafe_allow_html=True,
    )

    st.subheader("What is happening across the selected records?")

    a, b = st.columns([1.15, 1])

    with a:
        st.plotly_chart(
            charts.phase_points(long),
            use_container_width=True,
            key="overview_phase_points",
        )

    with b:
        st.plotly_chart(
            charts.bar_injury_impact(f),
            use_container_width=True,
            key="injury_impact_overview",
        )

    st.subheader("Automated descriptive insights")

    for s in insights(f):
        st.markdown(
            f'<div class="insight-card">{s}</div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="note">
            <b>Interpretation:</b> these are observational comparisons.
            They do not establish that an injury alone caused a change
            in team results. Team strength, opposition, schedule and
            other factors may also influence outcomes.
        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# 2. INJURY IMPACT
# =========================================================

with impact:

    st.markdown(
        '<div class="section-kicker">02 / Injury and team impact</div>',
        unsafe_allow_html=True,
    )

    st.subheader(
        "Which injury categories coincide with the largest performance drop?"
    )

    st.plotly_chart(
        charts.bar_injury_impact(f),
        use_container_width=True,
        key="injury_impact_detail",
    )

    c1, c2 = st.columns(2)

    with c1:
        st.plotly_chart(
            charts.monthly_heatmap(f),
            use_container_width=True,
            key="team_month_heatmap",
        )

    with c2:
        st.plotly_chart(
            charts.age_scatter(f),
            use_container_width=True,
            key="age_performance_scatter",
        )

    table = injury_impact(f)

    st.subheader("Injury impact comparison table")

    st.dataframe(
        table.round(3),
        use_container_width=True,
        hide_index=True,
    )

    st.download_button(
        "Download injury impact analysis",
        table.to_csv(index=False).encode(),
        "injury_impact_analysis.csv",
        "text/csv",
    )


# =========================================================
# 3. PLAYER RECOVERY
# =========================================================

with recovery:

    st.markdown(
        '<div class="section-kicker">03 / Player recovery</div>',
        unsafe_allow_html=True,
    )

    st.subheader(
        "How do player ratings compare before injury and after recovery?"
    )

    c1, c2 = st.columns(2)

    with c1:
        st.plotly_chart(
            charts.rating_phases(long),
            use_container_width=True,
            key="player_rating_phases",
        )

    with c2:
        st.plotly_chart(
            charts.recovery_hist(f),
            use_container_width=True,
            key="recovery_duration_histogram",
        )

    st.subheader("Comeback leaderboard")

    board = charts.comeback_table(players)

    if not board.empty:

        display = board.rename(
            columns={"Rating Change": "Rating Improvement"}
        )

        st.dataframe(
            display[
                [
                    "Name",
                    "Team Name",
                    "Season",
                    "Injury",
                    "Before injury",
                    "After recovery",
                    "Rating Improvement",
                ]
            ].head(20).round(2),
            use_container_width=True,
            hide_index=True,
        )

        st.caption(
            "Ranked by after-recovery average rating minus before-injury "
            "average rating. Records need valid ratings in both phases."
        )

    else:
        st.info(
            "No comparable pre-injury and post-recovery player ratings "
            "are available for this filter selection."
        )

    st.subheader("Player-level phase observations")

    if not players.empty:
        st.dataframe(
            players.round(2),
            use_container_width=True,
            hide_index=True,
        )


# =========================================================
# 4. TEAM AND SEASON ANALYSIS
# =========================================================

with team_tab:

    st.markdown(
        '<div class="section-kicker">04 / Team and season analysis</div>',
        unsafe_allow_html=True,
    )

    st.subheader(
        "How do injury records and team performance vary by team and season?"
    )

    ts = team_season(f)

    if not ts.empty:

        fig = px.bar(
            ts,
            x="Team Name",
            y="Injury_Records",
            color="Season",
            barmode="group",
            title="Injury record counts by team and season",
        )

        st.plotly_chart(
            charts.finish(fig),
            use_container_width=True,
            key="team_season_injury_counts",
        )

        fig2 = px.line(
            ts,
            x="Season",
            y="Avg_Points_Drop",
            color="Team Name",
            markers=True,
            title="Average before-minus-during points-per-match index",
        )

        st.plotly_chart(
            charts.finish(fig2),
            use_container_width=True,
            key="team_season_points_drop",
        )

        st.dataframe(
            ts.round(3),
            use_container_width=True,
            hide_index=True,
        )

    st.plotly_chart(
        charts.season_trend_chart(f),
        use_container_width=True,
        key="monthly_injury_trend",
    )

    st.caption(
        "Counts are not normalized by squad size, minutes played or exposure, "
        "which are not supplied in this dataset."
    )


# =========================================================
# 5. STATISTICAL ANALYSIS
# =========================================================

with stats:

    st.markdown(
        '<div class="section-kicker">05 / Statistical analysis</div>',
        unsafe_allow_html=True,
    )

    st.subheader("Descriptive statistics")

    numeric = f.select_dtypes(include=np.number)

    st.dataframe(
        numeric.describe().T.round(3),
        use_container_width=True,
    )

    st.subheader("Correlation matrix")

    corr = correlation_table(f)

    if not corr.empty:

        fig = px.imshow(
            corr,
            text_auto=".2f",
            zmin=-1,
            zmax=1,
            color_continuous_scale="RdBu_r",
            title="Pearson correlations among numeric measures",
        )

        st.plotly_chart(
            charts.finish(fig, height=560),
            use_container_width=True,
            key="correlation_matrix",
        )

    st.subheader("Before-injury vs during-absence comparison")

    test = statistical_tests(f)

    st.write(f"**Method:** {test['test']}")

    if "p_value" in test:

        st.metric(
            "Welch test p-value",
            f"{test['p_value']:.4f}",
        )

        st.write(
            f"Test statistic: {test['statistic']:.3f} "
            f"• n before: {test['n_before']} "
            f"• n during: {test['n_during']}"
        )

    st.warning(
        test["note"]
        + " The samples may be dependent because the same clubs and "
        "players can occur in multiple rows. Treat this test as "
        "exploratory, not definitive."
    )

    st.caption(
        "Correlation does not imply causation. Small groups and repeated "
        "player/team records can affect estimates."
    )


# =========================================================
# 6. DATA QUALITY AND EXPLORER
# =========================================================

with data_tab:

    st.markdown(
        '<div class="section-kicker">06 / Data quality and explorer</div>',
        unsafe_allow_html=True,
    )

    st.subheader("Data quality audit")

    quality = data_quality(raw, df)

    q1, q2, q3 = st.columns(3)

    q1.metric("Source rows", f"{len(raw):,}")
    q2.metric("Source columns", f"{len(raw.columns):,}")
    q3.metric(
        "Duplicate full rows",
        f"{int(raw.duplicated().sum()):,}",
    )

    st.dataframe(
        quality,
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Filtered dataset records")

    st.write(
        f"Showing **{len(f):,}** of **{len(df):,}** records."
    )

    display_cols = [
        "Name",
        "Team Name",
        "Position",
        "Age",
        "Season",
        "FIFA rating",
        "Injury",
        "Date of Injury",
        "Date of return",
        "Recovery Days",
        "Before Points Per Match",
        "During Points Per Match",
        "After Points Per Match",
        "Before Avg Player Rating",
        "After Avg Player Rating",
        "Player Rating Change",
        "Team Points Drop Index",
    ]

    display_cols = [
        c for c in display_cols
        if c in f.columns
    ]

    st.dataframe(
        f[display_cols],
        use_container_width=True,
        hide_index=True,
    )

    st.download_button(
        "Download filtered injury records (CSV)",
        f.to_csv(index=False).encode("utf-8"),
        "footlens_filtered_records.csv",
        "text/csv",
    )

    st.download_button(
        "Download data quality report (CSV)",
        quality.to_csv(index=False).encode(),
        "footlens_data_quality.csv",
        "text/csv",
    )


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.divider()

st.markdown(
    "**FootLens Analytics** · Student project for Mathematics for AI-II"
)

st.caption(
    "Methodology note: injury records are the unit of analysis unless "
    "stated otherwise. Match-level observations are up to three per phase. "
    "Missing match outcomes are excluded, not classified as losses. "
    "Recovery intervals over 365 days remain in the cleaned data but are "
    "excluded from the recovery KPI distribution to reduce likely date "
    "anomalies; inspect source dates before making conclusions."
)

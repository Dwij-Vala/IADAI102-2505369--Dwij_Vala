import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

DARK="#101b2b"; LIGHT="#f5f8fc"; INK="#17263b"; TEAL="#12a98b"; BLUE="#4779c7"; GRID="#dce4ee"
def finish(fig, dark=False, height=390):
    fig.update_layout(
        template="plotly_dark" if dark else "plotly_white",
        paper_bgcolor=DARK if dark else LIGHT, plot_bgcolor=DARK if dark else LIGHT,
        font=dict(color="#eaf2fa" if dark else INK),
        height=height, margin=dict(l=24,r=24,t=66,b=30),
        legend_title_text="", title_font=dict(size=17)
    )
    fig.update_xaxes(showgrid=True,gridcolor="#26374d" if dark else GRID,zerolinecolor=GRID)
    fig.update_yaxes(showgrid=True,gridcolor="#26374d" if dark else GRID,zerolinecolor=GRID)
    return fig

def empty(title,dark=False):
    f=go.Figure(); f.add_annotation(text="Not enough valid observations for this selection",xref="paper",yref="paper",x=.5,y=.5,showarrow=False)
    f.update_layout(title=title); return finish(f,dark)

def bar_injury_impact(df,dark=False):
    x=df.groupby("Injury").agg(Records=("Name","size"),Drop=("Team Points Drop Index","mean")).dropna().sort_values("Drop").tail(12).reset_index()
    if x.empty:return empty("Injury types with highest team performance drop",dark)
    f=px.bar(x,x="Drop",y="Injury",orientation="h",color="Drop",hover_data=["Records"],
        color_continuous_scale="Tealgrn",labels={"Drop":"Before minus during points per match"},
        title="Injury types associated with the largest team points-per-match drop")
    return finish(f,dark,460)

def phase_points(long,dark=False):
    x=long.dropna(subset=["Points"]).groupby("Phase").agg(
        PPM=("Points","mean"),Matches=("Points","count"),
        Win_Rate=("Result",lambda s:(s=="win").mean()),
        Draw_Rate=("Result",lambda s:(s=="draw").mean()),
        Loss_Rate=("Result",lambda s:s.isin(["lose","loss"]).mean())
    ).reindex(["Before injury","During absence","After recovery"]).reset_index()
    if x.empty:return empty("Team results across injury phases",dark)
    f=go.Figure()
    for c,n in [("Win_Rate","Win rate"),("Draw_Rate","Draw rate"),("Loss_Rate","Loss rate")]:
        f.add_trace(go.Bar(x=x["Phase"],y=x[c],name=n,customdata=x[["Matches"]],hovertemplate="%{x}<br>"+n+": %{y:.1%}<br>Matches: %{customdata[0]}<extra></extra>"))
    f.update_layout(barmode="group",title="Win, draw and loss rates by injury phase",yaxis_tickformat=".0%")
    return finish(f,dark)

def monthly_heatmap(df,dark=False):
    x=df.dropna(subset=["Date of Injury"]).pivot_table(index="Team Name",columns="Injury Month Number",values="Name",aggfunc="count",fill_value=0)
    x=x.reindex(columns=range(1,13),fill_value=0)
    if x.empty:return empty("Monthly injury frequency by team",dark)
    f=px.imshow(x,aspect="auto",color_continuous_scale="Teal",labels={"x":"Month number","y":"Team","color":"Records"},
                title="Injury frequency by team and month")
    f.update_xaxes(tickmode="array",tickvals=list(range(12)),ticktext=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])
    return finish(f,dark,440)

def age_scatter(df,dark=False):
    x=df.dropna(subset=["Age","Team Points Drop Index"]).copy()
    if x.empty:return empty("Player age vs team performance drop",dark)
    x["Recovery Size"]=x["Recovery Days"].fillna(0).clip(lower=0)
    f=px.scatter(x,x="Age",y="Team Points Drop Index",color="Position",size="Recovery Size",
        hover_data=["Name","Team Name","Injury","Season"],title="Player age vs team performance drop index",
        labels={"Team Points Drop Index":"Before minus during points per match","Recovery Days":"Recovery days"})
    return finish(f,dark)

def rating_phases(long,dark=False):
    x=long.dropna(subset=["Player Rating"]).groupby("Phase").agg(
        Rating=("Player Rating","mean"),N=("Player Rating","count")
    ).reindex(["Before injury","After recovery"]).dropna().reset_index()
    if x.empty:return empty("Average player rating before and after injury",dark)
    f=px.bar(x,x="Phase",y="Rating",text=x["Rating"].round(2),hover_data=["N"],
             title="Average player rating: before injury vs after recovery",color="Phase",
             color_discrete_sequence=[BLUE,TEAL])
    return finish(f,dark)

def recovery_hist(df,dark=False):
    x=df[df["Recovery Days"].between(0,365)]
    if x.empty:return empty("Recorded recovery duration distribution",dark)
    f=px.histogram(x,x="Recovery Days",nbins=30,marginal="box",
        title="Distribution of recorded injury-to-return intervals",
        labels={"Recovery Days":"Calendar days between injury and return"})
    return finish(f,dark)

def season_trend_chart(df,dark=False):
    x=df.dropna(subset=["Date of Injury"]).copy()
    x["Year-Month"]=x["Date of Injury"].dt.to_period("M").astype(str)
    x=x.groupby("Year-Month").size().reset_index(name="Injury Records")
    if x.empty:return empty("Monthly injury records over time",dark)
    f=px.line(x,x="Year-Month",y="Injury Records",markers=True,title="Monthly recorded injury trend")
    f.update_xaxes(tickangle=-45)
    return finish(f,dark)

def comeback_table(player_summary):
    if player_summary.empty:return player_summary
    x=player_summary.dropna(subset=["Rating Change"]).sort_values("Rating Change",ascending=False)
    return x

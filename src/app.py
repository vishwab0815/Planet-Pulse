import streamlit as st
import pandas as pd
import plotly.express as px
import os

# =============================================================================
# LOAD CLEANED DATA
# =============================================================================
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

CO2_PATH = os.path.join(DATA_DIR, "co2_clean.csv")
OCEAN_PH_PATH = os.path.join(DATA_DIR, "ocean_ph_clean.csv")

df_co2 = pd.read_csv(CO2_PATH, parse_dates=["date"])
df_ocean = pd.read_csv(OCEAN_PH_PATH, parse_dates=["date"])

# Extract year & month
df_co2["year"] = df_co2["date"].dt.year
df_co2["month"] = df_co2["date"].dt.strftime("%b")

df_ocean["year"] = df_ocean["date"].dt.year
df_ocean["month"] = df_ocean["date"].dt.strftime("%b")

# =============================================================================
# STREAMLIT CONFIG
# =============================================================================
st.set_page_config(
    page_title="Planet's Pulse — Climate Dashboard",
    page_icon="🌍",
    layout="wide",
)

st.markdown(
    """
    <h1 style='text-align: center; color: #003566;'>
        🌍 Planet's Pulse — Climate Analytics Dashboard
    </h1>
    <h4 style='text-align: center; color: grey;'>
        A BI-Style Visualization Platform for Climate Indicators
    </h4>
    """,
    unsafe_allow_html=True,
)

st.write("---")

# =============================================================================
# TABS FOR CO₂ AND OCEAN pH
# =============================================================================
tab1, tab2 = st.tabs(["🌡 Atmospheric CO₂ Analysis", "🌊 Ocean Surface pH Analysis"])

# =============================================================================
# TAB 1 — CO₂ DASHBOARD
# =============================================================================
with tab1:
    st.subheader("📈 Atmospheric CO₂ Dashboard")

    # Sidebar Filters for CO₂
    st.sidebar.subheader("CO₂ Filters")

    year_range = st.sidebar.slider(
        "Select CO₂ Year Range",
        int(df_co2["year"].min()),
        int(df_co2["year"].max()),
        (1970, 2024)
    )

    dfc = df_co2[(df_co2["year"] >= year_range[0]) & (df_co2["year"] <= year_range[1])]

    agg_type = st.sidebar.radio("Aggregation:", ["Monthly", "Yearly"], key="co2")

    # KPIs for CO₂
    col1, col2, col3 = st.columns(3)
    latest = dfc["co2"].iloc[-1]
    first = dfc["co2"].iloc[0]
    change = latest - first
    percent = (change / first) * 100

    col1.metric("Latest CO₂", f"{latest:.2f} ppm")
    col2.metric("Total Rise", f"{change:.2f} ppm")
    col3.metric("% Increase", f"{percent:.2f}%")

    st.write("")

    # Trend Chart
    if agg_type == "Yearly":
        dplot = dfc.groupby("year")["co2"].mean().reset_index()
        x_col = "year"
        title = "CO₂ Yearly Trend"
    else:
        dplot = dfc
        x_col = "date"
        title = "CO₂ Monthly Trend"

    fig = px.line(dplot, x=x_col, y="co2", markers=True, title=title)
    fig.update_layout(title_x=0.5, height=450, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

    # Pie Chart (Decade distribution)
    dfc["decade"] = (dfc["year"] // 10) * 10
    df_decade = dfc.groupby("decade")["co2"].mean().reset_index()

    fig_pie = px.pie(
        df_decade,
        names="decade",
        values="co2",
        title="CO₂ Levels by Decade",
    )
    fig_pie.update_layout(title_x=0.5)
    st.plotly_chart(fig_pie, use_container_width=True)

    # Bar Chart (Monthly Averages)
    df_month = dfc.groupby("month")["co2"].mean().reset_index()
    fig_bar = px.bar(df_month, x="month", y="co2", title="Average CO₂ per Month", text="co2")
    fig_bar.update_layout(title_x=0.5)
    st.plotly_chart(fig_bar, use_container_width=True)

    # Heatmap (Year vs Month)
    heat = dfc.pivot_table(index="year", columns="month", values="co2")
    fig_heat = px.imshow(heat, title="CO₂ Heatmap", color_continuous_scale="RdBu_r")
    fig_heat.update_layout(title_x=0.5, height=600)
    st.plotly_chart(fig_heat, use_container_width=True)

# =============================================================================
# TAB 2 — OCEAN pH DASHBOARD
# =============================================================================
with tab2:
    st.subheader("🌊 Ocean Surface pH Dashboard")

    # Sidebar Filters
    st.sidebar.subheader("Ocean pH Filters")

    year_range_ocean = st.sidebar.slider(
        "Select pH Year Range",
        int(df_ocean["year"].min()),
        int(df_ocean["year"].max()),
        (1970, 2024)
    )

    dfo = df_ocean[(df_ocean["year"] >= year_range_ocean[0]) & (df_ocean["year"] <= year_range_ocean[1])]

    # KPI CARDS FOR pH
    col1, col2, col3 = st.columns(3)
    latest_ph = dfo["pH"].iloc[-1]
    first_ph = dfo["pH"].iloc[0]
    change_ph = latest_ph - first_ph
    percent_ph = (change_ph / first_ph) * 100

    col1.metric("Latest pH", f"{latest_ph:.3f}")
    col2.metric("Total Change", f"{change_ph:.4f}")
    col3.metric("% Change", f"{percent_ph:.3f}%")

    st.write("")

    # Trend Chart (Ocean pH)
    fig_ocean = px.line(dfo, x="date", y="pH", markers=True, title="Ocean pH Trend (Monthly)")
    fig_ocean.update_layout(title_x=0.5, height=450, template="plotly_white")
    st.plotly_chart(fig_ocean, use_container_width=True)

    # Decade-wise distribution (pie)
    dfo["decade"] = (dfo["year"] // 10) * 10
    df_ph_decade = dfo.groupby("decade")["pH"].mean().reset_index()

    fig_pie_ph = px.pie(
        df_ph_decade,
        names="decade",
        values="pH",
        title="Ocean pH Distribution by Decade"
    )
    fig_pie_ph.update_layout(title_x=0.5)
    st.plotly_chart(fig_pie_ph, use_container_width=True)

    # Bar Chart (Average pH per Month)
    df_ph_month = dfo.groupby("month")["pH"].mean().reset_index()
    fig_bar_ph = px.bar(df_ph_month, x="month", y="pH", title="Average pH per Month", text="pH")
    fig_bar_ph.update_layout(title_x=0.5)
    st.plotly_chart(fig_bar_ph, use_container_width=True)

    # Heatmap (Year vs Month)
    heat2 = dfo.pivot_table(index="year", columns="month", values="pH")
    fig_heat2 = px.imshow(heat2, title="Ocean pH Heatmap", color_continuous_scale="Blues_r")
    fig_heat2.update_layout(title_x=0.5, height=600)
    st.plotly_chart(fig_heat2, use_container_width=True)

# =============================================================================
# FOOTER
# =============================================================================
st.write("---")
st.markdown(
    """
    <p style='text-align: center; color: grey;'>
        Data Sources: NOAA Mauna Loa CO₂ | NOAA Ocean Chemistry<br>
        Built with Streamlit + Plotly — Planet's Pulse (2025)
    </p>
    """,
    unsafe_allow_html=True,
)

import streamlit as st
import pandas as pd
import plotly.express as px
import os

# ----------------------------
# LOAD CLEAN DATA
# ----------------------------
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "co2_clean.csv")
df = pd.read_csv(DATA_PATH, parse_dates=["date"])

# ----------------------------
# STREAMLIT PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="Planet's Pulse — Climate Dashboard",
    page_icon="🌍",
    layout="centered",
)

# ----------------------------
# HEADER
# ----------------------------
st.markdown(
    """
    <h1 style='text-align: center; color: #003566;'>
        🌍 Planet's Pulse — Climate Dashboard
    </h1>
    <h4 style='text-align: center; color: grey;'>
        Atmospheric CO₂ Trend Analysis (Mauna Loa)
    </h4>
    """,
    unsafe_allow_html=True,
)

st.write("---")

# ----------------------------
# SIDEBAR FILTERS
# ----------------------------
st.sidebar.header("Filters")

mode = st.sidebar.radio(
    "CO₂ Aggregation:",
    ["Monthly", "Yearly Average"]
)

# ----------------------------
# DATA PROCESSING FOR CHART
# ----------------------------
if mode == "Yearly Average":
    df_plot = df.resample("Y", on="date").mean().reset_index()
    title = "Atmospheric CO₂ Levels — Yearly Mean (ppm)"
else:
    df_plot = df
    title = "Atmospheric CO₂ Levels — Monthly Trend (ppm)"

# ----------------------------
# PLOT FIGURE
# ----------------------------
fig = px.line(
    df_plot,
    x="date",
    y="co2",
    title=title,
    labels={"date": "Year", "co2": "CO₂ (ppm)"},
)

fig.update_layout(
    template="plotly_white",
    title_x=0.5,
    font=dict(size=14),
    height=500,
)

# ----------------------------
# DISPLAY
# ----------------------------
st.plotly_chart(fig, use_container_width=True)

# ----------------------------
# FOOTER
# ----------------------------
st.write("---")
st.markdown(
    """
    <p style='text-align: center; color: grey;'>
        Data Source: NOAA Mauna Loa Observatory<br>
        Built using Streamlit + Plotly
    </p>
    """,
    unsafe_allow_html=True,
)

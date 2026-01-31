# ===============================
# U.S. Air Pollution Dashboard – Streamlit Web App
# ===============================

import streamlit as st
from PIL import Image
import streamlit.components.v1 as components
import os

# ------------------------------
# Paths
# ------------------------------
ANALYSIS_DIR = r"C:/Users/PC Mart/Desktop/climate_pollution_analysis/analysis"

# Pollutants
pollutants = ["no2_mean", "o3_mean", "so2_mean", "co_mean"]

# ------------------------------
# Page Config
# ------------------------------
st.set_page_config(
    page_title="U.S. Air Pollution Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------
# Header
# ------------------------------
st.title("U.S. Air Pollution Dashboard (2010–2023)")
st.markdown("""
This dashboard visualizes trends in air pollution across the U.S., focusing on NO₂, O₃, SO₂, and CO.
The data is sourced from EPA monitoring stations.  
Understanding these trends helps raise awareness about air quality and health impacts.
""")

# ------------------------------
# Yearly Trends
# ------------------------------
st.header("Yearly Pollutant Trends")
yearly_trends_file = os.path.join(ANALYSIS_DIR, "yearly_trends.png")
if os.path.exists(yearly_trends_file):
    st.image(yearly_trends_file, use_column_width=True)
    st.markdown("""
**Explanation:**  
NO₂ and CO levels have different trends over the years.  
Regulatory policies and emission controls influence reductions in certain pollutants.
""")
else:
    st.warning("Yearly trends chart not found!")

# ------------------------------
# Monthly Trends
# ------------------------------
st.header("Monthly / Seasonal Pollutant Trends")
monthly_trends_file = os.path.join(ANALYSIS_DIR, "monthly_trends.png")
if os.path.exists(monthly_trends_file):
    st.image(monthly_trends_file, use_column_width=True)
    st.markdown("""
**Explanation:**  
O₃ levels peak in summer months due to sunlight-driven photochemical reactions.  
Seasonal trends can inform policies and public health advisories.
""")
else:
    st.warning("Monthly trends chart not found!")

# ------------------------------
# Top 10 Polluted States per Pollutant
# ------------------------------
st.header("Top 10 Polluted States (Latest Year)")
for pollutant in pollutants:
    st.subheader(pollutant.upper())
    top10_file = os.path.join(ANALYSIS_DIR, f"top10_{pollutant}_states.png")
    if os.path.exists(top10_file):
        st.image(top10_file)
        st.markdown(f"**Explanation:** High {pollutant.upper()} levels are often linked to urban and industrial activities. Protect yourself by monitoring local air quality.")
    else:
        st.warning(f"Top 10 states chart for {pollutant.upper()} not found!")

# ------------------------------
# Correlation Heatmap
# ------------------------------
st.header("Correlation Between Pollutants")
correlation_file = os.path.join(ANALYSIS_DIR, "pollutant_correlation.png")
if os.path.exists(correlation_file):
    st.image(correlation_file, use_column_width=True)
    st.markdown("""
**Explanation:**  
Strong correlations (e.g., NO₂ vs CO) suggest common pollution sources such as vehicles.  
Understanding correlations can help target interventions more effectively.
""")
else:
    st.warning("Correlation heatmap not found!")

# ------------------------------
# Animated Pollutant Trends
# ------------------------------
st.header("Animated Pollutant Trends by State")
for pollutant in pollutants:
    st.subheader(pollutant.upper())
    gif_file = os.path.join(ANALYSIS_DIR, f"animated_{pollutant}.gif")
    if os.path.exists(gif_file):
        st.image(gif_file)
        st.markdown(f"This animation shows how {pollutant.upper()} concentrations have changed across U.S. states over the years.")
    else:
        st.warning(f"Animated GIF for {pollutant.upper()} not found!")

# ------------------------------
# Interactive NO2 Map
# ------------------------------
st.header("Interactive NO₂ Concentration Map")
choropleth_file = os.path.join(ANALYSIS_DIR, f"choropleth_no2_states_2016.html")
if os.path.exists(choropleth_file):
    st.markdown("Hover over a state to see NO₂ levels. Zoom and pan to explore.")
    with open(choropleth_file, 'r', encoding='utf-8') as f:
        map_html = f.read()
    components.html(map_html, height=600)
else:
    st.warning("Interactive NO₂ map not found!")

# ------------------------------
# Awareness & Tips Section
# ------------------------------
st.header("Air Pollution Awareness & Tips")
st.markdown("""
- Avoid outdoor activities during high pollution days, especially for children, elderly, and those with respiratory conditions.
- Use public transport, carpool, or cycle to reduce emissions.
- Plant trees and green spaces in your community to improve air quality.
- Monitor the Air Quality Index (AQI) daily to stay informed.
- Support policies and initiatives targeting industrial emission reductions.
""")

st.markdown("---")
st.markdown("Data Source: EPA | Developed by Muhammad Shayan Ahmed")


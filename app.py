import streamlit as st
import os
from src.data_loader import load_data
from src.predictor import train_model, predict_temperature
from src.analysis import get_trend
from src.ai_report import generate_report
from utils.visualization import temperature_trend_chart

st.set_page_config(
    page_title="Climate Impact Analyzer",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 AI-Powered Climate Change Impact Analyzer")

st.markdown(
"""
Analyze historical climate trends and generate **AI-powered climate impact reports**.
"""
)



BASE_DIR = os.path.dirname(os.path.abspath(__file__))

data_path = os.path.join(BASE_DIR, "data", "GlobalLandTemperaturesByCity.csv")
data = load_data(data_path)
countries = sorted(data["Country"].unique())

st.sidebar.header("User Input")

country = st.sidebar.selectbox(
    "Select Country",
    countries
)

future_year = st.sidebar.slider(
    "Prediction Year",
    2025,
    2100,
    2040
)

sector = st.sidebar.selectbox(
    "Impact Sector",
    [
        "Agriculture",
        "Water Resources",
        "Urban Heat",
        "Energy Demand"
    ]
)

analyze = st.sidebar.button("Analyze Climate Impact")

if analyze:

    model, yearly = train_model(data, country)

    predicted_temp = predict_temperature(model, future_year)

    trend = get_trend(yearly)

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🌡 Temperature Trend")

        fig = temperature_trend_chart(yearly)

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("🔮 Prediction")

        st.metric(
            label=f"Predicted Temperature in {future_year}",
            value=f"{predicted_temp:.2f} °C"
        )

        st.write(f"Climate Trend: **{trend}**")

    st.subheader("🧠 AI Climate Impact Report")

    with st.spinner("Generating AI analysis..."):

        report = generate_report(
            country,
            predicted_temp,
            trend,
            sector,
            future_year
        )

    st.write(report)
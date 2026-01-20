import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="AI Flood Prediction System",
    page_icon="🌊",
    layout="centered"
)

# -----------------------------
# Title
# -----------------------------
st.title("🌊 AI-Based Flood Prediction & Early Warning System")
st.markdown("Predict flood risk using environmental parameters")

# -----------------------------
# Sidebar Inputs
# -----------------------------
st.sidebar.header("🔍 Input Parameters")

rainfall = st.sidebar.slider("Rainfall (mm)", 0, 500, 120)
water_level = st.sidebar.slider("River Water Level (m)", 0.0, 15.0, 6.0)
soil_moisture = st.sidebar.slider("Soil Moisture (%)", 0, 100, 60)
temperature = st.sidebar.slider("Temperature (°C)", 0, 50, 30)

# -----------------------------
# Prediction Logic (Demo Model)
# -----------------------------
def predict_flood(rainfall, water_level, soil_moisture, temperature):
    risk_score = (
        0.4 * rainfall +
        0.3 * water_level * 50 +
        0.2 * soil_moisture -
        0.1 * temperature * 5
    )

    if risk_score > 180:
        return "High Risk", risk_score
    elif risk_score > 120:
        return "Moderate Risk", risk_score
    else:
        return "Low Risk", risk_score

# -----------------------------
# Prediction Button
# -----------------------------
if st.button("🔮 Predict Flood Risk"):
    risk, score = predict_flood(
        rainfall, water_level, soil_moisture, temperature
    )

    st.subheader("📊 Prediction Result")

    if risk == "High Risk":
        st.error("🚨 HIGH FLOOD RISK")
        st.warning("Immediate evacuation and alert authorities!")
    elif risk == "Moderate Risk":
        st.warning("⚠️ MODERATE FLOOD RISK")
        st.info("Stay alert and monitor updates.")
    else:
        st.success("✅ LOW FLOOD RISK")
        st.info("No immediate threat detected.")

    st.metric("Flood Risk Score", round(score, 2))

# -----------------------------
# Visualization
# -----------------------------
st.subheader("📈 Input Parameter Visualization")

data = pd.DataFrame({
    "Parameter": ["Rainfall", "Water Level", "Soil Moisture", "Temperature"],
    "Value": [rainfall, water_level * 10, soil_moisture, temperature]
})

fig, ax = plt.subplots()
ax.bar(data["Parameter"], data["Value"])
ax.set_ylabel("Value")
ax.set_title("Environmental Factors")

st.pyplot(fig)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption("AI-Based Flood Prediction System | Academic Prototype")
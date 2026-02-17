import streamlit as st
import pickle
import numpy as np
import pandas as pd
import folium
from streamlit_folium import st_folium

# Load model
model = pickle.load(open('tempest_fwi_model.pkl', 'rb'))

st.set_page_config(page_title="Tempest FWI Predictor", layout="wide")
st.title("🔥 Tempest FWI: Fire Weather Index Predictor")

# Layout: Two columns
col1, col2 = st.columns([1, 1])

with col1:
    st.header("Weather Inputs")
    temp = st.slider("Temperature (°C)", 10, 50, 30)
    rh = st.slider("Relative Humidity (%)", 10, 100, 45)
    ws = st.slider("Wind Speed (km/h)", 0, 100, 20)
    rain = st.number_input("Rainfall (mm)", 0.0, 50.0, 0.0)
    
    if st.button("Predict Fire Risk"):
        prediction = model.predict([[temp, rh, ws, rain]])[0]
        st.subheader(f"Predicted FWI: {prediction:.2f}")
        
        if prediction > 15:
            st.error("DANGER: High Fire Risk Level!")
        else:
            st.success("SAFE: Low Fire Risk Level.")

with col2:
    st.header("Interactive Risk Map")
    # Default location (Algerian Forest Center)
    lat, lon = 36.74, 5.05
    
    # Map logic
    m = folium.Map(location=[lat, lon], zoom_start=8)
    folium.Marker([lat, lon], popup="Active Monitoring Station", tooltip="Algeria Forest").add_to(m)
    
    # Display map
    st_folium(m, width=600, height=400)
    st.info("The map shows the target forest area. Green markers indicate low risk; Red indicates high risk.")
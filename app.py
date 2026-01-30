import streamlit as st
import pickle
import numpy as np
import pandas as pd

with open("DT_model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("EV Optimal Charging Duration Predictor")

soc = st.number_input("SOC (%)")
voltage = st.number_input("Voltage (V)")
current = st.number_input("Current (A)")
battery_temp = st.number_input("Battery Temp (°C)")
ambient_temp = st.number_input("Ambient Temp (°C)")
charging_duration = st.number_input("Charging Duration (min)")
degradation_rate = st.number_input("Degradation Rate (%)")
charging_mode = st.selectbox("Charging Mode", ['Fast', 'Slow', 'Normal'])
efficiency = st.number_input("Efficiency (%)")
battery_type = st.selectbox("Battery Type", ['Li-ion', 'LiFePO4'])
charging_cycles = st.number_input("Charging Cycles")
ev_model = st.selectbox("EV Model", ['Model B', 'Model A', 'Model C'])

if st.button("Predict"):

    input_df = pd.DataFrame([{
        "SOC (%)": soc,
        "Voltage (V)": voltage,
        "Current (A)": current,
        "Battery Temp (°C)": battery_temp,          
        "Ambient Temp (°C)": ambient_temp,          
        "Charging Duration (min)": charging_duration,
        "Degradation Rate (%)": degradation_rate,
        "Charging Mode": charging_mode,
        "Efficiency (%)": efficiency,
        "Battery Type": battery_type,
        "Charging Cycles": charging_cycles,
        "EV Model": ev_model
    }])

    prediction = model.predict(input_df)[0]
    if prediction == 0:
        st.success(f"Undercharging")
    elif prediction == 1:
        st.success(f"Optimal Charging (Balanced)")
    else:
        st.success(f" Overcharging (Too Long)")

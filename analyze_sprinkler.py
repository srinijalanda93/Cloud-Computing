import streamlit as st
from google.cloud import firestore
from datetime import datetime
from collections import defaultdict

# Initialize Firestore with service account
db = firestore.Client.from_service_account_json("/Users/srinija/Desktop/llm_Labworks/firestore.json")

st.title("🌾 Smart Farming - Sprinkler Control Dashboard")

if st.button("Run Analysis"):
    # Query all documents from IoT_Farming collection
    docs = db.collection("IoT_Farming").stream()

    # Store data grouped by DeviceID
    device_data = defaultdict(list)

    for doc in docs:
        data = doc.to_dict()
        ts = data["Timestamp"]
        device = data["DeviceID"]
        temp = data["Temperature"]

        # Filter for today’s readings
        if ts[:10] == datetime.utcnow().date().isoformat():
            device_data[device].append(temp)

    # Display analysis
    if device_data:
        st.subheader("📊 Sprinkler Recommendations (Today)")
        for device, temps in device_data.items():
            if temps:
                avg_temp = sum(temps) / len(temps)
                status = "💧 Sprinkler On" if avg_temp > 25 else "❌ Sprinkler Off"

                st.write(f"**{device}** → Avg Temp = {avg_temp:.2f}°C → {status}")
            else:
                st.write(f"**{device}** → No readings for today")
    else:
        st.warning("No IoT readings found for today.")

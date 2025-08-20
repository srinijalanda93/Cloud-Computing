import streamlit as st
from google.cloud import firestore
import random, time
from datetime import datetime

# Initialize Firestore with service account
db = firestore.Client.from_service_account_json("/Users/srinija/Desktop/llm_Labworks/firestore.json")

st.title("🌾 Smart Farming IoT Data Generator")

# User inputs for fields
st.subheader("Enter 4 field locations")
fields = []
for i in range(4):
    field = st.text_input(f"Field {i+1} name:", key=f"field_{i}")
    if field:
        fields.append(field)

if len(fields) == 4:
    if st.button("Generate IoT Data"):
        devices = {f"Device_{i+1}": fields[i] for i in range(4)}

        for device, field in devices.items():
            for _ in range(4):
                now = datetime.utcnow().isoformat()
                temperature = round(random.uniform(20, 35), 2)
                humidity = round(random.uniform(40, 70), 2)

                data = {
                    "DeviceID": device,
                    "Timestamp": now,
                    "Field": field,
                    "Temperature": temperature,
                    "Humidity": humidity
                }

                # Store in Firestore
                db.collection("IoT_Farming").add(data)
                st.write(f"Inserted: {data}")

                time.sleep(0.2)

        st.success("✅ IoT Data inserted successfully into Firestore!")
else:
    st.info("👉 Please enter all 4 field locations to proceed.")

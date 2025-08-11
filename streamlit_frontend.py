
import streamlit as st
import requests

st.set_page_config(page_title="Login", page_icon="🔒", layout="centered")

st.markdown("""
<h1 style='text-align:center; font-size:2.5em; color:#2C3E50;'>Login</h1>
<p style='text-align:center; font-size:1.1em; color:#34495E;'>Professional Login Threat Detection</p>
""", unsafe_allow_html=True)

username = st.text_input("👤 Enter Username", placeholder="Enter Username")
ip_address = st.text_input("🌐 Enter IP Address", placeholder="Enter IP Address")

submit = st.button("Login")

if submit:
    if username and ip_address:
        with st.spinner("Analyzing... Please wait."):
            try:
                response = requests.post("http://localhost:8000/predict", json={"username": username, "ip_address": ip_address}, timeout=10).json()
                status = response.get("status", "SAFE")
                probability = response.get("probability", 0)
                details = response.get("details", "No additional details available.")

                status_display = "✅ Normal" if status == "SAFE" else "  🚨 Anomaly"
                probability_display = f"{probability*100:.2f}% Risk"

                st.markdown(f"""
                <div style='background:#F4F6F7; border-radius:12px; padding:25px; box-shadow:0 6px 18px rgba(0,0,0,0.08); max-width:600px; margin:auto;'>
                    <h2 style='text-align:center; color:#2C3E50;'>Analysis Report</h2>
                    <hr style='border:0.5px solid #BDC3C7;'>
                    <p style='font-size:1.3em; text-align:center; color:#2C3E50;'><strong>Status:</strong> {status_display}</p>
                    <p style='font-size:1.3em; text-align:center; color:#2C3E50;'><strong>Probability:</strong> {probability_display}</p>
                    <hr style='border:0.5px solid #BDC3C7;'>
                    <h4 style='color:#2C3E50;'>Details:</h4>
                    <p style='color:#34495E;'>{details}</p>
                </div>
                """, unsafe_allow_html=True)

            except Exception as e:
                st.error(f"❌ Error: {e}")
    else:
        st.warning("⚠️ Please enter both Username and IP Address to proceed.")
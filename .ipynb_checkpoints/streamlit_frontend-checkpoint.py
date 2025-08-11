import streamlit as st
import requests

st.set_page_config(page_title="🚀 Anomaly Detection Dashboard", page_icon="🔍", layout="centered")

st.title("Anomaly Detection Frontend")
st.write("Enter your login details to detect anomalies using your trained FastAPI model.")

st.markdown("---")

col1, col2 = st.columns(2)
with col1:
    username = st.text_input("👤 Username", placeholder="Enter your username")
with col2:
    ip_address = st.text_input("🌐 IP Address", placeholder="Enter IP address")

if st.button("Check Anomaly", use_container_width=True):
    if username and ip_address:
        payload = {"username": username, "ip_address": ip_address}
        with st.spinner("Analyzing... Please wait."):
            try:
                response = requests.post("http://127.0.0.1:8000/predict", json=payload)
                if response.status_code == 200:
                    result = response.json()
                    st.success(f"✅ Status: {result['status']}")
                    st.info(f"📝 Details: {result['details']}")
                    if 'score' in result:
                        st.metric(label="📊 Anomaly Score", value=f"{result['score']:.4f}")
                else:
                    st.error(f"❌ Error: {response.status_code} - {response.text}")
            except Exception as e:
                st.error(f"⚠️ Request failed: {e}")
    else:
        st.warning("⚠️ Please enter both username and IP address before submitting.")

st.markdown("---")
st.caption("Built with using Streamlit")



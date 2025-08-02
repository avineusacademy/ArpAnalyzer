import streamlit as st
import requests

st.title("ARP Table Analyzer")

device_type = st.selectbox("Select device type", ["Cisco", "Juniper", "Linux"])
arp_file = st.file_uploader("Upload ARP Table (.txt)", type=['txt'])
mac_file = st.file_uploader("Upload Switch MAC Table (.txt)", type=['txt'])

if st.button("Analyze") and arp_file and mac_file:
    with st.spinner("Analyzing..."):
        files = {
            'arp_file': (arp_file.name, arp_file, 'text/plain'),
            'mac_file': (mac_file.name, mac_file, 'text/plain'),
        }
        data = {
            'device_type': device_type
        }
        try:
            response = requests.post("http://backend:8000/analyze/", files=files, data=data)
            response.raise_for_status()
            results = response.json()['entries']
            st.success("Analysis Complete")
            st.dataframe(results)
        except Exception as e:
            st.error(f"Failed to analyze: {e}")
else:
    st.info("Please upload both ARP and MAC table files to proceed.")

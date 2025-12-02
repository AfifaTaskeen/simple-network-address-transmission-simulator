import streamlit as st
import socket
import pandas as pd

st.title("🌐 Simple NAT Simulator")
st.write("Convert private IPs to public IP:port mappings")

# Get your local IP
try:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    your_ip = s.getsockname()[0]
    s.close()
    st.success(f"Your IP: {your_ip}")
except:
    your_ip = "192.168.1.5"
    st.info(f"Using demo IP: {your_ip}")

# Add IPs
if 'ips' not in st.session_state:
    st.session_state.ips = [your_ip]

# Public IP
public_ip = st.text_input("Public IP", "49.207.18.90")

# Add more IPs
new_ip = st.text_input("Add another IP (like 192.168.1.10)")
if st.button("Add IP") and new_ip:
    st.session_state.ips.append(new_ip)
    st.rerun()

# Show NAT table
st.header("🔄 NAT Conversions")
for i, ip in enumerate(st.session_state.ips):
    port = 4001 + i
    st.write(f"**{ip}** → **{public_ip}:{port}**")

# Clear button
if st.button("Clear All"):
    st.session_state.ips = [your_ip]
    st.rerun()

st.info("This simulates how routers convert private IPs to public IPs with different ports!")
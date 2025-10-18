
import streamlit as st
from utils.storage import save_data, load_data
from utils.device_sim import simulate_device_data
from utils.ppt_generator import create_ppt

st.set_page_config(page_title="Smart Home Support System", layout="wide")

menu = ["Home", "Device Monitor", "Control Panel", "Report Generator", "Help"]
choice = st.sidebar.selectbox("Navigation", menu)

if choice == "Home":
    st.title("🏠 Smart Home Support System")
    st.write("Welcome to the multipage customer support dashboard for your Smart Home System.")
    st.info("Use the sidebar to navigate across pages.")

elif choice == "Device Monitor":
    st.title("📊 Real-Time Device Monitor")
    if st.button("Simulate Devices"):
        data = simulate_device_data()
        st.json(data)
        save_data(data)

elif choice == "Control Panel":
    st.title("⚙️ Control Panel")
    st.write("Toggle Smart Home devices below:")
    light = st.checkbox("Light", value=True)
    fan = st.checkbox("Fan", value=False)
    door = st.checkbox("Door Lock", value=True)
    st.success(f"Status — Light: {light}, Fan: {fan}, Door Locked: {door}")

elif choice == "Report Generator":
    st.title("📑 Generate Smart Home Report (PPT)")
    data = load_data()
    if st.button("Generate PPT"):
        if not data:
            st.warning("No data available! Please simulate devices first.")
        else:
            filename = create_ppt(data)
            with open(filename, "rb") as f:
                st.download_button("Download Report", f, file_name=filename)
elif choice == "Help":
    st.title("❓ Help & Support")
    st.write("For assistance, contact Smart Home Customer Support at: support@smarthome.com")

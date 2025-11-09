import streamlit as st
from PIL import Image
from driver_prediction import return_prediction
from message import send_alert

st.set_page_config(page_title="Distracted Driver Detection", layout="centered")
st.title("Distracted Driver Detection System")

mode = st.radio("Select Input Type", ["Upload Image", "Take Photo"])

img = None
if mode == "Upload Image":
    file = st.file_uploader("Upload image", type=["jpg", "jpeg", "png"])
    if file:
        img = Image.open(file)
else:
    cam_input = st.camera_input("Take a photo")
    if cam_input:
        img = Image.open(cam_input)

if img:
    st.image(img, caption="Driver Image", use_container_width=True)

    if st.button("Classify"):
        result = return_prediction(img)
        st.success(f"Detected Activity: {result}")

        if result != "SAFE_DRIVING":
            phone = st.text_input("Enter Driver Phone (e.g., +91XXXXXXXXXX)")
            if st.button("Send WhatsApp Alert"):
                if phone:
                    ok = send_alert(phone)
                    st.write("✅ Alert Sent" if ok else "❌ Alert Failed")
                else:
                    st.error("Please enter phone number.")

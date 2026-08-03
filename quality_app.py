import streamlit as st
import cv2
import numpy as np
from PIL import Image

from quality_assessment import quality_gate

st.set_page_config(
    page_title="Fingerprint Quality Assessment",
    page_icon="🖐️",
    layout="centered"
)

st.title("🖐️ Contactless Fingerprint Quality Assessment")

uploaded_file = st.file_uploader(
    "Upload Fingerprint Image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    image_np = np.array(image)

    if image_np.shape[-1] == 4:
        image_np = cv2.cvtColor(image_np, cv2.COLOR_RGBA2BGR)
    else:
        image_np = cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    result = quality_gate(image_np)

    st.subheader("Quality Metrics")

    st.write(f"**Blur Score:** {result['blur']['blur_score']}")
    st.write(f"**Brightness:** {result['brightness']['brightness_score']}")
    st.write(f"**Glare %:** {result['glare']['glare_percentage']}")
    st.write(f"**Finger Coverage:** {result['roi']['finger_coverage']}")
    st.write(f"**Ridge Score:** {result['ridge']['ridge_score']}")

    st.divider()

    st.metric(
        label="Composite Score",
        value=result["composite_score"]
    )

    if result["passed"]:
        st.success("✅ PASS")
    else:
        st.error("❌ FAIL")

    st.subheader("Guidance")

    for msg in result["guidance"]:
        st.write("- " + msg)
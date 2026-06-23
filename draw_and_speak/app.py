import streamlit as st
from streamlit_drawable_canvas import st_canvas
import joblib
import numpy as np
import cv2

st.title("✍️ Draw a Digit (0-9)")

# Load trained model
model = joblib.load("model.pkl")

# Canvas settings
canvas_result = st_canvas(
    fill_color="#000000",
    stroke_width=10,
    stroke_color="#FFFFFF",
    background_color="#000000",
    width=200,
    height=200,
    drawing_mode="freedraw",
    key="canvas",
)

if canvas_result.image_data is not None:
        # Preprocessing for MNIST input
    img = canvas_result.image_data
    img = cv2.cvtColor(img.astype('uint8'), cv2.COLOR_RGBA2GRAY)
    img = 255 - img  # Invert
    img = cv2.resize(img, (28, 28), interpolation=cv2.INTER_AREA)
    img = img / 255.0  # Normalize to [0, 1]
    input_img = img.reshape(1, -1)

    # Show preview
    st.image(img, width=150, caption="Processed 28x28 Input")

    if st.button("Predict"):
        prediction = model.predict(input_img)[0]
        st.success(f"✅ Predicted Digit: {prediction}")

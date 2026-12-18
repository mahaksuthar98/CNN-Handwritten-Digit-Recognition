
import streamlit as st
import numpy as np
import tensorflow as tf
from PIL import Image, ImageOps

st.set_page_config(page_title="Handwritten Digit Recognition", page_icon="🔢")

@st.cache_resource
def load_model():
    return tf.keras.models.load_model("models/cnn_digit_model.keras")

model = load_model()

st.title("🔢 Handwritten Digit Recognition")
st.write("Upload a handwritten digit image (0–9).")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("L")

    st.image(image, caption="Uploaded Image", width=200)

    image = ImageOps.invert(image)
    image = ImageOps.autocontrast(image)
    image = image.resize((28, 28))

    image_array = np.array(image).astype("float32") / 255.0
    image_array = image_array.reshape(1, 28, 28, 1)

    if st.button("Predict Digit"):
        prediction = model.predict(image_array, verbose=0)
        digit = int(np.argmax(prediction))
        confidence = float(np.max(prediction)) * 100

        st.success(f"Predicted Digit: {digit}")
        st.write(f"Confidence: {confidence:.2f}%")

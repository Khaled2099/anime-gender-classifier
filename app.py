import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image

# Load model
model = tf.keras.models.load_model("model/anime_gender_model.h5")

IMG_SIZE = 150

def predict(image):
    image = image.resize((IMG_SIZE, IMG_SIZE))
    image = np.array(image).astype("float32") / 255.0
    image = np.expand_dims(image, axis=0)

    prob = model.predict(image)[0][0]
    label = "Feminine" if prob >= 0.5 else "Masculine"

    return label, float(prob)

interface = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="pil"),
    outputs=[
        gr.Label(label="Prediction"),
        gr.Number(label="Confidence")
    ],
    title="Anime Gender Classification",
    description="Upload an anime image to classify as Masculine or Feminine."
)

if __name__ == "__main__":
    interface.launch()
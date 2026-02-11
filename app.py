from flask import Flask, render_template, request, jsonify
import tensorflow as tf
import numpy as np
from PIL import Image

app = Flask(__name__)

# Load model ONCE
model = tf.keras.models.load_model("model/anime_gender_model.h5")

IMG_SIZE = 150

def preprocess_image(image):
    image = image.resize((IMG_SIZE, IMG_SIZE))
    image = np.array(image).astype("float32") / 255.0
    image = np.expand_dims(image, axis=0)  # (1, 150, 150, 3)
    return image

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]
    image = Image.open(file).convert("RGB")

    img = preprocess_image(image)
    prob = model.predict(img)[0][0]

    prediction = "Feminine" if prob >= 0.5 else "Masculine"

    return jsonify({
        "prediction": prediction,
        "confidence": round(float(prob), 3)
    })

if __name__ == "__main__":
    app.run()
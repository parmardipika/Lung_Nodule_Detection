import gradio as gr
import numpy as np
import cv2
from tensorflow.keras.models import load_model
from tensorflow.keras.applications.efficientnet import preprocess_input

model = load_model("best_model.keras")

def predict(image):
    img = cv2.resize(image, (224,224))
    img_array = np.expand_dims(img, axis=0)
    img_array = preprocess_input(img_array)

    preds = model.predict(img_array)
    prob = preds[0][1]

    if prob > 0.35:
        return f"🟥 Lung Nodule Detected ({prob:.2f})"
    else:
        return f"🟩 Healthy ({prob:.2f})"

interface = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="numpy"),
    outputs="text",
    title="🫁 Lung Nodule Detection",
    description="Upload CT scan image"
)

interface.launch()
# 🫁 Lung Nodule Detection using Deep Learning

## 📌 Objective

The objective of this project is to develop a deep learning model capable of detecting lung nodules from CT scan images. The goal is to assist early diagnosis and reduce the chances of missing critical disease cases.

---

## 📊 Dataset

* Lung CT Scan Dataset
* Classes:

  * Healthy
  * Lung Nodule
* Total Images: ~20,000+ (Train + Validation + Test)

---

## 🧠 Model Architecture

* Base Model: EfficientNetB0 (Pretrained on ImageNet)
* Transfer Learning Approach
* Custom Layers:

  * Dense (512) + Batch Normalization + Dropout
  * Dense (256) + Dropout
  * Output Layer (Softmax)

---

## ⚙️ Training Strategy

### 🔹 Phase 1 (Feature Extraction)

* Base model frozen
* Learning Rate: 1e-4
* Used regularization (Dropout + L2)

### 🔹 Phase 2 (Fine-Tuning)

* Unfroze last layers of EfficientNet
* Lower learning rate: 1e-5
* Used Adam optimizer with label smoothing

---

## 📈 Performance Metrics

| Metric               | Value    |
| -------------------- | -------- |
| Accuracy             | **90%**  |
| Precision            | **0.91** |
| Recall (Lung Nodule) | **0.81** |
| F1 Score             | **0.89** |

---

## 🔥 Key Contribution (My Work)

One of the major improvements made in this project was optimizing the classification threshold:

* Default threshold: 0.5
* Optimized threshold: **0.35**

### ✔ Impact:

* Reduced false negatives significantly
* Improved recall for lung nodules
* Made the model safer for medical use

---

## 🧠 Model Explainability (Grad-CAM)

* Applied Grad-CAM to visualize model decisions
* Observed that the model focuses on broader lung regions
* Highlighted limitation of 2D CNNs for precise lesion localization

---

## 💻 Deployment

* Built an interactive UI using Gradio
* Features:

  * Upload CT scan image
  * Real-time prediction
  * Confidence score display

---

## ⚠️ Limitations

* Model uses 2D CT slices instead of full 3D volumes
* Limited precise localization of nodules
* Dataset may contain imbalance or noise

---

## 🚀 Future Improvements

* Implement 3D CNN models
* Use segmentation techniques (U-Net)
* Improve localization using advanced explainability methods
* Extend to multi-disease classification

---

## 🧑‍💻 Tech Stack

* Python
* TensorFlow / Keras
* OpenCV
* NumPy
* Gradio

---

## 🎯 Conclusion

This project demonstrates how deep learning can assist in medical imaging tasks. The focus was not only on achieving high accuracy but also on improving recall to minimize missed disease cases, making the system more reliable for real-world usage.

---

## 🧑‍🏫 Viva Insight (Important Line)

> "The focus of this project was not just accuracy, but reducing false negatives to make the model safer for real-world medical diagnosis."

---

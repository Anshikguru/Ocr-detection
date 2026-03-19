import cv2
import numpy as np
import easyocr
from tensorflow.keras.models import load_model
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

# Load CNN model
model = load_model("models/digit_model.h5")

# Load OCR
reader = easyocr.Reader(['en'])

# Preprocess image for digit model
def preprocess_digit(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, (28, 28))
    normalized = resized / 255.0
    reshaped = normalized.reshape(1, 28, 28, 1)
    return reshaped

# Digit prediction
def predict_digit(img):
    processed = preprocess_digit(img)
    prediction = model.predict(processed)
    digit = np.argmax(prediction)
    confidence = float(np.max(prediction))
    return digit, confidence

# OCR text extraction
def extract_text(img):
    result = reader.readtext(img)
    text = " ".join([res[1] for res in result])
    return text
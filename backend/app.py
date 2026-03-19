from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from inference.predict import predict_digit, extract_text
from flask_cors import CORS


app = Flask(__name__)

CORS(app)

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']
    
    # Convert image to OpenCV format
    file_bytes = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    # Digit prediction
    digit, confidence = predict_digit(img)

    # OCR text
    text = extract_text(img)

    return jsonify({
        "digit": int(digit),
        "confidence": confidence,
        "text": text
    })

if __name__ == "__main__":
    app.run(debug=True)
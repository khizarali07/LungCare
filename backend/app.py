import os
import numpy as np
import pandas as pd

from PIL import Image
from flask import Flask, request, jsonify
from tensorflow.keras.models import load_model
from flask_cors import CORS
import joblib
from tensorflow.keras.applications.efficientnet import preprocess_input


app = Flask(__name__)
CORS(app)

# Load model
MODEL_PATH = "models/lung_model.h5"
assert os.path.exists(MODEL_PATH), "Model file not found!"
lung_model = load_model(MODEL_PATH)

# Load survey model and scaler
SURVEY_MODEL_PATH = "models/lung_survey_model.h5"
SCALER_PATH = "models/lung_survey_scaler.pkl"

assert os.path.exists(SURVEY_MODEL_PATH), "Survey model file not found!"
assert os.path.exists(SCALER_PATH), "Scaler file not found!"

survey_model = load_model(SURVEY_MODEL_PATH)
survey_scaler = joblib.load(SCALER_PATH)
label_encoder = joblib.load("models/lung_survey_label_encoder.pkl")

@app.route("/")
def index():
    return jsonify({"message": "API is running"})


@app.route("/predict/lung-image", methods=["POST"])
def predict_lung_image():
    if 'file' not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    try: 
        # Load and preprocess image (same as your working script)
        image = Image.open(request.files['file']).convert("RGB")
        image = image.resize((224, 224))
        image_array = np.array(image)
        image_array = preprocess_input(image_array)  # Match training-time preprocessing
        image_array = np.expand_dims(image_array, axis=0)

        # Predict
        prediction = lung_model.predict(image_array)[0]

        # Handle output shape
        if len(prediction) == 1:  # Binary classification (sigmoid)
            prob = prediction[0]
            label = "Cancerous" if prob > 0.5 else "Normal"
            confidence = float(prob if prob > 0.5 else 1 - prob)
        else:  # Multi-class classification (softmax)
            class_index = int(np.argmax(prediction))
            label = "Cancerous" if class_index == 1 else "Normal"
            confidence = float(prediction[class_index])

        return jsonify({
            "prediction": label,
            "confidence": round(confidence * 100, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
@app.route("/predict/lung-csv", methods=["POST"])
def predict_lung_csv():
    try:
        input_data = request.get_json()
        if not input_data:
            return jsonify({"error": "No input data provided"}), 400

        df_input = pd.DataFrame([input_data])
        
        # Ensure column order matches training
        required_cols = ['GENDER', 'AGE', 'SMOKING', 'YELLOW_FINGERS', 'ANXIETY',
                         'PEER_PRESSURE', 'CHRONIC DISEASE', 'FATIGUE ', 'ALLERGY ',
                         'WHEEZING', 'ALCOHOL CONSUMING', 'COUGHING', 'SHORTNESS OF BREATH',
                         'SWALLOWING DIFFICULTY', 'CHEST PAIN']
        
        df_input = df_input[required_cols]

        # Label encode object types
        for col in df_input.columns:
            if df_input[col].dtype == 'object':
                df_input[col] = label_encoder.fit_transform(df_input[col]) # use same encoder logic as training

        # Scale input
        X_scaled = survey_scaler.transform(df_input)

        # Predict
        prediction = survey_model.predict(X_scaled)[0][0]
        label = "Cancer" if prediction > 0.5 else "Non Cancer"
        confidence = float(prediction if prediction > 0.5 else 1 - prediction)

        return jsonify({
            "prediction": label,
            "confidence": confidence
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)

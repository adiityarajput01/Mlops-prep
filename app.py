from flask import Flask, request, jsonify
import joblib
import numpy as np
import logging
import datetime
import os
import time

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "api.log")

logger = logging.getLogger()
logger.setLevel(logging.INFO)

formatter = logging.Formatter('%(levelname)s:%(asctime)s:%(name)s:%(message)s')

file_handler = logging.FileHandler(LOG_FILE)
file_handler.setFormatter(formatter)

streamhandler = logging.StreamHandler()
streamhandler.setFormatter(formatter)

logger.addHandler(file_handler)
logger.addHandler(streamhandler)


app = Flask(__name__)
try:
    model = joblib.load("model.pkl")
    logger.info("Model loaded successfully.")
except Exception as e:
    logger.error(f"Failed to load model: {e}")
    model = None

@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return jsonify({"error": "Model not available"}), 503
    start_time = time.time()
    try:
        data = request.get_json()
        logger.info(f"Incoming request data: {data}")
        features = np.array(data["features"]).reshape(1, -1)
        prediction = model.predict(features)
        duration = time.time() - start_time
        logger.info(f"Prediction: {prediction.tolist()} for input: {data} | Duration: {duration:.4f}s")
        return jsonify({"prediction": prediction.tolist(),"latency": duration}), 200
    except KeyError:
        logger.warning("Invalid input: 'features' key missing")
        return jsonify({"error": "Missing 'features' key in JSON"}), 400
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route("/", methods=["GET"])
def home():
    logger.info("Home endpoint accessed")
    return jsonify({"message": "ML API is running!", "status": "Success"}), 200

@app.route("/health", methods=["GET"])
def health_check():
    if model is not None:
        health_status ={
            "status": "healthy",
            "model_loaded": True,
            "timestamp": datetime.now().isoffromat()
        }
        logger.info("Health checked passed")
        return jsonify(health_status), 200
    else:
        logger.error("Health check failded: Model not loaded")
        return jsonify({"status":"unhealthy", "model_loaded": False}), 503

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)














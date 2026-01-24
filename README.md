# Iris ML API: Production-Ready MLOps Pipeline

A robust, containerized Machine Learning API designed with Observability and Automation at its core. This project demonstrates a full MLOps lifecycle: from training an Iris classifier to deploying a scalable Flask API via Docker and GitHub Actions.

## Key Features
1. Real-time Predictions: POST endpoint that serves model inferences instantly.
2. Deep Health Checks: /health endpoint monitoring both server status and model load state.
3. Dual-Layer Logging: Comprehensive logging to both a persistent file (api.log) and stdout for Docker/CloudWatch monitoring.
4. Production-Safe: Integrated Exception Handling to prevent API crashes on malformed data.
5. CI/CD Automated: Multi-stage pipeline for linting, testing, and automated deployment.

## Tech Stack
Framework: Flask (REST API)
ML Engine: Scikit-learn (Logistic Regression) & Joblib
Containerization: Docker (Optimized Python-slim images)
Automation: GitHub Actions (CI/CD)
Cloud Monitoring: AWS CloudWatch (Log streaming & Alarms)

## How to Run Locally
Option 1: Using Docker (Recommended)
This is the fastest way to run the API without installing dependencies locally.
bash
### 1. Build the image
docker build -t ml-api .

### 2. Run the container with a bind-mount for logs
docker run -p 5000:5000 -v $(pwd)/logs:/app/logs ml-api

Option 2: Without Docker
bash
### 1. Install dependencies
pip install -r requirements.txt

### 2. Run the app
python app.py

## Testing
The project uses the unittest framework to ensure high code quality.
bash
### Run all tests
python -m unittest discover tests
The test suite includes Positive Tests (valid predictions) and Negative Tests (handling missing JSON keys).

## Cloud Integration (AWS)
This project is architected for the cloud:
1. Observability: Integrated with AWS CloudWatch Agent to stream local logs (api.log) to the AWS Console.
2. Alerting: Configured CloudWatch Alarms to notify via SNS (Email) if prediction latency exceeds 1 second.
3. Storage: Automated model versioning with Amazon S3 during the CI/CD deployment phase.

## API Usage
Endpoint: POST /predict
Sample Request:
bash
curl -X POST http://localhost:5000/predict \
     -H "Content-Type: application/json" \
     -d '{"features": [5.1, 3.5, 1.4, 0.2]}'

Sample Response:
json
{
  "prediction": [0],
  "latency": 0.0012
}

## Project Structure
mlops/
├── app.py
├── model.pkl
├── requirement.txt
├── Dockerfile
├── tests/
│   └── test_app.py
├── logs/
│   └── api.log
├── .github/
│   └── workflows/
│       └── ci.yml
└── README.md


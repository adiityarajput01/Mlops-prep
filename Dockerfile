FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install flask joblib scikit-learn==1.8.0 numpy
CMD ["python", "app.py"]

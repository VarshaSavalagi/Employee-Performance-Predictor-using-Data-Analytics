# predict.py

import joblib
import pandas as pd
from src.data.data_loader import load_data
from src.data.data_cleaning import clean_data
from src.features.feature_engineering import feature_engineering

def predict_pipeline():
    print("🔮 Prediction Pipeline Started...")

    # Load model
    model = joblib.load("models/employee_perf_model.pkl")

    # Load data
    df = load_data()

    df = clean_data(df)
    df = feature_engineering(df)

    X = df.drop('performance', axis=1)

    predictions = model.predict(X)

    df['predictions'] = predictions

    df.to_csv("outputs/predictions/sample_predictions.csv", index=False)

    print("✅ Predictions saved!")

if __name__ == "__main__":
    predict_pipeline()
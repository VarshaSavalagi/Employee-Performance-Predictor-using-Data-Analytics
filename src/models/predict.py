import pandas as pd

def save_predictions(X_test, y_pred):
    df = X_test.copy()
    df['predictions'] = y_pred
    df.to_csv("outputs/predictions/sample_predictions.csv", index=False)
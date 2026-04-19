# train.py

from src.data.data_loader import load_data
from src.data.data_cleaning import clean_data
from src.features.feature_engineering import feature_engineering
from src.models.train_model import train_model

from sklearn.model_selection import train_test_split

def train_pipeline():
    print("🚀 Training Pipeline Started...")

    # Load Data
    df = load_data()

    if df is None:
        return

    # Clean Data
    df = clean_data(df)

    # Feature Engineering
    df = feature_engineering(df)

    # Split Data
    X = df.drop('performance', axis=1)
    y = df['performance']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    # Train Model
    model = train_model(X_train, y_train)

    print("✅ Model Trained and Saved!")

if __name__ == "__main__":
    train_pipeline()
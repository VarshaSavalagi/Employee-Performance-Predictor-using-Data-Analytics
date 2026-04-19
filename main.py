from src.utils.helper import create_folders
from src.data.data_generator import generate_data
from src.data.data_cleaning import clean_data
from src.features.feature_engineering import feature_engineering
from src.visualization.visualize import plot_distribution, plot_correlation
from src.models.train_model import train_model
from src.models.evaluate import evaluate_model
from src.models.predict import save_predictions

from sklearn.model_selection import train_test_split

def main():
    print("🚀 Starting Employee Performance Project...")

    # Step 1: Create folders
    create_folders()

    # Step 2: Generate Data
    df = generate_data()

    # Step 3: Clean Data
    df = clean_data(df)

    # Step 4: Feature Engineering
    df = feature_engineering(df)

    # Save processed data
    df.to_csv("data/processed/employee_processed.csv", index=False)

    # Step 5: Visualization
    plot_distribution(df)
    plot_correlation(df)

    # Step 6: Split Data
    X = df.drop('performance', axis=1)
    y = df['performance']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

    # Step 7: Train Model
    model = train_model(X_train, y_train)

    # Step 8: Evaluate
    y_pred = evaluate_model(model, X_test, y_test)

    # Step 9: Save Predictions
    save_predictions(X_test, y_pred)

    print("✅ Project Completed Successfully!")

if __name__ == "__main__":
    main()
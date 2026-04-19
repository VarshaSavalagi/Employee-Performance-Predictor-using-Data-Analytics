from sklearn.ensemble import RandomForestClassifier
import joblib

def train_model(X_train, y_train):
    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    joblib.dump(model, "models/employee_perf_model.pkl")
    return model
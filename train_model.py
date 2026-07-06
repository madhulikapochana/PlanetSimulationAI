import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

#loading the dataset
data = pd.read_csv("asteroid_data.csv")
#features (inputs)
X = data[[
    "start_x",
    "start_y",
    "start_distance",
    "start_vx",
    "start_vy",
    "mass",
    "radius"
]]

#target - what the model predicts
y = data["outcome"]
#train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size = 0.2,
    random_state=42
)

#train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
model.fit(X_train, y_train)

#test model
predictions = model.predict(X_test)
#probabilities = model.predict_proba(X_test)
#confidence = probabilities.max()
accuracy = accuracy_score(y_test, predictions)
print(f"Accuracy: {accuracy:.2%}")
print()

print(classification_report(y_test, predictions))

#save model
joblib.dump(model, "asteroid_model.pkl")
print("Model saved!")

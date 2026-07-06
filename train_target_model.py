import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load dataset
data = pd.read_csv("asteroid_data.csv")
collision_data = data[data["outcome"] == "Collision"]
X = collision_data[[
    "start_x",
    "start_y",
    "start_distance",
    "start_vx",
    "start_vy",
    "mass",
    "radius"
]]

y = collision_data["planet_hit"]
print(collision_data["planet_hit"].isna().sum())
print(collision_data["planet_hit"].value_counts())
print(collision_data["planet_hit"].isna().sum())
print(collision_data["planet_hit"].value_counts(dropna=False))

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Train
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Test
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy: {accuracy:.2%}")
print()

print(classification_report(y_test, predictions))

# Save
joblib.dump(model, "planet_model.pkl")

print("Planet model saved!")
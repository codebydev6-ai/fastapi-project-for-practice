import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle

# Your sample or actual training data
data = {
    "age": [64, 51, 67, 60, 40],
    "weight": [59.8, 100.6, 114.5, 117.8, 70.0],
    "height": [1.63, 1.68, 1.74, 1.66, 1.59],
    "income_lpa": [3.87, 11.99, 0.61, 50.0, 28.16664],
    "smoker": [False, True, True, True, True],
    "city": ["Mumbai", "Bangalore", "Mumbai", "Lucknow", "Bangalore"],
    "occupation": ["retired", "unemployed", "retired", "business_owner", "government_job"],
    "insurance_premium_category": ["Medium", "High", "High", "High", "Low"]
}

df = pd.DataFrame(data)

# Feature engineering
df["bmi"] = df["weight"] / (df["height"] ** 2)
df["age_group"] = pd.cut(df["age"], bins=[0, 25, 45, 60, 120], labels=["young", "adult", "senior", "elder"])
df["lifestyle_risk"] = df.apply(
    lambda x: "high" if x["smoker"] and x["bmi"] > 30 else ("medium" if x["smoker"] or x["bmi"] > 27 else "low"),
    axis=1
)
df["city_tier"] = df["city"].apply(
    lambda c: 1 if c in ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"] else
              2 if c in ["Lucknow", "Indore", "Patna", "Ranchi", "Jaipur"] else 3
)

# Model inputs
X = df[["bmi", "age_group", "lifestyle_risk", "city_tier", "income_lpa", "occupation"]]
y = df["insurance_premium_category"]

# Label encoding
encoders = {}
for col in ["age_group", "lifestyle_risk", "occupation"]:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col])
    encoders[col] = le

target_encoder = LabelEncoder()
y = target_encoder.fit_transform(y)
encoders["insurance_premium_category"] = target_encoder

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump((model, encoders), f)

print("✅ Model saved to model.pkl")
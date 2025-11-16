import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pickle
import os

# Load the updated dataset
df = pd.read_csv("../data/combined_label_dataset.csv")

# Select input features
X = df[["cpu_usage", "mem_usage", "hours_used", "storage_gb"]]
y = df["combined_label"]

label_encoder=LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)

# Train MultiOutputClassifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save model
os.makedirs("../models", exist_ok=True)
with open("../models/model.pkl", "wb") as f:
    pickle.dump(model, f)

# Save all label encoders
with open("../models/label_encoder.pkl", "wb") as f:
    pickle.dump(label_encoder, f)

# print("Model and label encoder saved successfully")
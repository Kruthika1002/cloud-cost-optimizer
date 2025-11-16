import os
import pickle
import numpy as np
import pandas as pd

# Set model/encoder paths
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "model.pkl")
ENCODERS_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "label_encoder.pkl")

# Load model and encoders
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

with open(ENCODERS_PATH, "rb") as f:
    label_encoder = pickle.load(f)

# Predict for a single resource
def predict_combined_label(resource):
    input_features = {
        "cpu_usage": resource["cpu_usage"],
        "mem_usage": resource["mem_usage"],
        "hours_used": resource["hours_used"],
        "storage_gb": resource["storage_gb"]
    }

    input_df = pd.DataFrame([input_features])
    prediction_encoded = model.predict(input_df)
    decoded_label = label_encoder.inverse_transform(prediction_encoded)[0]

    # Split label into components
    parts = decoded_label.split("_")
    if len(parts) < 4:
        raise ValueError(f"Invalid label format: {decoded_label}")
    
    provider = parts[0]
    plan = parts[-1]
    region = parts[-2]
    instance = "_".join(parts[1:-2])  # everything between provider and region

    return {
        "cloud_provider": provider,
        "instance_type": instance,
        "region": region,
        "pricing_plan": plan
    }

# Predict for a batch of resources
def predict_combined_batch(resource_list):
    results = []
    for resource in resource_list:
        prediction = predict_combined_label(resource)
        results.append(prediction)
    return results

import os
import json
from flask import Flask, request, jsonify, send_file, render_template
from flask_cors import CORS
from utils.ml_utils import predict_combined_batch, predict_combined_label
from utils.cost_utils import (
    load_pricing_flat,
    get_user_config_cost,
    find_cheapest_alternative,
    calculate_cost
)
from utils.pdf_generator import generate_pdf_report

app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app)

# --- Serve Frontend Pages ---
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/advice")
def advice_page():
    return render_template("advice.html")

@app.route("/compare")
def compare_page():
    return render_template("compare.html")

# --- Simulated Profiles ---
SIMULATION_PROFILES = {
    "web-hosting": {
        "description": "Basic website server with low load",
        "resources": [{"cpu_usage": 0.4, "mem_usage": 0.5, "hours_used": 720, "storage_gb": 80}]
    },
    "ml-training": {
        "description": "High-CPU workload for machine learning",
        "resources": [{"cpu_usage": 0.85, "mem_usage": 0.9, "hours_used": 500, "storage_gb": 150}]
    },
    "backup-server": {
        "description": "Low CPU but high storage needs",
        "resources": [{"cpu_usage": 0.2, "mem_usage": 0.3, "hours_used": 720, "storage_gb": 500}]
    },
    "api-service": {
        "description": "Moderate compute backend for mobile or web apps",
        "resources": [{"cpu_usage": 0.6, "mem_usage": 0.7, "hours_used": 400, "storage_gb": 100}]
    }
}

@app.route("/simulate-profiles", methods=["GET"])
def list_simulation_profiles():
    profiles = [{"id": k, "description": v["description"]} for k, v in SIMULATION_PROFILES.items()]
    return jsonify({"profiles": profiles})

@app.route("/simulate/<profile>", methods=["GET"])
def simulate_profile(profile):
    if profile in SIMULATION_PROFILES:
        return jsonify({"resources": SIMULATION_PROFILES[profile]["resources"]})
    return jsonify({"error": "Invalid profile name"}), 400

@app.route("/analyze", methods=["POST"])
def analyze_resources():
    data = request.get_json()
    resources = data.get("resources")

    if not resources:
        return jsonify({"error": "Missing resources input"}), 400

    pricing_data = load_pricing_flat()
    results = []

    for resource in resources:
        prediction = predict_combined_label(resource)

        matching = next(
            (item for item in pricing_data if
             item["cloud_provider"] == prediction["cloud_provider"] and
             item["region"] == prediction["region"] and
             item["instance_type"] == prediction["instance_type"]),
            None
        )

        if not matching:
            continue

        estimated_cost = matching["price_per_hour"]

        results.append({
            "cloud_provider": prediction["cloud_provider"],
            "region": prediction["region"],
            "instance_type": prediction["instance_type"],
            "pricing_plan": prediction["pricing_plan"],
            "estimated_cost": estimated_cost
        })

    if not results:
        return jsonify({"error": "No matching configurations found"}), 400

    return jsonify({"results": results})


@app.route("/compare", methods=["POST"])
def compare_manual():
    try:
        data = request.get_json()
        user = data.get("resource")

        # Validate required fields
        required_fields = ["cloud_provider", "region", "instance_type", "cpu_usage", "mem_usage", "storage_gb", "hours_used"]
        missing = [f for f in required_fields if f not in user]
        if missing:
            return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

        # Load pricing.json as flat list
        with open("data/pricing.json") as f:
            nested = json.load(f)
            pricing_data = []
            for provider, regions in nested.items():
                for region, instances in regions.items():
                    for instance_type, price in instances.items():
                        pricing_data.append({
                            "cloud_provider": provider,
                            "region": region,
                            "instance_type": instance_type,
                            "price_per_hour": price
                        })

        # Get user's current cost
        user_cost = get_user_config_cost(user, pricing_data)
        if not user_cost:
            return jsonify({"error": "Invalid configuration. Check provider, region, and instance."}), 400

        # Find cheapest option
        cheaper = find_cheapest_alternative(user, pricing_data)

        return jsonify({
            "current": user_cost,
            "cheaper_alternative": cheaper,
            "message": "Cheaper alternative found." if cheaper else "You're already using the best option!"
        })

    except Exception as e:
        print("Error during compare:", str(e))  # This will show in your terminal
        return jsonify({"error": "Server error during comparison."}), 500

@app.route("/report", methods=["POST"])
def generate_report():
    data = request.get_json()
    if "results" not in data or not isinstance(data["results"], list):
        return jsonify({"error": "Invalid input. 'results' must be a list."}), 400

    report_path = generate_pdf_report(data)
    return send_file(report_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
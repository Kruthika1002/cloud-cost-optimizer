import json
import os

PRICING_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "pricing.json")

def load_pricing_flat():
    with open(PRICING_PATH, "r") as f:
        raw_data = json.load(f)

    pricing_list = []
    for provider, regions in raw_data.items():
        for region, instances in regions.items():
            for instance_type, price_per_hour in instances.items():
                pricing_list.append({
                    "cloud_provider": provider,
                    "region": region,
                    "instance_type": instance_type,
                    "price_per_hour": price_per_hour
                })
    return pricing_list


def calculate_cost(price_per_hour, storage_gb, hours_used=1, storage_cost_per_gb=0.1):
    return round(price_per_hour * hours_used + storage_gb * storage_cost_per_gb, 4)


def get_user_config_cost(user, pricing_data):
    for entry in pricing_data:
        if (entry["cloud_provider"] == user["cloud_provider"] and
            entry["region"] == user["region"] and
            entry["instance_type"] == user["instance_type"]):
            return {
                "cloud_provider": entry["cloud_provider"],
                "region": entry["region"],
                "instance_type": entry["instance_type"],
                "estimated_cost": calculate_cost(
                    entry["price_per_hour"],
                    user["storage_gb"],
                    hours_used=user["hours_used"]
                ),
                "pricing_plan": "on_demand"
            }
    return None


def find_cheapest_alternative(user, pricing_data):
    cheapest = None
    for entry in pricing_data:
        est_cost = calculate_cost(
            entry["price_per_hour"],
            user["storage_gb"],
            hours_used=user["hours_used"]
        )
        if not cheapest or est_cost < cheapest["estimated_cost"]:
            cheapest = {
                "cloud_provider": entry["cloud_provider"],
                "region": entry["region"],
                "instance_type": entry["instance_type"],
                "estimated_cost": est_cost,
                "pricing_plan": "on_demand"
            }
    return cheapest
import pandas as pd
import random
import os

# Valid provider-instance-region pairs
providers = ['AWS', 'Azure', 'GCP']
instances = {
    'AWS': ['t2.micro', 't2.small', 't2.medium'],
    'Azure': ['B1s', 'B2s', 'D2s_v3'],
    'GCP': ['e2-micro', 'e2-small', 'n1-standard-1']
}
regions = {
    'AWS': ['us-east-1', 'us-west-2'],
    'Azure': ['eastus', 'westeurope'],
    'GCP': ['us-central1', 'europe-west1']
}
plans = ['on-demand', 'reserved', 'spot']

# Generate valid samples only
data = []
for _ in range(200):
    cpu = round(random.uniform(0.2, 0.95), 2)
    mem = round(random.uniform(0.3, 0.95), 2)
    hours = random.randint(100, 720)
    storage = random.randint(20, 200)

    provider = random.choice(providers)
    instance = random.choice(instances[provider]) 
    region = random.choice(regions[provider])
    plan = random.choice(plans)

    
    combined_label = f"{provider}_{instance}_{region}_{plan}"

    data.append([
        cpu, mem, hours, storage, combined_label
    ])

# Save
df = pd.DataFrame(data, columns=[
    "cpu_usage", "mem_usage", "hours_used", "storage_gb", "combined_label"
])

output_path = os.path.join(os.path.dirname(__file__), "combined_label_dataset.csv")
df.to_csv(output_path, index=False)
print(f"Valid dataset saved to {output_path}")

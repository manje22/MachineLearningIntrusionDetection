import pandas as pd
import json

CSV_PATH = "Train_data.csv"
JSON_PATH = "Train_data.json"
CSV_PATH_TEST = "Test_data.csv"
JSON_PATH_TEST = "Test_data.json"

df = pd.read_csv(CSV_PATH)
df_TEST = pd.read_csv(CSV_PATH_TEST)

records = df.to_dict(orient="records")
records_test = df_TEST.to_dict(orient="records")

with open(JSON_PATH, "w") as f:
    json.dump(records, f, indent=2)

with open(JSON_PATH_TEST, "w") as f:
    json.dump(records_test, f, indent=2)

print(f"Converted {len(records)} rows to {JSON_PATH}")
print(f"Converted {len(records_test)} rows to {JSON_PATH_TEST}")

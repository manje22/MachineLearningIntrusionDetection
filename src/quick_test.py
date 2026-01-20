from predict import predict_one

# Get a sample from your test data
import pandas as pd
test_df = pd.read_csv('data/Test_data.csv')
sample = test_df.iloc[15].drop('class').to_dict()

prediction = predict_one(sample)
print(f"Prediction: {prediction}")
print(f"Actual: {test_df.iloc[15]['class']}")
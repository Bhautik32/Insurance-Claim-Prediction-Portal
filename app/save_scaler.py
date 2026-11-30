import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Load dataset
file_path = "vehicle_insurance_claims_dataset.csv"
df = pd.read_csv(file_path)

# Drop non-feature columns
feature_df = df.drop(["claim_id", "user_id", "policy_id", "incident_date"], axis=1)

# Encode categorical columns
categorical_cols = feature_df.select_dtypes(include=["object"]).columns
encoder = LabelEncoder()
for col in categorical_cols:
    feature_df[col] = encoder.fit_transform(feature_df[col])

# Prepare features and fit scaler
X = feature_df.drop("claim_status", axis=1)
scaler = StandardScaler()
scaler.fit(X)

# Save scaler file
joblib.dump(scaler, "insurance_claim_scaler.pkl")
print("Scaler saved as insurance_claim_scaler.pkl")

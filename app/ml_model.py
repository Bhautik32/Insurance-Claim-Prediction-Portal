# Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, r2_score

# Models
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier

# Step 2: Load Dataset
df = pd.read_csv("vehicle_insurance_claims_dataset.csv")

# Step 3: Exploratory Data Analysis (EDA)
print("="*60)
print("DATASET INFO")
print("="*60)
print(f"Total Rows: {df.shape[0]}, Total Columns: {df.shape[1]}")
print("\nColumn Names:\n", df.columns.tolist())
print("\nTop 5 Rows:\n", df.head())

# Visualize target distribution
sns.countplot(x="claim_status", data=df)
plt.title("Claim Status Distribution")
plt.show()

# Step 4: Preprocessing
# Drop ID columns that don’t help prediction
df = df.drop(["claim_id", "user_id", "policy_id", "incident_date"], axis=1)

# Encode categorical variables
categorical_cols = df.select_dtypes(include=["object"]).columns
encoder = LabelEncoder()
for col in categorical_cols:
    df[col] = encoder.fit_transform(df[col])

# Features (X) and Target (y)
X = df.drop("claim_status", axis=1)
y = df["claim_status"]

# Scale numerical features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Step 5: Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# Step 6: Train Multiple Models
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Random Forest": RandomForestClassifier(n_estimators=200),
    "Gradient Boosting": GradientBoostingClassifier(),
    "SVM (RBF Kernel)": SVC(kernel="rbf"),
    "KNN": KNeighborsClassifier(n_neighbors=5)
}

results = {}

for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    acc = accuracy_score(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    results[name] = {"Accuracy": acc, "R2 Score": r2}
    
    print("="*60)
    print(f"{name} Results")
    print("="*60)
    print("Accuracy:", acc)
    print("R2 Score:", r2)
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
    print("Classification Report:\n", classification_report(y_test, y_pred))

# Step 7: Compare Models
results_df = pd.DataFrame(results).T
print("\nModel Comparison:\n", results_df)

# Step 8: Save the Best Model
best_model = RandomForestClassifier(n_estimators=200)
best_model.fit(X_train, y_train)

# # Save model
# joblib.dump(best_model, "insurance_claim_model.pkl")

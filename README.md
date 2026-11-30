# Insurance Claim Prediction Portal

An interactive Streamlit portal for exploring vehicle insurance claims, viewing claim analytics, and generating machine-learning predictions. The app includes login and registration, customer and admin dashboards, and uses a saved model and scaler.

## Project files

 ```text
Insurance-Claim-Prediction-Portal/
├── app/
│   ├── admin_dashboard.py
│   ├── auth.py
│   ├── customer_dashboard.py
│   ├── db_setup.py
│   ├── login_page.py
│   ├── ml_model.py
│   └── save_scaler.py
├── insurance_claim_model.pkl
├── insurance_claim_scaler.pkl
├── vehicle_insurance_claims_dataset.csv
├── README.md
├── requirements.txt
├── .gitignore
├── user_data.db                 # created locally when the app initializes
└── predicted_claims.csv         # generated locally by the app
```

`app/login_page.py` is the Streamlit entry point. The training workflow in `app/ml_model.py` reads `vehicle_insurance_claims_dataset.csv`; the saved model and scaler are used by the app.

## Setup

1. Install Python.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Keep the model, scaler, and dataset in the project folder as shown above.
4. Start the app from the project folder:

   ```bash
   streamlit run app/login_page.py
   ```

The app initializes `user_data.db` for local user data and may create `predicted_claims.csv` while running. These are local runtime files; do not upload them.

## Important notes

- The Python files currently contain paths specific to the original developer's computer. Update those paths to project-relative paths before running the app from another computer.
- The dataset is included so readers can inspect the data used by the training workflow. Publish it only if its license permits redistribution and it contains no private or sensitive information.
- Only load the `.pkl` model files if you trust their source.

# Vehicle Insurance Claim Prediction Portal

An end-to-end Streamlit application for managing vehicle insurance claims, generating claim-status predictions, and viewing customer and administrative analytics.

The portal combines a role-based user interface, SQLite authentication, saved machine-learning artifacts, and CSV-based claim records.

## Features

### Customer Portal

- Register and sign in with a username or email address
- Submit vehicle insurance claim information
- Generate an **Approved**, **Pending**, or **Rejected** claim-status prediction
- View claims associated with the logged-in customer
- Search and analyze a claim by Claim ID
- Review claim, vehicle, incident, and fraud-related information
- Explore claim trends through interactive charts

### Admin Portal

- View and search registered users
- Add, update, and delete customer accounts
- View total customer and claim statistics
- Analyze claim status, incident type, vehicle type, fraud distribution, and damage severity
- Review and manage the application's claim analytics

### Machine Learning

- Compares Logistic Regression, Random Forest, Gradient Boosting, RBF SVM, and KNN during training
- Applies label encoding and feature scaling during preprocessing
- Uses an 80/20 train-test split with `random_state=42`
- Saves a scaler and loads the trained model with Joblib
- Generates predictions from customer-submitted claim details
- Re-trains or replaces the saved model using `app/ml_model.py` and `app/save_scaler.py`

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Core application and machine-learning logic |
| Streamlit | Web interface and role-based dashboards |
| SQLite | User account and authentication storage |
| Scikit-learn | Data preprocessing, model training, and prediction |
| Pandas | Dataset and CSV record handling |
| NumPy | Numerical operations |
| Joblib | Loading and saving model/scaler artifacts |
| Bcrypt | Password hashing |
| Altair / Matplotlib / Seaborn | Data visualization |

## Project Structure

```text
Insurance_Claim_Prediction_Portal/
├── app/
│   ├── login_page.py          # Streamlit entry point
│   ├── auth.py                # Registration and authentication
│   ├── db_setup.py            # SQLite initialization and default admin
│   ├── customer_dashboard.py  # Customer claim workflow and analytics
│   ├── admin_dashboard.py     # User management and admin analytics
│   ├── ml_model.py            # Model training and evaluation
│   └── save_scaler.py         # Scaler creation
├── insurance_claim_model.pkl
├── insurance_claim_scaler.pkl
├── vehicle_insurance_claims_dataset.csv
├── predicted_claims.csv
├── user_data.db
├── requirements.txt
└── README.md
```

`predicted_claims.csv` and `user_data.db` are runtime files. If they do not exist or contain stale data, start the application and submit a new claim or run the database setup as described below.

## Application Workflow

1. The application initializes the SQLite database.
2. A user registers or signs in.
3. The system verifies the password using Bcrypt and identifies the user role.
4. Customers submit claim and vehicle details.
5. The application scales the input and loads the saved machine-learning model.
6. The model predicts the claim status.
7. The claim record is saved to `predicted_claims.csv`.
8. Customers and administrators can search, filter, and visualize claim information.

## Installation

### Prerequisites

- Python 3.10 or newer
- Pip
- A terminal or command prompt

### 1. Clone the repository

```bash
git clone https://github.com/Bhautik32/Insurance-Claim-Prediction-Portal.git
cd Insurance_Claim_Prediction_Portal
```

### 2. Create and activate a virtual environment

**Windows**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Command Prompt**

```bat
.venv\Scripts\activate.bat
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the database

The login page initializes `user_data.db` automatically. To initialize it separately:

```bash
python app/db_setup.py
```

This creates the `user` table and a default administrator if it does not already exist.

| Role | Username | Password |
| --- | --- | --- |
| Administrator | `admin` | `AdminPass123` |

> **Security note:** Change or remove the default credentials before deploying or sharing the application. The password is hashed in the database, but `db_setup.py` contains the default credential and should not be used unchanged in production.

### 5. Run the application

```bash
streamlit run app/login_page.py
```

Open the local URL displayed in the terminal, usually `http://localhost:8501`.

## Data and Model Files

| File | Purpose |
| --- | --- |
| `vehicle_insurance_claims_dataset.csv` | Reference dataset used for training and some analytics |
| `insurance_claim_model.pkl` | Saved trained classification model |
| `insurance_claim_scaler.pkl` | Saved feature scaler |
| `predicted_claims.csv` | Newly submitted and predicted claim records |
| `user_data.db` | SQLite user authentication database |

The saved model and scaler must use compatible preprocessing and feature order. Load them only from a trusted source because Python pickle files can execute code while loading.

## Important Configuration Note

Some dashboard files currently contain absolute Windows paths beginning with `C:\Insurance_Claim_Prediction_Portal`. Update these paths before moving the project to another computer or deployment environment.

Prefer project-relative paths such as:

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_FILE = BASE_DIR / "insurance_claim_model.pkl"
SCALER_FILE = BASE_DIR / "insurance_claim_scaler.pkl"
PREDICTED_FILE = BASE_DIR / "predicted_claims.csv"
```

## Privacy and Security

- Customer claim queries should verify the logged-in user's `user_id`
- Passwords are stored as Bcrypt hashes rather than plain text
- Do not commit real user credentials or sensitive claim information
- Confirm that the dataset license permits redistribution before publishing it
- Remove or replace the default SQLite database before creating a public deployment
- Predictions are for academic and demonstration purposes and must not be used as an official insurance decision

## Retraining the Model

From the project directory, run:

```bash
python app/ml_model.py
python app/save_scaler.py
```

The training script compares several classifiers and reports accuracy, R2 score, confusion matrices, and classification reports. Replace or update the saved `.pkl` files whenever the preprocessing or feature order changes.

## Suggested Improvements

- Replace absolute paths with environment variables or project-relative paths
- Separate claim records from the original reference dataset
- Add automated tests for authentication and claim ownership
- Evaluate model performance with cross-validation and verified test metrics
- Add password reset and account role validation
- Add downloadable reports and audit logs
- Move runtime data and secrets to environment-specific configuration
- Add CI/CD and deployment configuration

## Author

**Bhautik Sarvaiya**

BCA – Artificial Intelligence and Data Analytics

- GitHub: [Bhautik32](https://github.com/Bhautik32)
- LinkedIn: [Sarvaiya Bhautik](https://linkedin.com/in/sarvaiya-bhautik-15095b2b9/)

---

If this project helped you learn Streamlit or machine learning application development, consider giving the repository a star.

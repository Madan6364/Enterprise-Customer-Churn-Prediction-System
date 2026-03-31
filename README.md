### Enterprise Customer Churn Prediction System

A complete end-to-end **Machine Learning production project** that predicts whether a customer is likely to churn using real-world enterprise workflow practices.

This project covers everything from **data preprocessing → model training → API development → interactive dashboard → deployment → GitHub-ready structure**.

---

#### Project Overview

Customer churn prediction is one of the most important real-time use cases in industries like:

* Telecom
* Banking
* Insurance
* SaaS Companies
* E‑commerce Platforms

This system helps businesses identify customers who are likely to leave and take preventive action.

---

#### Key Features

* End-to-end Machine Learning pipeline
* Data cleaning and preprocessing
* Feature engineering
* Model training using Scikit‑learn
* Model evaluation and prediction
* FastAPI backend (production-style API)
* Interactive Streamlit dashboard
* Deployment-ready project structure
* Clean and professional GitHub setup

---

#### Tech Stack

**Programming Language**

* Python

**Libraries Used**

* Pandas
* NumPy
* Scikit‑learn
* Joblib
* FastAPI
* Uvicorn
* Streamlit
* Matplotlib
* Seaborn

**Tools & Platforms**

* VS Code
* Git & GitHub
* REST API
* Machine Learning Pipeline

---

#### Project Structure

```
enterprise-churn-system/
│
├── data/
│   ├── raw_data.csv
│   ├── cleaned_data.csv
│
├── notebooks/
│   ├── 01_data_cleaning.py
│   ├── 02_model_training.py
│
├── models/
│   ├── churn_model.pkl
│   ├── scaler.pkl
│
├── app/
│   ├── main.py
│   ├── model.py
│   ├── schema.py
│
├── dashboard/
│   ├── dashboard.py
│
├── templates/
│   ├── index.html
│
├── static/
│   ├── style.css
│
├── requirements.txt
├── README.md
├── .gitignore
└── Procfile
```

---

#### How to Run This Project (Step-by-Step)

##### Step 1: Clone the Repository

```
git clone https://github.com/your-username/enterprise-customer-churn-prediction.git
cd enterprise-customer-churn-prediction
```

---

##### Step 2: Install Dependencies

```
pip install -r requirements.txt
```

---

##### Step 3: Data Cleaning

```
python notebooks/01_data_cleaning.py
```

This will generate:

```
data/cleaned_data.csv
```

---

##### Step 4: Train the Machine Learning Model

```
python notebooks/02_model_training.py
```

This will generate:

```
models/churn_model.pkl
models/scaler.pkl
```

---

##### Step 5: Run the FastAPI Backend

```
python -m uvicorn app.main:app --reload
```

Open this in browser:

```
http://127.0.0.1:8000/docs
```

You will see the **interactive API documentation (Swagger UI)**.

---

##### Step 6: Run the Dashboard

```
streamlit run dashboard/dashboard.py
```

The dashboard will open automatically in your browser.

---

#### Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Feature Engineering
4. Model Training (Random Forest Classifier)
5. Model Evaluation
6. Model Saving using Joblib
7. API Integration using FastAPI
8. Dashboard Integration using Streamlit
9. Deployment Ready System

---

#### Real‑World Use Case

This project simulates a **real enterprise churn prediction system** used in telecom companies to:

* Identify high‑risk customers
* Reduce customer loss
* Improve retention strategies
* Increase company revenue

---

#### Deployment Ready

This project can be deployed easily on:

* Render
* Railway
* HuggingFace Spaces
* AWS / Azure / GCP (for advanced deployment)

---

#### Skills Demonstrated

This project demonstrates strong practical knowledge in:

* Machine Learning
* Data Preprocessing
* Feature Engineering
* Model Building
* API Development
* Dashboard Development
* GitHub Project Structuring
* End-to-End ML Pipeline

---

#### Future Improvements

* Add advanced feature engineering
* Add multiple ML models (XGBoost, LightGBM)
* Add model performance comparison
* Deploy using Docker
* Add real-time customer data pipeline

---


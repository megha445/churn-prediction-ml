# 📊 Customer Churn Prediction — Telecom Industry

A complete end-to-end machine learning project that predicts customer churn and identifies the key factors driving customer loss. This project includes a fully trained model, complete preprocessing & modeling pipeline, and clear business insights based on telecom customer behavior.

---

## 📋 Overview

This project aims to:

* **Analyze churn behavior**
* **Predict customer churn using ML**
* **Identify business drivers** that cause customers to leave
* **Provide data-driven recommendations** to reduce churn

The pipeline includes:

1. Exploratory Data Analysis (EDA)
2. Data Cleaning & Preprocessing
3. Feature Engineering
4. Model Training & Evaluation
5. Final Business Report

---

## 📊 Dataset Summary

The dataset contains **7,043 customers** with demographic, billing, and service-related information.

### Key Features:

* **Demographics:** gender, SeniorCitizen, Partner, Dependents
* **Services:** Phone, Internet, TechSupport, Streaming
* **Account Info:** tenure, contract type, payment method
* **Billing:** MonthlyCharges, TotalCharges
* **Target:** Churn (Yes/No → converted to 1/0)

**Dataset file:** `data/telecom_churn.csv`

---

## 🏗️ Project Structure

```
customer-churn-analysis/
├── data/
│   └── telecom_churn.csv
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_preprocessing.ipynb
│   └── 03_modeling.ipynb
├── src/
│   ├── data_processing.py
│   ├── feature_engineering.py
│   └── model_training.py
├── models/
│   └── churn_model.pkl
├── reports/
│   └── churn_analysis_report.md
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

### 2️⃣ Run the EDA Notebook

```
notebooks/01_EDA.ipynb
```

### 3️⃣ Run Preprocessing

```
notebooks/02_preprocessing.ipynb
```

This will:
* Clean data
* Convert types
* Encode categorical variables
* Scale numerical features
* Create train/test sets

### 4️⃣ Train the Model

```
notebooks/03_modeling.ipynb
```

This notebook:
* Trains a Random Forest model
* Evaluates accuracy, precision, recall, F1
* Saves model → `models/churn_model.pkl`

---

## 🤖 Model Details

### Algorithm Used

**Random Forest Classifier**

### Hyperparameters

```python
n_estimators = 200
random_state = 42
```

### Performance

| Metric | Score |
|--------|-------|
| Accuracy | ~80–82% |
| Precision | Good |
| Recall | Good |
| F1 Score | Balanced |

---

## 📈 Key Insights From Analysis

### 🔥 Top Factors Influencing Churn

1. **Contract Type**
   * Month-to-month customers churn much more

2. **Tenure**
   * Low-tenure (new) customers are highest risk

3. **Monthly Charges**
   * Higher charges → higher churn

4. **TechSupport / OnlineSecurity**
   * Customers missing these services tend to churn

5. **Internet Type**
   * Fiber optic users churn more than DSL users

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib / Seaborn
* Jupyter Notebook

---

## 🔮 Future Improvements

* Add XGBoost / LightGBM models
* Hyperparameter tuning (GridSearch / RandomizedSearch)
* Create a Streamlit / Gradio dashboard
* Implement SHAP for explainability
* Build a FastAPI REST API endpoint
* Automate retraining pipeline

---

## 🙌 Author

**Megha Reddy**  
Computer Science Engineering Student — Machine Learning Enthusiast

---

⭐ **Feel free to star the project or contribute!**
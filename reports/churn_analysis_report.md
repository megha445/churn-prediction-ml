# 📊 Customer Churn Analysis Report  
### Telecom Churn Prediction Project  
---

## 1. 🔍 Business Objective
Telecom companies lose significant revenue when customers discontinue services (*churn*).  
The objective of this project is to:

- Identify patterns that lead to churn  
- Build a predictive model  
- Provide actionable insights to reduce customer churn  

---

## 2. 📁 Dataset Overview

| Detail | Value |
|-------|--------|
| Source | telecom_churn.csv |
| Total Rows | ~7,000 |
| Total Columns | 21 |
| Target Column | **Churn** (Yes/No → 1/0) |

### Key Feature Categories
- **Customer demographic**: gender, SeniorCitizen, Partner, Dependents  
- **Account information**: tenure, contract type, payment method  
- **Services subscribed**: InternetService, TechSupport, StreamingTV  
- **Billing info**: MonthlyCharges, TotalCharges  

---

## 3. 🔎 Exploratory Data Analysis (EDA)

### 3.1 Churn Distribution
- Around **26% customers churned**  
- Imbalanced dataset but acceptable for modeling  

### 3.2 High-Risk Customer Segments
Customers more likely to churn:

- Month-to-month contract users  
- Electronic check payment users  
- Fiber optic internet customers  
- Customers with high monthly charges  
- Customers lacking security/tech-support services  

### 3.3 Correlations with Churn  
Top factors correlated with churn:

| Feature | Correlation |
|---------|-------------|
| MonthlyCharges | **+0.19** |
| SeniorCitizen | **+0.16** |
| Tenure | **−0.35** (strong negative) |

Interpretation:
- **Short-term customers (low tenure)** are more likely to leave  
- Customers paying high monthly charges tend to churn more  
- Long-term customers are more stable (loyal)  

---

## 4. 🧼 Data Preprocessing Summary

### Steps Performed:

#### ✔ Handling numeric fields  
- Converted `TotalCharges`, `MonthlyCharges`, `tenure`, and `SeniorCitizen` to numeric  
- Removed rows with invalid or missing `TotalCharges`

#### ✔ Cleaning target column  
- `Churn`: Yes → 1, No → 0  

#### ✔ Dropped irrelevant columns  
- Removed `customerID` (not useful for modeling)

#### ✔ Encoded categorical variables  
- Label Encoding for 16 categorical features  

#### ✔ Feature scaling  
- Standard scaling applied to numeric features  

#### ✔ Train-Test Split  
- 80% training, 20% testing  

---

## 5. 🤖 Model Development

### Algorithm Used:
- **Random Forest Classifier**

### 5.1 Model Performance

| Metric | Score |
|--------|--------|
| **Accuracy** | ~80–82% |
| Precision | Good |
| Recall | Good |
| F1-score | Balanced |

---

## 6. 📈 Confusion Matrix Interpretation

- True Positives: Model correctly predicted churners  
- False Positives: Model predicted churn but customer stayed  
- False Negatives: *Most critical* — model missed churners  

Keeping false negatives low is essential because missing a churner is expensive.

---

## 7. ⭐ Key Drivers of Customer Churn

Based on feature importance and EDA:

### 7.1 Top Contributors to Churn
1. **Contract Type**  
   - Month-to-month contract users churn far more  
2. **Tenure**  
   - New customers (0–6 months) at highest risk  
3. **Monthly Charges**  
   - Higher bills increase likelihood of churn  
4. **Online Security / Tech Support**  
   - Lack of protection services → higher churn  
5. **Internet Service Type**
   - Fiber optic users churn more often  

---

## 8. 📌 Strategic Recommendations

### 🎯 Reduce Month-to-Month Churn
- Offer discounts for annual contracts  
- Improve onboarding experience for new customers  

### 🎯 Reduce High-Monthly-Charge Churn
- Provide personalized pricing plans  
- Bundle services for cost reduction  

### 🎯 Improve Customer Retention Services
- Offer free trials of OnlineSecurity / TechSupport  
- Target customers without protection services  

### 🎯 Improve Customer Support for New Users
- First 3 months: engage heavily with support, personalized help  

---

## 9. 🧾 Conclusion

This churn analysis identifies **who is likely to churn** and **why**.  
The predictive model helps the company:

- Prioritize at-risk customers  
- Take targeted retention actions  
- Reduce churn-related revenue loss  

The top influencers of churn include:

- Contract type  
- Tenure  
- Monthly charges  
- Service-related features  

By implementing the recommendations, the company can **substantially reduce churn** and improve customer satisfaction.

---

## 10. 📦 Files Produced in This Project

- ✔ `01_EDA.ipynb`  
- ✔ `02_preprocessing.ipynb`  
- ✔ `03_modeling.ipynb`  
- ✔ `models/churn_model.pkl`  
- ✔ `reports/churn_analysis_report.md` (this file)  

---

# ✅ End of Report

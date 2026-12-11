# ChurnGuard – Customer Churn Prediction

## Project Overview

ChurnGuard is a machine learning-based customer churn prediction application built using the IBM Telco Customer Churn dataset.

The application predicts whether a customer is likely to leave a telecommunications service provider. It also displays the predicted churn probability to help understand customer retention risks.

## Objectives

- Analyse customer data to identify churn patterns.
- Perform Exploratory Data Analysis (EDA).
- Clean and preprocess the dataset.
- Engineer useful features.
- Train and evaluate multiple machine learning models.
- Build a user-friendly Streamlit application for churn prediction.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Streamlit
- Joblib

## Machine Learning Models

The following models were developed and evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

Logistic Regression was selected for the final prediction pipeline based on its overall evaluation performance.

## Final Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 80.67% |
| Precision | 66.24% |
| Recall | 55.61% |
| F1-Score | 60.47% |
| ROC-AUC | 83.73% |

## Application Features

### Dashboard
- Total customer count
- Churn rate and retention rate
- Customer churn distribution
- Contract-based churn analysis
- Important churn factors

### Predict Churn
- Enter customer information.
- Generate churn predictions.
- View predicted churn probability.
- Visualise the prediction result.

### Model Performance
- Evaluation metrics
- Model comparison chart
- Confusion matrix
- Key performance insights

## Project Structure

```text
Customer_Churn_Prediction/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── models/
├── src/
├── app/
│   └── components/
├── reports/
│   └── visualizations/
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Customer_Churn_Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
cd app
streamlit run app.py
```

## 📸 Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Predict Churn
![Predict Churn](screenshots/predict_churn.png)

### Prediction Result
![Prediction Result](screenshots/predict_churn_prediction.png)

### Model Performance
![Model Performance](screenshots/Model_Performance1.png)

### Model Performance
![Model Performance](screenshots/Model_Performance2.png)

## Dataset

The project uses the IBM Telco Customer Churn dataset, containing customer information, subscribed services, account details and churn status.

## Conclusion

ChurnGuard demonstrates an end-to-end machine learning workflow, from data analysis and preprocessing to model development, evaluation and deployment through Streamlit.

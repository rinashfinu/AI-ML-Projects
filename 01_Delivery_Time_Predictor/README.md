# Delivery Time and Late-Order Predictor

## Overview
A machine learning project to predict food delivery time and identify potentially late orders.

## Dataset
- Original rows: 3,440
- Duplicate rows removed: 40
- Invalid records removed: 15
- Final rows: 3,385
- Train-test split: 70:30
- Random state: 42

## Libraries Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## Data Preprocessing
- Checked missing values
- Removed duplicate records
- Removed invalid delivery times
- Filled missing values using median
- Standardized categorical labels
- Applied one-hot encoding
- Encoded traffic conditions

## Regression Models
- Baseline Model
- Linear Regression
- Decision Tree Regressor

Best model: Decision Tree Regressor

- Baseline MAE: 12.44
- Linear Regression MAE: 6.33
- Decision Tree MAE: 5.54
- Decision Tree R²: 0.7978

## Classification Models
- Logistic Regression
- Decision Tree Classifier

Best model: Logistic Regression

- Accuracy: 0.889
- Precision: 0.848
- Recall: 0.773
- F1-score: 0.809

## Sample Predictions
- Order A: 27 minutes, range 22–32, not late
- Order B: 82 minutes, range 73–91, late
- Order C: 144 minutes, range 135–153, late

## Top Features
1. Traffic score: 0.351
2. Distance: 0.320
3. Promised delivery time: 0.221

## Tools
- Google Colab
- Python

## Learning Outcomes
- Data cleaning
- Exploratory data analysis
- Feature engineering
- Regression and classification
- Model evaluation
- Making predictions

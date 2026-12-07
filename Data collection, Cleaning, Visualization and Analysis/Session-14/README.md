# Session 14 – Exploratory Data Analysis (EDA) Part 1

## Overview
This session focuses on Exploratory Data Analysis (EDA) using a
fictional loan application dataset for an NBFC.

The dataset contains 1,500 loan applications generated using
NumPy with a random seed of 42.

## Dataset Details
- Total Records: 1,500
- Age: 21–60
- Monthly Income: ₹15,000–₹1,50,000
- Loan Amount: ₹50,000–₹8,00,000
- Tenure: 12, 24, 36, 48, 60 months
- Employment: Salaried, Self-employed, Business
- City Tier: 1, 2, 3
- Credit Score: 550–850
- Defaulted: 0 or 1

## Tasks Covered

### 1. Data Generation
Generated 1,500 synthetic loan applications using NumPy.

### 2. Univariate Analysis
- Numerical descriptive statistics
- Normalized categorical value counts
- Histograms
- Categorical countplots

### 3. Bivariate Analysis
- Monthly income vs loan amount scatterplot
- Correlation with defaulted
- Default rates by employment and city tier

### 4. Multivariate Analysis
- Pairplot
- Correlation heatmap
- Identification of feature relationships

### 5. Findings
Created five evidence-based findings using the generated dataset.

## Files
- `loan_eda.ipynb`
- `loan_applications.csv`
- `loan_numeric.png`
- `loan_categorical.png`
- `loan_scatter.png`
- `default_rates.csv`
- `loan_pairplot.png`
- `loan_heatmap.png`
- `loan_eda_findings.csv`

## Tools & Libraries
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Random Seed
42

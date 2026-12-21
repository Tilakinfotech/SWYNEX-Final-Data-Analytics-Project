# Amazon Sales Analytics | SWYNEX Data Analytics Case Study

## Project Overview
This project analyzes Amazon India sales data to identify sales trends, top-performing product categories, customer order patterns, and state-wise revenue performance.

The project was completed as part of the Data Analytics Internship at SWYNEX Technologies.

## Problem Statement
The objective is to analyze Amazon sales data and create an interactive dashboard that helps understand business performance through key metrics and visualizations.

## Dataset Information
- Dataset: Amazon Sale Report
- Total Records: 128,975
- Original Columns: 24
- Data Period: 31 March 2022 – 29 June 2022
- Business Domain: E-commerce

## Tools & Technologies
- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Matplotlib
- Seaborn

## Data Cleaning Process
The following steps were performed:
1. Loaded and inspected the original dataset.
2. Checked missing values and duplicate records.
3. Removed unnecessary columns such as `index` and `Unnamed: 22`.
4. Converted the Date column into a proper date format.
5. Reviewed missing values in important business columns.
6. Saved the cleaned dataset as `Amazon_Sales_Cleaned.csv`.

Note: Missing values were reviewed and retained where replacing them could affect data accuracy.

## Key Business KPIs

| KPI | Result |
|---|---:|
| Total Sales | ₹78,592,678.30 |
| Total Orders | 120,378 |
| Total Quantity | 116,649 |
| Average Order Value | ₹652.88 |

## Analysis Performed
- Category-wise sales analysis
- Monthly sales trend analysis
- Order status analysis
- State-wise sales analysis
- Top 10 products by sales

## Key Business Insights
1. Set was the highest revenue-generating category, contributing approximately ₹3.92 crore.
2. Maharashtra recorded the highest state-wise sales of approximately ₹1.33 crore.
3. April 2022 was the highest sales month, with approximately ₹2.88 crore in sales.
4. Shipped was the most common order status, with 77,804 records.
5. J0230-SKD-M was the top-performing SKU, generating approximately ₹5.28 lakh in sales.

## Interactive Dashboard Features
- KPI cards for sales, orders, quantity, and average order value.
- Category, state, status, and date filters.
- Monthly sales trend chart.
- Category-wise sales visualization.
- Order status distribution.
- State-wise sales analysis.
- Top products analysis.
- Data preview and CSV download option.

## Project Files
- `app.py` – Streamlit dashboard application
- `analysis.py` – Sales analysis
- `clean_data.py` – Data cleaning process
- `inspect_data.py` – Dataset inspection
- `verify_data.py` – Data verification
- `check_data.py` – Initial data check
- `Amazon_Sales_Cleaned.csv` – Cleaned dataset
- `Amazon Sale Report.csv` – Original dataset

## How to Run the Project

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit openpyxl
```

Run the dashboard:

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit in your browser.

## Conclusion
This project demonstrates the use of Python-based data cleaning, exploratory data analysis, business insights, and interactive dashboard development to understand e-commerce sales performance.

**Project completed as part of the SWYNEX Technologies Data Analytics Internship.**
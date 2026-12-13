# Retail Sales ETL Pipeline and Analytics Dashboard

## 1. Project Overview

This project focuses on building an end-to-end Retail Sales ETL Pipeline using Python, Pandas, SQL Server, and Power BI.

The goal is to extract retail sales data, clean and transform it, load it into SQL Server, perform business analysis using SQL, and build an interactive Power BI dashboard.

## 2. Business Use Case

A retail company wants to understand its sales performance across different regions, products, and customer segments.

This project helps answer questions such as:
- What are the monthly sales trends?
- Which products generate the highest sales?
- Which region generates the highest sales and profit?
- Which customer segment contributes the most revenue?
- How much total sales and profit does the business generate?

## 3. Technologies Used

- Python
- Pandas
- SQL Server
- SQL
- Power BI Desktop
- VS Code
- Git and GitHub

## 4. Project Architecture

CSV Dataset → Python ETL → Cleaned CSV → SQL Server → SQL Views → Power BI Dashboard

## 5. Dataset Information

Dataset: Sample Superstore

- Original records: 9,994
- Original columns: 21
- Processed columns: 23
- Data period: 2014–2017

## 6. ETL Process

### Extract
- Read the raw CSV dataset using Pandas.
- Loaded the dataset into a Pandas DataFrame.

### Transform
- Standardized column names.
- Converted order and shipping dates into date format.
- Created an Order Month column.
- Calculated Profit Margin.
- Checked for duplicate records and missing values.

### Load
- Created a SQL Server database named RetailSalesDB.
- Created the retail_sales table.
- Loaded 9,994 processed records into SQL Server.

## 7. SQL Analysis

Created SQL queries and views to analyze:

- Monthly Sales
- Top 10 Products by Sales
- Sales by Region
- Sales by Customer Segment
- Profit by Region

## 8. Power BI Dashboard

The dashboard includes:

- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Profit Margin
- Monthly Sales Trend
- Top 10 Products by Sales
- Sales by Customer Segment
- Sales by Region
- Profit by Region

## 9. Key Business Insights

- Total Sales: 2,297,200.86
- Total Profit: 286,397.02
- Total Orders: 5,009
- Total Customers: 793
- Overall Profit Margin: approximately 12.47%

The West region generated the highest sales and profit among the four regions.

The Consumer segment contributed the highest sales.

## 10. Project Structure

```text
retail-sales-etl/
│
├── config/
├── data/
│   ├── raw/
│   └── processed/
├── logs/
├── notebooks/
├── sql/
├── src/
│   ├── transform_data.py
│   ├── load_data_to_sql.py
│   └── validate_data.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 11. Project Outcome

Successfully built a local end-to-end retail sales ETL pipeline and developed a Power BI dashboard to analyze business performance.


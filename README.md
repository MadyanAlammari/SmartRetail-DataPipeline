# SmartRetail Data Pipeline

An end-to-end ETL (Extract, Transform, Load) pipeline built with Python to simulate a real-world retail data engineering workflow.

This project demonstrates how raw retail data is extracted, validated, transformed, and loaded into a relational SQLite database following data engineering best practices.

---

# Features

- Automatic CSV Extraction
- Data Validation
- Data Cleaning & Transformation
- SQLite Database Loading
- SQL Analysis Queries
- SQL Views
- Modular Project Structure

---

# Technologies

- Python
- Pandas
- NumPy
- Faker
- SQLite
- SQL

---

# Project Structure

```
SmartRetail-DataPipeline
│
├── dashboard
├── data
│   ├── raw
│   └── processed
├── database
│   └── smart_retail.db
├── sql
│   ├── queries.sql
│   └── views.sql
├── src
│   ├── config.py
│   ├── extract.py
│   ├── generate_data.py
│   ├── load.py
│   ├── transform.py
│   └── validate.py
├── main.py
├── requirements.txt
└── README.md
```

---

# ETL Workflow

```
Raw CSV Files
      │
      ▼
Extract
      │
      ▼
Validate
      │
      ▼
Transform
      │
      ▼
SQLite Database
      │
      ▼
SQL Views
```

---

# Data Pipeline

## Extract

Automatically reads all CSV files from the raw data folder.

## Validate

Checks:

- Missing values
- Dataset dimensions
- Data quality

## Transform

Performs:

- Duplicate removal
- Missing value handling
- Invalid quantity removal
- Data cleaning

## Load

Loads the processed datasets into SQLite.

---

# SQL

The project includes SQL scripts for:

- Total Customers
- Total Orders
- Total Revenue
- Top Selling Products
- Revenue by Category
- Monthly Revenue
- Top Customers
- Orders by City
- Return Analysis

---

# Dataset

Synthetic retail data generated using the Faker library.

Includes:

- Customers
- Products
- Orders
- Returns

---

# Future Improvements

- Azure Blob Storage
- Azure Data Factory
- Azure SQL Database
- Power BI Dashboard
- Automated Cloud ETL Pipeline

---

# Author

**Madyan Alammari**

Bachelor of Computer Science

King Abdulaziz University

First-Class Honors with Distinction

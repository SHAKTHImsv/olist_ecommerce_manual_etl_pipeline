# Olist Brazilian E-Commerce ETL Pipeline

An end-to-end **ETL (Extract, Transform, Load) Data Engineering Project** built using Python, Pandas, and PostgreSQL. This project processes real-world Brazilian e-commerce data, performs data cleaning and validation, and loads the transformed datasets into a relational database for further analysis.

## Project Overview

The objective of this project is to build a manual ETL pipeline that extracts raw e-commerce datasets, cleans and transforms the data using Python and Pandas, validates data quality, and loads the processed datasets into PostgreSQL.

The project uses the Brazilian E-Commerce Public Dataset by Olist, which contains information about customers, orders, products, sellers, payments, reviews, and geographical locations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | ETL development |
| Pandas | Data extraction, cleaning and transformation |
| PostgreSQL | Relational database storage |
| SQL | Database creation and data verification |
| SQLAlchemy | Python-to-PostgreSQL connection |
| Psycopg2 | PostgreSQL database driver |
| Git & GitHub | Version control |

## Dataset

**Source:** [Brazilian E-Commerce Public Dataset by Olist – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The project uses nine CSV datasets:

1. Customers
2. Geolocation
3. Order Items
4. Order Payments
5. Order Reviews
6. Orders
7. Products
8. Sellers
9. Product Category Translation

## ETL Architecture

```text
          RAW CSV DATASETS
                 |
                 v
          EXTRACTION
             Python
                 |
                 v
       DATA EXPLORATION
                 |
                 v
       DATA CLEANING
            Pandas
                 |
                 v
      DATA TRANSFORMATION
                 |
                 v
       DATA VALIDATION
      Referential Integrity
                 |
                 v
       PROCESSED CSV FILES
                 |
                 v
        LOAD INTO DATABASE
            SQLAlchemy
                 |
                 v
           POSTGRESQL
       9 Relational Tables
                 |
                 v
        SQL VERIFICATION
```

## Project Structure

```text
olist_etl_pipeline/
│
├── data/
│   ├── raw/
│   │   └── Original CSV datasets
│   │
│   └── processed/
│       ├── customers.csv
│       ├── geolocation.csv
│       ├── order_items.csv
│       ├── order_payments.csv
│       ├── order_reviews.csv
│       ├── orders.csv
│       ├── products.csv
│       ├── sellers.csv
│       └── product_category.csv
│
├── src/
│   ├── extract.py
│   ├── clean.py
│   ├── validate.py
│   ├── save_data.py
│   ├── create_tables.sql
│   └── load_postgres.py
│
├── requirements.txt
└── README.md
```

## ETL Implementation

### 1. Extraction

- Loaded nine CSV datasets using Pandas.
- Organized the extracted datasets using a Python dictionary.
- Inspected dataset dimensions, columns, data types, and missing values.

### 2. Data Cleaning and Transformation

Performed data cleaning and transformation operations, including:

- Checked and removed exact duplicate records where appropriate.
- Standardized ZIP code prefixes using string formatting.
- Converted date columns into datetime format.
- Aggregated geolocation records using ZIP code prefixes.
- Calculated average latitude and longitude for each ZIP code.
- Selected the most frequent city and state values.
- Checked invalid prices, freight values, and payment values.
- Preserved meaningful missing values instead of deleting valid records.

### 3. Data Validation

Performed data quality checks, including:

- Primary key uniqueness checks.
- Composite key validation.
- Missing value checks.
- Duplicate record checks.
- Referential integrity validation between related datasets.

Validated the following relationships:

- Orders → Customers
- Order Items → Orders
- Order Items → Products
- Order Items → Sellers
- Order Payments → Orders
- Order Reviews → Orders
- Products → Product Categories

**Data quality observation:** 13 products referenced two category names missing from the original translation table. Their original category names were preserved, and additional category records were prepared with null English translations.

### 4. Saving Processed Data

- Saved all nine cleaned datasets as separate CSV files.
- Stored the processed datasets in the `data/processed/` directory.
- Kept raw datasets separate from processed datasets.

### 5. PostgreSQL Integration

- Created the `olist_dw` database.
- Designed nine relational tables.
- Defined primary keys and foreign key constraints.
- Connected Python to PostgreSQL using SQLAlchemy and Psycopg2.
- Loaded processed CSV datasets in foreign-key dependency order.

### 6. SQL Verification

Verified database loading using:

- Table record counts.
- Table inspection.
- SELECT queries.
- INNER JOIN operations.

Example:

```sql
SELECT
    o.order_id,
    o.order_status,
    c.customer_city,
    c.customer_state
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
LIMIT 10;
```

## Dataset Summary

| Dataset | Processed Records |
|---|---:|
| Customers | 99,441 |
| Geolocation | 19,015 |
| Order Items | 112,650 |
| Order Payments | 103,886 |
| Order Reviews | 99,224 |
| Orders | 99,441 |
| Products | 32,951 |
| Sellers | 3,095 |
| Product Categories | 73 |

## Installation and Execution

### Prerequisites

- Python 3.x
- PostgreSQL
- pip
- Git

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd olist_etl_pipeline
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install pandas sqlalchemy psycopg2-binary
```

### 4. Run extraction and cleaning

```bash
cd src
python extract.py
python clean.py
```

### 5. Run data validation

```bash
python validate.py
```

### 6. Save processed datasets

```bash
python save_data.py
```

### 7. Create PostgreSQL database and tables

Create the database:

```sql
CREATE DATABASE olist_dw;
```

Connect to the database and execute the SQL statements in `create_tables.sql`.

### 8. Load datasets into PostgreSQL

Configure your PostgreSQL connection credentials in `load_postgres.py`, then run:

```bash
python load_postgres.py
```

### 9. Verify the database

Connect to PostgreSQL:

```bash
psql -U postgres -d olist_dw
```

Execute SQL queries to verify table counts and relationships.

## Key Learning Outcomes

Through this project, I gained practical experience in:

- Building a manual ETL pipeline using Python.
- Working with multiple real-world datasets.
- Data cleaning and transformation using Pandas.
- Data quality checks and referential integrity.
- Relational database design.
- PostgreSQL integration with Python.
- SQL queries and relational joins.
- Organizing an ETL project using modular Python scripts.

## Future Enhancements

The current implementation is a manual ETL pipeline. Future improvements will include:

- Docker containerization.
- Automated ETL workflow orchestration using Apache Airflow.
- Incremental data loading.
- Integration with APIs for new incoming data.
- Pipeline scheduling, logging, and error handling.
- Advanced SQL analytics and reporting.

## Author

**Shakthivishwa M.**

GitHub: [SHAKTHImsv](https://github.com/SHAKTHImsv)

---

**Project Status:** Manual ETL Pipeline Completed

*Built as a hands-on Data Engineering project to understand the complete ETL workflow using Python, Pandas, and PostgreSQL.*
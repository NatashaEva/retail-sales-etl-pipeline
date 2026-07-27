# 🛒 Retail Sales ETL Pipeline

![Python](https://img.shields.io/badge/Python-3.12-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![Docker](https://img.shields.io/badge/Docker-Container-blue)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-purple)

An end-to-end ETL (Extract, Transform, Load) pipeline built with **Python**, **PostgreSQL**, and **Docker** to process retail sales data. The pipeline performs data extraction, validation, transformation, logging, and loads the cleaned data into a PostgreSQL database.

---

# 📌 Project Overview

This project demonstrates a complete ETL workflow using a retail sales dataset.

The pipeline automatically:

- Extracts retail sales data from a CSV file
- Performs data quality validation
- Cleans and transforms the dataset
- Saves processed data
- Loads transformed data into PostgreSQL
- Generates data quality reports
- Logs every ETL process

This project was developed as a portfolio project for a **Data Engineer Internship**.

---

# 🛠 Tech Stack

- Python
- Pandas
- PostgreSQL
- Docker
- SQLAlchemy
- DBeaver
- Logging
- SQL

---

# 📂 Project Structure

```text
Retail-Sales-ETL/
│
├── data/
│   ├── raw/
│   │   └── retail_sales_dataset.csv
│   └── processed/
│       └── processed_sales.csv
│
├── logs/
│   └── etl.log
│
├── reports/
│   └── data_quality_report.txt
│
├── sql/
│   └── analysis.sql
│
├── src/
│   ├── extract.py
│   ├── validate.py
│   ├── transform.py
│   ├── load.py
│   ├── logger.py
│   └── main.py
│
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# 🏗 ETL Pipeline Architecture

```text
                   Retail Sales CSV
                          │
                          ▼
                  Extract Data
                          │
                          ▼
                Data Validation
                          │
                          ▼
               Data Transformation
                          │
             ┌────────────┴────────────┐
             │                         │
             ▼                         ▼
   processed_sales.csv         PostgreSQL Database
                                        │
                                        ▼
                                SQL Data Analysis
```

---

# ⚙️ Features

### ✅ Extract

- Reads retail sales dataset from CSV
- Displays dataset information

---

### ✅ Data Validation

Performs automatic validation including:

- Missing values
- Duplicate rows
- Duplicate Transaction ID
- Invalid Quantity
- Invalid Price
- Incorrect Total Amount

Validation results are saved into:

```
reports/data_quality_report.txt
```

---

### ✅ Data Transformation

The transformation process includes:

- Convert Date into datetime
- Create Year column
- Create Month column
- Create Month Name
- Create Quarter
- Create Day Name
- Calculate Total Amount

Processed dataset is saved into:

```
data/processed/processed_sales.csv
```

---

### ✅ Load

Loads transformed data into PostgreSQL using SQLAlchemy.

Database runs inside Docker.

---

### ✅ Logging

Every ETL activity is recorded inside

```
logs/etl.log
```

Example:

```text
INFO Extract started
INFO Validation completed
INFO Transformation completed
INFO 1000 rows loaded into PostgreSQL
```

---

# 🗄 Database

Database:

```
retail_db
```

Table:

```
sales
```

The table contains both original and transformed columns.

Example:

| Column |
|---------|
| Transaction ID |
| Date |
| Customer ID |
| Gender |
| Age |
| Product Category |
| Quantity |
| Price per Unit |
| Total Amount |
| Year |
| Month |
| Month_Name |
| Quarter |
| Day_Name |
| Calculated_Total |

---

# 📊 SQL Analysis

Example SQL queries:

### Total Revenue by Product Category

```sql
SELECT
    "Product Category",
    SUM("Total Amount") AS revenue
FROM sales
GROUP BY "Product Category"
ORDER BY revenue DESC;
```

---

### Revenue by Month

```sql
SELECT
    "Month_Name",
    SUM("Total Amount") AS revenue
FROM sales
GROUP BY "Month_Name";
```

---

### Average Transaction by Gender

```sql
SELECT
    "Gender",
    AVG("Total Amount") AS average_transaction
FROM sales
GROUP BY "Gender";
```

---

# 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/retail-sales-etl.git
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Start PostgreSQL

```bash
docker compose up -d
```

---

### Configure Environment

Create a `.env` file using `.env.example`.

Example:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=retail_db
DB_USER=postgres
DB_PASSWORD=your_password
```

---

### Run ETL Pipeline

```bash
python src/main.py
```

---

# 📈 Sample Output

```text
EXTRACT SUCCESS

Rows : 1000

Validation Complete

Transformation Complete

LOAD SUCCESS

Rows Loaded : 1000
```

# 📊 Dataset

Dataset used: 

**Retail Sales and Customer Demographics Dataset**

Source: https://www.kaggle.com/datasets/mohammadtalib786/retail-sales-dataset

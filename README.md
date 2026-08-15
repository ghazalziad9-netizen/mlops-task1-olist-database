# MLOps Training 2026/2027 — Task 1: Get the Data Into a Database

## Overview
This task loads the **Brazilian E-Commerce Public Dataset by Olist** (from Kaggle) into a local **PostgreSQL** database running inside **Docker**. The goal is to prepare the data for the upcoming ML problem: **predicting whether an order will be delivered late.**

## Dataset
- Source: [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- 9 CSV files covering orders, customers, products, sellers, payments, reviews, and geolocation
- ~100,000 orders from 2016–2018

## Tools Used
- **Docker Desktop** — to run PostgreSQL in an isolated container
- **PostgreSQL 18** — relational database
- **DBeaver** — GUI for connecting to and querying the database
- **Python** (pandas, SQLAlchemy, psycopg2) — to automate loading CSVs into the database

## Steps

### 1. Run PostgreSQL in Docker
```bash
docker run --name olist-postgres -e POSTGRES_PASSWORD=olist123 -e POSTGRES_DB=olist_db -p 5432:5432 -d postgres
```

### 2. Install Python dependencies
```bash
pip install pandas sqlalchemy psycopg2-binary
```

### 3. Load the CSV files into PostgreSQL
The script `load_olist_data.py` (included in this repo):
- Connects to the `olist_db` database
- Reads every CSV file in the dataset folder
- Creates one table per CSV file and loads the data into it

```bash
python load_olist_data.py
```

### 4. Tables created
| Table | Rows | Description |
|---|---|---|
| customers | 99,441 | Customer info and location |
| geolocation | 1,000,163 | Zip code to lat/lng mapping |
| orders | 99,441 | Order status and timestamps |
| order_items | 112,650 | Products/sellers per order |
| order_payments | 103,886 | Payment method and value |
| order_reviews | 99,224 | Customer reviews and scores |
| products | 32,951 | Product attributes |
| sellers | 3,095 | Seller info and location |
| product_category_name_translation | 71 | Category names (PT → EN) |

### 5. Verifying the setup
Connected via DBeaver and tested a simple query:
```sql
SELECT * FROM orders LIMIT 10;
```

Then tested a JOIN between two related tables (orders ↔ customers), joined on `customer_id`:
```sql
SELECT 
    o.order_id,
    o.order_status,
    c.customer_city,
    c.customer_state
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
LIMIT 10;
```
Both queries returned correct results, confirming the tables are properly loaded and related.

## Problem We're Solving
Using this data, the eventual goal is to build a model that predicts whether an order will be delivered **late** — based on features like order purchase date, estimated delivery date, seller location, customer location, product category, and shipping details.

## Files in this repo
- `load_olist_data.py` — Python script to load all CSVs into PostgreSQL
- `README.md` — this file

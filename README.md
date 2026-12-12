# Olist ETL Pipeline

A simple, modular **ETL (Extract → Transform → Load)** pipeline in Python that cleans and combines e-commerce data from the Olist dataset with Pandas and loads the result into **MySQL**.

## Features

- Separate modules for extract, transform and load
- Combines orders, order items and customers into one analysis-ready table
- Calculates order totals and delivery performance
- Loads into MySQL using SQLAlchemy and PyMySQL
- Logs each stage and any errors to `etl.log`
- Reads the database password from an environment variable

## Project Structure

```
.
├── data/
│   └── raw/            # Olist CSV files (not committed)
├── etl/
│   ├── extract.py      # Reads the CSV files
│   ├── transform.py    # Cleans and merges the data
│   └── load.py         # Writes the result to MySQL
├── main.py             # Runs the pipeline and handles logging
├── .gitignore
└── README.md
```

## How It Works

```
CSV files ──► Extract ──► Transform ──► Load ──► MySQL (olist_dw.clean_orders)
```

**1. Extract** reads three files:

- `olist_orders_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_customers_dataset.csv`

**2. Transform**

- Removes duplicate orders and customers
- Converts date columns to datetime
- Keeps only delivered orders
- Standardises city and state text
- Sums price and freight and counts items per order
- Merges orders, customers and order totals
- Drops rows with no delivery date or total price

**3. Load** writes the result to the `clean_orders` table. The table is replaced on each run.

### Added Columns

| Column | Description |
|---|---|
| `total_price` | Sum of item prices in the order |
| `total_freight` | Sum of freight charges in the order |
| `item_count` | Number of items in the order |
| `delivery_days` | Whole days from purchase to delivery |
| `is_late` | `1` if delivered after the estimated delivery timestamp, else `0` |

## Requirements

- Python 3.9+
- MySQL Server

```bash
pip install pandas sqlalchemy pymysql
```

## Setup

**1. Clone the repository**

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

**2. Add the data**

Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and place the three CSV files in `data/raw/`.

**3. Create the database**

```sql
CREATE DATABASE olist_dw;
```

**4. Set your MySQL password**

Windows (PowerShell):

```powershell
$env:MYSQL_PASSWORD="your_password"
```

macOS / Linux:

```bash
export MYSQL_PASSWORD="your_password"
```

The default user is `root` on `localhost:3306`. Edit `etl/load.py` if yours differs.

## Usage

```bash
python main.py
```

Example `etl.log` output (your row counts depend on the data used):

```
2026-12-10 12:28:26,381 - INFO - Extract started
2026-12-10 12:28:26,422 - INFO - Extracted: 2515 orders
2026-12-10 12:28:26,422 - INFO - Transform started
2026-12-10 12:28:26,486 - INFO - Transformed: 2285 rows
2026-12-10 12:28:26,486 - INFO - Load started
2026-12-10 12:28:27,304 - INFO - Load finished successfully
```

## Troubleshooting

| Error | Fix |
|---|---|
| `Pipeline failed: 'MYSQL_PASSWORD'` | Set the environment variable (step 4) |
| `Unknown database 'olist_dw'` | Create the database (step 3) |
| `Can't connect to MySQL server` | Start MySQL and check the host and port |

## Future Improvements

- Add a `requirements.txt`
- Add data-quality checks
- Add unit tests
- Schedule runs with Airflow, cron or Task Scheduler

## Tech Stack

Python · Pandas · SQLAlchemy · PyMySQL · MySQL
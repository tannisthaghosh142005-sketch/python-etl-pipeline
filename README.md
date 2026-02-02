# End-to-End Data Pipeline (ETL) using Python

## Overview
This project implements a production-style ETL (Extract, Transform, Load) pipeline using Python.  
It ingests real-world retail data from Kaggle, validates schema integrity, cleans and transforms raw records, loads trusted data into a relational database, and generates analytics and visual insights.

The pipeline mirrors how data engineering teams convert raw, unreliable data into analytics-ready datasets.

---

## Business Problem
Raw business data is often:
- Incomplete
- Inconsistent
- Filled with duplicates and invalid values

Using such data directly leads to incorrect reports and poor decisions.  
This project demonstrates how an ETL pipeline ensures **data quality, reliability, and traceability**.

---

## Architecture

Kaggle Dataset  
→ Ingestion  
→ Schema Validation  
→ Cleaning & Transformation  
→ SQLite Data Warehouse  
→ Analytics & Visualization  

---

## Tech Stack
- Python
- pandas (data processing)
- sqlite3 (lightweight data warehouse)
- matplotlib (visualization)
- pytest (data quality & unit tests)
- logging (pipeline observability)

---

## Dataset
- **Source:** Kaggle – Online Retail Dataset
- **Type:** Real transactional retail data
- **Challenges:**
  - Missing customer IDs
  - Negative quantities (returns)
  - Invalid prices
  - Duplicate records

This dataset was chosen to simulate **real-world production data issues**.

---

## Project Structure
python-etl-pipeline/
├── data/ # Raw input data
├── src/ # ETL, analytics, visualization code
├── db/ # SQLite data warehouse
├── logs/ # Pipeline execution logs
├── tests/ # Data quality & unit tests
├── requirements.txt
├── README.md


---

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
2. Run ETL pipeline
python src/main.py
3. Run analytics & visualizations
from src.visualize import (
    plot_monthly_revenue,
    plot_top_customers,
    plot_revenue_by_country
)

plot_monthly_revenue()
plot_top_customers()
plot_revenue_by_country()
4. Run tests
pytest
Output
Cleaned transactional data stored in SQLite

Monthly revenue trend

Top customers by revenue

Revenue distribution by country

Execution logs for debugging and monitoring

Testing & Data Quality
Schema validation tests

Invalid data filtering tests

Ensures no negative quantities or prices reach the warehouse

Future Improvements
Incremental data loads

Workflow orchestration (Airflow)

Cloud data warehouse (PostgreSQL / BigQuery)

Dockerized deployment

License
MIT


---

## 4️⃣ REQUIREMENTS FILE (VERY IMPORTANT)

Open `requirements.txt`  
It should contain **only**:

```txt
pandas
matplotlib
pytest




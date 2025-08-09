# 🛫 Flight Delay Prediction & Analysis

## Objective
Predict flight delays and analyze delay patterns using FAA data.

## Tools
- Python (Pandas, Scikit-learn)
- PostgreSQL
- Power BI

## Project Structure
- Clean & process FAA flight data
- Store in PostgreSQL
- Train delay prediction model
- Visualize with Power BI

## How to Run
1. Setup virtual environment
2. Clean data using `01_data_cleaning.ipynb`
3. Run SQL schema from `create_tables.sql`
4. Insert data with `db_insert.py`
5. Train model via `02_model_training.ipynb`
6. Explore dashboard in `PowerBI_Report.pbix`
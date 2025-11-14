# Synthetic E-Commerce Dataset

This project generates sample e-commerce data, ingests it into a SQLite database, and offers ready-made analytics queries.

## Folder Structure

```
cursor1/
├── data/                # CSV sources
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── payments.csv
├── ingest.py            # Loads CSVs into ecom.db (SQLite)
├── run_queries.py       # Runs example SQL queries and prints results
└── README.md
```

## Prerequisites

- Python 3.9+ with `pip`
- `pandas` installed (`pip install pandas`)

## Usage

1. **Install dependencies** (recommended virtual environment):
   ```bash
   pip install pandas
   ```
2. **Ingest CSVs into SQLite**:
   ```bash
   python ingest.py
   ```
   This creates/refreshes `ecom.db` in the project root.
3. **Run sample analytics queries**:
   ```bash
   python run_queries.py
   ```
   You will see:
   - Detailed order summary (all tables joined)
   - Revenue per order
   - Customer lifetime value
   - Order + payment status alignment

## Pushing to GitHub

1. Initialize git (if not already):
   ```bash
   git init
   git add .
   git commit -m "Initial commit: synthetic e-commerce dataset"
   ```
2. Create a new GitHub repository (through the GitHub UI or CLI).
3. Add the remote and push:
   ```bash
   git remote add origin https://github.com/<username>/<repo>.git
   git branch -M main
   git push -u origin main
   ```

After pushing, share your repo URL for collaboration or deployment.***


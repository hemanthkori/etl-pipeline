# Simple ETL Pipeline: Customer and Orders Data

This project demonstrates a basic **ETL pipeline** using Python. We generate synthetic customer and order datasets, merge them, clean the data, aggregate sales by region, and visualise the results. This provides a template for building more complex ETL processes.

## Tools & Libraries

- 🐍 Python (Pandas, NumPy)
- 📊 Matplotlib for visualisation

## Pipeline Steps

1. **Extract**: Load raw data from `customers.csv` and `orders.csv`.
2. **Transform**: Merge datasets on `customer_id`, handle missing values, and prepare for analysis.
3. **Load**: Aggregate total sales by region and save to `sales_by_region.csv`.
4. **Visualise**: Create a bar chart of total sales by region stored in `images/sales_by_region.png`.

## Usage

Run the analysis script:

```bash
python analysis.py
```

This will merge the data, generate an aggregated CSV, and plot total sales by region.

## Visualisation

![Sales by Region](images/sales_by_region.png)

## Insights

The bar chart reveals which regions generate the highest total sales in the synthetic dataset. This simple ETL pipeline can be extended to include more complex transformations and data sources.

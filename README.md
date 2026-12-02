# Cafe Sales: Data Cleaning Project

Cleaning a deliberately messy, artificially generated café sales dataset (10,000 rows)
with Python and SQL, then answering a few business questions with the cleaned data.

**Dataset:** [Cafe Sales - Dirty Data for Cleaning Training](https://www.kaggle.com/datasets/ahmedmohamed2003/cafe-sales-dirty-data-for-cleaning-training) on Kaggle (not included in this repo).

## Tools
Python (Pandas, NumPy, Matplotlib), SQL (SQLite)

## The problem
Every column contained blanks or placeholder text such as `ERROR` and `UNKNOWN`,
and all numeric and date columns were stored as text.

## What I did
1. Inspected the data and found 3,256 placeholder values (`ERROR`, `UNKNOWN`, empty).
2. Converted placeholders to real missing values and fixed data types.
3. Checked for duplicates: none (0 duplicate transaction IDs).
4. Checked that Quantity × Price = Total on complete rows: 0 inconsistencies.
5. Recovered missing numbers only where they could be calculated exactly from the
   other two values in the same row: 462 totals, 495 prices, 441 quantities.
6. Recovered 489 missing item names using price, only where a price belongs to a
   single item (1.0 Cookie, 1.5 Tea, 2.0 Coffee, 5.0 Salad).
7. Loaded the cleaned data into SQLite and wrote SQL queries for the analysis.

No values were invented.

## Data quality: before and after
| Column | Missing before | Missing after |
|---|---|---|
| Item | 9.7% | 4.8% |
| Quantity | 4.8% | 0.4% |
| Price Per Unit | 5.3% | 0.4% |
| Total Spent | 5.0% | 0.4% |
| Payment Method | 31.8% | 31.8% |
| Location | 39.6% | 39.6% |
| Transaction Date | 4.6% | 4.6% |

Payment method, location, and date cannot be reconstructed from other columns, so
they are left as Unknown or empty instead of being guessed.

## Findings
- Salad generates the most revenue, because it is the highest-priced item.
- Coffee has about as many orders as Salad but much less revenue.
- Revenue is split almost evenly between in-store and takeaway, and between the
  three payment methods.
- Monthly revenue is flat through 2023.

![Revenue by item](charts/revenue_by_item.png)
![Monthly revenue](charts/monthly_revenue.png)
![Data quality](charts/data_quality_before_after.png)

## Limitations
- The dataset is artificially generated, so patterns are weak and should not be
  read as real business insights.
- Location is unknown for about 40% of rows, so the in-store vs takeaway comparison
  uses only the known rows.
- Item recovery only worked for prices belonging to one item, so Cake, Juice,
  Sandwich, and Smoothie are slightly undercounted compared to the others.

## How to run
```bash
pip install pandas numpy matplotlib
# download the dataset from Kaggle into data/dirty_cafe_sales.csv
python clean_data.py
python make_report.py
python load_sql.py
python make_charts.py
```
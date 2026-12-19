# Practical 2: Data Cleaning and Manipulation using NumPy and Pandas

## Objective
To load a real-world dataset using Pandas, inspect its structure, clean missing and duplicate values, perform data manipulation, and compare NumPy vectorised operations with traditional Python loops.

## Technologies Used
- Python
- NumPy
- Pandas

## Dataset
Retail Sales Dataset (`sales.csv`)

The dataset contains:
- Order ID
- Product
- Category
- Quantity
- Price
- City

## Operations Performed

1. Loaded the CSV dataset into a Pandas DataFrame.
2. Inspected dataset structure using `info()` and `isnull()`.
3. Identified and removed duplicate records.
4. Handled missing values using `fillna()`.
5. Corrected data types.
6. Filtered electronics products.
7. Sorted records based on total sales.
8. Grouped data category-wise and calculated total sales.
9. Performed vectorised calculations using NumPy.
10. Compared NumPy results with Python loop calculations.

## How to Run

Install the required libraries:

```bash
pip install pandas numpy
```

Execute the program:

```bash
python main.py
```

## Output
The program generates `cleaned_sales.csv`, containing cleaned sales records and calculated total sales.

## Conclusion
Successfully performed data cleaning, manipulation, grouping, aggregation and numerical operations using NumPy and Pandas. Also verified that NumPy vectorised calculations produce results equivalent to Python loop calculations.
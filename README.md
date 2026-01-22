# Cafe Sales Data Cleaning Project

This repository contains a Python script that cleans a "dirty" dataset of cafe sales, preparing it for analysis.

## The Problem
The provided dataset contained numerous missing values marked as "UNKNOWN", "ERROR", or blank spaces in critical columns like Quantity, Price, Total Spent, and Location. This messy data prevents accurate business reporting.

## The Solution (clean_data.py)
A Python script using the **pandas** library was developed to systematically clean the data:

*   **Categorical Data:** Missing `Payment Method`, `Item`, and `Location` values were filled with "Missing" or "Unknown Item".
*   **Numerical Data:** Missing `Quantity` and `Price Per Unit` values were filled with the column's average (mean) value.
*   **Calculated Data:** The `Total Spent` column was entirely recalculated using the newly cleaned `Quantity * Price Per Unit` to ensure accuracy.
*   **Dates:** Rows with missing `Transaction Date` values were removed entirely.

## How to Run the Script
1. Clone this repository to your local machine.
2. Ensure you have Python installed.
3. Install required libraries: `pip install pandas openpyxl`
4. Run the script from your terminal: `python clean_data.py`

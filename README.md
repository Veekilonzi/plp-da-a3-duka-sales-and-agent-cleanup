# Duka Sales Analysis and Mobile Money Agent Data Cleaning

## Project Overview

This project contains two data analysis engagements completed using Python, Pandas and NumPy.

## Engagement 1: Duka Electronics Sales Analysis

The Duka Electronics dataset contains 1,000 sales orders across five branches.

### Executive Summary

- The dataset contained 1,000 orders across five branches.
- Nairobi recorded the highest branch revenue at KES 26,106,100.
- Laptops generated the highest product revenue of KES 41,535,000.
- Weekdays accounted for 723 orders, compared with 277 weekend orders.
- April was the best-performing month, generating KES 13,518,300.

### Outputs

- `duka_sales_exploration.ipynb` – sales analysis notebook.
- `excel/duka_branch_summary.xlsx` – Excel summaries and PivotTable.
- `outputs/premium_online_coast_capital.csv` – filtered premium online orders.

## Engagement 2: Mobile Money Agent Data Cleaning

This engagement focused on cleaning mobile money transaction records and joining agent information.

### Data Cleaning Summary

- Original transaction rows: 612
- Duplicate transactions removed: 12
- Cleaned transaction rows: 600
- Missing or invalid amounts imputed: 20
- Unknown agent references identified: 7
- Unusual transaction amounts flagged: 53

### Outputs

- `cleaning_pipeline.py` – reusable cleaning function.
- `agent_cleanup.ipynb` – cleaning and analysis notebook.
- `outputs/agent_transactions_clean.csv` – cleaned transaction dataset.

## Tools and Libraries

- Python
- Pandas
- NumPy
- OpenPyXL
- Jupyter Notebook

## How to Run the Project

1. Clone or download this repository.
2. Install the required libraries:

   `pip install -r requirements.txt`

3. Run the data generator:

   `python generate_data.py`

4. Open `duka_sales_exploration.ipynb` in Jupyter Notebook or VS Code.
5. Open `agent_cleanup.ipynb` and run the cells from top to bottom.

## Data Privacy

The project considers data quality, responsible handling of financial records and the Kenya Data Protection Act, 2019.

# plp-da-a3-duka-sales-and-agent-cleanup

Week 3 Data Analysis assignment: Duka sales exploration and mobile money agent data cleaning.

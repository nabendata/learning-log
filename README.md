# Data & AI — Learning Log

A practical learning repository documenting my six-month transition into data analytics and AI development. I am building on a mathematics background with hands-on Python, data analysis and business reporting exercises.

This repository contains learning exercises and evolving solutions, not production applications. The Python files have short exercise descriptions in comments so their objectives are easy to understand. Some early drafts are intentionally preserved to show progress.

## Featured projects

| Project | Skills | Source |
|---|---|---|
| Restaurant performance dashboard | Pandas aggregation, Matplotlib, business metrics and figure export | [Python script](miniproject_day12.py) |
| Solar energy performance | NumPy arrays, axis reductions, masking and broadcasting | [Python script](miniproject_day11_numpy.py) |
| Regional sales reporting | Joins, relationship validation, revenue and profit aggregation | [Python script](day09_project.py) |
| E-commerce data-quality pipeline | Deduplication, data validation, rejected records and CSV export | [Python script](day8_ecom.py) |
| Multidimensional sales reports | Pivot tables, crosstabs, reshaping and CSV reports | [Python script](day10_project.py) |

### Restaurant performance dashboard

![Four-chart restaurant performance dashboard](restaurant_dashboard.png)

A synthetic dataset of three branches over four weeks. The analysis compares weekly revenue and expenses, ranks branch profit, and explores waiting times and their relationship to order volume.

Analysis note: inspect scatter plots for outliers before interpreting correlation coefficients; a single unusual observation can substantially affect the result.

## Learning progression

| Session | Topics | Exercises and projects |
|---|---|---|
| Day 1 | Python lists, dictionaries, conditions, functions | [Statistics](exercice-1.py), [Orders](exercice-2.py), [FizzBuzz](exercice-3.py), [Discounts](exercice-4.py), [Sales validation](exercice-5.py) |
| Day 2 | Loops, filtering and aggregation | [Numbers](day2.py), [Sales](day2_ex1.py), [Pay](day2_ex2.py), [Payroll](day2_ex3.py), [Restaurant analyzer](restaurant_analyzer.py) |
| Day 3 | Dictionary operations and business analysis | [Products](day3_ex2.py), [Weekly sales](day3_ex3.py) |
| Day 4 | Reusable functions and CSV reporting | [Revenue analysis](day4.py), [Functions](day4-1.py), [Department report](day4_csv.py) |
| Day 5 | Data cleaning and exception handling | [Salary analysis](day5_review.py), [Cleaning](day5_cleaningdata.py), [Advanced cleaning draft](day5_advanced_cleaning.py) |
| Days 6–7 | Pandas fundamentals, missing values, duplicates | [Shipments](day6_pandas.py), [Solar installations](solar_installations_analysis.py), [Missing values](day07_cleaning.py), [Duplicates](day07_cleaning2.py), [Inventory](inventory.py), [Meter readings](meter_reading.py) |
| Day 8 | Grouped analysis and data-quality pipelines | [Travel bookings](travel_bookings.py), [Retail performance](retail_day8.py), [E-commerce pipeline](day8_ecom.py) |
| Day 9 | Joins and merge validation | [Inner/left](day09_joins.py), [Cardinality](day09_joins2.py), [Outer](day09_joins3.py), [Regional report](day09_project.py) |
| Day 10 | Reshaping and multidimensional reports | [Pivot](day10_pivot.py), [Pivot tables and crosstabs](day10_pivot_agg.py), [Melt](day10_melt.py), [Reporting project](day10_project.py) |
| Day 11 | NumPy fundamentals | [Arrays](day11_numpy.py), [Indexing and broadcasting](day11_numpy2.py), [Solar performance project](miniproject_day11_numpy.py) |
| Day 12 | Data visualization | [Line](day12_matplotlib.py), [Bar](day12_matplotlib2.py), [Histogram](day12_histogram.py), [Scatter](day12_scatter.py), [Subplots](day12_matplotlib3.py), [Dashboard](miniproject_day12.py) |
| Day 13 | Exploratory data analysis | In progress |

## Run the examples

Clone the repository and run the scripts from its root directory. Python 3 and the following libraries are used:

```bash
pip install pandas numpy matplotlib
python miniproject_day12.py
```

Some exercises read or write local CSV files. The dashboard script writes `restaurant_dashboard.png` and opens a Matplotlib figure. The datasets are small learning examples. Earlier exercises may contain unfinished or exploratory code.

## Next steps

Exploratory analysis, SQL and BI, data pipelines, APIs, cloud fundamentals, and practical AI automation and agent development.

[Learning log](LEARNING_LOG.md) · [Master roadmap](MASTER_ROADMAP%20%282%29.md)

Documentation has been assisted by an AI tutor; exercise solutions are preserved as learning work, including corrections and draft attempts.

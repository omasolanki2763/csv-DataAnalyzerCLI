# CSV Data Analyzer CLI

A command-line tool that analyzes any CSV file and produces descriptive statistics, frequency counts, missing value reports, and matplotlib charts — built with pure Python, no pandas.

## What It Does

For every column in the CSV:
- **Numeric columns:** computes mean, median, mode, and standard deviation
- **Categorical columns:** computes value frequency counts
- **All columns:** reports missing value count and percentage, saves a pie chart showing present vs missing

Saves three sets of charts as PNG files:
- `Missing/` — pie chart per column (present vs missing values)
- `Numerical/` — histogram per numeric column
- `Categorial/` — bar chart per categorical column

Writes a summary report to a `.txt` file.

## Usage

```bash
python main.py --file <path_to_csv> --output <path_to_report.txt>
```

**Example:**
```bash
python main.py --file Titanic-Dataset.csv --output report.txt
```

## Requirements

- Python 3.9+
- `matplotlib`

Install dependencies:
```bash
pip install matplotlib
```

## Project Structure

```
csv_DataAnalyzerCLI/
├── main.py          # Main CLI script
├── Missing/         # Generated: pie charts for missing values (gitignored)
├── Numerical/       # Generated: histograms for numeric columns (gitignored)
├── Categorial/      # Generated: bar charts for categorical columns (gitignored)
└── README.md
```

## Why No Pandas?

This project intentionally avoids pandas. Using only `csv`, `statistics`, `collections`, and `matplotlib` forces a clear understanding of what higher-level libraries actually abstract — data types, missing value handling, aggregation logic, and frequency counting all have to be thought through explicitly.

## Tested On

- Titanic Dataset (Kaggle)

## Version

v1.0 — Week 1 of 32-week ML/Data Engineering project roadmap.
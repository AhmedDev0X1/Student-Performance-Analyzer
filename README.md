# Student Performance Analyzer

This is a small Python program that takes student grades from a CSV file and turns them into a report and a few charts.

## What it does

First it checks the data in the file. Then it works out each student's average, marks who passed and who failed, and finds the top student. It also shows some overall numbers for the class.

The results are saved as a CSV file in `output/`, and the charts go in `charts/`.

I used Pandas to handle the data and Matplotlib for the charts.

## Running it

You'll need Python and two libraries:

```
pip install pandas matplotlib
```

Put your data in `data/students.csv`, then run:

```
python main.py
```

## Files

```
Student-Performance-Analyzer/
├── charts/         # generated charts
├── data/
│   └── students.csv
├── output/         # generated report
├── main.py
└── README.md
```
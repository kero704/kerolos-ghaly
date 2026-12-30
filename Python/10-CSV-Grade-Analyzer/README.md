# CSV Grade Analyzer

Reads student grades from a CSV file and calculates summary statistics.

## Run
```bash
python main.py
```
Use the included `grades.csv` sample or provide another CSV path. Required columns: `student,grade`.

## Features
- Average and median
- Highest and lowest grade
- Per-student results
- Skips invalid rows and grades outside 0–100

## Concepts
CSV parsing, `statistics`, pathlib, validation, and error handling.

import csv
from pathlib import Path
import statistics

SAMPLE = Path(__file__).with_name("grades.csv")

def read_grades(path: Path):
    records = []
    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                grade = float(row["grade"])
                if 0 <= grade <= 100: records.append((row["student"].strip(), grade))
            except (KeyError, ValueError):
                continue
    return records

def main():
    path = Path(input(f"CSV path [{SAMPLE}]: ").strip() or SAMPLE)
    try:
        records = read_grades(path)
        if not records:
            print("No valid grade rows found. Expected columns: student,grade"); return
        scores = [grade for _, grade in records]
        print(f"Students: {len(scores)}")
        print(f"Average: {statistics.mean(scores):.2f}")
        print(f"Median: {statistics.median(scores):.2f}")
        print(f"Highest: {max(scores):.2f}")
        print(f"Lowest: {min(scores):.2f}")
        print("\nResults:")
        for name, grade in records: print(f"{name}: {grade:.1f}")
    except OSError as error:
        print("Could not open CSV:", error)

if __name__ == "__main__": main()

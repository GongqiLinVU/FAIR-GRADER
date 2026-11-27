"""Independent workbook-level check using openpyxl and Python arithmetic."""
import csv
import sys
from openpyxl import load_workbook

book = load_workbook(sys.argv[1], read_only=True, data_only=True)
assert book.sheetnames == ["Sheet1"]
header, *rows = book.active.values
assert len(rows) == 140 and len(header) == 6
with open(sys.argv[2]) as stream:
    for result in csv.DictReader(stream):
        index = header.index(result["method"])
        residuals = [r[index] - r[2] for r in rows]
        assert sum(e*e for e in residuals) == int(result["sse"])
        assert residuals.count(0) == int(result["exact"])
        assert abs(float(result["mse"]) - sum(e*e for e in residuals)/140) < 1e-12
print("Verified all four recalculated MSEs and exact-match counts.")

"""Refuse to pass while any cell the checker must fill is blank, or a prediction isn't get / unsure / miss.
Run: python3 check_table.py <filled csv>"""
import csv, sys
bad = []
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")):
    for c in ["where_in_transcript", "prompt_line_asking", "pulls_against", "prediction", "why"]:
        if not r[c].strip():
            bad.append(f"{r['id']}: {c} is blank")
    if r["prediction"].strip().lower() not in ("get", "unsure", "miss"):
        bad.append(f"{r['id']}: prediction must be get, unsure or miss")
print("\n".join(bad) if bad else "PASS: no blank cells")
sys.exit(1 if bad else 0)

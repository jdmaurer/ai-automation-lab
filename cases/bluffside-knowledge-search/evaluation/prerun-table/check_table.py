# Refuses to call the pre-run check done while any judgment cell is blank.
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
need = ['section_with_it', 'instruction_asking', 'pulls_against', 'prediction', 'why']
blank = [(r['case_id'], r['row'], c) for r in rows for c in need if not (r.get(c) or '').strip()]
bad = [(r['case_id'], r['row']) for r in rows if (r.get('prediction') or '').strip() not in ('pass', 'miss', 'unsure')]
print(f"{len(rows)} rows; {len(blank)} blank cells; {len(bad)} bad predictions")
for b in blank[:10]: print('BLANK', *b)
sys.exit(1 if blank or bad or len(rows) != 194 else 0)

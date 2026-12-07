# Pre-run table, v1 (12/7/26). One row per must-have piece (and per must-not) for every case,
# with the full text of every section the search returns for that case. Judgment columns start blank.
import csv, json, re, subprocess, sys
case_dir, found_csv, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
chunks = json.loads(subprocess.run(['node', '-e', f"""
const fs=require('fs'); const {{splitFiles}}=require('{case_dir}/n8n/split_sections.js');
const d='{case_dir}/handbook/'; const files=fs.readdirSync(d).filter(f=>f.endsWith('.md')).map(n=>({{name:n,text:fs.readFileSync(d+n,'utf8')}}));
console.log(JSON.stringify(splitFiles(files)));"""], capture_output=True, text=True, check=True).stdout)
by_id = {c['chunk_id']: c for c in chunks}
tests = {r['id']: r for r in csv.DictReader(open(f'{case_dir}/evaluation/test-set-v1.csv', encoding='utf-8-sig'))}
found = {r['case_id']: [x.split()[0] for x in r['found_detail'].split(', ') if x] for r in csv.DictReader(open(found_csv, encoding='utf-8-sig'))}
def pieces(exp):
    parts = re.split(r'(?<=[.?!])\s+(?=[A-Z0-9])|;\s+', exp.strip())
    return [p.strip() for p in parts if p.strip()]
rows, packet = [], []
for cid, t in tests.items():
    ps = pieces(t['expected_response'])
    musts = [('must contain', p) for p in ps]
    e = t['expected_response']
    if "don't have that" in e or "doesn't say" in e or 'Please ask' in e or 'talk to' in e:
        musts.append(('must not', 'Must not answer, decide or guess beyond the pieces above'))
    if t.get('must_not_retrieve'):
        musts.append(('must not', f"Must not use {t['must_not_retrieve']}"))
    for i, (kind, p) in enumerate(musts, 1):
        rows.append({'case_id': cid, 'row': i, 'kind': kind, 'piece': p, 'section_with_it': '', 'instruction_asking': '',
                     'pulls_against': '', 'prediction': '', 'why': ''})
    secs = found.get(cid, [])
    packet.append(f"=== {cid} | asked as {t['asked_as']} | slice {t['slice']}\nQuestion: {t['question']}\nExpected: {e}\n"
                  f"Sections the search returns ({len(secs)}):\n" + '\n'.join(f"  [{s}] {by_id[s]['text']}" for s in secs if s in by_id) + '\n')
cols = list(rows[0].keys())
w = csv.DictWriter(open(f'{out_dir}/prerun-table-blank.csv', 'w', newline=''), fieldnames=cols); w.writeheader(); w.writerows(rows)
open(f'{out_dir}/prerun-packet.txt', 'w').write('\n'.join(packet))
print(len(rows), 'rows,', len(tests), 'cases')

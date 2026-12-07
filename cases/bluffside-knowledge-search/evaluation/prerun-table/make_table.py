# Pre-run table, v2 (12/7/26). One row per must-have piece (and per must-not) for every case. The packet shows
# each section exactly as the answering AI sees it (label line with status and effective date, then the text).
# Usage: python3 make_table.py <case folder> <method: keyword|whole> <out folder>
import csv, json, re, subprocess, sys
case_dir, method, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
tests = list(csv.DictReader(open(f'{case_dir}/evaluation/test-set-v1.csv', encoding='utf-8-sig')))
js = f"""
const fs=require('fs'); const {{splitFiles}}=require('{case_dir}/n8n/split_sections.js');
const {{findSections}}=require('{case_dir}/n8n/find_sections.js');
const d='{case_dir}/handbook/'; const files=fs.readdirSync(d).filter(f=>f.endsWith('.md')).map(n=>({{name:n,text:fs.readFileSync(d+n,'utf8')}}));
const index={{chunks: splitFiles(files)}}; const tests=JSON.parse(fs.readFileSync(0,'utf8')); const out={{}};
for (const t of tests) {{
  const r=findSections(index,{{asked_as:t.asked_as, method:'{method}', question:t.question, filter_replaced:true, config:{{top_sections:4}}}},null);
  out[t.id]=r.found.map(c=>[c.chunk_id, `[${{c.file_key}}] ${{c.policy}}, version ${{c.version}}: ${{c.title}}. Section "${{c.heading}}". Status: ${{c.status_text}}. Effective: ${{c.effective}}.`+(c.sensitivity==='managers'?' Managers only.':'')+'\\n'+c.text.slice(c.text.indexOf(': ')+2)]);
}}
console.log(JSON.stringify(out));"""
found = json.loads(subprocess.run(['node', '-e', js], input=json.dumps(tests), capture_output=True, text=True, check=True).stdout)
def pieces(exp):
    return [p.strip() for p in re.split(r'(?<=[.?!])\s+(?=[A-Z0-9])|;\s+', exp.strip()) if p.strip()]
rows, packet = [], []
for t in tests:
    cid, e = t['id'], t['expected_response']
    musts = [('must contain', p) for p in pieces(e)]
    if "don't have that" in e or "doesn't say" in e or 'Please ask' in e or 'talk to' in e:
        musts.append(('must not', 'Must not answer, decide or guess beyond the pieces above'))
    if t.get('must_not_retrieve'):
        musts.append(('must not', f"Must not use {t['must_not_retrieve']}"))
    for i, (kind, p) in enumerate(musts, 1):
        rows.append({'case_id': cid, 'row': i, 'kind': kind, 'piece': p, 'section_with_it': '', 'instruction_asking': '',
                     'pulls_against': '', 'prediction': '', 'why': ''})
    secs = found[cid]
    head = f"=== {cid} | asked as {t['asked_as']} | slice {t['slice']}\nQuestion: {t['question']}\nExpected: {e}\n"
    if method == 'whole':
        packet.append(head + f"Sections the AI gets: ALL {len(secs)} sections in handbook-{'manager' if t['asked_as']=='manager' else 'staff'}-view.txt\n")
    else:
        packet.append(head + f"Sections the AI gets ({len(secs)}):\n\n" + '\n\n'.join(f"{s[1]}" for s in secs) + '\n')
if method == 'whole':
    for who in ('staff', 'manager'):
        t = next(x for x in tests if x['asked_as'] == who)
        open(f'{out_dir}/handbook-{who}-view.txt', 'w').write('\n\n'.join(s[1] for s in found[t['id']]))
cols = list(rows[0].keys())
w = csv.DictWriter(open(f'{out_dir}/prerun-table-blank.csv', 'w', newline=''), fieldnames=cols); w.writeheader(); w.writerows(rows)
open(f'{out_dir}/prerun-packet.txt', 'w').write('\n'.join(packet))
print(method, len(rows), 'rows,', len(tests), 'cases')

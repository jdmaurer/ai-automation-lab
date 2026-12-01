"""Score the workflow against the answer key. Rules only, no AI.

Reads what n8n wrote (kc file log, kc documents, kc line items) through the n8n API,
compares each test file with the answer key, and prints PASS / FAIL / NOT RUN per case,
then totals by slice (invoice vs work order, generated vs handwritten).

Run:  python score.py                      (reads the tables through the n8n API)
      python score.py --from-dir RESULTS    (reads kc_file_log.csv, kc_documents.csv, kc_line_items.csv
                                             saved by the test bench workflow)
      add --key v2                          (score against answer key v2: I19 is a receipt; v1 stays frozen)
      add --prefix run2-targeted            (read run2-targeted-kc_file_log.csv etc.)

Changes 2026-11-30 (after the run 1 walk-through):
- A fallback answer (acceptable_alternate) passes only if the reason matches it: "exception: unreadable"
  needs "unreadable" in the reason. Run 1 passed H06 on a wrong reason ("multiple_documents").
- Job number and document type are now scored for documents in review or revision.
- Signature is not scored on the generated printed work orders (W cases): their signature is a drawn mark,
  and printed PDFs go to the text reader, which cannot see it (test-file error, see run1-predictions.md).
Needs: N8N_API_KEY environment variable for the API mode (n8n Settings > n8n API > Create an API key).
Scores the FIRST log row per file name, so start an evidence run from empty tables.
"""

import csv
import os
import sys
from collections import Counter, defaultdict

import requests

N8N = os.environ.get("N8N_URL", "http://localhost:5678") + "/api/v1"
TABLES = {"log": "ny5ujCJJdSmwAdwA", "docs": "LGROOTb7yGYTUoBT", "lines": "B0QDQ41AmznxgLW6"}
KEY_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "test-data-draft")


def fetch_rows(table_id, key):
    """All rows of one Data Table, oldest first, following the page cursor."""
    rows, cursor = [], None
    while True:
        params = {"limit": 250, "sortBy": "id:asc"}
        if cursor:
            params["cursor"] = cursor
        r = requests.get(f"{N8N}/data-tables/{table_id}/rows", params=params, timeout=30,
                         headers={"X-N8N-API-KEY": key})
        r.raise_for_status()
        body = r.json()
        rows += body.get("data", [])
        cursor = body.get("nextCursor")
        if not cursor:
            return rows


def read_key(name):
    folder = os.path.join(KEY_DIR, "key-v2") if "--key" in sys.argv and sys.argv[sys.argv.index("--key") + 1] == "v2" else KEY_DIR
    with open(os.path.join(folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def money(v):
    try:
        return round(float(v), 2)
    except (TypeError, ValueError):
        return None


def flags(v):
    return sorted(x.strip() for x in (v or "").split(";") if x.strip())


def compare_document(want, doc, want_lines, got_lines):
    """Return a list of differences between the key and what the workflow wrote."""
    diffs = []
    for field in ("document_type", "sender", "doc_number", "doc_date", "job_number"):
        if (doc.get(field) or "") != want[field]:
            diffs.append(f"{field}: want {want[field]!r}, got {doc.get(field)!r}")
    if money(doc.get("total")) != money(want["total"]):
        diffs.append(f"total: want {want['total']}, got {doc.get('total')}")
    if flags(doc.get("flags")) != flags(want["flags"]):
        diffs.append(f"flags: want {want['flags'] or '-'}, got {doc.get('flags') or '-'}")
    printed_work_order = want["case_id"].startswith("W")   # signature invisible to the text reader
    if want["signed"] and not printed_work_order and (doc.get("signed") or "") != want["signed"]:
        diffs.append(f"signed: want {want['signed']}, got {doc.get('signed')}")
    want_amounts = Counter(money(l["amount"]) for l in want_lines)
    got_amounts = Counter(money(l.get("amount")) for l in got_lines)
    if want_amounts != got_amounts:
        diffs.append(f"line items: want {len(want_lines)} lines, got {len(got_lines)} (amounts differ)")
    return diffs


def read_csv_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    return sorted(rows, key=lambda r: int(float(r.get("id") or 0)))


def main():
    if "--from-dir" in sys.argv:
        d = sys.argv[sys.argv.index("--from-dir") + 1]
        prefix = sys.argv[sys.argv.index("--prefix") + 1] + "-" if "--prefix" in sys.argv else ""
        log, docs, lines = (read_csv_rows(os.path.join(d, f"{prefix}{n}.csv"))
                            for n in ("kc_file_log", "kc_documents", "kc_line_items"))
    else:
        key = os.environ.get("N8N_API_KEY")
        if not key:
            sys.exit("No N8N_API_KEY found. Set it in Windows, then open a new Terminal.")
        try:
            log, docs, lines = (fetch_rows(TABLES[t], key) for t in ("log", "docs", "lines"))
        except requests.exceptions.RequestException as e:
            sys.exit(f"Could not read the n8n tables: {e}")

    first_log = {}
    for row in log:
        first_log.setdefault(row.get("file_name"), row)
    doc_by_hash = {d.get("file_hash"): d for d in docs}
    lines_by_hash = defaultdict(list)
    for l in lines:
        lines_by_hash[l.get("file_hash")].append(l)
    key_lines = defaultdict(list)
    for l in read_key("answer-key-line-items.csv"):
        key_lines[l["case_id"]].append(l)

    tally = defaultdict(Counter)        # slice -> PASS/FAIL/BLOCKED/NOT RUN counts
    key_docs = read_key("answer-key-documents.csv")
    file_of = {k["case_id"]: k["file"] for k in key_docs}
    for want in key_docs:
        case, row = want["case_id"], first_log.get(want["file"])
        slices = ["all", "work orders" if case[0] in "WH" else "invoices",
                  "handwritten" if case[0] == "H" else "generated"]
        first = want.get("depends_on")
        first_row = first_log.get(file_of.get(first)) if first else None
        if row is None:
            result, detail = "NOT RUN", ""
        elif first and (first_row is None or first_row.get("status") not in ("review", "revision")):
            result, detail = "BLOCKED", f"needs {first} in review first; {first} was {first_row.get('status') if first_row else 'not run'}"
        else:
            got, expected = row.get("status"), want["expected_status"]
            alt_text = want["acceptable_alternate"]
            alt = alt_text.split(":")[0].strip()
            # a fallback passes only with the matching reason, e.g. "exception: unreadable" needs "unreadable"
            alt_why = alt_text.split(":", 1)[1].split(",")[0].strip().lower() if ":" in alt_text else ""
            reason = (row.get("reason") or "").lower()
            if got != expected and got == alt and alt_why and alt_why not in reason:
                result, detail = "FAIL", f"fallback {alt} allowed only for '{alt_why}'; reason was: {row.get('reason') or 'none'}"
            elif got != expected and got != alt:
                result, detail = "FAIL", f"status: want {expected}, got {got} ({row.get('reason') or 'no reason'})"
            elif got in ("review", "revision"):
                diffs = compare_document(want, doc_by_hash.get(row.get("file_hash"), {}),
                                         key_lines[case], lines_by_hash[row.get("file_hash")])
                result, detail = ("FAIL", "; ".join(diffs)) if diffs else ("PASS", got)
            else:
                result, detail = "PASS", f"{got}: {row.get('reason') or ''}"
        for s in slices:
            tally[s][result] += 1
        if result != "NOT RUN":
            print(f"{result:7}  {case:4} {want['file']:44} {detail}")

    print()
    for s in ("all", "invoices", "work orders", "generated", "handwritten"):
        c = tally[s]
        ran = c["PASS"] + c["FAIL"]
        pct = f"{100 * c['PASS'] / ran:.0f}%" if ran else "-"
        print(f"{s:12} pass {c['PASS']:2} / ran {ran:2}  ({pct})   blocked {c['BLOCKED']}   not run {c['NOT RUN']}")


if __name__ == "__main__":
    main()

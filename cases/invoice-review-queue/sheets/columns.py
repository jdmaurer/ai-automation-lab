"""Columns of the Kettle Creek review sheet (Google Sheets), Week 9 Block B item 3, 2026-12-04.
The workflow only ever APPENDS rows. The last two document columns are left blank for the
person who checks each row (Josh's call, Dec 4: approval recorded where the office works)."""
DOC_COLS = ["received_at", "document_type", "sender", "doc_number", "doc_date", "job_number", "customer",
            "technician", "subtotal", "tax", "total", "signed", "flags", "status", "reason", "version",
            "file_name", "doc_key", "correlation_id", "approved_by", "approved_on"]
APPROVAL = ["approved_by", "approved_on"]          # filled in by a person, never by the workflow
LINE_COLS = ["doc_key", "line_no", "item_type", "description", "qty", "unit_price", "amount",
             "technician", "hours", "job_number"]

# v0.6 (Dec 4): the problem pile. Every file whose status is "exception" gets one row here, so the
# person who works the sheet sees it. The last two columns are filled in by that person when it's dealt with.
EXC_COLS = ["received_at", "file_name", "reason", "document_type", "sender", "doc_number", "correlation_id",
            "handled_by", "handled_on"]
HANDLED = ["handled_by", "handled_on"]
EXC_TAB_ID = 777000001   # sheetId chosen when the tab was added

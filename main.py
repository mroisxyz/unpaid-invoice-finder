import os

ENTRY = """FORMULA (Google Sheets, paste in F2):
=FILTER(A2:A200, ISNA(MATCH(A2:A200, D2:D200, 0)), A2:A200<>"")

EXAMPLE
A (invoices)  D (paid)
INV-101       INV-101
INV-102       INV-103
INV-103
INV-105
F2 spills: INV-102, INV-105

WHEN TO USE: month-end reconciliation - paste the ledger in A and the bank's payments in D, and every invoice that never got paid lists itself, instead of eyeballing 400 rows.

ERROR CHECKLIST
- Equal, aligned ranges: A2:A200 beside D2:D200. Start D at D1 and every match shifts.
- Text vs numbers: bank "102" vs ledger 102 never match - wrap both in TEXT(...,"0") or VALUE().
- Blank rows: remove A2:A200<>"" and the empty tail floods the result.
- Trailing spaces: a pasted ID with a space breaks MATCH - TRIM both ranges."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
if not 1 <= len(ENTRY) <= 1000:
    raise SystemExit("entry is %d chars, the gate allows 1 to 1000" % len(ENTRY))
with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
    handle.write(ENTRY)
print("wrote %d chars to %s" % (len(ENTRY), out_path))

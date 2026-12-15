import os

ENTRY = """Reconcile 500 invoices vs bank payments (Google Sheets)

Paste in C2; fills C2:C501. A=invoice ID, B=billed, D=paid ID, E=paid amount.

=MAP(A2:A501,B2:B501,LAMBDA(id,billed,IF(id="","",LET(diff,ROUND(billed-SUMIF($D$2:$D$501,id,$E$2:$E$501),2),IF(diff=0,"✓ paid in full","⚠ diff "&diff)))))

Example (A | B | D | E -> C)
INV-01 | 150000 | INV-01 | 100000 -> ✓ paid in full
INV-02 | 200000 | INV-01 | 50000 -> ⚠ diff 25000
INV-03 | 75000 | INV-02 | 175000 -> ⚠ diff 75000

Use it when: month-end matching means hunting invoices in the bank list and adding part-payments by hand — this flags unpaid, part-paid, overpaid.

Error checklist
□ diff = full billed: ID mismatch/trailing space in D — match A and D.
□ Payment ignored: E stored as text — reformat as numbers (SUMIF skips text).
□ Negative diff or false ✓: overpaid, or B blank/wrong — check B.
□ Invoice twice in A: each row tests full B against all payments — one row each.
□ #REF!: clear C3:C501. Past row 501: extend all four ranges."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

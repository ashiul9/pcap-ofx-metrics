import sys
added = 0
for line in sys.stdin:
    if line.startswith("+<TRNAMT>"):
        added += 1
        sys.stdout.write(f"ofx_diff_txn_total {added}\n")
        sys.stdout.flush()
if added == 0:
    sys.stdout.write("ofx_diff_txn_total 0\n")
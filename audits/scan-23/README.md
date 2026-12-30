# Scan 23, 30 December 2026: PASS, 7 of 7 items
The signed verdict, report and protocol of Grokbot, an external AI auditor commissioned by us, for the public-evidence scope of CAIN-42. What the PASS covers and what it does not: [main README](../../README.md#external-ai-audit-scan-23-30-december-2026).

Check the signatures yourself:

    for f in SCAN23_VERDICT.json SCAN23_FORENSIC_AUDIT_REPORT.md SCAN23_PROTOCOL.md; do
      openssl pkeyutl -verify -pubin -inkey auditor_scan23_ed25519.pub -rawin -in $f -sigfile $f.sig
    done

A valid signature shows that the holder of this key signed the file and that it was not changed. We received the key together with the files. The logs in the auditor's archive are not here.

# File Upload Security Assessment Lab — Assessment Report

**Scope:** Synthetic local evidence only.
**Cases:** 4 | **Control checks:** 20
**Evidence SHA-256:** `538d663594225e1b5fca6427395a41391cf7ee1bd09883b7fdab15f1d2db3dbd`

## Status summary

| Status | Checks |
|---|---:|
| PASS | 7 |
| OPEN | 5 |
| REMEDIATED | 7 |
| REGRESSION | 1 |

## Active risk

| Severity | Active findings |
|---|---:|
| High | 5 |
| Medium | 1 |
| Low | 0 |

## Finding register

| ID | Component | Risk | Baseline | Retest | Status |
|---|---|---|---|---|---|
| CASE-001:UPL-01 | document-upload | High | FAIL | PASS | REMEDIATED |
| CASE-001:UPL-02 | document-upload | High | FAIL | PASS | REMEDIATED |
| CASE-001:UPL-03 | document-upload | High | FAIL | PASS | REMEDIATED |
| CASE-001:UPL-04 | document-upload | High | FAIL | PASS | REMEDIATED |
| CASE-001:UPL-05 | document-upload | Medium | PASS | PASS | PASS |
| CASE-002:UPL-01 | avatar-upload | High | FAIL | PASS | REMEDIATED |
| CASE-002:UPL-02 | avatar-upload | High | FAIL | PASS | REMEDIATED |
| CASE-002:UPL-03 | avatar-upload | High | FAIL | PASS | REMEDIATED |
| CASE-002:UPL-04 | avatar-upload | High | FAIL | FAIL | OPEN |
| CASE-002:UPL-05 | avatar-upload | Medium | PASS | PASS | PASS |
| CASE-003:UPL-01 | attachment-upload | High | PASS | PASS | PASS |
| CASE-003:UPL-02 | attachment-upload | High | PASS | PASS | PASS |
| CASE-003:UPL-03 | attachment-upload | High | PASS | PASS | PASS |
| CASE-003:UPL-04 | attachment-upload | High | PASS | PASS | PASS |
| CASE-003:UPL-05 | attachment-upload | Medium | PASS | FAIL | REGRESSION |
| CASE-004:UPL-01 | document-upload | High | FAIL | NOT_PROVIDED | OPEN |
| CASE-004:UPL-02 | document-upload | High | FAIL | NOT_PROVIDED | OPEN |
| CASE-004:UPL-03 | document-upload | High | FAIL | NOT_PROVIDED | OPEN |
| CASE-004:UPL-04 | document-upload | High | FAIL | NOT_PROVIDED | OPEN |
| CASE-004:UPL-05 | document-upload | Medium | PASS | NOT_PROVIDED | PASS |

## Remediation and retesting

### CASE-001:UPL-01 — File acceptance policy
- **Impact:** Acceptance of policy-violating content can expose application and storage components.
- **Remediation:** Reject invalid type, size or content evidence at the application boundary.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `170628b2768d771fc3421c0077701fd02109f4aaaa02c60458d4d55794a4c749`

### CASE-001:UPL-02 — Content inspection
- **Impact:** Trusting superficial metadata may permit unexpected or harmful content.
- **Remediation:** Independently inspect accepted content and reject mismatches.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `170628b2768d771fc3421c0077701fd02109f4aaaa02c60458d4d55794a4c749`

### CASE-001:UPL-03 — Quarantine control
- **Impact:** Unreviewed uploads may become available before required safety checks finish.
- **Remediation:** Enforce a quarantine and explicit release gate where policy requires it.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `170628b2768d771fc3421c0077701fd02109f4aaaa02c60458d4d55794a4c749`

### CASE-001:UPL-04 — Storage isolation
- **Impact:** Unsafe placement of uploaded files can expose the application to unexpected content handling.
- **Remediation:** Keep uploads outside executable/public application paths and access them through controlled handlers.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `170628b2768d771fc3421c0077701fd02109f4aaaa02c60458d4d55794a4c749`

### CASE-002:UPL-01 — File acceptance policy
- **Impact:** Acceptance of policy-violating content can expose application and storage components.
- **Remediation:** Reject invalid type, size or content evidence at the application boundary.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `a398c62787c2eae5e859e1e6953e933dfaabae6dde73dacb8425080bc6900a07`

### CASE-002:UPL-02 — Content inspection
- **Impact:** Trusting superficial metadata may permit unexpected or harmful content.
- **Remediation:** Independently inspect accepted content and reject mismatches.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `a398c62787c2eae5e859e1e6953e933dfaabae6dde73dacb8425080bc6900a07`

### CASE-002:UPL-03 — Quarantine control
- **Impact:** Unreviewed uploads may become available before required safety checks finish.
- **Remediation:** Enforce a quarantine and explicit release gate where policy requires it.
- **Status:** REMEDIATED
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `a398c62787c2eae5e859e1e6953e933dfaabae6dde73dacb8425080bc6900a07`

### CASE-002:UPL-04 — Storage isolation
- **Impact:** Unsafe placement of uploaded files can expose the application to unexpected content handling.
- **Remediation:** Keep uploads outside executable/public application paths and access them through controlled handlers.
- **Status:** OPEN
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `a398c62787c2eae5e859e1e6953e933dfaabae6dde73dacb8425080bc6900a07`

### CASE-003:UPL-05 — Download authorization
- **Impact:** Unauthenticated or unauthorized retrieval may expose uploaded documents.
- **Remediation:** Check authorization for each stored object before download.
- **Status:** REGRESSION
- **Baseline evidence digest:** `170628b2768d771fc3421c0077701fd02109f4aaaa02c60458d4d55794a4c749`
- **Retest evidence digest:** `d2b6636677ee53e50497ff3549dc79f924bb9a82dc326bea7104b1043260f87a`

### CASE-004:UPL-01 — File acceptance policy
- **Impact:** Acceptance of policy-violating content can expose application and storage components.
- **Remediation:** Reject invalid type, size or content evidence at the application boundary.
- **Status:** OPEN
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `not supplied`

### CASE-004:UPL-02 — Content inspection
- **Impact:** Trusting superficial metadata may permit unexpected or harmful content.
- **Remediation:** Independently inspect accepted content and reject mismatches.
- **Status:** OPEN
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `not supplied`

### CASE-004:UPL-03 — Quarantine control
- **Impact:** Unreviewed uploads may become available before required safety checks finish.
- **Remediation:** Enforce a quarantine and explicit release gate where policy requires it.
- **Status:** OPEN
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `not supplied`

### CASE-004:UPL-04 — Storage isolation
- **Impact:** Unsafe placement of uploaded files can expose the application to unexpected content handling.
- **Remediation:** Keep uploads outside executable/public application paths and access them through controlled handlers.
- **Status:** OPEN
- **Baseline evidence digest:** `c0e49733262a1492b586bcb25452fd6bbf67b9c7a00407045012c7aa63d18daf`
- **Retest evidence digest:** `not supplied`

## Limitations

This is a deterministic assessment of provided synthetic observations, not proof of vulnerability in a real system. Severity labels are qualitative. A passing retest verifies the supplied evidence only.

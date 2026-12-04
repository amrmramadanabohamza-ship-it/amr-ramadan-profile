# Future Academy — Pilot and UAT Plan

## 1. Pilot objective

Verify that the academy-configured toolkit supports the intended IT workflows without using real academy records. Test the workbook in the exact spreadsheet application/version intended for later use, once that environment is identified.

## 2. Entry criteria

- Academy-specific copy is separate from the public reference workbook.
- All rows use synthetic records.
- Proposed unit names and dropdown lists have been reviewed for pilot use.
- Pilot file location and access are controlled and approved for synthetic testing.
- Test owner and testers are identified.
- A known-good copy is retained before testing.

If a controlled pilot location cannot yet be identified, conduct local testing with synthetic records only and do not share the file.

## 3. Test scenarios

| ID | Scenario | Expected result |
|---|---|---|
| PILOT-01 | Open workbook and inspect all sheets | No repair prompt; all expected sheets visible |
| PILOT-02 | Add a synthetic asset for each sample unit | Unique ID and dropdown values work; dashboard updates |
| PILOT-03 | Edit asset status | Controlled status accepted; dashboard reflects change |
| PILOT-04 | Create a service request | New record persists; category, priority, status, and unit validate |
| PILOT-05 | Change request status | Dashboard counts and chart update correctly |
| PILOT-06 | Create and close a synthetic incident | Impact, urgency, priority, status, and dates behave as specified |
| PILOT-07 | Create and complete maintenance task | Asset link, due date, status, and dashboard behave as specified |
| PILOT-08 | Enter invalid dropdown value | Invalid value is rejected or clearly flagged |
| PILOT-09 | Enter formula-like untrusted text | Import/export handling is safe; no unintended formula execution |
| PILOT-10 | Expand beyond configured row limit | Documented extension procedure works or expansion is blocked |
| PILOT-11 | Open as read-only test role in target platform | Read-only role cannot edit or upload |
| PILOT-12 | Test access with each approved role | Each role has only its authorized access |
| PILOT-13 | Test external sharing restrictions | Unauthorized external sharing is blocked |
| PILOT-14 | Restore a safe test copy from backup | Restore succeeds within approved recovery objectives |
| PILOT-15 | Export an aggregate report | No personal or confidential fields are exposed |
| PILOT-16 | Review retention/disposal procedure | Test copy is handled according to approved process |

PILOT-11 through PILOT-16 cannot be passed until the target platform and institutional policies are selected and approved.

## 4. Defect handling

For each failure record:
- Test ID
- Workbook/platform version
- Reproduction steps using synthetic data only
- Expected versus actual result
- Severity and operational impact
- Owner and target correction
- Retest result and evidence reference

Do not include real user information, passwords, access tokens, device serials, or confidential logs in defect records.

## 5. Acceptance criteria

- All workbook functional scenarios pass.
- No critical or high-severity defect remains open.
- Role-based access tests pass in the approved target platform.
- Backup restore test passes against approved RPO/RTO.
- Retention, disposal, incident escalation, and external sharing procedures are approved.
- Data owner and service owner sign off the final field list and workflow.
- Authorized institutional approver records GO decision.

## 6. Current status

| Area | Status |
|---|---|
| Public toolkit v0.3 UAT | User-accepted based on reported tests |
| Academy-specific data model | Proposed; awaiting owner review |
| Academy pilot workbook copy | Created as a separate local v0.1 file; user reports local operation and functional testing completed successfully with synthetic data. This is user-reported evidence, not an independently witnessed test or production-platform validation. |
| Target platform | Unknown |
| Identity and access configuration | Pending |
| Backup and restore | Pending |
| Retention and disposal | Pending |
| Academy pilot UAT (local workbook functional trial) | User-reported PASS; target-platform and institutional-control UAT remain pending |
| Production approval | NO-GO |



## 7. Local workbook test result — 2026-12-04

The academy-specific pilot workbook v0.1 was created as a separate local file, outside the public repository. The user confirmed that it was opened, operated, and tested successfully, with all attempted checks reported as satisfactory.

**Recorded result:** PASS — local workbook operation and user-reported functional trial.

**Evidence boundary:**
- This result records the user's test confirmation; detailed test-by-test evidence and screenshots were not supplied.
- It applies to the local synthetic-data workbook only.
- It does not establish validation in the academy's eventual approved cloud/platform environment.
- Access-control, external-sharing, backup/restore, retention/disposal, and institutional approval scenarios remain pending.
- The workbook binary is not committed to this public repository.

## 8. Decision

A successful workbook-only pilot does not authorize real data processing. Production use requires a separate written institutional approval based on the completed controls above.

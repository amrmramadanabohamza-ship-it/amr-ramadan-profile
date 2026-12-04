# Changelog

## [0.3.3] — 2026-12-04

### Added
- Added a Future Academy pilot workspace with a platform-neutral deployment blueprint.
- Added a proposed data dictionary, field-minimization rules, and provisional classification labels.
- Added a proposed role-based access model and explicit storage-platform decision gates.
- Added synthetic-data pilot scenarios and UAT / production acceptance criteria.

### Scope and limitations
- Documentation only; no academy records, credentials, or private operational details were added.
- The academy's approved storage platform, identity provider, access approvers, data classification, backup, and retention policies remain unconfirmed.
- Production use remains NO-GO until institutional approvals and control evidence are recorded.

## [0.3.2] — 2026-12-04

### Added
- Added an operational-readiness checklist covering governance, data classification, approved storage, access control, backup and recovery, retention, workflow, spreadsheet controls, and incident response.
- Added a readiness decision rule: no real institutional data until applicable gates are evidenced and authorized institutional owners approve the intended use.
- Linked the checklist from the project README and roadmap.

### Scope
- Documentation only. No workbook binary, institutional data, or operational settings were changed.
- All readiness gates remain pending until reviewed and approved by the institution.

## [0.3.1] — 2026-12-04

### User acceptance
- Recorded completion of eight user acceptance test groups for workbook v0.3.
- Recorded user acceptance based on the user's reported results.
- Closed defect UAT-DEF-004 (Service Requests add-record operation) based on the user's confirmation that the issue was fixed and the function now works.
- Clarified that the defect closure is user-confirmed; independent technical reproduction of the fix was not performed.

### Documentation
- Updated the validation report, Excel workbook guide, project README, and portfolio README to reflect UAT acceptance.
- Kept institutional privacy, access-control, backup, retention, and operational review as separate prerequisites before real institutional data is entered.

## [0.3.0] — 2026-12-04

### Published
- Published `IT_Operations_Toolkit_v0.3.xlsx` in the project directory and verified its GitHub file entry and download URL.
- Updated the project README and portfolio-level README to identify v0.3 as the latest published workbook.

### Added
- Expanded operational dashboard with ten indicators.
- Four structured registers, nine dropdown validations, conditional formatting, and a request-status chart.
- Fictional demonstration records for assets, service requests, incidents, and maintenance.
- Dedicated v0.3 validation report.

### Verified
- Confirmed seven worksheets, four tables, nine dropdown validation rules, and one dashboard chart.
- Recalculated formulas through LibreOffice and inspected cached dashboard values against the fictional demo records.

### Remaining limitations
- No cross-version visual rendering test, security audit, or penetration test has been performed.
- Institutional review remains necessary before operational use with real data.

## [0.2.3] — 2026-12-04

### Corrected
- Updated the project README to reflect the verified Active state of the `Protect Main Branch` ruleset.
- Recorded that the ruleset blocks branch deletion and non-fast-forward updates; pull requests are not required and direct commits remain allowed.
- Recorded verified removal of the duplicate workbook filename while retaining the canonical v0.2 workbook.
- Updated the roadmap to distinguish completed repository controls from pending workbook validation.

### Documentation
- At the time of this entry, v0.3 was still a local candidate; its subsequent publication is recorded in v0.3.0 above.
- Expanded KPI definitions for average first-response time and average closure time, including measurement safeguards.
- Clarified that full Excel/LibreOffice recalculation and scenario-based testing were still pending at that point.

## [0.2.2] — 2026-12-04

### Added
- Read-only GitHub repository security review with the observed ruleset enforcement state.
- Access-control and change-management operating procedure.

### Historical findings
- The ruleset was observed as disabled during the earlier review; it was subsequently activated and verified.
- Two workbook filenames were found to reference identical file content; the duplicate was later removed after verification.
- No penetration test or full account-security audit was performed.

## [0.2.1] — 2026-12-04

### Added
- Published the Excel workbook `IT_Operations_Toolkit_v0.2.xlsx` in the project directory.
- Added direct workbook download links to the project README and portfolio README.
- Updated the project roadmap to reflect workbook publication.

## [0.2.0] — 2026-12-04

### Added
- Excel workbook guide covering the dashboard, registers, validation, and safe-use guidance.
- Structural verification notes for the seven-sheet workbook and its four register tables.

### Security
- Reiterated that only synthetic examples belong in this public repository.
- Documented spreadsheet formula-injection precautions and the need to store real operational copies in approved private systems.

## [0.1.0] — 2026-12-02

### Added
- Initial project scope and usage guide.
- Security and privacy baseline.
- Asset, service desk, incident, and preventive maintenance procedures.
- Operational metrics definitions.
- Blank CSV schemas for asset, request, incident, and maintenance.

### Security
- Explicit prohibition on publishing credentials, personal data, and confidential institutional records.
- Guidance for account protection, least privilege, secret exposure response, and spreadsheet formula injection.

All notable project changes are documented here.

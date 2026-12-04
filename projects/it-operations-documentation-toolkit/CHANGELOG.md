# Changelog

## [0.3.0-candidate] — 2026-12-04

### Added
- Created a v0.3 Excel candidate with an expanded operational dashboard, four structured registers, nine dropdown validations, conditional formatting, and a request-status chart.
- Added fictional scenario records for assets, service requests, incidents, and maintenance.
- Added a dedicated v0.3 validation report.

### Verified
- Confirmed seven worksheets, four tables, nine dropdown validation rules, and one dashboard chart.
- Recalculated formulas through LibreOffice and inspected cached dashboard values against the fictional demo records.

### Pending
- Upload the workbook binary to GitHub and verify the published file and download URL.
- Complete user visual review and acceptance.
- Do not treat this candidate as production-ready.

## [0.2.3] — 2026-12-04

### Corrected
- Updated the project README to reflect the verified Active state of the `Protect Main Branch` ruleset.
- Recorded that the ruleset blocks branch deletion and non-fast-forward updates; pull requests are not required and direct commits remain allowed.
- Recorded verified removal of the duplicate workbook filename while retaining the canonical v0.2 workbook.
- Updated the roadmap to distinguish completed repository controls from pending workbook validation.

### Documentation
- Clarified that v0.3 is planned and not yet released.
- Expanded KPI definitions for average first-response time and average closure time, including measurement safeguards.
- Clarified that full Excel/LibreOffice recalculation and scenario-based testing are still pending.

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

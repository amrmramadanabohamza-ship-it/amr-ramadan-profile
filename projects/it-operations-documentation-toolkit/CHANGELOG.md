# Changelog

## [0.2.2] — 2026-12-04

### Added
- Read-only GitHub repository security review with the observed ruleset enforcement state.
- Access-control and change-management operating procedure.

### Security findings
- The `Protect Main Branch` ruleset exists but GitHub reports enforcement as `disabled`; manual activation is required.
- The repository tree contains two workbook filenames pointing to the same blob. No file was deleted.
- No penetration test or full account-security audit was performed.

## [0.2.1] — 2026-12-04

### Added
- Published the Excel workbook `IT_Operations_Toolkit_v0.2.xlsx` in the project directory.
- Added direct workbook download links to the project README and portfolio README.
- Updated the project roadmap to reflect workbook publication.


All notable project changes are documented here.

## [0.2.0] — 2026-12-04

### Added
- Excel workbook guide covering the dashboard, registers, validation, and safe-use requirements.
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
- Blank CSV schemas for asset, request, incident, and maintenance records.

### Security
- Explicit prohibition on publishing credentials, personal data, and confidential institutional records.
- Guidance for account protection, least privilege, secret exposure response, and spreadsheet formula injection.

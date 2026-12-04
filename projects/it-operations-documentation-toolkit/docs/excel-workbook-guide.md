# Excel Workbook Guide — IT Operations Toolkit

**Published workbook:** `IT_Operations_Toolkit_v0.2.xlsx`  
**Candidate workbook:** `IT_Operations_Toolkit_v0.3.xlsx`  
**Candidate status:** Created, structurally checked, and recalculated locally; awaiting upload to GitHub and user acceptance.  
**Production status:** Not approved as a production record system.

## Purpose

The workbook provides a starter dashboard and structured registers for IT assets, service requests, incidents, and maintenance. Both versions use fictional demonstration records only.

## Worksheets

| Worksheet | Purpose |
|---|---|
| `Dashboard` | Summary indicators and request-status chart |
| `Assets` | IT asset register |
| `Service Requests` | Service request and support tracking |
| `Incidents` | Incident and outage tracking |
| `Maintenance` | Preventive/corrective maintenance planning and follow-up |
| `Lists` | Controlled values used by dropdowns |
| `Read Me` | Usage guidance and security limitations |

## v0.3 candidate improvements

- Ten dashboard indicators for asset, request, incident, and maintenance records.
- Request-status breakdown and a bar chart.
- Four structured register tables.
- Nine dropdown validation rules for controlled values.
- Conditional formatting for selected high-priority, completed, and overdue statuses.
- Fictional DEMO records for assets, requests, incidents, and maintenance.
- Date formats and explicit security/limitations guidance.

The registers are configured for rows 5–504. If expanding the workbook beyond that range, update tables, validations, formulas, and tests together.

## v0.3 local validation

The candidate was opened and saved through LibreOffice to force formula recalculation. A subsequent read-only inspection confirmed:

- Seven expected worksheets.
- Four structured register tables.
- Nine dropdown validation rules.
- One dashboard chart.
- Dashboard cached values matched the nine fictional demonstration records:
  - 2 assets (1 in service, 1 in repair).
  - 3 requests (2 open, 1 resolved/closed).
  - 2 incidents (1 still open/investigating).
  - 2 maintenance tasks due/overdue.
- Request-status chart source counts matched the demonstration request records.

This is a structural and formula-recalculation check using a fictional dataset. It does not establish visual rendering consistency across all Excel versions, full business-process correctness, security certification, or production readiness. The candidate still requires a human review in the target spreadsheet application.

See [v0.3 Validation Report](v0.3-validation-report.md).

## Safe-use requirements

1. Keep public-repository copies limited to fictional examples.
2. Never enter passwords, MFA codes, API keys, access tokens, private keys, connection strings, or recovery codes.
3. Do not publish real staff/student identifiers, device serial numbers, MAC/IP addresses, internal network details, incident evidence, or confidential institutional records.
4. Keep any operational copy in an institution-approved private storage location with access controls, backup, retention, and ownership defined.
5. Do not treat this workbook as a ticketing platform, CMDB, monitoring system, secure database, or access-control mechanism.
6. Review formulas, dropdown values, and reporting logic before adapting the workbook to an organization's procedures.

## CSV and spreadsheet safety

Treat imported text as untrusted. Do not paste unreviewed external content into cells that may be interpreted as formulas. Be cautious with values beginning with characters such as `=`, `+`, `-`, or `@` when importing or exporting CSV data.

## Reporting limitations

Average first-response and closure-time metrics are not calculated in v0.3. Although timestamp fields exist, reporting requires approved rules for business hours, pause periods, eligible records, and missing timestamps. Do not introduce SLA claims until targets and measurement rules are formally approved.

Maintenance overdue status is manually selected; the workbook does not automatically calculate it from the due date.

## Release gate

The v0.3 candidate must be uploaded and verified on GitHub, visually reviewed by the user, and accepted for its intended use before it is described as the current published version. Institutional operational use requires separate policy, privacy, access-control, backup, retention, and process review.

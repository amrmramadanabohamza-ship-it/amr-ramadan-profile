# Excel Workbook Guide — IT Operations Toolkit

**Published workbook:** `IT_Operations_Toolkit_v0.3.xlsx`  
**Previous version:** `IT_Operations_Toolkit_v0.2.xlsx`  
**UAT status:** Accepted by the user on 2026-12-04; see the [v0.3 validation and UAT report](v0.3-validation-report.md).  
**Production status:** Not approved as a production record system; institutional operational approval remains separate.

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

## v0.3 features

- Ten dashboard indicators for asset, request, incident, and maintenance records.
- Request-status breakdown and a bar chart.
- Four structured register tables.
- Nine dropdown validation rules for controlled values.
- Conditional formatting for selected high-priority, completed, and overdue statuses.
- Fictional DEMO records for assets, requests, incidents, and maintenance.
- Date formats and explicit security/limitations guidance.

The registers are configured for rows 5–504. If expanding the workbook beyond that range, update tables, validations, formulas, and tests together.

## Validation and user acceptance

Structural checks confirmed seven worksheets, four structured tables, nine dropdown validation rules, and one dashboard chart. Dashboard formula outputs were recalculated and checked against the fictional demonstration records.

The user completed eight UAT test groups and reported passing results for workbook opening, Dashboard, Assets, Incidents, Maintenance, Lists, and Read Me. The Service Requests test initially found a failure when adding a new request; the user later confirmed that the issue was fixed and the add operation now works. Defect UAT-DEF-004 is therefore recorded as closed based on user confirmation; an independent technical reproduction of the fix was not performed.

See [v0.3 Validation and UAT Report](v0.3-validation-report.md).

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

## Operational release gate

UAT acceptance confirms that the user-tested workbook functions passed the reported acceptance checks. Before using real institutional records, obtain separate approval for privacy, access control, backup, retention, record ownership, and operating procedures. Keep all operational copies in approved private storage.

# Excel Workbook Guide — IT Operations Toolkit

**Current workbook:** `IT_Operations_Toolkit_v0.2.xlsx`  
**Current version:** 0.2  
**Status:** Published as a controlled demonstration; not approved as a production record system.  
**Next planned version:** 0.3 (under development; not yet released).

## Purpose

This workbook provides a starter dashboard and structured registers for IT assets, service requests, incidents, and maintenance. It contains fictional demonstration records only.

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

## Workbook features

- Structured Excel tables for the four operational registers.
- Dropdown validations for selected status, type, priority, impact, urgency, and other controlled fields.
- Conditional formatting for selected priority and status values.
- Dashboard formulas that summarize records in the workbook.
- Synthetic sample records prefixed with `DEMO-`; these are examples, not institutional records.

The registers are prepared for rows 5–504. If expanding the workbook beyond that range, update the tables, validations, and dashboard formulas and test them before use.

## Safe-use requirements

1. Keep this public-repository copy limited to fictional examples.
2. Never enter passwords, MFA codes, API keys, access tokens, private keys, connection strings, or recovery codes.
3. Do not publish real staff/student identifiers, device serial numbers, MAC/IP addresses, internal network details, incident evidence, or confidential institutional records.
4. Keep any operational copy in an institution-approved private storage location with access controls, backup, retention, and ownership defined.
5. Do not treat this workbook as a ticketing platform, CMDB, monitoring system, secure database, or access-control mechanism.
6. Review formulas, dropdown values, and reporting logic before adapting the workbook to an organization's procedures.

## CSV and spreadsheet safety

Treat imported text as untrusted. Do not paste unreviewed external content into cells that may be interpreted as formulas. Be cautious with values beginning with characters such as `=`, `+`, `-`, or `@` when importing or exporting CSV data.

## Validation status

The workbook structure was checked for the expected seven worksheets, four structured register tables, and dropdown validations. This is a structural check only; formulas have not yet been confirmed through a full Excel/LibreOffice recalculation and scenario-based operational test. It is not a security audit, penetration test, or formal operational acceptance test.

## Planned v0.3 validation and improvements

- Open a working copy in Microsoft Excel or LibreOffice and confirm formulas and chart recalculation.
- Test fictional scenarios for new, in-progress, resolved, and closed service requests; incidents; assets under repair; and due/overdue maintenance.
- Check blank dates, invalid status values, duplicate IDs, and records outside the configured table range.
- Review dashboard definitions and add average first-response and closure-time metrics only where the required timestamps are consistently captured.
- Add a monthly reporting view using aggregated data and clearly documented exclusions.
- Record only verified changes in `CHANGELOG.md`; do not label v0.3 released until workbook and documentation checks pass.

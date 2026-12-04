# IT Operations Documentation Toolkit

**Status:** In progress — documentation, templates, and Excel workbook v0.2 and v0.3 are published; v0.3 has passed local structural and formula-recalculation checks. User acceptance testing and institutional review remain pending.  
**Maintainer:** Amr Ramadan  
**Focus:** IT service operations, asset governance, incident handling, preventive maintenance, and operational reporting.

## 1. Purpose

A reusable, vendor-neutral toolkit for organizing day-to-day IT operations in small and medium organizations, with an initial emphasis on educational environments. It provides controlled templates and documented workflows for asset inventory, service requests, incidents, maintenance, and operational review.

This repository is a reference toolkit. It is **not** a ticketing system, CMDB, monitoring platform, or security product.

## 2. Design principles

- **Data minimization:** collect only what is necessary to operate and resolve a request.
- **No secrets:** never store passwords, API keys, tokens, recovery codes, private keys, or connection strings.
- **No real personal or institutional data in this public repository:** use fictional examples only.
- **Least privilege:** grant access only to people who need it for their role.
- **Accountability:** record ownership, status, timestamps, and approvals where appropriate.
- **Secure disposal:** retain operational records only for an approved period, then securely dispose of them.
- **Traceability:** document changes and preserve an audit trail in the organization's approved system.

## 3. Toolkit contents

| Path | Purpose |
|---|---|
| `templates/asset-register.csv` | Blank IT asset inventory structure |
| `templates/service-request.csv` | Blank service-request tracking structure |
| `templates/incident-log.csv` | Blank incident tracking structure |
| `templates/maintenance-log.csv` | Blank preventive/corrective maintenance structure |
| `docs/asset-management.md` | Asset lifecycle and inventory procedure |
| `docs/service-desk-workflow.md` | Request triage, prioritization, escalation, and closure |
| `docs/incident-management.md` | Incident handling and escalation procedure |
| `docs/preventive-maintenance.md` | Maintenance planning and evidence |
| `docs/security-and-privacy.md` | Security baseline and safe handling rules |
| `docs/repository-security-review.md` | Read-only review of repository security configuration |
| `docs/access-control-and-change-management.md` | Access model, direct-update workflow, and change-control procedure |
| `docs/operational-metrics.md` | Definitions for operational KPIs |
| `docs/excel-workbook-guide.md` | Excel workbook structure, usage, validation, and safe-use guidance |
| `docs/v0.3-validation-report.md` | Structural and formula-recalculation test results for workbook v0.3 |

## 4. Excel workbooks

The latest published workbook is **v0.3**:

- **[Download IT Operations Toolkit v0.3 (Excel)](https://raw.githubusercontent.com/amrmramadanabohamza-ship-it/amr-ramadan-profile/main/projects/it-operations-documentation-toolkit/IT_Operations_Toolkit_v0.3.xlsx)**
- [View workbook v0.3 on GitHub](https://github.com/amrmramadanabohamza-ship-it/amr-ramadan-profile/blob/main/projects/it-operations-documentation-toolkit/IT_Operations_Toolkit_v0.3.xlsx)
- [Download the previous workbook v0.2](https://raw.githubusercontent.com/amrmramadanabohamza-ship-it/amr-ramadan-profile/main/projects/it-operations-documentation-toolkit/IT_Operations_Toolkit_v0.2.xlsx)
- [Read the workbook guide](docs/excel-workbook-guide.md)
- [Read the v0.3 validation report](docs/v0.3-validation-report.md)

Version 0.3 contains fictional demonstration records only. Its workbook structure and dashboard formula outputs were checked locally after recalculation with LibreOffice. These checks do not constitute cross-version visual testing, a security audit, penetration testing, or institutional acceptance. Do not use it with real operational data until it has been reviewed and approved for the intended environment.

## 5. Quick start

1. Read [Security and Privacy](docs/security-and-privacy.md) before entering any data.
2. Download a blank CSV template and open it in a spreadsheet application.
3. Store operational copies only in an organization-approved private location with access controls.
4. Replace the example identifiers with organization-approved identifiers; do not use personal identifiers unless necessary and authorized.
5. Define a record owner, review frequency, and retention period before operational use.
6. Review metrics monthly and improve the workflow based on evidence.

## 6. Priority model

Use the organization's approved priority matrix. If none exists, the following is a starting point that must be adapted:

| Priority | Example impact | Target handling |
|---|---|---|
| P1 — Critical | Broad outage, safety impact, or critical service unavailable | Immediate escalation under local incident procedure |
| P2 — High | Multiple users or a key business/learning service affected | High-priority queue and frequent updates |
| P3 — Normal | Individual user or non-critical service affected | Standard queue |
| P4 — Low | Information, planned change, or minor request | Scheduled handling |

Do not publish response-time promises until they are approved by the organization and resourced.

## 7. Security boundary and current repository controls

This public repository contains documentation, blank schemas, and fictional workbook examples only. Real inventories, user details, incident narratives, network diagrams, IP addresses, device serial numbers, vendor quotations, and internal procedures must remain in approved private systems.

The `Protect Main Branch` ruleset is verified as **Active** on the default branch. Its configured rules prevent branch deletion and non-fast-forward updates (force pushes). It does not require pull requests, so direct commits to `main` remain possible. This is a limited branch-protection configuration, not a full security audit.

The duplicate workbook filename `IT_Operations_Toolkit_v0.2 (1).xlsx` was verified identical to the canonical workbook and deleted; the canonical v0.2 workbook remains alongside v0.3.

See [SECURITY.md](../../../SECURITY.md), [Security and Privacy](docs/security-and-privacy.md), [Repository Security Review](docs/repository-security-review.md), and [Access Control and Change Management](docs/access-control-and-change-management.md).

## 8. Roadmap

- [x] Publish initial documentation and blank CSV schemas.
- [x] Publish the Excel starter workbook with synthetic demonstration data (v0.2).
- [x] Activate and verify the default-branch ruleset; deletion and force-push protection are active.
- [x] Verify and remove the duplicate workbook filename while preserving the canonical file.
- [x] Create, recalculate, and structurally validate workbook v0.3.
- [x] Upload v0.3 to the project directory and verify its GitHub file entry.
- [x] Update the portfolio-level README download link to v0.3.
- [ ] Complete user acceptance testing and institutional review before operational use.
- [ ] Consider automation only after access, privacy, backup, and security requirements are approved.

## 9. Disclaimer

Adapt this toolkit to applicable laws, contracts, institutional policies, and security requirements. It does not replace a formal information-security management system, legal advice, vendor guidance, or an organization's approved incident-response plan.

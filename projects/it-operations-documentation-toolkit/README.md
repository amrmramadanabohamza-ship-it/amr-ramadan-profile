# IT Operations Documentation Toolkit

**Status:** In progress — documentation, templates, and Excel workbook published  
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
| `docs/github-repository-security-checklist.md` | GitHub account, repository, and branch-protection configuration checklist |
| `docs/repository-security-review.md` | Read-only review of live repository security configuration and findings |
| `docs/access-control-and-change-management.md` | Access model, direct-update workflow, and change-control procedure |
| `docs/operational-metrics.md` | Definitions for operational KPIs |
| `docs/excel-workbook-guide.md` | Excel workbook structure, usage, validation, and safe-use guidance |

## 4. Excel workbook

The starter Excel workbook is available here:

- **[Download IT Operations Toolkit v0.2 (Excel)](https://raw.githubusercontent.com/amrmramadanabohamza-ship-it/amr-ramadan-profile/main/projects/it-operations-documentation-toolkit/IT_Operations_Toolkit_v0.2.xlsx)**
- [View workbook file on GitHub](https://github.com/amrmramadanabohamza-ship-it/amr-ramadan-profile/blob/main/projects/it-operations-documentation-toolkit/IT_Operations_Toolkit_v0.2.xlsx)
- [Read the workbook guide](docs/excel-workbook-guide.md)

The workbook contains fictional demonstration records only. It is a starter tracking aid, not a production ticketing system or secure database. Review the guide and security boundary before adapting it.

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

## 7. Security boundary

This public repository contains documentation and empty schemas only. Real inventories, user details, incident narratives, network diagrams, IP addresses, device serial numbers, vendor quotations, and internal procedures must remain in approved private systems. Public visibility is not appropriate for operational records.

See [SECURITY.md](../../../SECURITY.md), [Security and Privacy](docs/security-and-privacy.md), and the [GitHub Repository Security Configuration Checklist](docs/github-repository-security-checklist.md).

The checklist is guidance, not proof that GitHub security features have been enabled. The latest read-only review found that the `Protect Main Branch` ruleset exists but its enforcement is currently `disabled`; it must be switched to **Active** in GitHub Settings before branch protection can be claimed. The review also found two workbook paths referencing the same file content; no duplicate was deleted. See [Repository Security Review](docs/repository-security-review.md) and [Access Control and Change Management](docs/access-control-and-change-management.md).

## 8. Roadmap

- [x] Publish initial documentation and blank CSV schemas.
- [x] Publish the Excel starter workbook with synthetic demonstration data.
- [ ] Validate templates and workbook formulas with a controlled, fictional dataset.
- [x] Add repository security review and access/change-management procedures.
- [ ] Activate the default-branch ruleset in GitHub and verify the live state.
- [ ] Resolve the duplicate workbook filename after confirming the canonical path.
- [ ] Add a review checklist and versioned change log.
- [ ] Consider automation only after access, privacy, backup, and security requirements are approved.

## 9. Disclaimer

Adapt this toolkit to applicable laws, contracts, institutional policies, and security requirements. It does not replace a formal information-security management system, legal advice, vendor guidance, or an organization's approved incident-response plan.

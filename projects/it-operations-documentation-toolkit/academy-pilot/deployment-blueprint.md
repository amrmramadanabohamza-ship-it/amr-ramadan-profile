# Future Academy — Deployment Blueprint

## 1. Objective and scope

Adapt the IT Operations Documentation Toolkit to support IT service operations at Future Academy for Science and Technology, Mansoura. The initial scope covers:
- IT asset inventory
- Service requests and support work
- IT incidents and service disruption
- Preventive and corrective maintenance
- Management dashboard and operational review

This is a controlled design blueprint, not evidence of an approved institutional system.

## 2. Environment architecture

| Environment | Purpose | Data permitted | Location |
|---|---|---|---|
| Public reference | Portfolio, documentation, generic templates | Synthetic examples only | Existing public GitHub repository |
| Academy pilot | Test academy-specific labels, workflows, formulas, and role procedures | Synthetic test records only | Temporary controlled workspace; location must be approved before pilot files are shared |
| Production | Authorized operational recordkeeping | Minimum approved institutional data | Institution-approved private platform only |

**Important:** the public GitHub repository must never become the academy's production data store. A private copy must not be created in a personal account as a substitute for institutional approval.

## 3. Logical components

1. **Configuration layer:** approved organizational units, asset categories, request categories, priorities, statuses, service hours, and reporting periods.
2. **Operational registers:** Assets, Service Requests, Incidents, and Maintenance.
3. **Reporting layer:** aggregate counts and trends; avoid personal or sensitive record details.
4. **Identity and access layer:** individual institutional identities, approved groups, least privilege, MFA, and access review. The workbook itself does not enforce identity or row-level access.
5. **Storage and protection layer:** approved tenant/server, sharing restrictions, encryption, backup, restore, retention, and disposal.
6. **Governance layer:** named data/service owners, change approvals, incident escalation, and review records.

## 4. Initial organizational configuration

Use these as provisional dropdown values only:
- Engineering
- Computers
- Commerce
- Nursing
- Higher Education

Do not assume this list is exhaustive or that these labels match the academy's formal organizational structure. Obtain confirmation from the academy owner before freezing the configuration.

## 5. Recommended operational workflow

1. Receive a request through an academy-approved channel.
2. Verify requester identity through the approved institutional process.
3. Classify the record as service request, incident, access request, maintenance task, or change.
4. Assign an approved priority using a management-approved impact/urgency matrix.
5. Assign the responsible support role.
6. Record only minimum necessary information.
7. Escalate approvals, security events, procurement, and changes to the appropriate authorized owner.
8. Verify resolution with the requester using an approved channel.
9. Close the record and retain it under the approved schedule.
10. Review aggregated service metrics.

## 6. Technology decision gates

The following are intentionally unresolved:
- Approved storage platform and institutional tenant ownership
- Institutional identity provider, SSO, MFA, and account lifecycle
- Whether simultaneous editing and audit history are required
- Encryption and data residency requirements
- Backup frequency, RPO, RTO, restore testing, and backup owner
- Retention schedule, legal holds, and secure disposal
- External sharing policy and approved report recipients
- Spreadsheet application/version and supported features

No platform-specific implementation should begin until these decisions are documented.

## 7. Workbook limitations

- Worksheet protection, hidden tabs, and dropdowns are usability controls, not a security boundary.
- A shared spreadsheet generally does not provide robust row-level authorization or a complete ticket audit trail.
- Do not use it for passwords, authentication secrets, medical/student records, HR case files, sensitive security investigations, or detailed network/security configurations.
- If the approved process requires granular permissions, immutable audit logs, concurrent workflows, or regulated data controls, select an institution-approved service-management platform rather than forcing Excel to serve as one.

## 8. Production exit criteria

Production remains **NO-GO** until all applicable items have evidence:
- Written platform approval and institutional ownership
- Approved field list and data classification
- Named service owner, data owner, and access approver
- Approved access matrix and successful role tests
- Approved backup and successful restore test
- Approved retention and disposal schedule
- Approved workflow, priority matrix, escalation, and service hours
- Pilot UAT passed in the target platform/version
- Written production decision and review date

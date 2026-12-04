# Future Academy — Access and Storage Model

**Status:** Proposed control design only. No institutional platform or permission has been confirmed or configured.

## 1. Current known position

- Approved academy storage platform: **Unknown**.
- Institutional identity provider / SSO: **Not confirmed**.
- MFA requirements for the target platform: **Not confirmed**.
- Named data owner, storage owner, and access approver: **Not confirmed**.
- Backup, retention, external sharing, and audit-log policies: **Not supplied**.
- A prior Future Academy Notion page existed in a personal workspace, private and unshared; it is not evidence of an academy-owned or approved platform.

## 2. Proposed role matrix

These are role patterns, not grants of access. Replace role titles and responsibilities with academy-approved assignments.

| Role | Proposed responsibilities | Minimum access concept |
|---|---|---|
| Institutional sponsor / authorized manager | Approves scope, policy exceptions, and production release | Read aggregate reports; approve decisions |
| IT service owner / IT Manager | Owns service process, assigns operational responsibility, reviews performance | Manage workflow configuration and operational oversight |
| IT systems/support technician | Diagnose and resolve assigned requests; maintain approved records | Edit assigned operational records |
| IT operations/field support | Execute approved support and maintenance tasks | Edit assigned task records |
| Data owner / department representative | Confirms business purpose and data access for their area | Approve access to their area's information; view only what is necessary |
| Read-only management reviewer | Reviews approved aggregate reports | Read-only, preferably aggregated |
| Platform administrator | Configures tenant, identity, storage, logs, backup, and access groups | Administrative access limited to named authorized personnel |

Do not assume that the IT Manager should approve every individual service record. Define operational delegation and escalation separately from institutional policy approval.

## 3. Access principles

1. Individual institutional accounts only; no shared logins.
2. MFA and SSO where supported and required by academy policy.
3. Least privilege and role-based groups.
4. Separate platform administration from routine record processing where feasible.
5. Access requests require identity verification, business justification, data-owner approval, and an auditable record.
6. Remove or revise access promptly when staff change role or leave.
7. Review access on a defined schedule and after organizational changes.
8. External sharing disabled by default unless explicitly approved.
9. Export/download rights restricted to users with a documented need.
10. The workbook cannot enforce row-level permissions; storage-platform controls must do so where needed.

## 4. Storage decision record

Complete after the academy identifies the platform owner and approves a platform.

| Decision | Required evidence | Status |
|---|---|---|
| Platform name and service | Written confirmation from authorized academy owner | Pending |
| Tenant/account ownership | Institution-controlled tenant/account evidence | Pending |
| Data location and contractual suitability | Platform/security/privacy review | Pending |
| Identity and MFA | Configuration evidence and sign-in test | Pending |
| Sharing and external access | Settings evidence and test | Pending |
| Audit logs | Availability, retention, and reviewer identified | Pending |
| Backup and restore | Approved schedule and successful restore test | Pending |
| Retention and disposal | Approved records schedule and procedure | Pending |
| Data export | Authorized roles and secure handling procedure | Pending |

## 5. Platform-neutral deployment requirements

The eventual platform must provide, directly or through approved compensating controls:
- Institution ownership and administrative control
- Individual accounts and MFA
- Permission groups and least-privilege sharing
- Controlled external sharing
- Version history or change traceability
- Audit logs appropriate to the risk
- Backup and recoverability
- Retention and secure disposal controls
- Approved export and incident-response procedures

If the selected platform cannot meet the required controls, do not use it for production records. Reassess the platform or use an approved service-management solution.

## 6. Backup, recovery, and retention

Do not invent backup frequency, retention duration, RPO, or RTO. The academy's platform owner and records owner must define them based on operational criticality and policy.

Required evidence before production:
- Named backup owner
- Backup frequency and protected retention
- Separation of backup administration from ordinary editing
- Restore test using a safe copy
- Recorded RPO/RTO targets
- Approved retention schedule
- Secure disposal method for originals, exports, local copies, and expired backups

## 7. Approval record

Complete in the academy's approved private governance location, not in this public repository:
- Approved platform:
- Platform / tenant owner:
- Data owner:
- Service owner:
- Access approver:
- Approved roles and groups:
- MFA / SSO evidence:
- External sharing decision:
- Audit-log evidence:
- Backup and restore evidence:
- Retention schedule reference:
- Exceptions:
- Production decision and date:
- Next review date:

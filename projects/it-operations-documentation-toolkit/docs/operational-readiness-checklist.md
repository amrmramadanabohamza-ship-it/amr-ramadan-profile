# Operational Readiness Checklist

**Purpose:** A decision and evidence checklist to complete before adapting the public IT Operations Documentation Toolkit for real institutional records.

**Current decision:** **NO-GO for real institutional data** until every applicable gate below is reviewed and approved by the institution's authorized owners. This document is a planning aid; it is not institutional approval, a security certification, or evidence that controls have been implemented.

## 1. Governance and ownership

- [ ] Name the business/service owner accountable for the operational process.
- [ ] Name the data owner and the person authorized to approve access.
- [ ] Identify the institution's IT, information-security, privacy/legal, and records-management contacts, as applicable.
- [ ] Define who can create, assign, update, close, export, and administer records.
- [ ] Approve the workflow, escalation path, and service hours.
- [ ] Record the approval date, approver role, scope, and review date.

**Evidence to retain:** approved responsibility matrix, workflow, and sign-off record in the institution's approved private system.

## 2. Data classification and minimization

- [ ] Classify each proposed field under the institution's data-classification policy.
- [ ] Confirm the specific operational purpose for each field.
- [ ] Remove fields that are not necessary for that purpose.
- [ ] Decide whether names, contact details, staff/student identifiers, device identifiers, or incident narratives are genuinely required.
- [ ] Define handling rules for sensitive incidents, HR matters, student records, and other restricted categories.
- [ ] Confirm that no real institutional data will be committed to this public GitHub repository.

**Evidence to retain:** approved field list, data classification, purpose, and minimization decision.

## 3. Approved storage and sharing

- [ ] Select a storage platform explicitly approved by the institution.
- [ ] Confirm the platform's ownership, tenant/account, data location, and contractual/policy suitability.
- [ ] Confirm encryption in transit and at rest where supported and required.
- [ ] Enable MFA and restrict external sharing.
- [ ] Define role-based access using individual accounts and least privilege.
- [ ] Test access using representative roles, including a read-only user.
- [ ] Confirm audit logging and periodic access review.
- [ ] Prohibit personal cloud drives, public links, and personal GitHub repositories for operational records unless formally approved.

**Evidence to retain:** platform approval, access matrix, configuration evidence, and access-test results. Do not place screenshots containing private data in this public repository.

## 4. Backup, recovery, and continuity

- [ ] Identify the system and owner responsible for backups.
- [ ] Define recovery point objective (RPO) and recovery time objective (RTO) with the service owner.
- [ ] Confirm backup frequency, retention, encryption, and access separation.
- [ ] Confirm backups are protected from ordinary user deletion or alteration.
- [ ] Perform a restore test using a safe test copy.
- [ ] Record the restore result, duration, issues, and corrective actions.
- [ ] Define the manual fallback process during an outage.

**Evidence to retain:** approved backup policy, test log, and recovery procedure.

## 5. Retention and secure disposal

- [ ] Identify the applicable institutional retention schedule and any legal or contractual obligations.
- [ ] Define retention periods by record type; do not invent a universal period.
- [ ] Define who authorizes deletion or archival.
- [ ] Confirm how exports, local copies, email attachments, and backups are handled.
- [ ] Test secure disposal under the approved platform's capabilities.
- [ ] Define any legal hold or incident-investigation exception.

**Evidence to retain:** approved retention schedule and disposal procedure.

## 6. Operational workflow and service targets

- [ ] Approve request categories, priorities, statuses, ownership, and escalation rules.
- [ ] Define what qualifies as a request versus an incident.
- [ ] Define business hours, holidays, pause conditions, and timestamp rules before calculating response or closure KPIs.
- [ ] Approve service targets only if they are resourced and formally authorized.
- [ ] Define review cadence, report recipients, and aggregation/suppression rules.
- [ ] Confirm who may export or share operational reports.

**Evidence to retain:** approved workflow, priority matrix, KPI definitions, and reporting permissions.

## 7. Spreadsheet-specific controls

- [ ] Confirm the approved spreadsheet application and supported version.
- [ ] Restrict edit permissions and protect formulas/configuration areas where supported.
- [ ] Verify validation lists, formulas, and dashboard behavior in the approved environment.
- [ ] Define a controlled process for extending table, formula, and validation ranges.
- [ ] Test import/export handling for formula injection and untrusted text.
- [ ] Keep a known-good version and change log before significant edits.
- [ ] Confirm that hidden sheets are not treated as a security boundary.

**Evidence to retain:** test results, approved master-copy location, and change record.

## 8. Incident response and monitoring

- [ ] Identify the contact for suspected data exposure, unauthorized access, or loss.
- [ ] Define notification and escalation timelines under institutional policy.
- [ ] Define evidence preservation, access-log review, containment, and recovery responsibilities.
- [ ] Define how access is revoked when a person changes role or leaves.
- [ ] Schedule periodic access, configuration, and process reviews.
- [ ] Record exceptions and corrective actions.

**Evidence to retain:** approved incident procedure, contact route, and review log.

## 9. Readiness decision

Do not enter real institutional data until all applicable controls have evidence and the authorized institutional owners have approved the intended use.

| Gate | Required decision/evidence | Status |
|---|---|---|
| Governance | Named owners and documented responsibilities | Pending |
| Data | Classification, purpose, and approved field list | Pending |
| Storage | Institution-approved platform and sharing controls | Pending |
| Access | Approved role matrix, MFA, and access test | Pending |
| Backup | Approved backup plan and successful restore test | Pending |
| Retention | Approved retention and disposal rules | Pending |
| Workflow | Approved process, escalation, and KPI definitions | Pending |
| Spreadsheet | Environment test and controlled master copy | Pending |
| Incident response | Contact, escalation, and evidence process | Pending |
| Final authorization | Sign-off by authorized institutional owners | Pending |

**Decision rule:** Any unresolved applicable gate means **NO-GO** for real data. Use fictional demonstration records only until the institution records an explicit approval.

## 10. Approval record template

Complete this record only in the institution's approved private system.

- Institution / department:
- Intended use and scope:
- Approved storage platform:
- Business/service owner:
- Data owner:
- IT/security reviewer:
- Privacy/records reviewer, if applicable:
- Approved user roles:
- Data classification and approved fields:
- Backup and restore evidence reference:
- Retention schedule reference:
- Exceptions and compensating controls:
- Decision: GO / NO-GO
- Approval date:
- Next review date:

---
This checklist must be adapted to the institution's policies, applicable law, contracts, and approved systems. It does not itself authorize processing or storage of institutional data.

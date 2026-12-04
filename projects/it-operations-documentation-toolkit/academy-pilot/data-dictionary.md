# Future Academy — Data Dictionary and Field Controls

## 1. Purpose

Define a minimum, controlled data model for the academy pilot. This document does not authorize collection of any real data. All pilot rows must be fictional.

## 2. Classification labels (proposed, pending institutional policy)

| Label | Meaning for pilot design | Handling |
|---|---|---|
| Public | Approved generic information | May be published after review |
| Internal | Routine operational information not intended for public release | Private approved institutional workspace |
| Confidential | Personal, security, contractual, or sensitive operational information | Exclude from this spreadsheet unless separately approved and protected |
| Restricted | Credentials, authentication secrets, highly sensitive records, or regulated case content | Never enter in this toolkit |

These labels are a proposed working vocabulary only. Replace them with the academy's official classification scheme when provided.

## 3. Register fields

### Assets

| Field | Purpose | Proposed class | Rule |
|---|---|---|---|
| Asset ID | Internal reference | Internal | Use non-meaningful generated ID; no serial number |
| Asset category | Device type | Internal | Controlled list |
| Manufacturer / model | Support identification | Internal | Include only if needed |
| Department / unit | Responsible organizational unit | Internal | Use approved unit dropdown |
| General location | Broad site/building-level location if needed | Internal | Avoid room-level location unless approved |
| Status | Lifecycle state | Internal | Controlled list |
| Assigned team/role | Accountability | Internal | Prefer role/team over personal name |
| Acquisition / warranty dates | Lifecycle planning | Internal | Collect only if needed |
| Last verification date | Inventory control | Internal | Date only |
| Notes | Exception context | Internal / may become Confidential | No personal details, secrets, network details, or sensitive case notes |

**Exclude by default:** serial numbers, MAC/IP addresses, exact room locations, staff/student names, personal phone numbers, purchase invoices, and credentials.

### Service Requests

| Field | Purpose | Proposed class | Rule |
|---|---|---|---|
| Request ID | Internal reference | Internal | Generated ID |
| Date received | Workload and traceability | Internal | Use consistent timezone |
| Category | Routing | Internal | Controlled list |
| Request summary | Describe needed service | Internal | Brief, no sensitive details |
| Priority | Work ordering | Internal | Approved matrix only |
| Status | Workflow state | Internal | Controlled list |
| Assigned role/team | Accountability | Internal | Prefer role/team |
| Department / unit | Organizational context | Internal | Approved dropdown |
| First response / closure dates | KPI measurement | Internal | Define measurement rules first |
| Resolution summary | Closeout evidence | Internal | Avoid personal or security-sensitive details |

Do not store passwords, MFA codes, student/staff identifiers, medical details, HR matters, or identity documents in the request description.

### Incidents

| Field | Purpose | Proposed class | Rule |
|---|---|---|---|
| Incident ID | Internal reference | Internal | Generated ID |
| Detected / reported date | Timeline | Internal | Consistent timezone |
| Affected service | Scope | Internal | Generic service name |
| Impact / urgency / priority | Triage | Internal | Approved matrix |
| Status | Workflow | Internal | Controlled list |
| Assigned role/team | Accountability | Internal | Role-based |
| Restoration / closure dates | Recovery metrics | Internal | Define event semantics |
| Summary | High-level issue | Internal | No sensitive indicators or evidence |

Detailed security incident evidence, suspected compromise indicators, logs, personal data, and investigative narratives belong only in a separately approved restricted incident system.

### Maintenance

| Field | Purpose | Proposed class | Rule |
|---|---|---|---|
| Maintenance ID | Internal reference | Internal | Generated ID |
| Asset ID | Link to asset | Internal | Use toolkit ID, not serial |
| Task type | Preventive/corrective | Internal | Controlled list |
| Due / performed dates | Scheduling | Internal | Date format |
| Assigned role/team | Accountability | Internal | Role/team |
| Status | Progress | Internal | Controlled list |
| Outcome summary | Maintenance evidence | Internal | No credentials or sensitive configuration |

## 4. Proposed controlled lists

The following are starter values for pilot validation only; they require academy owner approval:
- Organizational units: Engineering, Computers, Commerce, Nursing, Higher Education.
- Request categories: Hardware, Software, Network/Connectivity, Account/Access, Printing/Peripheral, Other.
- Priority: Critical, High, Normal, Low.
- Request status: New, Assigned, In Progress, Pending, Resolved, Closed, Cancelled.
- Asset status: In Service, In Repair, In Storage, Retired.
- Incident impact/urgency: use the current workbook's controlled values pending approval; do not redefine priority without a management-approved matrix.

## 5. Data quality rules

- Use generated unique references; do not embed names, IDs, or department codes that reveal personal information.
- Use consistent date/time format and timezone.
- Keep notes concise and factual.
- Avoid duplicate records and define how duplicates are handled.
- Validate controlled values; do not create free-text alternatives for priority/status.
- Keep reports aggregated and suppress small groups where they could identify a person.

## 6. Approval required

The academy data owner must approve:
- The official classification labels
- Each field and its purpose
- The final unit list and controlled values
- Any personal data fields (if genuinely necessary)
- The approved operational storage location and authorized user roles

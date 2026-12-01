# IT Incident Management

## Purpose

Restore normal service safely, limit impact, preserve evidence, and prevent recurrence.

## Incident record

Use `templates/incident-log.csv`. Record:
- Unique incident reference
- Date/time detected and reported (with timezone)
- Affected service and broad impact
- Priority and current status
- Assigned support role
- Actions taken and escalation timestamps
- Restoration and closure timestamps
- Root-cause status and follow-up action

Keep detailed technical evidence, personal data, and sensitive indicators in the approved private incident-management system.

## Handling stages

1. **Detect and record:** capture initial facts without speculation.
2. **Triage:** assess impact, urgency, scope, and whether a security event is suspected.
3. **Contain:** apply approved actions that limit further harm; obtain authorization where required.
4. **Escalate:** notify the service owner, security lead, privacy contact, or management according to severity.
5. **Investigate:** preserve logs and evidence; restrict access to those who need it.
6. **Recover:** restore service from trusted sources and verify integrity.
7. **Communicate:** provide factual updates through approved channels; do not disclose sensitive details broadly.
8. **Close and learn:** document cause when known, lessons, and preventive actions.

## Security incident trigger examples

- Suspected account compromise or credential exposure
- Malware or ransomware indicators
- Unauthorized access or data disclosure
- Unexpected privileged changes
- Loss or theft of a device containing institutional data
- Unusual outbound traffic or service behavior

Do not investigate beyond your authorization. Follow the organization's incident response plan and preserve evidence.

# IT Operations Metrics

Metrics should support service improvement, not reward superficial ticket closure. Define the reporting period, data source, exclusions, and owner before publishing a KPI.

| Metric | Definition | Interpretation |
|---|---|---|
| Request volume | Count of requests received in the period | Workload trend; segment by service/category |
| Incident volume | Count of incidents recorded in the period | Reliability trend; investigate spikes |
| First response time | Time from valid receipt to first human response | Responsiveness; define business hours and pause rules |
| Mean time to restore (MTTR) | Total restoration duration divided by restored incidents | Recovery performance; segment by severity |
| SLA attainment | Eligible records meeting approved target / eligible records | Service commitment performance |
| Reopen rate | Closed records reopened / records closed | Resolution quality; interpret with context |
| Asset verification rate | Assets verified in period / assets due for verification | Inventory confidence |
| Preventive maintenance completion | Completed scheduled tasks / tasks due | Maintenance discipline |

## Reporting safeguards

- Use aggregated counts and trends where possible.
- Suppress small groups that could identify individuals.
- Do not include names, email addresses, student/staff IDs, device serials, or sensitive incident descriptions in public reports.
- Do not compare teams without normalizing for workload, service criticality, and staffing.
- Document missing data and measurement limitations.

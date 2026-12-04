# IT Operations Metrics

Metrics should support service improvement, not reward superficial ticket closure. Define the reporting period, data source, exclusions, operating hours, and owner before publishing a KPI.

| Metric | Definition | Interpretation |
|---|---|---|
| Request volume | Count of requests received in the period | Workload trend; segment by service/category |
| Incident volume | Count of incidents recorded in the period | Reliability trend; investigate spikes |
| Average first response time | Sum of elapsed time from valid receipt to first human response, divided by eligible requests with both timestamps | Responsiveness; define business hours, pause rules, and treatment of outliers |
| Average closure time | Sum of elapsed time from valid receipt to closure, divided by eligible closed requests with valid timestamps | End-to-end handling duration; separate requests from incidents where useful |
| Mean time to restore (MTTR) | Total restoration duration divided by restored incidents | Recovery performance; segment by severity and define the restoration event |
| SLA attainment | Eligible records meeting an approved target / eligible records | Service commitment performance; only use formally approved targets |
| Reopen rate | Closed records reopened / records closed | Resolution quality; interpret with context |
| Asset verification rate | Assets verified in period / assets due for verification | Inventory confidence |
| Preventive maintenance completion | Completed scheduled tasks / tasks due | Maintenance discipline |

## Measurement rules

- Calculate time metrics only when the required timestamps are present and reliable.
- State whether durations use calendar hours or business hours; do not mix the two.
- Exclude cancelled, duplicate, test, or otherwise ineligible records only under a documented rule.
- Report sample size alongside averages; consider median and percentile values when outliers distort the mean.
- Do not publish SLA attainment unless the target and measurement rules have been approved and resourced.

## Reporting safeguards

- Use aggregated counts and trends where possible.
- Suppress small groups that could identify individuals.
- Do not include names, email addresses, student/staff IDs, device serials, or sensitive incident descriptions in public reports.
- Do not compare teams without normalizing for workload, service criticality, and staffing.
- Document missing data and measurement limitations.

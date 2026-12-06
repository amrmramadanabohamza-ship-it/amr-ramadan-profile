# Workflow Automation Demonstrator

A practical, zero-dependency Python workflow automation demonstrator that ingests sample IT & classroom support tickets from CSV, applies deterministic triage and routing rules, and generates a structured JSON queue plus an operational Markdown summary report.

> **Status:** Active (`v1.0`)  
> **Maintainer:** Amr Ramadan — IT & Digital Learning Manager

## Workflow Overview

1. **Input (`data/sample_tickets.csv`):** Reads incoming support requests (room/location, category, description).
2. **Automated Triage (`scripts/triage_tickets.py`):**
   - Flags time-sensitive incidents (e.g., exam halls, network outages) as **High** priority.
   - Routes each ticket to the appropriate queue (`Classroom AV & Smartboards`, `Identity & Access`, `Network & Infrastructure`, or `General IT Helpdesk`).
3. **Outputs (`output/`):**
   - `routed_tickets.json` — Structured, machine-readable ticket queue.
   - `triage_summary.md` — Human-readable operational summary by priority and queue.

## Repository Structure

```text
workflow-automation-demonstrator/
├── README.md
├── data/
│   └── sample_tickets.csv
├── scripts/
│   └── triage_tickets.py
└── output/
    ├── routed_tickets.json
    └── triage_summary.md
```

## How to Run

From inside the `workflow-automation-demonstrator/` directory:

```bash
python3 scripts/triage_tickets.py
```

*Requires Python 3.8+ (uses standard library modules only: `csv`, `json`, `pathlib`, `collections`).*

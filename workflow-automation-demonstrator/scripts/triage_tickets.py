"""Automated IT Support Ticket Triage & Summary Report Generator.

Reads sample tickets from data/sample_tickets.csv, assigns priority and
routing queues using deterministic rules, and writes structured outputs
to output/routed_tickets.json and output/triage_summary.md.
"""

from collections import Counter
import csv
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_CSV = BASE_DIR / "data" / "sample_tickets.csv"
OUTPUT_DIR = BASE_DIR / "output"


QUEUE_MAP = {
    "Classroom AV": "Classroom AV & Smartboards",
    "Account Access": "Identity & Access",
    "Network": "Network & Infrastructure",
    "Software": "Software & Lab Provisioning",
    "Hardware": "Hardware & Peripherals",
}


def determine_priority(location: str, category: str, description: str) -> str:
    text = f"{location} {category} {description}".lower()
    if "exam" in text or "locked out" in text or "dropping connections" in text:
        return "High"
    if category in {"Classroom AV", "Network", "Account Access"}:
        return "Medium"
    return "Normal"


def route_tickets(csv_path: Path) -> list[dict]:
    routed = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            category = row["category"].strip()
            location = row["location"].strip()
            description = row["description"].strip()
            priority = determine_priority(location, category, description)
            assigned_queue = QUEUE_MAP.get(category, "General IT Helpdesk")
            routed.append(
                {
                    "ticket_id": row["ticket_id"].strip(),
                    "submitted_at": row["submitted_at"].strip(),
                    "location": location,
                    "category": category,
                    "priority": priority,
                    "assigned_queue": assigned_queue,
                    "description": description,
                    "status": row["status"].strip(),
                }
            )
    return routed


def build_markdown_summary(routed: list[dict]) -> str:
    priority_counts = Counter(t["priority"] for t in routed)
    queue_counts = Counter(t["assigned_queue"] for t in routed)

    lines = [
        "# Automated Ticket Triage Summary",
        "",
        f"**Total Tickets Processed:** {len(routed)}",
        "",
        "## Breakdown by Priority",
        "",
        "| Priority | Count |",
        "| :--- | ---: |",
    ]
    for level in ("High", "Medium", "Normal"):
        lines.append(f"| {level} | {priority_counts.get(level, 0)} |")

    lines.extend(
        [
            "",
            "## Breakdown by Assigned Queue",
            "",
            "| Assigned Queue | Count |",
            "| :--- | ---: |",
        ]
    )
    for queue, count in queue_counts.most_common():
        lines.append(f"| {queue} | {count} |")

    lines.extend(
        [
            "",
            "## High-Priority Tickets Requiring Immediate Action",
            "",
        ]
    )
    high_tickets = [t for t in routed if t["priority"] == "High"]
    if high_tickets:
        for t in high_tickets:
            lines.append(
                f"- **{t['ticket_id']}** ({t['location']} → *{t['assigned_queue']}*): {t['description']}"
            )
    else:
        lines.append("- None")

    return "\n".join(lines) + "\n"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    routed = route_tickets(INPUT_CSV)

    json_out = OUTPUT_DIR / "routed_tickets.json"
    md_out = OUTPUT_DIR / "triage_summary.md"

    json_out.write_text(json.dumps(routed, indent=2), encoding="utf-8")
    md_out.write_text(build_markdown_summary(routed), encoding="utf-8")

    print(f"Processed {len(routed)} tickets -> {json_out.name}, {md_out.name}")


if __name__ == "__main__":
    main()

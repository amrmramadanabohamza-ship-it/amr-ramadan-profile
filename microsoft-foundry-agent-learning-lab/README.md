# Microsoft Foundry Agent Learning Lab

A scoped, practical learning lab exploring AI agent design, system instructions, behavioral guardrails, and evaluation scenarios—built around a realistic **Educational IT Support Triage Agent** use case.

> **Status:** Active (`v1.0`)  
> **Maintainer:** Amr Ramadan — IT & Digital Learning Manager  
> **Context:** Applied learning companion to *Microsoft Applied Skills: Get started developing agents in Microsoft Foundry*.

## Lab Objectives

1. Define clear **agent roles, boundaries, and escalation rules** in a structured specification.
2. Separate **self-service troubleshooting** from **human IT escalation** (e.g., hardware faults, account lockouts, exam-hall incidents).
3. Document **repeatable test scenarios** to evaluate response accuracy, tone, and guardrail adherence before deployment.

## Repository Structure

```text
microsoft-foundry-agent-learning-lab/
├── README.md
├── specs/
│   └── it-support-triage-agent-spec.md
├── evaluations/
│   └── test-scenarios.md
└── notes/
    └── foundry-lab-observations.md
```

## Included Artifacts

| File | Purpose |
| :--- | :--- |
| [IT Support Triage Agent Spec](./specs/it-support-triage-agent-spec.md) | System instructions, scope boundaries, and structured triage output format |
| [Evaluation Test Scenarios](./evaluations/test-scenarios.md) | Five realistic campus IT test cases with expected agent behavior |
| [Foundry Lab Observations](./notes/foundry-lab-observations.md) | Key takeaways on instruction design, grounding, and safe escalation |

## Disclaimer

This repository contains **design specifications, prompt patterns, and evaluation documentation** for educational and portfolio demonstration purposes. No API keys, credentials, or institutional production data are stored here.

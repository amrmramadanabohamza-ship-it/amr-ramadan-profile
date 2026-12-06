# Foundry Lab Observations & Key Takeaways

Notes recorded while designing and testing scoped agent specifications in this learning lab:

1. **Narrow Scope Beats Broad Instructions:** Defining exactly what the agent *must not* do (e.g., no password handling, no hardware disassembly, no out-of-scope tasks) improves reliability more than adding extra descriptive adjectives.
2. **Structured Outputs Simplify Operations:** Requiring a predictable JSON escalation block bridges the gap between conversational AI and real IT ticketing workflows.
3. **Priority Rules Need Explicit Triggers:** Time-sensitive environments like examination halls require explicit escalation triggers so the agent does not waste instructional time on multi-turn troubleshooting.
4. **Evaluation Before Deployment:** Testing against edge cases (out-of-scope requests, sensitive data prompts, urgent incidents) reveals instruction gaps early.

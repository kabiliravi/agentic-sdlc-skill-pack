# Component relationships

![Component relationships workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Read inputs/connections.csv.
2. Identify source and destination.
3. Check protocol fields.
4. Construct component graph.
5. Generate components.drawio.
6. Review trust boundaries.

Explain why each dependency exists and mark sensitive flows for security review.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For architecture-detailed-design, what evidence should I gather before I proceed from "Check protocol fields" to "Construct component graph"? How can I verify the result of "Review trust boundaries"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

# Backlog construction

![Backlog construction workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Read inputs/backlog.csv.
2. Check capability and epic.
3. Link stories to requirements.
4. Review acceptance criteria.
5. Build product-backlog.xlsx.
6. Check exported story IDs.

Keep stable external IDs for later synchronization and investigate duplicate stories.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For backlog-capability-epic-story, what evidence should I gather before I proceed from "Link stories to requirements" to "Review acceptance criteria"? How can I verify the result of "Check exported story IDs"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

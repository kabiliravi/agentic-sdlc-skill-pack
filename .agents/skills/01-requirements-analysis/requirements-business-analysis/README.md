# Requirements traceability

![Requirements traceability workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Read inputs/requirements.csv.
2. Validate required columns.
3. Review owners and priorities.
4. Assign requirement IDs.
5. Preview requirements register.
6. Approve acceptance methods.

Separate assumptions from confirmed statements. Require an observable acceptance method.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For requirements-business-analysis, what evidence should I gather before I proceed from "Review owners and priorities" to "Assign requirement IDs"? How can I verify the result of "Approve acceptance methods"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

# Repository topology

![Repository topology workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Read inputs/repositories.csv.
2. Check repository names.
3. Map owners and components.
4. Review requested visibility.
5. Preview repositories.csv.
6. Approve creation separately.

Keep private work private and check ownership before creating or publishing repositories.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For repo-topology-bootstrap, what evidence should I gather before I proceed from "Map owners and components" to "Review requested visibility"? How can I verify the result of "Approve creation separately"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

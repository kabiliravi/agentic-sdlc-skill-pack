# Tracker import preview

![Tracker import preview workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Read outputs/stories.csv.
2. Choose Jira or Azure DevOps.
3. Validate unique external IDs.
4. Map work item fields.
5. Generate import CSV.
6. Reconcile against tracker.

This CLI prepares a dry run. Review parent links and existing edits before importing.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For jira-ado-backlog-sync, what evidence should I gather before I proceed from "Validate unique external IDs" to "Map work item fields"? How can I verify the result of "Reconcile against tracker"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

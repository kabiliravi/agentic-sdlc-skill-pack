# Build a source manifest

![Build a source manifest workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Choose project root.
2. Inspect inputs directory.
3. Identify source documents.
4. Assign source identifiers.
5. Preview input-manifest.csv.
6. Review gaps with owners.

A missing source requires clarification. Downstream artifacts must retain the source identifiers.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For sdlc-master-orchestrator, what evidence should I gather before I proceed from "Identify source documents" to "Assign source identifiers"? How can I verify the result of "Review gaps with owners"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

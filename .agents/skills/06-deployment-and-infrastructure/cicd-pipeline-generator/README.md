# Pipeline generation

![Pipeline generation workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Choose repository slug.
2. Select CI provider.
3. Choose build tool.
4. Map tool to test command.
5. Generate CI template and matrix.
6. Review release controls.

Confirm secrets, agent labels and required approvals on the actual CI platform before enabling.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For cicd-pipeline-generator, what evidence should I gather before I proceed from "Choose build tool" to "Map tool to test command"? How can I verify the result of "Review release controls"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

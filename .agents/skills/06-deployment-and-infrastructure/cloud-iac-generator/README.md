# Cloud IaC generation

![Cloud IaC generation workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Choose cloud and environment.
2. Select approved region.
3. Pin provider version.
4. Map provider settings.
5. Generate main.tf.json.
6. Review a separate plan.

The generated provider configuration is a starting point. Check identity, remote state and costs before applying.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For cloud-iac-generator, what evidence should I gather before I proceed from "Pin provider version" to "Map provider settings"? How can I verify the result of "Review a separate plan"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

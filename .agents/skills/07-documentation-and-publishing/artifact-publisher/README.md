# Artifact publication review

![Artifact publication review workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Read inputs/publication.csv.
2. Confirm artifact path.
3. Review data classification.
4. Validate intended destination.
5. Create publication manifest.
6. Authorize external release.

Keep restricted artifacts out of public destinations. Confirm the audience independently.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For artifact-publisher, what evidence should I gather before I proceed from "Review data classification" to "Validate intended destination"? How can I verify the result of "Authorize external release"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

# Package a skill catalog

![Package a skill catalog workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Choose source checkout.
2. Specify version and name.
3. Validate skill metadata.
4. Review included files.
5. Build local ZIP.
6. Inspect extracted launchers.

Untracked, nonignored files can enter a release. Inspect the archive for sensitive artifacts before distribution.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For skill-plugin-release, what evidence should I gather before I proceed from "Validate skill metadata" to "Review included files"? How can I verify the result of "Inspect extracted launchers"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

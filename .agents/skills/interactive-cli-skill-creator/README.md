# Create a standalone skill

![Create a standalone skill workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Choose trusted checkout.
2. Set category and skill name.
3. Describe tools and purpose.
4. Preview shared files.
5. Approve scaffold generation.
6. Test menu and cancellation.

Implement domain logic after generation. Keep optional dependencies lazy and preserve approval prompts.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For interactive-cli-skill-creator, what evidence should I gather before I proceed from "Describe tools and purpose" to "Preview shared files"? How can I verify the result of "Test menu and cancellation"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

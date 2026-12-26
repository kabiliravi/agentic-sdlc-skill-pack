# Decision rules and tests

![Decision rules and tests workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Read inputs/decisions.csv.
2. Verify rule identifiers.
3. Review expected values.
4. Generate decision module.
5. Generate test fixtures.
6. Run in an isolated environment.

Generated tests mirror supplied decisions. Add independent negative cases before relying on coverage.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For application-code-unit-tests, what evidence should I gather before I proceed from "Review expected values" to "Generate decision module"? How can I verify the result of "Run in an isolated environment"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

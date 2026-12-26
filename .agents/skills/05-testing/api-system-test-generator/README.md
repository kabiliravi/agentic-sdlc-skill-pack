# API contract test generation

![API contract test generation workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Read inputs/api-tests.csv.
2. Validate IDs and paths.
3. Check expected status codes.
4. Generate Python tests.
5. Review test endpoint.
6. Run on an approved test system.

Include negative cases and keep real access tokens out of fixtures and logs.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For api-system-test-generator, what evidence should I gather before I proceed from "Check expected status codes" to "Generate Python tests"? How can I verify the result of "Run on an approved test system"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

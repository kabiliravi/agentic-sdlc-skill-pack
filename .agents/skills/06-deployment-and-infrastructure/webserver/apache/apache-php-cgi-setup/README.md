# Apache CGI readiness

![Apache CGI readiness workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Choose target host.
2. Inspect PHP and Apache.
3. Review CGI handler plan.
4. Approve setup separately.
5. Run Apache configtest.
6. Verify php-cgi version.

Review the handler scope and exposure. Validate with a non-sensitive test endpoint and remove test files.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For apache-php-cgi-setup, what evidence should I gather before I proceed from "Review CGI handler plan" to "Approve setup separately"? How can I verify the result of "Verify php-cgi version"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

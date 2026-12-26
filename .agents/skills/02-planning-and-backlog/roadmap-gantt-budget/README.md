# Schedule and budget modeling

![Schedule and budget modeling workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Walk through the task

1. Read inputs/tasks.csv.
2. Check owners and durations.
3. Review daily rates.
4. Calculate task effort and cost.
5. Build project-plan.xlsx.
6. Validate assumptions and dates.

Test a delay scenario and identify the work that drives the budget. Rates are planning inputs.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For roadmap-gantt-budget, what evidence should I gather before I proceed from "Review daily rates" to "Calculate task effort and cost"? How can I verify the result of "Validate assumptions and dates"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

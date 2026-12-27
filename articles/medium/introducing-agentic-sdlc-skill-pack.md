# What should happen when someone clicks Export twice?

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

*An introduction to the Agentic SDLC Skill Pack, from a one-line feature request to a test that can catch the wrong implementation.*

![A single export button branches into two identical reports](introducing-agentic-sdlc-skill-pack.png)

I once asked a command-line tool to start a Jenkins build. It came back with a build number, a failure and a convincing explanation of what went wrong.

There was one problem. The build was from yesterday.

When I opened Jenkins, I could see the old failure. I couldn’t tell from the tool’s response whether my new request had even made it into the queue. And because the job could deploy an application, I had a reason to hesitate before pressing Build again.

That experience changed the question I ask when I read a requirement like this one.

> A customer can export their monthly report.

**What should the customer do if they click Export and nothing happens?**

Let’s use a fictional reporting application to follow that question through the [Agentic SDLC Skill Pack](https://github.com/kabiliravi/agentic-sdlc-skill-pack). You can try the first part locally with a CSV file. You won’t need a model subscription, a cloud account or a ticketing system.

## Three people could ship three different features

Imagine a customer clicks Export. The server accepts the request, but the browser loses the response. Five seconds later, the customer clicks again.

A front-end developer might disable the button until the request finishes. A back-end developer might create a job for each request and return a tracking number. A tester might click once, wait for the download and check that the totals match.

All three could point to the original sentence and say they’d covered it. The customer could still end up with two exports.

Before writing a story, I’d bring one concrete choice to the product owner. If the browser retries the same operation, should the customer get a second report or a way to find the first one?

For this example, suppose we agree on the following behavior.

> If the same customer retries an identical export with the same request key within ten minutes, return the original job ID and create no additional job.

That sentence gives us something we can observe. It also leaves a useful distinction intact. A customer might deliberately request a fresh copy of the same report. Selecting the same month twice doesn’t tell us whether the second click was a retry.

## Where the skill pack fits

The repository contains 16 skills covering requirements, planning, architecture, development, testing, delivery and supporting tools. I use the term *skill* for a folder that gives a person and an AI assistant a shared procedure.

Take [requirements-business-analysis](https://github.com/kabiliravi/agentic-sdlc-skill-pack/tree/main/.agents/skills/01-requirements-analysis/requirements-business-analysis). Its README describes the review. Its `SKILL.md` gives an assistant instructions for the work. Its Python script takes structured input and produces a draft requirements register.

There’s a small detail in the [catalog code](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/.agents/skills/common/catalog.py) that I particularly like. The terminal walkthrough reads the numbered steps straight from the README. If a team adds a review step to that section, the next person opening the walkthrough sees it.

Changing the checklist won’t change the Python validation rules. If the team wants to enforce the new rule, that deserves its own code change and test.

![Requirements traceability workflow from input review to acceptance methods](https://raw.githubusercontent.com/kabiliravi/agentic-sdlc-skill-pack/main/.agents/skills/01-requirements-analysis/requirements-business-analysis/assets/workflow.png)

## Try one requirement in the terminal

Use Bash or Git Bash with Git and Python 3.11 or newer. Clone the repository and make a fresh directory for the example so you can experiment without touching a real project.

```bash
git clone https://github.com/kabiliravi/agentic-sdlc-skill-pack.git
cd agentic-sdlc-skill-pack
demo=$(mktemp -d)
mkdir "$demo/inputs"
cat > "$demo/inputs/requirements.csv" <<'CSV'
type,statement,source,priority,owner,acceptance_method
functional,"Retrying the same export within 10 minutes with the same customer, payload and request key returns the original job ID",review-01,high,Reporting team,"Retry after losing the first response and verify one job exists"
CSV
python -c "from pathlib import Path; import sys; print(Path(sys.argv[1]).resolve())" "$demo"
bash .agents/skills/start.sh
```

Copy the absolute project path printed just before the catalog opens. On Windows, the Python command gives you the path in the format the local Python process understands.

1. Open **01-requirements-analysis** and highlight **requirements-business-analysis**. If the catalog is in flat view, highlight the skill directly.
2. Press **!** to open the six-step walkthrough. Use **D** to mark a step reviewed and advance, or **O** to open the skill from the current step.
3. Choose **L** for this machine. In the skill menu, press **O** to choose the project folder and paste the path you copied.
4. Press **G** to preview the register. At the CSV prompt, use `inputs/requirements.csv`.

The preview should show one requirement for review, a proposed `requirements-register.csv` and a manifest. You’ll also see reminders about missing project configuration and standards. We deliberately started with an almost empty directory.

The first row gets the ID `REQ-0001` and the status `draft`. The generator assigns IDs in row order. If you reorder the input and generate a fresh register, the IDs can change. Keep that in mind before using one as a permanent reference in a backlog.

## My favorite part of this demo is making it fail

Leave the preview open. In a text editor, change **10 minutes** to **15 minutes** in the input CSV and save it.

Now choose **W** and type **WRITE**. The tool should stop with this message.

```text
Source changed. Preview again.
```

The [shared phase script](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/.agents/skills/common/phase.py) recorded a checksum when it read the input. It checks the file again before writing. The person who reviewed the ten-minute rule never saw the fifteen-minute version.

Restore the agreed ten minutes, save the CSV, then use **G** again. Review the new preview, choose **W**, type **WRITE** and press **T** to verify the saved outputs. Open `outputs/requirements-register.csv` in the demo directory to read the full row.

The verification can tell me whether the saved file matches the manifest. Only the people responsible for the feature can tell me whether ten minutes is the right business rule.

## The test that would let a bug through

The [API system test generator](https://github.com/kabiliravi/agentic-sdlc-skill-pack/tree/main/.agents/skills/05-testing/api-system-test-generator) generates GET checks from a test ID, a path and an expected HTTP status. That’s useful for a quick check that an endpoint responds as expected.

Creating an export would usually involve a POST, so I’d write a separate integration test. Even there, it’s tempting to stop at the status code. Imagine the server recorded these two responses for the same request key.

```text
First attempt     202 Accepted    job ID 831
Retry             202 Accepted    job ID 832
```

Both status checks pass. The requirement fails.

I’d put a second test in the application’s integration suite. Let the first request reach the server, discard its response, then repeat the request with the same customer, payload and key. Compare the returned ID with the first job recorded by the test harness. Finally, count the jobs created for that operation.

That last check matters. A service could return the original ID and still enqueue a second job.

## Where I bring in an AI assistant

At this point I have a much better question for an assistant than “Generate tests for report exports.”

> Review REQ-0001. Identify cases where a retry could create duplicate work even if the API returns the same job ID. Separate tests we can write today from decisions we still need the product owner to make.

From the skill menu, **@** opens the assistant. **R** retrieves relevant guide passages. You can choose the optional LangGraph path for retrieval, inspect the request and decide whether to type **SEND**. The [provider guide](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/.agents/skills/common/README.md) explains the available credentials and local model option.

I’d include the sanitized requirement text in the question. The guide explains the procedure. It can’t tell the assistant what the product owner decided in our example.

One question I’d take back to the team is what to do when the customer reuses the request key but changes the month. Returning the original job could give them the wrong report. Creating a new job could hide a client bug. I’d want that decision written down before either behavior became a test expectation.

## Start with one handoff

The [full catalog](https://github.com/kabiliravi/agentic-sdlc-skill-pack#illustrated-skill-catalog) includes a master orchestrator, backlog planning, architecture, CI/CD and publishing. For deployment work, phase 06 can also open the companion [agentic-devops](https://github.com/kabiliravi/agentic-devops) checkout.

My suggestion is to start with a feature your team already shipped. Pick one sentence from the original request and one test that passed. Ask whether the feature could still fail the customer while that test stays green.

For my Jenkins build, the tool could describe a real failure and still leave me wondering whether a new build existed. For the export feature, two successful responses could hide a duplicate job.

What’s the equivalent of that second job in your application?

---

[LGPL v3 or later](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/LICENSE) · [Incorporated GPL v3 terms](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/COPYING)

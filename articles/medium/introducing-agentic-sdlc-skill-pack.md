# Building the Agentic SDLC Skill Pack

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

*How I’m turning the work between a business requirement and a software release into reusable skills for developers and AI assistants.*

![Building the Agentic SDLC Skill Pack. A terminal connects requirements, architecture, development and release through a review gate.](introducing-agentic-sdlc-skill-pack.png)

The first screen I want to see when I bring an AI assistant into a software project is a list of what we know, what we’re missing and who can make the next decision.

That preference explains a lot about the [Agentic SDLC Skill Pack](https://github.com/kabiliravi/agentic-sdlc-skill-pack), an open-source project I’m building around the software development life cycle. When you run the master orchestrator’s local preview, you get two surprisingly ordinary files. One lists the source documents. The other lists the decisions the team still needs to make.

Every decision starts as **pending**.

I put that detail first because it captures the problem I’m working on. An AI assistant can turn a paragraph into a plausible backlog in seconds. If one sentence in that paragraph was a suggestion from an early workshop, how would the developer reading story 27 know that nobody had approved it?

I want the answer to survive the trip from the workshop to the release.

## Why I put the process in a Git repository

Think about all the context a team needs to repeat when it starts a new project. What counts as an approved requirement? How do we name a component? Where do we record an architecture decision? Who owns the estimate? What evidence does a release reviewer expect?

I could put those instructions into a long prompt. Then someone would improve a copy, someone else would keep using the original, and we’d have to compare chat histories to work out why two projects produced different results.

I wanted to be able to review a change to the process the same way I review a change to code. If we decide that every requirement needs an owner and an observable acceptance method, I want to see where that rule is documented, what the tool checks and what happens when we leave a field blank.

That led me to organize the repository around **skills**. Each skill has a defined job, instructions a compatible agent can read, a guide a person can follow and scripts for the parts that can be checked or generated consistently.

## What I’ve built so far

The pack has 16 skills. Fourteen sit in eight numbered phases, from **00 Orchestration** through **07 Documentation and Publishing**. Two more help me create interactive skills and package releases of the skill pack itself.

The [master orchestrator](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/.agents/skills/00-orchestration/sdlc-master-orchestrator/SKILL.md) describes how the phases depend on each other. Each skill also works independently. A team with an approved backlog can go straight to architecture. A developer who needs a CI pipeline can start in phase 06.

Here’s how I think about the work that moves between those phases.

**Requirements and planning.** The requirements tool turns structured input into a draft register. The backlog tool groups stories under capabilities and epics. One worksheet I care about is called `Requirement_Trace`. It puts requirement IDs next to story IDs so a reviewer can ask which business decision justifies a particular piece of work.

**Architecture and development.** The architecture tool takes connections described by source, destination and protocol and builds an editable draw.io component map. Someone can move a component, question a dependency or point out a missing system. Other skills cover naming standards, repository layout, application code and unit tests.

**Testing and delivery.** The API test generator can produce Python checks for expected HTTP responses. The pipeline generator can draft configurations for Jenkins, GitHub Actions, GitLab CI and Azure Pipelines. Infrastructure and publishing have their own review steps. A generated pipeline still needs an owner to check its build environment, permissions and release policy.

The [illustrated catalog](https://github.com/kabiliravi/agentic-sdlc-skill-pack#illustrated-skill-catalog) includes the workflows and editable diagrams.

## What “agentic” means in this project

I separate three kinds of work.

An **assistant** can read source material, point out contradictions and propose a sequence of tasks. A **script** can check required columns, generate a workbook or verify that a file hasn’t changed. A **person** decides whether an assumption is acceptable and whether the project can proceed.

Take a requirement that says a service must be available during business hours. I’d ask an assistant to find every reference to business hours across the supplied documents. I’d want it to flag the difference between a support agreement that says Eastern time and a customer brief that says local time.

I can write a script that rejects an empty acceptance method. I can’t tell it which agreement the customer intended to approve. That question belongs in the review, with the conflicting sources attached.

This distinction also matters when reading the repository. The orchestration instructions describe a complete delivery process. The local orchestrator command starts with an inventory and a review register. Running it won’t create a Jira project, deploy infrastructure or certify a release.

## Take a five-minute tour with a sample project

You can see that boundary for yourself with Git, Bash or Git Bash, and Python 3.11 or newer. There’s no model account or cloud subscription involved.

```bash
git clone https://github.com/kabiliravi/agentic-sdlc-skill-pack.git
cd agentic-sdlc-skill-pack
demo=$(mktemp -d)
mkdir "$demo/inputs"
echo "Support hours follow Eastern time." > "$demo/inputs/support.md"
echo "Business hours follow customer local time." > "$demo/inputs/brief.md"
python -c "from pathlib import Path; import sys; print(Path(sys.argv[1]).resolve())" "$demo"
bash .agents/skills/start.sh
```

Copy the project path printed just before the catalog opens.

1. Open **00-orchestration** and highlight **sdlc-master-orchestrator**. If you’re in flat view, select the skill directly.
2. Press **!** to see the walkthrough. Press **O** to open the tool and choose **L** for this machine.
3. In the skill menu, press **O** to choose the project directory and paste the path you copied.
4. Press **G** to preview the files. The sample intentionally leaves out the project configuration and enterprise standards, so expect reminders about missing files.
5. To keep the drafts, choose **W**, review the destination and type **WRITE**. Press **T** to verify the saved outputs.

Open `outputs/input-manifest.csv`. You should find two source records. Open `outputs/gate-register.csv` and you’ll find eight decisions, including the requirements baseline, design review, system tests and release approval.

The inventory can tell you exactly which files were supplied. It won’t spot the time-zone conflict on its own. That’s the first review task I’d give an assistant, and I’d ask it to quote both documents before suggesting a question for the customer.

![The master orchestrator inventories source documents and identifies gaps for review.](https://raw.githubusercontent.com/kabiliravi/agentic-sdlc-skill-pack/main/.agents/skills/00-orchestration/sdlc-master-orchestrator/assets/workflow.png)

## The part that surprised me was how much terminal work I ended up doing

Once I had several skills, I kept running into the same usability questions. How do I get back to the previous step? Can I read what an option does before selecting it? If I paste a long error, can I edit out machine names and credentials before sending it anywhere?

I built shared controls for keyboard navigation, read-only help, log search and multiline editing. I also added an [interactive CLI skill creator](https://github.com/kabiliravi/agentic-sdlc-skill-pack/tree/main/.agents/skills/interactive-cli-skill-creator) so a new skill can start with those conventions.

One design decision has saved me from maintaining the same procedure in several places. The catalog reads the numbered walkthrough directly from the skill README. The wiki publisher generates its pages from those same READMEs. When I improve a review step, I can change the text once. A change to the actual validation rule still needs code and tests.

## Where LangChain and LangGraph fit

I added optional AI assistance so a developer can ask a question at the step where they’re stuck. The [AI guide](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/docs/README.md) covers the provider integrations, local model option and retrieval flow.

From a skill menu, **@** opens the assistant. **R** lets you ask a question grounded in the local guides. You can choose the LangGraph retrieval path, inspect the proposed request and decide whether to send it. The guide retrieval feature searches documentation. To review project-specific wording, I need to supply an authorized, sanitized excerpt as well.

For the example above, I’d ask the assistant to draft two acceptance tests for a customer in a different time zone, one under each interpretation. Seeing two different expected results for the same request makes the decision much easier to discuss.

## What I’m working toward

The next question I want the pack to answer well is **what needs another review when a decision changes?**

Today, the tools can record source checksums and produce a requirement-to-story worksheet. There’s still work between those two facts and a reliable report showing which stories, diagrams, tests and release decisions a changed requirement affects. A small example is the requirements generator assigning IDs in row order. Reordering a file can change those IDs. Long-lived projects need stable references across revisions.

That’s a useful test of where I take the project next. If a customer changes the definition of business hours three months into delivery, I want the team to find the affected work without rereading three months of conversations.

I’m developing the operational side in a companion repository, [agentic-devops](https://github.com/kabiliravi/agentic-devops). Phase 06 can open that catalog when the companion checkout is available. That’s where a pipeline design meets an actual build agent, a repository credential and a running service.

If you try the [Agentic SDLC Skill Pack](https://github.com/kabiliravi/agentic-sdlc-skill-pack), I’d love to hear about one handoff your team struggles with. What did the next person need to know, and where did the information get lost? A small, anonymized example in a [GitHub issue](https://github.com/kabiliravi/agentic-sdlc-skill-pack/issues) would help me decide what to build next.

## Hashtags

#AgenticAI #AgenticSDLC #SDLC #ArtificialIntelligence #GenerativeAI #AIAgents #AgentSkills #AIOrchestration #MultiAgentSystems #LangChain #LangGraph #RAG #LLMOps #SoftwareEngineering #SoftwareArchitecture #EnterpriseArchitecture #SolutionArchitecture #RequirementsEngineering #BusinessAnalysis #Agile #DevOps #CICD #HumanInTheLoop #ResponsibleAI #AIGovernance #DeveloperProductivity #WorkflowAutomation #OpenSource #GitHub #FutureOfSoftwareDevelopment #NasimKabiliravi #Kabiliravi #AgenticDevOps #AgenticEngineering #BuildingInPublic #OpenSourceJourney #EngineeringWithAI

## References

### Project code and examples

- [Master orchestrator](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/.agents/skills/00-orchestration/sdlc-master-orchestrator/scripts/cli.py) — See how the demo creates the source inventory and eight pending review decisions.
- [Shared phase runner](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/.agents/skills/common/phase.py) — Follow a draft through preview, source checks, writing and verification.
- [Backlog workbook generator](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/.agents/skills/02-planning-and-backlog/backlog-capability-epic-story/scripts/cli.py) — Inspect how the workbook links stories to requirement IDs.
- [AI retrieval implementation](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/.agents/skills/common/enterprise_ai.py) — Explore how the pack retrieves guide passages and uses LangGraph.

### Official specifications and documentation

- [Agent Skills specification](https://agentskills.io/specification) — Understand the skill directory structure and required `SKILL.md` fields.
- [LangChain retrieval guide](https://docs.langchain.com/oss/python/langchain/retrieval) — Explore how documents are indexed and retrieved for a question.
- [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) — Learn how graphs coordinate stateful workflows and human review.
- [GitHub Actions workflows](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows) — Review the events, jobs and steps behind automated wiki publishing.

---

[LGPL v3 or later](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/LICENSE) · [Incorporated GPL v3 terms](https://github.com/kabiliravi/agentic-sdlc-skill-pack/blob/main/COPYING)

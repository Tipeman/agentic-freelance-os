# Agentic Freelance OS

Agentic Freelance OS is a multi-agent workflow prototype for independent developers and small AI service teams. It helps process freelance project opportunities through structured requirement analysis, fit scoring, proposal drafting, delivery planning, code draft planning, and QA review.

The project is designed for long-context and agentic coding models such as Xiaomi MiMo, Claude Code, Cursor, OpenClaw, Hermes Agent, and other OpenAI-compatible tooling.

## Why This Project Needs a High Token Plan

Freelance project work is not a single prompt task. A useful agent pipeline must repeatedly read long project descriptions, infer client intent, compare technical fit, generate tailored proposals, draft implementation plans, review risks, and improve the output through critic loops.

For each project opportunity, the expected workflow contains:

| Stage | Purpose | Estimated Tokens |
| --- | --- | --- |
| Requirement analysis | Convert client text into structured goals, deliverables, constraints, risks | 2k - 5k |
| Fit scoring | Evaluate budget, technical fit, effort, likelihood of winning | 1k - 2k |
| Proposal drafting | Generate a client-specific proposal with scope and milestones | 2k - 6k |
| Delivery planning | Produce architecture, task breakdown, assumptions, acceptance criteria | 3k - 8k |
| Code draft planning | Generate implementation outline or starter code plan | 5k - 15k |
| QA review | Critic pass for missing details, risks, contradictions, hallucination | 3k - 6k |

Estimated total per opportunity: **16k - 42k tokens** before retries and refinement loops.

At 50 to 200 opportunities per day, this becomes a real high-throughput AI workflow rather than casual chat usage.

## Workflow

```mermaid
flowchart LR
    A[Project Intake] --> B[Requirement Analyst]
    B --> C[Fit Scoring Agent]
    C --> D[Proposal Agent]
    D --> E[Delivery Planner]
    E --> F[Code Draft Planner]
    F --> G[QA Critic]
    G --> H[Final Opportunity Brief]
```

## Current Prototype

This repository currently contains a runnable local demo:

- Loads sample freelance opportunities from JSON.
- Runs deterministic analysis logic that mirrors the planned agent stages.
- Produces a structured opportunity brief.
- Demonstrates the output format that future LLM agents will fill with richer reasoning.

Run it locally:

```bash
python src/main.py --project-file data/sample_projects.json
```

Generate Markdown output:

```bash
python src/main.py --project-file data/sample_projects.json --format markdown
```

## Planned MiMo Integration

The next implementation step is to replace deterministic placeholder analysis with model-backed agents using Xiaomi MiMo API through OpenAI-compatible clients.

Planned agent roles:

- Requirement Analyst Agent
- Fit Scoring Agent
- Proposal Agent
- Delivery Planner Agent
- Code Draft Planner Agent
- QA Critic Agent
- Memory and Feedback Agent

## Evidence for Xiaomi MiMo Orbit Application

This repository is intended to support an application for Xiaomi MiMo Orbit creator token allocation. Supporting materials are available in:

- [Token usage plan](docs/token-plan.md)
- [Application answers](docs/application-answers.md)
- [Screenshot plan](docs/screenshot-plan.md)
- [Roadmap](docs/roadmap.md)

## Integrity Statement

This repository does not claim production traffic, paid revenue, historical token usage, or completed customer delivery unless separately verified. The current state is a prototype and application package showing a credible high-token workflow, a runnable demo, and a concrete implementation roadmap.


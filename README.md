# Agentic Freelance OS

A multi-agent workflow system for independent developers and small AI service teams. Automates freelance project processing — from opportunity intake through requirement analysis, fit scoring, proposal generation, delivery planning, and QA review.

## Features

- **Multi-stage agent pipeline** — Each project opportunity flows through 6 specialized analysis stages
- **Smart scoring engine** — Budget, scope, and signal-based fit evaluation
- **Proposal generation** — Tailored client proposals with scope and milestones
- **Delivery planning** — Architecture, task breakdown, acceptance criteria
- **QA critic loop** — Automated review for risks, contradictions, and gaps
- **Markdown output** — Clean structured briefs for human review

## Architecture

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

## Supported Models

Designed for long-context and agentic coding models:

- **Xiaomi MiMo V2.5 Pro** — Primary reasoning model
- **Xiaomi MiMo V2.5** — Multimodal support (text, image, video, audio)
- **Xiaomi MiMo TTS** — Voice synthesis for audio deliverables
- Claude Code / Cursor / OpenCode / Cline
- Any OpenAI-compatible API endpoint

## Quick Start

```bash
# Clone
git clone https://github.com/Tipeman/agentic-freelance-os.git
cd agentic-freelance-os

# Install dependencies
pip install -r requirements.txt

# Run with sample data
python src/main.py --project-file data/sample_projects.json

# Generate Markdown output
python src/main.py --project-file data/sample_projects.json --format markdown
```

## Token Consumption Model

Each project opportunity requires ~16k-42k tokens across all stages. At scale (50-200 opportunities/day), this becomes a high-throughput workflow.

| Stage | Purpose | Est. Tokens |
| --- | --- | --- |
| Requirement analysis | Structured goals, deliverables, risks | 2k - 5k |
| Fit scoring | Budget/technical fit evaluation | 1k - 2k |
| Proposal drafting | Client-specific proposal | 2k - 6k |
| Delivery planning | Architecture, milestones, acceptance | 3k - 8k |
| Code draft planning | Implementation outline | 5k - 15k |
| QA review | Risk and quality check | 3k - 6k |

**Estimated per-opportunity total: 16k - 42k tokens** (before retries and refinement loops)

At 50-200 opportunities per day, daily consumption reaches 800k - 8.4M tokens — making a high-tier token plan essential for continuous operation.

## Roadmap

- [x] Deterministic analysis prototype
- [x] Sample data and demo pipeline
- [x] Token consumption model documentation
- [ ] MiMo API adapter (OpenAI-compatible)
- [ ] LLM-backed agent roles (replacing deterministic scoring)
- [ ] Multi-project batch processing
- [ ] Feedback memory and learning loop
- [ ] Web UI for pipeline management

## Contributing

Contributions welcome. Open an issue or submit a pull request.

## License

MIT

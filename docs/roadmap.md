# Roadmap

## Phase 1: Repository and Application Package

Status: current phase.

- Create project README.
- Add token usage plan.
- Add application answers.
- Add runnable local demo.
- Add sample input data and sample output.

## Phase 2: MiMo API Adapter

- Add OpenAI-compatible client configuration.
- Support model name, base URL, API key, and timeout through environment variables.
- Add token usage logging.
- Add retry and error handling.

## Phase 3: Agent Pipeline

- Replace deterministic placeholder analysis with LLM-backed agents.
- Add separate prompts for analyst, scorer, proposal writer, planner, and critic.
- Add JSON schema validation for each stage.
- Save intermediate artifacts for auditability.

## Phase 4: Evaluation Layer

- Create a small benchmark set of freelance opportunities.
- Compare short-context and long-context output quality.
- Track manual correction time, missing-risk count, and proposal readiness.
- Run prompt variants and record the best configuration.

## Phase 5: Practical Workflow

- Add import/export for real project opportunities.
- Add memory of accepted and rejected opportunity patterns.
- Add human review queue.
- Add final proposal export.


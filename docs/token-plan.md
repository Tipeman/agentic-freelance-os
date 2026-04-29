# Token Usage Plan

## Overview

Agentic Freelance OS is designed as a multi-agent pipeline that processes freelance project opportunities at scale. Each opportunity goes through multiple stages, including requirement analysis, fit scoring, proposal generation, delivery planning, code draft planning, and QA review.

This token plan is written for the Xiaomi MiMo Orbit application. It explains why a high allocation such as Max Plan is useful for this project.

## Per-Opportunity Token Model

| Stage | What Happens | Estimated Tokens |
| --- | --- | --- |
| Requirement Analysis | Parse project description, client intent, constraints, deliverables, missing information | 2k - 5k |
| Fit Scoring | Score opportunity by budget, technical match, delivery complexity, client clarity | 1k - 2k |
| Proposal Generation | Draft tailored proposal, scope, milestones, risk notes, questions to ask client | 2k - 6k |
| Solution Planning | Generate architecture, implementation phases, dependency plan, acceptance criteria | 3k - 8k |
| Code Draft Planning | Produce code structure, starter modules, test plan, implementation notes | 5k - 15k |
| QA / Critic Review | Review proposal and plan for hallucination, missing assumptions, contradictions | 3k - 6k |

Estimated total per opportunity: **16k - 42k tokens**.

## Daily Workload Scenarios

| Opportunities Per Day | Estimated Daily Usage |
| --- | --- |
| 50 | 800k - 2.1M tokens |
| 100 | 1.6M - 4.2M tokens |
| 200 | 3.2M - 8.4M tokens |

This estimate excludes retry loops, prompt variants, memory summarization, dataset evaluation, and model comparison tests.

## Why Max Plan Is Justified

The project benefits from a high token allocation because it requires:

- Long project descriptions and client context.
- Multi-agent decomposition instead of single-turn chat.
- Proposal, code, and QA loops for the same opportunity.
- Batch processing of many opportunities.
- Evaluation runs comparing prompt versions and agent roles.
- Long-context reuse across prior opportunities and user feedback.

## Planned Usage of Xiaomi MiMo

The first month of token usage will focus on:

1. Building an OpenAI-compatible MiMo client adapter.
2. Running batch analysis on sample project opportunities.
3. Testing long-context proposal generation.
4. Running QA critic loops on generated outputs.
5. Comparing short-context vs long-context workflow quality.
6. Recording token usage, latency, error rate, and output quality.

## Usage Measurement

The project will track:

- Number of opportunities processed.
- Tokens consumed per stage.
- Retry count per stage.
- Proposal acceptance readiness score.
- QA critic issue count.
- Manual correction time saved.

## Integrity Boundary

This plan is an estimate for a prototype and evaluation workflow. It does not claim already-consumed token volume or production usage. Actual usage will be measured after MiMo API access is available.


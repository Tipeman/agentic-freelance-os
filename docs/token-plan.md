# Token Usage Model

## Overview

Agentic Freelance OS is designed as a multi-agent pipeline that processes freelance project opportunities at scale. Each opportunity goes through multiple stages, including requirement analysis, fit scoring, proposal generation, delivery planning, code draft planning, and QA review.

## Per-Opportunity Token Model

| Stage | Purpose | Est. Tokens |
| --- | --- | --- |
| Requirement analysis | Convert client text into structured goals, deliverables, constraints, risks | 2k - 5k |
| Fit scoring | Evaluate budget, technical fit, effort, likelihood of winning | 1k - 2k |
| Proposal drafting | Generate a client-specific proposal with scope and milestones | 2k - 6k |
| Delivery planning | Produce architecture, task breakdown, assumptions, acceptance criteria | 3k - 8k |
| Code draft planning | Generate implementation outline or starter code plan | 5k - 15k |
| QA review | Critic pass for missing details, risks, contradictions, hallucination | 3k - 6k |

**Total per opportunity: 16k - 42k tokens** (before retries and refinement loops)

## Daily Scale Scenarios

| Scenario | Opportunities/Day | Daily Tokens | Monthly Tokens |
| --- | --- | --- | --- |
| Solo developer | 10-20 | 160k - 840k | 5M - 25M |
| Small team | 50-100 | 800k - 4.2M | 24M - 126M |
| High-throughput | 100-200 | 1.6M - 8.4M | 48M - 252M |

## Why High Token Allocation Matters

This is not a single-prompt chatbot. The pipeline requires:
- Multiple LLM calls per opportunity (6+ stages)
- Retry and refinement loops within each stage
- Long-context processing (full project descriptions, prior proposals)
- Critic passes that re-read and verify prior outputs

A high token plan enables continuous batch processing without hitting rate limits or quota exhaustion mid-workflow.

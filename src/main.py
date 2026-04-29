from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class OpportunityBrief:
    project_id: str
    title: str
    score: int
    recommendation: str
    risk_level: str
    proposal_angle: str
    delivery_plan: list[str]
    qa_notes: list[str]


def load_projects(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("Project file must contain a JSON list.")
    return data


def score_project(project: dict[str, Any]) -> int:
    score = 50
    budget = int(project.get("budget_usd") or 0)
    description = str(project.get("description") or "")
    signals = set(project.get("client_signals") or [])

    if budget >= 2000:
        score += 20
    elif budget >= 800:
        score += 12
    elif budget >= 300:
        score += 6

    if len(description) > 180:
        score += 10
    if "clear deliverable" in signals or "specific pain" in signals:
        score += 10
    if "risk of vague scope" in signals:
        score -= 8
    if "needs architecture" in signals:
        score += 5

    return max(0, min(score, 100))


def build_delivery_plan(project: dict[str, Any]) -> list[str]:
    skills = ", ".join(project.get("skills") or [])
    return [
        "Clarify success criteria and final deliverables.",
        f"Confirm technical stack and required skills: {skills}.",
        "Create a minimal implementation plan with milestones.",
        "Deliver a first working version for client review.",
        "Run QA review and prepare handoff notes.",
    ]


def analyze_project(project: dict[str, Any]) -> OpportunityBrief:
    score = score_project(project)
    risk_level = "low" if score >= 78 else "medium" if score >= 60 else "high"
    recommendation = "prioritize" if score >= 75 else "review manually" if score >= 60 else "skip or ask clarifying questions"

    title = str(project.get("title") or "Untitled project")
    budget = project.get("budget_usd", "unknown")

    proposal_angle = (
        f"Position the proposal around fast requirement clarification, a small first milestone, "
        f"and measurable delivery for a ${budget} budget."
    )

    qa_notes = [
        "Do not overpromise production readiness before seeing the full codebase or documents.",
        "Ask for examples, access requirements, and acceptance criteria before final quote.",
        "Keep the first milestone narrow enough to prove value quickly.",
    ]

    return OpportunityBrief(
        project_id=str(project.get("id") or "unknown"),
        title=title,
        score=score,
        recommendation=recommendation,
        risk_level=risk_level,
        proposal_angle=proposal_angle,
        delivery_plan=build_delivery_plan(project),
        qa_notes=qa_notes,
    )


def render_markdown(briefs: list[OpportunityBrief]) -> str:
    sections = ["# Agentic Freelance OS Sample Output"]
    for brief in briefs:
        sections.append(f"## {brief.title}")
        sections.append(f"- Project ID: {brief.project_id}")
        sections.append(f"- Fit score: {brief.score}/100")
        sections.append(f"- Recommendation: {brief.recommendation}")
        sections.append(f"- Risk level: {brief.risk_level}")
        sections.append(f"- Proposal angle: {brief.proposal_angle}")
        sections.append("")
        sections.append("Delivery plan:")
        sections.extend(f"- {item}" for item in brief.delivery_plan)
        sections.append("")
        sections.append("QA notes:")
        sections.extend(f"- {item}" for item in brief.qa_notes)
        sections.append("")
    return "\n".join(sections).strip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Agentic Freelance OS local demo.")
    parser.add_argument("--project-file", type=Path, default=Path("data/sample_projects.json"))
    parser.add_argument("--format", choices=["json", "markdown"], default="json")
    args = parser.parse_args()

    projects = load_projects(args.project_file)
    briefs = [analyze_project(project) for project in projects]

    if args.format == "markdown":
        print(render_markdown(briefs))
        return

    print(json.dumps([brief.__dict__ for brief in briefs], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()


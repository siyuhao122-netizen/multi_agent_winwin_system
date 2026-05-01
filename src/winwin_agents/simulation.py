from __future__ import annotations

import json
from pathlib import Path

from .agents.coordinator import CoordinatorAgent
from .agents.critic import CriticAgent
from .agents.optimizer import OptimizerAgent
from .agents.reporter import ReporterAgent
from .agents.stakeholder import StakeholderAgent
from .memory import JsonlMemory
from .models import Issue, NegotiationState, Stakeholder


def build_default_agents(stakeholders: list[Stakeholder]):
    stakeholder_agents = [StakeholderAgent(stakeholder) for stakeholder in stakeholders]
    return [*stakeholder_agents, OptimizerAgent(), CriticAgent()]


def run_simulation(
    stakeholders: list[Stakeholder],
    issues: list[Issue],
    rounds: int,
    output_dir: str | Path,
) -> NegotiationState:
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    state = NegotiationState(stakeholders=stakeholders, issues=issues)
    memory = JsonlMemory(output_path / "events.jsonl")
    coordinator = CoordinatorAgent(build_default_agents(stakeholders), memory=memory)
    final_state = coordinator.run(state, rounds=rounds)

    reporter = ReporterAgent()
    report = reporter.render_report(final_state)
    (output_path / "report.md").write_text(report, encoding="utf-8")
    (output_path / "final_state.json").write_text(
        json.dumps(final_state.to_dict(), indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return final_state

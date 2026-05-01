from __future__ import annotations

from ..models import AgentMessage, MessageType, NegotiationState
from ..scoring import enumerate_proposals, pareto_frontier
from .base import BaseAgent


class OptimizerAgent(BaseAgent):
    """Searches the proposal space for balanced, Pareto-aware candidates."""

    def __init__(self, name: str = "optimizer"):
        super().__init__(name=name)

    def act(self, state: NegotiationState) -> list[AgentMessage]:
        candidates = enumerate_proposals(state.stakeholders, state.issues)
        frontier = pareto_frontier(candidates)
        best = max(frontier, key=lambda proposal: proposal.metrics["winwin_score"])
        best.rationale = (
            "Selected from Pareto frontier using weighted blend of average utility, "
            "minimum utility, Nash social welfare, and conflict penalty."
        )
        state.add_proposal(best)
        return [
            AgentMessage(
                sender=self.name,
                message_type=MessageType.PROPOSAL,
                content=f"Optimizer selected {best.proposal_id} with score {best.metrics['winwin_score']}.",
                data={
                    "selected_proposal": best.to_dict(),
                    "candidate_count": len(candidates),
                    "pareto_frontier_count": len(frontier),
                },
            )
        ]

from __future__ import annotations

from ..models import AgentMessage, MessageType, NegotiationState, Stakeholder
from ..scoring import build_proposal
from .base import BaseAgent


class StakeholderAgent(BaseAgent):
    """Agent that advocates for one stakeholder while allowing concessions."""

    def __init__(self, stakeholder: Stakeholder):
        super().__init__(name=f"stakeholder:{stakeholder.name}")
        self.stakeholder = stakeholder

    def act(self, state: NegotiationState) -> list[AgentMessage]:
        selected = {}
        for issue in state.issues:
            best_option = max(
                issue.options,
                key=lambda option: build_proposal(
                    proposal_id="tmp",
                    stakeholders=[self.stakeholder],
                    selected_options={issue.name: option},
                    rationale="single-issue preference check",
                ).utilities[self.stakeholder.name],
            )
            selected[issue.name] = best_option

        proposal = build_proposal(
            proposal_id=f"{self.stakeholder.name.lower()}-round-{state.round_index}",
            stakeholders=state.stakeholders,
            selected_options=selected,
            rationale=f"{self.stakeholder.name} proposes the options that maximize its signed weighted utility.",
        )

        return [
            AgentMessage(
                sender=self.name,
                message_type=MessageType.PROPOSAL,
                content=(
                    f"{self.stakeholder.name} preferred proposal has win-win score "
                    f"{proposal.metrics['winwin_score']}."
                ),
                data={"proposal": proposal.to_dict()},
            )
        ]

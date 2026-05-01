from __future__ import annotations

from ..models import AgentMessage, MessageType, NegotiationState
from .base import BaseAgent


class CriticAgent(BaseAgent):
    """Checks whether the current best proposal clears stakeholder veto thresholds."""

    def __init__(self, name: str = "critic"):
        super().__init__(name=name)

    def act(self, state: NegotiationState) -> list[AgentMessage]:
        if not state.proposals:
            return [
                AgentMessage(
                    sender=self.name,
                    message_type=MessageType.CRITIQUE,
                    content="No proposal available for critique.",
                )
            ]

        proposal = max(state.proposals, key=lambda item: item.metrics["winwin_score"])
        blockers = []
        accepted = []
        thresholds = {stakeholder.name: stakeholder.veto_threshold for stakeholder in state.stakeholders}
        for name, utility in proposal.utilities.items():
            if utility < thresholds[name]:
                blockers.append(name)
            else:
                accepted.append(name)
        proposal.blocked_by = blockers
        proposal.accepted_by = accepted

        if blockers:
            content = (
                f"Proposal {proposal.proposal_id} is blocked by {', '.join(blockers)}. "
                "Increase their utility or relax constraints before finalizing."
            )
        else:
            content = f"Proposal {proposal.proposal_id} clears all veto thresholds."

        return [
            AgentMessage(
                sender=self.name,
                message_type=MessageType.CRITIQUE,
                content=content,
                data={"proposal": proposal.to_dict(), "thresholds": thresholds},
            )
        ]

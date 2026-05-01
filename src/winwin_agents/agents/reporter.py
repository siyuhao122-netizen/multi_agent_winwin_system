from __future__ import annotations

from ..models import AgentMessage, MessageType, NegotiationState
from .base import BaseAgent


class ReporterAgent(BaseAgent):
    """Generates a markdown decision memo from final negotiation state."""

    def __init__(self, name: str = "reporter"):
        super().__init__(name=name)

    def act(self, state: NegotiationState) -> list[AgentMessage]:
        report = self.render_report(state)
        return [
            AgentMessage(
                sender=self.name,
                message_type=MessageType.REPORT,
                content=report,
                data={"status": state.status},
            )
        ]

    def render_report(self, state: NegotiationState) -> str:
        proposal = state.final_proposal
        lines = [
            "# Multi-Agent Win-Win Decision Report",
            "",
            f"Status: **{state.status}**",
            f"Rounds: **{state.round_index}**",
            "",
        ]
        if not proposal:
            lines.append("No final proposal was generated.")
            return "\n".join(lines)

        lines.extend(
            [
                "## Final proposal",
                "",
                f"Proposal ID: `{proposal.proposal_id}`",
                "",
                "### Selected options",
                "",
            ]
        )
        for issue, option in proposal.selected_options.items():
            lines.append(f"- **{issue}**: {option}")

        lines.extend(["", "### Stakeholder utilities", ""])
        for name, utility in sorted(proposal.utilities.items()):
            lines.append(f"- **{name}**: {utility}")

        lines.extend(["", "### Win-win metrics", ""])
        for name, value in proposal.metrics.items():
            lines.append(f"- **{name}**: {value}")

        lines.extend(
            [
                "",
                "### Acceptance",
                "",
                f"Accepted by: {', '.join(proposal.accepted_by) if proposal.accepted_by else 'n/a'}",
                f"Blocked by: {', '.join(proposal.blocked_by) if proposal.blocked_by else 'none'}",
                "",
                "### Rationale",
                "",
                proposal.rationale,
            ]
        )
        return "\n".join(lines)

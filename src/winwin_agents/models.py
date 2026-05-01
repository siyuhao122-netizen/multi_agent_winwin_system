from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from enum import Enum
from typing import Any


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class MessageType(str, Enum):
    OBSERVATION = "observation"
    PROPOSAL = "proposal"
    CRITIQUE = "critique"
    DECISION = "decision"
    REPORT = "report"


@dataclass(frozen=True)
class Stakeholder:
    name: str
    weights: dict[str, float]
    veto_threshold: float = 50.0
    description: str = ""


@dataclass(frozen=True)
class Option:
    name: str
    effects: dict[str, float]
    cost: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Issue:
    name: str
    options: list[Option]


@dataclass
class Proposal:
    proposal_id: str
    selected_options: dict[str, str]
    utilities: dict[str, float]
    metrics: dict[str, float]
    rationale: str = ""
    accepted_by: list[str] = field(default_factory=list)
    blocked_by: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class AgentMessage:
    sender: str
    message_type: MessageType
    content: str
    data: dict[str, Any] = field(default_factory=dict)
    created_at: str = field(default_factory=utc_now)

    def to_dict(self) -> dict[str, Any]:
        output = asdict(self)
        output["message_type"] = self.message_type.value
        return output


@dataclass
class NegotiationState:
    stakeholders: list[Stakeholder]
    issues: list[Issue]
    round_index: int = 0
    messages: list[AgentMessage] = field(default_factory=list)
    proposals: list[Proposal] = field(default_factory=list)
    final_proposal: Proposal | None = None
    status: str = "initialized"

    def add_message(self, message: AgentMessage) -> None:
        self.messages.append(message)

    def add_proposal(self, proposal: Proposal) -> None:
        self.proposals.append(proposal)

    def to_dict(self) -> dict[str, Any]:
        return {
            "round_index": self.round_index,
            "status": self.status,
            "stakeholders": [asdict(item) for item in self.stakeholders],
            "issues": [
                {"name": issue.name, "options": [asdict(option) for option in issue.options]}
                for issue in self.issues
            ],
            "messages": [message.to_dict() for message in self.messages],
            "proposals": [proposal.to_dict() for proposal in self.proposals],
            "final_proposal": self.final_proposal.to_dict() if self.final_proposal else None,
        }

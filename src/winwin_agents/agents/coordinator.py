from __future__ import annotations

from ..memory import JsonlMemory
from ..models import AgentMessage, MessageType, NegotiationState
from .base import BaseAgent


class CoordinatorAgent(BaseAgent):
    """Runs the multi-agent negotiation loop and persists trace events."""

    def __init__(self, agents: list[BaseAgent], memory: JsonlMemory | None = None, name: str = "coordinator"):
        super().__init__(name=name)
        self.agents = agents
        self.memory = memory

    def act(self, state: NegotiationState) -> list[AgentMessage]:
        return [
            AgentMessage(
                sender=self.name,
                message_type=MessageType.OBSERVATION,
                content=f"Starting round {state.round_index} with {len(self.agents)} agents.",
            )
        ]

    def run(self, state: NegotiationState, rounds: int = 5) -> NegotiationState:
        state.status = "running"
        for round_index in range(1, rounds + 1):
            state.round_index = round_index
            for message in self.act(state):
                self._record(state, message)

            for agent in self.agents:
                for message in agent.act(state):
                    self._record(state, message)

            best = max(state.proposals, key=lambda item: item.metrics["winwin_score"], default=None)
            if best and not best.blocked_by and best.accepted_by:
                state.final_proposal = best
                state.status = "consensus"
                self._record(
                    state,
                    AgentMessage(
                        sender=self.name,
                        message_type=MessageType.DECISION,
                        content=f"Consensus reached on {best.proposal_id} in round {round_index}.",
                        data={"proposal": best.to_dict()},
                    ),
                )
                return state

        if state.proposals:
            state.final_proposal = max(state.proposals, key=lambda item: item.metrics["winwin_score"])
            state.status = "best_effort"
        else:
            state.status = "failed"
        return state

    def _record(self, state: NegotiationState, message: AgentMessage) -> None:
        state.add_message(message)
        if self.memory:
            self.memory.append(message.to_dict())

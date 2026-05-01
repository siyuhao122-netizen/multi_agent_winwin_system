from __future__ import annotations

from abc import ABC, abstractmethod

from ..models import AgentMessage, NegotiationState


class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def act(self, state: NegotiationState) -> list[AgentMessage]:
        """Return messages produced by the agent for this round."""

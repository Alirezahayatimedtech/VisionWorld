"""Behavior policy contract."""
from typing import Protocol, Any

class Policy(Protocol):
    def act(self, observation: Any, task: str, history: Any) -> Any:
        """Use only the observer's available sensory information."""
        ...

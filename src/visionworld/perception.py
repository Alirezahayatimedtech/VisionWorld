"""Planned physiological observation engine."""
from typing import Protocol, Any
from .clinical import VisualField

class PerceptionEngine(Protocol):
    def observe(self, rgb: Any, gaze_deg: tuple[float, float],
                field: VisualField) -> Any:
        """Return a constrained observation, not an asserted subjective percept."""
        ...

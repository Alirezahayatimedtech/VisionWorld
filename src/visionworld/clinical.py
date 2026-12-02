"""Clinical field contract; measured samples are not a perceptual image."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class FieldSample:
    x_deg: float
    y_deg: float
    value_db: float

    def __post_init__(self):
        if not all(isfinite(x) for x in (self.x_deg, self.y_deg, self.value_db)):
            raise ValueError("Field samples must be finite; omit invalid samples")

@dataclass(frozen=True)
class VisualField:
    participant_id: str
    eye: str
    quantity: str
    samples: tuple[FieldSample, ...]

    def __post_init__(self):
        if self.eye not in {"OD", "OS"}:
            raise ValueError("eye must be OD or OS")
        if self.quantity not in {"threshold", "total_deviation"}:
            raise ValueError("Explicit sensitivity quantity required")
        if not self.participant_id or not self.samples:
            raise ValueError("Participant ID and valid samples required")

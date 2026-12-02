"""Minimal evaluation utilities."""
from math import isfinite

def assert_disjoint_participants(train, test):
    overlap = set(train) & set(test)
    if overlap:
        raise ValueError("Participant leakage detected")

def pointwise_mae(predicted, observed):
    if len(predicted) != len(observed) or not observed:
        raise ValueError("Aligned, nonempty sequences required")
    if not all(isfinite(x) for x in (*predicted, *observed)):
        raise ValueError("Filter invalid samples before evaluation")
    return sum(abs(p-o) for p,o in zip(predicted, observed)) / len(observed)

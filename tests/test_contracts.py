import pytest
from visionworld.clinical import FieldSample, VisualField
from visionworld.evaluation import assert_disjoint_participants, pointwise_mae

def test_field():
    field = VisualField("source:p1", "OD", "total_deviation",
                        (FieldSample(3, -3, -12),))
    assert field.samples[0].value_db == -12
    with pytest.raises(ValueError):
        VisualField("p1", "invalid", "threshold", field.samples)

def test_leakage():
    assert_disjoint_participants(["a"], ["b"])
    with pytest.raises(ValueError):
        assert_disjoint_participants(["a"], ["a"])

def test_mae():
    assert pointwise_mae([-10, -5], [-12, -5]) == 1
    with pytest.raises(ValueError):
        pointwise_mae([], [])

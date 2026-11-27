import pytest
from src.detectors import ZScoreDetector, ThresholdDetector

@pytest.fixture
def sample_values():
    values = [50, 51, 49, 50, 52, 48, 50, 51, 49, 50,
              50, 51, 49, 50, 52, 48, 50, 51, 49, 500]
    return values

def test_detector(sample_values):
    result = ZScoreDetector().detect(sample_values)
    assert result[19]
    assert result.sum() == 1

@pytest.mark.parametrize("threshold", [2, 3, 4])
def test_zscore_thresholds(threshold, sample_values):
    result = ZScoreDetector(threshold).detect(sample_values)
    assert result[19]

def test_threshold_detector(sample_values):
    result = ThresholdDetector(limit=100).detect(sample_values)
    assert result[19]
    assert result.sum() == 1

def test_identical_values():
    result = ZScoreDetector().detect([50] * 10)
    assert result.sum() == 0
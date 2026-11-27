import numpy as np
from src.utils import timer, log_call

class Detector():
    def detect(self, values):
        raise NotImplementedError

class ZScoreDetector(Detector):
    def __init__(self, threshold=3):
        self.threshold = threshold

    @timer
    @log_call
    def detect(self, values):
        np_values = np.array(values)
        mean = np.mean(np_values)
        std = np.std(np_values)
        if std == 0:
            return np.zeros(len(np_values), dtype=bool)
        else:
            z = (np_values - mean) / std
            return np.abs(z) > self.threshold

class ThresholdDetector(Detector):
    def __init__(self, limit):
        self.limit = limit

    @timer
    @log_call
    def detect(self, values):
        return np.array(values) > self.limit
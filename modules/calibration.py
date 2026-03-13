import numpy as np
from utils.math_utils import distance

class AdaptiveCalibration:

    def __init__(self):

        self.samples = []
        self.threshold = 0.2

    def collect(self,landmarks):

        wrist = landmarks[0]
        middle = landmarks[12]

        size = distance(wrist,middle)

        self.samples.append(size)

    def compute(self):

        avg = np.mean(self.samples)

        self.threshold = avg * 0.25

    def get(self):

        return self.threshold
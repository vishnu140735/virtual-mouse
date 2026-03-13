from utils.math_utils import distance

class AdaptiveThreshold:

    def calculate(self, landmarks):

        wrist = landmarks[0]
        middle = landmarks[12]

        hand_size = distance(wrist, middle)

        return hand_size * 0.3
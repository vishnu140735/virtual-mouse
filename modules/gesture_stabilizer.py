from collections import deque

class GestureStabilizer:

    def __init__(self, window=5):

        self.window = window
        self.history = deque(maxlen=window)

    def stabilize(self, gesture):

        if gesture is None:
            return None

        self.history.append(gesture)

        if len(self.history) < self.window:
            return None

        most_common = max(set(self.history), key=self.history.count)

        if self.history.count(most_common) > self.window // 2:
            return most_common

        return None
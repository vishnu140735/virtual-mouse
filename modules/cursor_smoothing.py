class CursorSmoothing:

    def __init__(self):

        self.prev_x = None
        self.prev_y = None

    def smooth(self, x, y, dragging=False):

        # stronger smoothing during normal movement
        if dragging:
            alpha = 0.6
        else:
            alpha = 0.85

        if self.prev_x is None:

            self.prev_x = x
            self.prev_y = y

            return x, y

        smooth_x = alpha * self.prev_x + (1 - alpha) * x
        smooth_y = alpha * self.prev_y + (1 - alpha) * y

        self.prev_x = smooth_x
        self.prev_y = smooth_y

        return smooth_x, smooth_y
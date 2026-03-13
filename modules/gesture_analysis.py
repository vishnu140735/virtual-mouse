from utils.math_utils import distance

class GestureAnalysis:

    def detect(self, landmarks, threshold):

        thumb = landmarks[4]
        index = landmarks[8]
        middle = landmarks[12]
        ring = landmarks[16]
        pinky = landmarks[20]

        thumb_tip = landmarks[4]
        thumb_base = landmarks[2]

        thumb_up = thumb_tip[1] < thumb_base[1]
        thumb_down = thumb_tip[1] > thumb_base[1]
        index_up = index[1] < landmarks[6][1]
        middle_up = middle[1] < landmarks[10][1]
        ring_up = ring[1] < landmarks[14][1]
        pinky_up = pinky[1] < landmarks[18][1]

        # thumb-middle distance
        pinch_middle = distance(thumb, middle)

        # drag gesture (very tight pinch)
        if pinch_middle < threshold * 0.5:
           return "drag"

            # left click
        if pinch_middle < threshold * 0.8:
           return "left_click"

        # Activate system
        if thumb_up and index_up and middle_up and ring_up and pinky_up:
            return "activate"

        # Deactivate system
        if not index_up and not middle_up and not ring_up and not pinky_up and not thumb_up:
            return "deactivate"

        # Screenshot (thumb + pinky)
        if thumb_up and pinky_up and not index_up and not middle_up and not ring_up:
            return "screenshot"

        # Left click (thumb + middle pinch)
        if pinch_middle < threshold * 0.6:
            return "left_click"

        # Cursor move
        if index_up and not middle_up and not pinky_up and not thumb_up and not ring_up:
            return "move"

        # Right click
        if index_up and middle_up and not ring_up:
            return "right_click"

        # Scroll
        if index_up and pinky_up :

            if index[1] < pinky[1] - 0:
                return "scroll_up"

            if index[1] > pinky[1] + 0:
                return "scroll_down"

        # Zoom in
        if index_up and middle_up and ring_up and not pinky_up :
            return "zoom_in"

        # Zoom out
        if index_up and middle_up and ring_up and pinky_up:
            return "zoom_out"
        
        # only thumb active
        if thumb_up and not index_up and not middle_up and not ring_up:
            return "volume_up"

        if thumb_down and not index_up and not middle_up and not ring_up:
           return "volume_down"

        return None
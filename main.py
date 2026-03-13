import cv2
import numpy as np

from modules.video_capture import VideoCapture
from modules.hand_tracking import HandTracking
from modules.gesture_analysis import GestureAnalysis
from modules.adaptive_threshold import AdaptiveThreshold
from modules.gesture_stabilizer import GestureStabilizer
from modules.cursor_smoothing import CursorSmoothing
from modules.command_execution import CommandExecution
from modules.temporal_filter import TemporalFilter
from modules.kalman_filter import KalmanFilter

FRAME_WIDTH = 640
FRAME_HEIGHT = 580
CONTROL_MARGIN = 100

camera = VideoCapture()
tracker = HandTracking()
gesture_detector = GestureAnalysis()
threshold_calc = AdaptiveThreshold()
stabilizer = GestureStabilizer()
smoother = CursorSmoothing()
temporal_filter = TemporalFilter()
kalman = KalmanFilter()
executor = CommandExecution()

system_active = True

print("System Started")

while True:

    frame = camera.get_frame()

    frame = cv2.resize(frame, (FRAME_WIDTH, FRAME_HEIGHT))

    frame, landmarks = tracker.detect(frame)

    cv2.rectangle(
        frame,
        (CONTROL_MARGIN, CONTROL_MARGIN),
        (FRAME_WIDTH - CONTROL_MARGIN, FRAME_HEIGHT - CONTROL_MARGIN),
        (255, 0, 255),
        2
    )

    command="None"
    

    if landmarks:

        threshold = threshold_calc.calculate(landmarks)

        raw_gesture = gesture_detector.detect(landmarks, threshold)

        gesture = stabilizer.stabilize(raw_gesture)

        gesture = temporal_filter.filter(gesture)

        if gesture == "deactivate":
            system_active = False
            

        if gesture == "activate":
            system_active = True
            

        index = landmarks[8]

        x = int(index[0] * FRAME_WIDTH)
        y = int(index[1] * FRAME_HEIGHT)

        mapped_x = np.interp(
            x,
            (CONTROL_MARGIN, FRAME_WIDTH - CONTROL_MARGIN),
            (0, 1)
        )

        mapped_y = np.interp(
            y,
            (CONTROL_MARGIN, FRAME_HEIGHT - CONTROL_MARGIN),
            (0, 1)
        )

        dragging=executor.dragging

        smooth_x, smooth_y = smoother.smooth(mapped_x, mapped_y,dragging)

        dead_zone = 0.01

        if abs(mapped_x - smooth_x) < dead_zone:
          smooth_x = smoother.prev_x

        if abs(mapped_y - smooth_y) < dead_zone:
          smooth_y = smoother.prev_y

        smooth_x, smooth_y = kalman.filter(smooth_x, smooth_y)

        if system_active:

            executor.move_cursor(smooth_x, smooth_y)

            if gesture == "drag":
                executor.start_drag()
                command="Dragging"

            elif gesture == "left_click":
                executor.left_click()
                command="left click"

            elif gesture == "right_click":
                executor.right_click()
                command="right click"

            elif gesture == "scroll_up":
                executor.scroll_up()
                command="scroll up"

            elif gesture == "scroll_down":
                executor.scroll_down()
                command="scroll down"

            elif gesture == "zoom_in":
                executor.zoom_in()
                command="zoom in"

            elif gesture == "zoom_out":
                executor.zoom_out()
                command="zoom out"

            elif gesture == "screenshot":
                executor.screenshot()
                command="Screenshot"

        else:

            executor.stop_drag()

    status = "ACTIVE" if system_active else "PAUSED"

    cv2.putText(
        frame,
        f"System: {status}",
        (10, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
    frame,
    f"Command: {command}",
    (10,40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0,255,0),
    2
)

    cv2.imshow("Virtual Mouse System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
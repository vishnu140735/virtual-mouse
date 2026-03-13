import pyautogui
import time
import datetime
import math

pyautogui.FAILSAFE = False


class CommandExecution:

    def __init__(self):

        self.screen_w, self.screen_h = pyautogui.size()

        self.last_click = 0
        self.last_screenshot = 0
        self.last_volume=0
        self.last_action_time=0
        self.drag_delay=0.25
        self.action_delay=0.25

        self.dragging = False
        self.drag_start_time= None
        

    def move_cursor(self, x, y):

        if x is None or y is None:
            return

        x = max(0, min(1, x))
        y = max(0, min(1, y))

        screen_x = int(x * self.screen_w)
        screen_y = int(y * self.screen_h)

        pyautogui.moveTo(screen_x, screen_y)
    
    def left_click(self):

        current=time.time()

        if current - self.last_action_time > self.action_delay:

            pyautogui.click()

            self.last_action_time = current

    def right_click(self):

        if time.time() - self.last_action_time > self.action_delay:

            pyautogui.rightClick()

            self.last_action_time= time.time()

    def start_drag(self):

     current_time = time.time()

     if self.drag_start_time is None:
        self.drag_start_time = current_time

     # start drag only if pinch held long enough
     if not self.dragging and (current_time - self.drag_start_time) > self.drag_delay:

        pyautogui.mouseDown()
        self.dragging = True


    def stop_drag(self):

     self.drag_start_time = None

     if self.dragging:

        pyautogui.mouseUp()
        self.dragging = False

    def scroll_up(self):
        current=time.time()

        if current - self.last_action_time > self.action_delay:
           pyautogui.scroll(50)
           self.last_action_time = current


    def scroll_down(self):
        current=time.time()

        if current - self.last_action_time > self.action_delay:
           pyautogui.scroll(-50)
           self.last_action_time = current


    def zoom_in(self):
        current=time.time()

        if current - self.last_action_time > self.action_delay:
          pyautogui.hotkey('ctrl', '+')
          self.last_action_time = current

    def zoom_out(self):
        current=time.time()

        if current - self.last_action_time > self.action_delay:
          pyautogui.hotkey('ctrl', '-')
          self.last_action_time = current

    def volume_up(self):

       if time.time() - self.last_volume > 0.3:

         pyautogui.press("volumeup")
         self.last_volume = time.time()


    def volume_down(self):

       if time.time() - self.last_volume > 0.3:

         pyautogui.press("volumedown")
         self.last_volume = time.time()    
  
    def screenshot(self):

        if time.time() - self.last_screenshot < 2:
            return

        filename = f"screenshot_{int(time.time())}.png"

        img = pyautogui.screenshot()

        img.save(filename)

        print("Screenshot saved:", filename)

        self.last_screenshot = time.time()


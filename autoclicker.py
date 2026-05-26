from time import sleep
from threading import Thread
from pynput.mouse import Button, Controller
from pynput.keyboard import Listener, KeyCode

delay = 0.01
btn = Button.right
toggleKey = KeyCode(char="[")
stopKey = KeyCode(char="]")

class ClickMouse(Thread):
    def __init__(self, delay, button):
        super(ClickMouse, self).__init__()
        self.delay = delay
        self.button = button
        self.running = False
        self.program_running = True
  
    def start_clicking(self):
        self.running = True
  
    def stop_clicking(self):
        self.running = False
  
    def exit(self):
        self.stop_clicking()
        self.program_running = False

    def run(self):
        while self.program_running:
            while self.running:
                Controller().click(self.button)
                sleep(self.delay)
            sleep(0.1)

click_thread = ClickMouse(delay, btn)
click_thread.start()

def on_press(key): 
    if key == toggleKey:
        if click_thread.running:
            print("\rNot Clicking", end="")
            click_thread.stop_clicking()
        else:
            print("\rClicking    ", end="")
            click_thread.start_clicking()

    elif key == stopKey:
        click_thread.exit()
        listener.stop()
  
with Listener(on_press=on_press) as listener:
    listener.join()
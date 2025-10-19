# screenshot app with python
import time
import pyautogui

def screenshot():
    name = int(round(time.time() * 1000))
    name = 'C:/Users/omuet/OneDrive/Pictures/Screenshots//{}.png'.format(name)
    time.sleep(5)
    img  = pyautogui.screenshot(name)
    img.show()
    
screenshot()
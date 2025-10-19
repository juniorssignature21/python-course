# screenshot app with python
import time
import pyautogui
import tkinter as tk

def screenshot():
    name = int(round(time.time() * 1000))
    name = 'C:/Users/omuet/OneDrive/Pictures/Screenshots//{}.png'.format(name)
    time.sleep(5)
    img  = pyautogui.screenshot(name)
    img.show()
    
root = tk.Tk()
root.title("Screenshot App")
frame = tk.Frame(root)
frame.pack()

button = tk.Button(
    frame,
    text="Take Screenshot",
    command=screenshot
)

button.pack(side=tk.LEFT)

close = tk.Button(
    frame,
    text="QUIT",
    command=root.destroy
)
close.pack(side=tk.LEFT)

root.mainloop()
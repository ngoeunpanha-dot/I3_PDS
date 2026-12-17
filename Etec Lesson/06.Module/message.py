import pyautogui
import time

message = "#Hello! Miss Universe, Hola Puerto Rico"

print("You have 2s to prepare message")
time.sleep(10)   #Switch to Your Chat Window


for i in range(100):
    pyautogui.write(message)
    pyautogui.press("enter")
    time.sleep(0.5)







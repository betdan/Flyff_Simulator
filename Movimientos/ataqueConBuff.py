import pyautogui
import time

# Desactivar la característica fail-safe
pyautogui.FAILSAFE = False

from utils.config import Config

def ataqueConBuff():
    config = Config()
    debug = config.debug
    pyautogui.press('c')
    time.sleep(5)
    pyautogui.press('c')
    time.sleep(5)

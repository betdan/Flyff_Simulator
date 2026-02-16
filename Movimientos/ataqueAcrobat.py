import pyautogui
import time

# Desactivar la característica fail-safe
pyautogui.FAILSAFE = False

def ataqueAcrobat(tiempo, debug):
    if debug: print("Ataque")
    time.sleep(tiempo)



import pyautogui

# Desactivar la característica fail-safe
pyautogui.FAILSAFE = False

from utils.config import Config

def presionaTecla(tecla):
    config = Config()
    debug = config.debug
    if debug: print("presionaTecla")
    # Presiona la tecla
    pyautogui.keyDown(tecla)
    # Suelta la tecla
    pyautogui.keyUp(tecla)


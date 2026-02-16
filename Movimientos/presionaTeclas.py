import pyautogui
import time

# Desactivar la característica fail-safe
pyautogui.FAILSAFE = False

from utils.config import Config

def cambiarVentana():
    config = Config()
    debug = config.debug
    if debug:
        print("cambiarVentana")

    # Presionar Alt + Tab
    try:
        pyautogui.keyDown('alt')
        time.sleep(0.1)
        pyautogui.keyDown('tab')
        pyautogui.keyUp('tab')
        pyautogui.keyUp('alt')
        time.sleep(0.3)

    except Exception as e:
        print("Error al cambiar de ventana:", e)

def regresaVentana():
    config = Config()
    debug = config.debug
    if debug:
        print("regresaVentana")

    # Presionar Alt + Tab
    try:
        pyautogui.keyDown('alt')
        time.sleep(0.1)
        pyautogui.keyDown('tab')
        pyautogui.keyUp('tab')
        pyautogui.keyUp('alt')
        time.sleep(0.3)

    except Exception as e:
        print("Error al cambiar de ventana:", e)

def tiempoEspera(tiempo):
    config = Config()
    debug = config.debug
    if debug:
        print("tiempoEspera")

    # Presionar Alt + Tab
    try:
        time.sleep(tiempo)

    except Exception as e:
        print("Error al esperar:", e)
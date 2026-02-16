import pygetwindow as gw
import pyautogui
import cv2
import numpy as np

from PIL import ImageGrab

# Desactivar la característica fail-safe
pyautogui.FAILSAFE = False

from utils.config import Config

def seleccionaVentana():
    config = Config()
    debug = config.debug
    programa = config["programa"]

    # Obtén todas las ventanas con el título 'Microsoft Edge'
    _windows = gw.getWindowsWithTitle(programa)

    # Verifica si hay al menos una ventana de Microsoft Edge
    if _windows:
        # Obtiene la primera ventana de Microsoft Edge
        _windows = _windows[0]

        # Activa la ventana
        _windows.activate()
        return True
    else:
        print("No se encontraron ventanas abiertas.")
        return False

def seleccionaVentanaRM():
    config = Config()
    debug = config.debug
    programa = config["programaRM"]

    # Obtén todas las ventanas con el título 'Microsoft Edge'
    _windows = gw.getWindowsWithTitle(programa)

    # Verifica si hay al menos una ventana de Microsoft Edge
    if _windows:
        # Obtiene la primera ventana de Microsoft Edge
        _windows = _windows[0]

        # Activa la ventana
        _windows.activate()
        return True
    else:
        print("No se encontraron ventanas abiertas.")
        return False
import pygetwindow as gw
import pyautogui
import cv2
import numpy as np

from PIL import ImageGrab
from Analizar import seleccionMob, capturaVida
from Movimientos import presionaTecla

from utils.config import Config

def tomarCaptura():
    config = Config()
    debug = config.debug
    img_screenshot = config["folder_images"] + config["images"]["img_screenshot"]
    programa = config["programa"]

    if debug: print("<<<< Función: tomarCaptura >>>>")
    if debug: print("Parametros: img_screenshot[" + img_screenshot + "], " + "programa[" + programa + "]")

    if not capturaVida.capturaVida():
        #print("Curandose")
        presionaTecla.presionaTecla("1")

    # Obtén todas las ventanas con el título 'Microsoft Edge'
    _windows = gw.getWindowsWithTitle(programa)

    # Verifica si hay al menos una ventana de Microsoft Edge
    if _windows:
        if debug: print("Ventana activa")
        # Obtiene la primera ventana de Microsoft Edge
        _windows = _windows[0]

        # Activa la ventana
        _windows.activate()
        # Captura la ventana de Microsoft Edge y guárdala como una imagen
        screenshot = pyautogui.screenshot(region=(_windows.left, _windows.top, _windows.width, _windows.height))

        # Guarda Imagen
        screenshot.save(img_screenshot)

        return True
    else:
        if debug: print("Error: No se encontraron ventanas abiertas.")
        return False

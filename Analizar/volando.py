import cv2
import numpy as np
import pyautogui
import mss
from Movimientos import presionaTecla, presionaTeclas, esperar

from utils.config import Config

def volando():
    config = Config()
    debug = config.debug
    if debug: print("volando")
    
    presionaTecla.presionaTecla("i", debug)
    
    esperar.esperar(0.5, debug)

    img_patron_path = config["folder_images"] + config["images"]["img_volando"]
    if debug: print("img_patron_path:", img_patron_path)

    # Cargar la imagen de la plantilla en color
    template = cv2.imread(img_patron_path)

    # Verificar si la imagen de la plantilla se cargó correctamente
    if template is None:
        print("Error: No se pudo cargar la imagen de la plantilla.")
        return False

    # Convertir la imagen de la plantilla a escala de grises
    template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

    # Dimensiones de pantalla
    screen_width, screen_height = pyautogui.size()
    region = {
        "top": 0,
        "left": int(screen_width // 2),
        "width": int(screen_width // 2),
        "height": int(screen_height // 2)
    }
    
    # Captura de pantalla con MSS
    with mss.mss() as sct:
        sct_img = sct.grab(region)
        screen = np.array(sct_img)
        screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

        if debug: cv2.imwrite(config["folder_images"] + "screenshot_volando.png", screen)


    # Obtener la captura de pantalla en color
    screen = np.array(pyautogui.screenshot())

    # Convertir la captura de pantalla a escala de grises
    screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

    # Realizar la búsqueda de la plantilla en la pantalla
    res = cv2.matchTemplate(screen_gray, template_gray, cv2.TM_CCOEFF_NORMED)
    loc = np.where(res >= 0.95)

    if debug: print("loc:", loc)
    
    presionaTecla.presionaTecla("i", debug)

    if len(loc[0]) > 0:
        if debug: print("Encontro el patron de volando")
        return True
    else:
        if debug: print("No encontro el patron de volando")
        return False

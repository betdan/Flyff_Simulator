import pyautogui
import numpy as np
import cv2
from Movimientos import darBuff, ataqueConBuff
from Movimientos.movement_manager import movement_manager as mov

# Desactivar la característica fail-safe
pyautogui.FAILSAFE = False

from utils.config import Config

def capturaPartner():
    config = Config()
    debug = config.debug
    result = False
    img_patrones_partners = config["images"]["images_patron_partners"]
    if debug: print("<<<<< Funcion analizaSeleccionMob >>>>>>")

    try:

        for Nombre, detalles in img_patrones_partners.items():
            img_patron_ataque_nombre = config["folder_images"] + config["folder_images_partners"] + detalles["Nombre"]
            if debug: print("img_patron_ataque_nombre:", img_patron_ataque_nombre)
            img_patron_ataque_estado = detalles["Estado"]
            if debug: print("img_patron_ataque_estado:", img_patron_ataque_estado)

            if img_patron_ataque_estado:
                # Cargar la imagen a buscar en escala de grises
                template = cv2.imread(img_patron_ataque_nombre, cv2.IMREAD_GRAYSCALE)

                # Obtener la captura de pantalla en color
                screen = np.array(pyautogui.screenshot())

                # Convertir la captura de pantalla a escala de grises
                screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

                # Realizar la búsqueda de la plantilla en la pantalla
                res = cv2.matchTemplate(screen_gray, template, cv2.TM_CCOEFF_NORMED)
                loc = np.where(res >= 0.8)

                if debug: print("loc[" + str(loc)+ "]")

                if len(loc[0]) > 0:
                    result = True
                    break
                else:
                    result = False
        return result
    except Exception as e:
        print(f"Error: {str(e)}")
        return False
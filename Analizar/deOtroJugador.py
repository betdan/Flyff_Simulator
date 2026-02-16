import cv2
import numpy as np
import pyautogui

from utils.config import Config

def deOtroJugador(screenshot=None):
    config = Config()
    debug = config.debug
    if debug: print("deOtroJugador")

    img_patron_path = config["folder_images"] + config["images"]["img_no_puedes_atacar_otro_jugador"]
    if debug: print("img_patron_path:", img_patron_path)

    # Cargar la imagen de la plantilla en color
    template = cv2.imread(img_patron_path)

    # Verificar si la imagen de la plantilla se cargó correctamente
    if template is None:
        print("Error: No se pudo cargar la imagen de la plantilla.")
        return False

    # Convertir los píxeles rojos a amarillo en la imagen de la plantilla
    template_hsv = cv2.cvtColor(template, cv2.COLOR_BGR2HSV)
    bajo_rojo = np.array([0, 140, 140])
    alto_rojo = np.array([5, 255, 255])
    mascara_roja = cv2.inRange(template_hsv, bajo_rojo, alto_rojo)
    template[mascara_roja > 0] = [0, 255, 255]  # Amarillo en BGR

    # Convertir la imagen de la plantilla a escala de grises
    template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

    # Obtener la captura de pantalla en color
    if screenshot is None:
        screen = np.array(pyautogui.screenshot())
    else:
        screen = screenshot

    # Convertir la captura de pantalla a escala de grises
    screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

    # Realizar la búsqueda de la plantilla en la pantalla
    res = cv2.matchTemplate(screen_gray, template_gray, cv2.TM_CCOEFF_NORMED)
    loc = np.where(res >= 0.8)

    if debug: print("loc:", loc)

    if len(loc[0]) > 0:
        if debug: print("Encontro el patron de deOtroJugador")
        return True
    else:
        if debug: print("No encontro el patron de deOtroJugador")
        return False

import cv2
import numpy as np
import pyautogui
import json

from utils.config import Config

def capturaMensaje():
    config = Config()
    debug = config.debug
    if debug: print("capturaMensaje")

    IsCapturaMensaje = config["capturaMensaje"]
    if not IsCapturaMensaje:
        return False

    img_patron_path = config["folder_images"] + config["images"]["img_mensaje"]
    if debug: print("img_patron_path:", img_patron_path)

    template = cv2.imread(img_patron_path)
    if template is None:
        print("Error: No se pudo cargar la imagen de la plantilla.")
        return False

    template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

    screen_width, screen_height = pyautogui.size()

    height_captura = int(screen_height * 0.75)
    y_inicio = int(screen_height * 0.25)

    width_captura = int(screen_width * 0.5)
    x_inicio = int((screen_width - width_captura) / 2)

    region = (x_inicio, y_inicio, width_captura, height_captura)

    if debug: print("region:", region)

    screen = np.array(pyautogui.screenshot(region=region))
    screen_bgr = cv2.cvtColor(screen, cv2.COLOR_RGB2BGR)
    screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)

    bajo_verde = np.array([40, 40, 40])
    alto_verde = np.array([80, 255, 255])

    mascara_verde = cv2.inRange(screen_hsv, bajo_verde, alto_verde)

    img_mod = np.zeros_like(screen_bgr)
    img_mod[mascara_verde > 0] = [255, 255, 255]

    screen_gray = cv2.cvtColor(img_mod, cv2.COLOR_BGR2GRAY)

    res = cv2.matchTemplate(screen_gray, template_gray, cv2.TM_CCOEFF_NORMED)
    loc = np.where(res >= 0.95)

    if debug: print("coincidencias:", len(loc[0]))

    if len(loc[0]) > 0:
        if debug: print("✔ Se encontró el patrón de mensaje")
        return True
    else:
        if debug: print("✖ No se encontró el patrón de mensaje")
        return False



if __name__ == "__main__":
    from utils.config import Config
    resultado = capturaMensaje()
    print("Resultado capturaMensaje:", resultado)
    

import cv2
import numpy as np
import pyautogui

from utils.config import Config

def capturaMuerte():
    config = Config()
    debug = config.debug
    if debug: print("capturaMuerte")

    # Ruta de la imagen patrón
    img_patron_path = config["folder_images"] + config["images"]["img_muerto"]
    if debug: print("img_patron_path:", img_patron_path)

    # Cargar la imagen de la plantilla en color
    template = cv2.imread(img_patron_path)

    # Verificar si la imagen de la plantilla se cargó correctamente
    if template is None:
        print("Error: No se pudo cargar la imagen de la plantilla.")
        return False

    # Convertir la plantilla a escala de grises
    template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

    # Capturar solo la parte superior y centrada de la pantalla
    screen_width, screen_height = pyautogui.size()
    width_captura = screen_width // 2
    height_captura = screen_height // 2

    # Calcular coordenada X para centrar
    x = (screen_width - width_captura) // 2
    y = 0

    # Región de captura (x, y, width, height)
    region = (x, y, width_captura, height_captura)

    # Captura de pantalla en memoria
    screen = np.array(pyautogui.screenshot(region=region))

    # Guardar captura (opcional para debug)
    if debug:
        pyautogui.screenshot(config["folder_images"] + "capturaMuerte.png", region=region)

    # Convertir la captura de pantalla a escala de grises
    screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

    # Realizar la búsqueda de la plantilla en la pantalla
    res = cv2.matchTemplate(screen_gray, template_gray, cv2.TM_CCOEFF_NORMED)
    loc = np.where(res >= 0.9)  # Umbral 90%

    if debug: print("loc:", loc)

    # Validar si se encontró coincidencia
    if len(loc[0]) > 0:
        if debug: print("Se encontró el patrón de 'muerte'")
        return True
    else:
        if debug: print("No se encontró el patrón de 'muerte'")
        return False
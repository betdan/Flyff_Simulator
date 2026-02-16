import cv2
import numpy as np
import pyautogui
import json



from utils.config import Config

def capturaSinMP():
    config = Config()
    debug = config.debug
    if debug: print("capturaSinMP")

    img_patron_path = config["folder_images"] + config["images"]["img_sin_mp"]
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

    # Coordenadas pantallas
    screen_width, screen_height = pyautogui.size()
    # Capturar la parte inferior (30% de la altura)
    height_captura = int(screen_height * 0.30)
    width_captura = int(screen_width * 1.0)  # 100% del ancho
    x_inicio = 0
    y_inicio = screen_height - height_captura  # Empieza desde la parte inferior

    region = (x_inicio, y_inicio, width_captura, height_captura)

    # Obtener la captura de pantalla en color
    screen = np.array(pyautogui.screenshot(region=region))
    screen_bgr = cv2.cvtColor(screen, cv2.COLOR_RGB2BGR)
    screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)

    # Máscaras de colores
    bajo_rojo1, alto_rojo1 = np.array([0, 50, 50]), np.array([10, 255, 255])
    bajo_rojo2, alto_rojo2 = np.array([170, 50, 50]), np.array([255, 255, 255])

    mascara_roja = cv2.bitwise_or(
        cv2.inRange(screen_hsv, bajo_rojo1, alto_rojo1),
        cv2.inRange(screen_hsv, bajo_rojo2, alto_rojo2)
    )

    img_mod = np.zeros_like(screen_bgr)
    img_mod[mascara_roja > 0] = [255, 255, 255]      # Rojo -> Blanco
    cv2.imwrite("Images\\" + "mascara_final_capturaSinMP.png", img_mod)

    # Convertir la captura de pantalla a escala de grises
    screen_gray = cv2.cvtColor(screen, cv2.COLOR_BGR2GRAY)

    # Realizar la búsqueda de la plantilla en la pantalla
    res = cv2.matchTemplate(screen_gray, template_gray, cv2.TM_CCOEFF_NORMED)
    loc = np.where(res >= 0.8)

    if debug: print("loc:", loc)

    if len(loc[0]) > 0:
        if debug: print("Encontró el patrón de 'sin mp'")
        return True
    else:
        if debug: print("No encontró el patrón de 'sin mp'")
        return False


if __name__ == "__main__":
    from utils.config import Config
    config = Config()
    capturaSinMP()

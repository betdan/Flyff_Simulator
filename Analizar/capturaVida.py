import numpy as np
import cv2

from utils.config import Config

def capturaVida():
    config = Config()
    debug = config.debug
    img_patrones_vida = config["images"]["images_vida"]
    images_patrones_activos = {k: v for k, v in img_patrones_vida.items() if v["Estado"]}

    if debug: print("<<<<< Funcion capturaVida >>>>>>")

    try:
        import pyautogui

        screen_width, screen_height = pyautogui.size()

        width_captura = int(screen_width) / 5
        height_captura = int(screen_height) / 2.1
        x_inicio, y_inicio = 0, height_captura

        region = (x_inicio, y_inicio, width_captura, height_captura)

        screen = np.array(pyautogui.screenshot(region=region))

        screen_bgr = cv2.cvtColor(screen, cv2.COLOR_RGB2BGR)
        screen_hsv = cv2.cvtColor(screen_bgr, cv2.COLOR_BGR2HSV)

        bajo_rojo1, alto_rojo1 = np.array([0, 50, 50]), np.array([10, 255, 255])
        bajo_rojo2, alto_rojo2 = np.array([170, 50, 50]), np.array([255, 255, 255])
        bajo_verde, alto_verde = np.array([40, 40, 40]), np.array([80, 255, 255]) 
        bajo_marron, alto_marron = np.array([10, 100, 20]), np.array([20, 255, 200])
        bajo_amarillo, alto_amarillo = np.array([22, 85, 85]), np.array([30, 255, 255])

        mascara_roja = cv2.bitwise_or(
            cv2.inRange(screen_hsv, bajo_rojo1, alto_rojo1),
            cv2.inRange(screen_hsv, bajo_rojo2, alto_rojo2)
        )
        mascara_verde = cv2.inRange(screen_hsv, bajo_verde, alto_verde)
        mascara_marron = cv2.inRange(screen_hsv, bajo_marron, alto_marron)
        mascara_amarilla = cv2.inRange(screen_hsv, bajo_amarillo, alto_amarillo)

        img_mod = np.zeros_like(screen_bgr)
        img_mod[mascara_marron > 0] = [0, 0, 0]          # Marrón -> Negro
        img_mod[mascara_verde > 0] = [0, 0, 0]           # Verde a -> Negro
        img_mod[mascara_amarilla > 0] = [0, 0, 0]        # Amarillo -> Negro
        img_mod[mascara_roja > 0] = [255, 255, 255]      # Rojo -> Blanco

        screen_gray = cv2.cvtColor(img_mod, cv2.COLOR_BGR2GRAY)

        if debug: cv2.imwrite(config["folder_images"] + config["folder_images_debug"] + "screenshot_capturaVida_masked.png",img_mod)

        mean_value = np.mean(screen_gray)

        if debug:
            print(f"Valor medio: {mean_value}")

        if mean_value <= 2:
            return True

        templates = {}
        for Nombre, detalles in images_patrones_activos.items():
            img_path = (config["folder_images"] + config["folder_images_vida"] + detalles["Nombre"])
            templates[Nombre] = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

        for Nombre, template_gray in templates.items():
            res = cv2.matchTemplate(screen_gray, template_gray, cv2.TM_CCOEFF_NORMED)
            loc = np.where(res >= 0.85)

            if debug: print(f"loc[{Nombre}]: {loc}")

            if len(loc[0]) > 0:
                return True

        return False

    except Exception as e:
        print(f"Error: {str(e)}")
        return True
